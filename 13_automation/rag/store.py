"""建立可重建的 FTS5／向量索引，依當次允許的來源開啟唯讀查詢。"""
import json
import os
import re
import sqlite3
import tempfile
from pathlib import Path
from contextlib import closing

from chunks import EXTRA, ks, split
from embedding import Embedder, cache_vectors

CONFIG=Path("13_automation/rag/config.json")
DATABASE=ks.CACHE/"rag.sqlite"


def corpus(root):
    cfg=json.loads((root/CONFIG).read_text())
    docs=ks.documents(root,EXTRA)
    items={}
    for doc in docs.values():
        for item in split(doc,cfg["chunk_size"],cfg["overlap"]):
            key=f'{item["id"]}:{item["start"]}-{item["end"]}'
            items[key]=item
    stamp=ks.digest(ks.encode(["rag-v1",cfg,ks.index_rows(docs),sorted(items)]).encode())
    return cfg,items,stamp


def features(item):
    body=re.sub(r"^文件版本 .*?$","",item["text"],flags=re.M)
    body=re.sub(r"\]\([^)]+\)","]",body)
    return " ".join([item["title"],*item["heading"],body])


def build(root):
    cfg,items,stamp=corpus(root)
    model=Embedder(cfg)
    path=root/DATABASE
    path.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        target=Path(tmp)/"new.sqlite"
        db=sqlite3.connect(target)
        try:
            db.execute("CREATE TABLE vectors(key TEXT PRIMARY KEY,vector TEXT NOT NULL)")
            if path.exists():
                with closing(sqlite3.connect(path.as_uri()+"?mode=ro",uri=True)) as old:
                    # Only import currently eligible keys, never copy deleted vectors or old pages.
                    wanted={ks.digest((model.signature+"\0"+features(c)).encode()) for c in items.values()}
                    db.executemany("INSERT INTO vectors VALUES (?,?)",(r for r in old.execute("SELECT key,vector FROM vectors") if r[0] in wanted))
            mapping,count=cache_vectors(db,model,[features(c) for c in items.values()],cfg["batch_size"])
            db.execute("CREATE TABLE chunks (id TEXT PRIMARY KEY, vector_key TEXT NOT NULL)")
            db.execute("CREATE TABLE meta (stamp TEXT, model TEXT, version TEXT)")
            db.execute("INSERT INTO meta VALUES (?,?,?)",(stamp,model.model,cfg["version"]))
            db.execute("CREATE VIRTUAL TABLE words USING fts5(heading, body, id UNINDEXED)")
            for key,c in items.items():
                body=features(c)
                db.execute("INSERT INTO chunks VALUES (?,?)",(key,mapping[body]))
                db.execute("INSERT INTO words VALUES (?,?,?)",(" ".join(ks.tokens(" ".join(c["heading"])))," ".join(ks.tokens(body)),key))
            db.commit()
        finally:
            db.close()
        os.replace(target,path)
    return {"chunks":len(items),"new_vectors":count,"model":model.model,"version":cfg["version"]}


class Store:
    def __init__(self, root):
        cfg,self.items,stamp=corpus(root)
        self.model=Embedder(cfg)
        self.db=sqlite3.connect((root/DATABASE).as_uri()+"?mode=ro",uri=True)
        if self.db.execute("SELECT stamp FROM meta").fetchone()!=(stamp,):
            self.db.close()
            raise ValueError("來源或設定已變更，須重建 RAG 索引")

    def eligible(self, kind=None,status=None,tag=None,decision=None,document=None):
        return {k for k,c in self.items.items() if (not kind or c["kind"]==kind)
                and (not status or c["status"]==status) and (not tag or tag in c["tags"])
                and (not decision or decision in c["decisions"]) and (not document or document==c["id"])}

    def vector_search(self, question, allowed):
        q=self.model.vector(question)
        scores=[]
        for key,raw in self.db.execute("SELECT c.id,v.vector FROM chunks c JOIN vectors v ON v.key=c.vector_key"):
            if key in allowed:
                similarity=sum(a*b for a,b in zip(q,json.loads(raw),strict=True))
                if similarity>0:
                    scores.append((key,similarity))
        return sorted(scores,key=lambda x:(-x[1],x[0]))

    def keyword_search(self, question, allowed):
        words=ks.terms(question)
        if not words:
            return []
        expression=" OR ".join('"'+w+'"' for w in words)
        return [r[0] for r in self.db.execute("SELECT id FROM words WHERE words MATCH ? ORDER BY bm25(words,3,1),rowid",(expression,)) if r[0] in allowed]
