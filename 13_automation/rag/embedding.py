"""離線批次 embedding。模型簽章包含影響向量的全部設定。"""
import collections
import hashlib
import math
import re

from chunks import ks


class Embedder:
    def __init__(self, cfg):
        self.model = cfg["model"]
        self.dim = cfg["dimensions"]
        self.groups = cfg["concepts"] if self.model == "xk-bilingual-concepts" else []
        if self.model not in ("xk-bilingual-concepts","xk-token-hash") or not 64 <= self.dim <= 4096 or len(self.groups)>=self.dim:
            raise ValueError("不支援的 embedding 設定")
        self.signature = ks.digest(ks.encode([self.model,cfg["version"],self.dim,self.groups]).encode())

    def batch(self, texts):
        return [self.vector(text) for text in texts]

    def vector(self, text):
        text = text.casefold()
        vec = [0.0]*self.dim
        for i, group in enumerate(self.groups):
            if any(w.casefold() in text for w in group):
                vec[i] = 4.0
        for term,count in collections.Counter(t for t in ks.tokens(text) if len(t)>1).items():
            key=int.from_bytes(hashlib.blake2s(term.encode(),digest_size=4).digest(),"big")
            vec[len(self.groups)+key%(self.dim-len(self.groups))] += (1 if key%2 else -1)*(1+math.log(count))
        norm=math.sqrt(sum(x*x for x in vec)) or 1
        return [x/norm for x in vec]


def cache_vectors(db, model, texts, batch_size):
    if batch_size < 1:
        raise ValueError("batch_size 必須大於零")
    db.execute("CREATE TABLE IF NOT EXISTS vectors (key TEXT PRIMARY KEY, vector TEXT NOT NULL)")
    keyed={ks.digest((model.signature+"\0"+text).encode()):text for text in texts}
    existing={r[0] for r in db.execute("SELECT key FROM vectors")}
    missing=sorted(keyed.keys()-existing)
    for i in range(0,len(missing),batch_size):
        keys=missing[i:i+batch_size]
        vectors=model.batch([keyed[k] for k in keys])
        db.executemany("INSERT INTO vectors VALUES (?,?)",[(k,ks.encode(v)) for k,v in zip(keys,vectors,strict=True)])
    db.executemany("DELETE FROM vectors WHERE key=?",[(k,) for k in existing-keyed.keys()])
    return {text:k for k,text in keyed.items()},len(missing)
