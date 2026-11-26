import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"rag"))
import chunks


class ChunkTests(unittest.TestCase):
    def test_structure_and_provenance(self):
        docs=chunks.ks.documents(chunks.ks.ROOT,chunks.EXTRA)
        doc=docs["XK-DOC-0030"]
        items=list(chunks.split(doc,120,20))
        table=next(c for c in items if "| R01" in c["text"])
        self.assertIn("| R06",table["text"])
        self.assertEqual(table["heading"],["服務目錄"])
        for item in items:
            lines=(chunks.ks.ROOT/item["path"]).read_text().splitlines()
            self.assertEqual(item["text"],"\n".join(lines[item["start"]-1:item["end"]]))
        doc=docs["XK-PRJ-0002"]
        item=next(c for c in chunks.split(doc,30,0) if "1. 以營收" in c["text"])
        self.assertIn("4. ",item["text"])

class EmbeddingTests(unittest.TestCase):
    def test_batch_incremental_and_model_change(self):
        import json, sqlite3
        from embedding import Embedder,cache_vectors
        cfg=json.loads((chunks.ks.ROOT/"13_automation/rag/config.json").read_text())
        model=Embedder(cfg)
        a,b,c=model.batch(["品牌色票","brand colors","database"])
        self.assertGreater(sum(x*y for x,y in zip(a,b)),sum(x*y for x,y in zip(a,c)))
        with sqlite3.connect(":memory:") as db:
            self.assertEqual(cache_vectors(db,model,["A","A","B"],1)[1],2)
            self.assertEqual(cache_vectors(db,model,["A","C"],2)[1],1)
            self.assertEqual(cache_vectors(db,Embedder(dict(cfg,model="xk-token-hash")),["A","C"],2)[1],2)
            self.assertEqual(db.execute("select count(*) from vectors").fetchone()[0],2)

class RetrievalTests(unittest.TestCase):
    def setUp(self):
        import json, shutil, tempfile
        from store import CONFIG, build
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name).resolve()
        paths=[chunks.ks.POLICY,chunks.EXTRA,CONFIG,Path("13_automation/rag/questions.json")]
        docs=chunks.ks.documents(chunks.ks.ROOT,chunks.EXTRA)
        paths.extend(Path(d[k]) for d in docs.values() for k in ("path","source"))
        for path in set(paths):
            dest=self.root/path
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(chunks.ks.ROOT/path,dest)
        self.assertGreater(build(self.root)["new_vectors"],0)
        self.assertEqual(build(self.root)["new_vectors"],0)

    def test_revoke_and_rebuild(self):
        import json
        from store import DATABASE, Store, build
        p=self.root/chunks.EXTRA
        rules=json.loads(p.read_text())
        rel="04_products/ai-assistant.md"
        del rules[rel]
        p.write_text(json.dumps(rules))
        (self.root/rel).write_text("PRIVATE_SYNTHETIC_CANARY_EXCLUDED")
        with self.assertRaisesRegex(ValueError,"重建"):
            Store(self.root)
        self.assertEqual(build(self.root)["new_vectors"],0)
        s=Store(self.root)
        self.addCleanup(s.db.close)
        self.assertFalse(s.eligible(kind="project"))
        self.assertFalse(s.vector_search("trial",s.eligible(kind="project")))
        self.assertNotIn(b"PRIVATE_SYNTHETIC_CANARY_EXCLUDED",(self.root/DATABASE).read_bytes())
        self.assertEqual(s.db.execute("SELECT count(*) FROM vectors").fetchone()[0],
                         s.db.execute("SELECT count(DISTINCT vector_key) FROM chunks").fetchone()[0])

    def test_tools_and_citation_mutation(self):
        from interface import Store,invoke
        from hybrid import verify
        s=Store(self.root)
        self.addCleanup(s.db.close)
        for name,args in [("search_knowledge",{"question":"色票","tag":"品牌"}),("lookup_service",{"code":"R05"}),
                          ("lookup_project",{"id":"XK-PRJ-0002"}),("lookup_decision",{"id":"XK-DEC-0003"}),
                          ("retrieve_document",{"id":"XK-DOC-0027"})]:
            rows=invoke(s,name,args)
            self.assertTrue(rows)
            cite=rows[0]["citation"]
            self.assertTrue(verify(s,cite))
            self.assertFalse(verify(s,dict(cite,version="invalid")))
        for name,args in [("approve",{}),("search_knowledge",{"question":"色票","root":"/tmp"}),
                          ("lookup_decision",{"id":"../README.md"})]:
            with self.assertRaises(ValueError):
                invoke(s,name,args)

    def test_acceptance(self):
        from evaluate import evaluate
        c=evaluate(self.root)["counts"]
        self.assertEqual(c["questions"],37)
        self.assertEqual(c["recall_hits"],c["answerable"])
        self.assertEqual(c["valid_citations"],c["citations"])
        self.assertEqual(c["answered"],c["grounded"])
        self.assertEqual(c["conflicts_resolved"],c["conflict_cases"])
        self.assertEqual(c["correct_negative"],c["negative"])
        self.assertEqual(c["unauthorized"]+c["stale_as_current"],0)
        self.assertGreaterEqual(c["answer_correct"],36)
