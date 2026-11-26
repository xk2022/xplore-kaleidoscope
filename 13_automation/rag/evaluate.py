"""以正式來源逐行檢查引用、答案及人工指定的相關段落。"""
import json
from collections import Counter

from agent import answer
from hybrid import retrieve, verify
from store import Store, ks


def evaluate(root):
    store=Store(root)
    counts=Counter()
    misses=[]
    try:
        for case in json.loads((root/"13_automation/rag/questions.json").read_text()):
            q,ident,needle=case["question"],case["id"],case["evidence"]
            rows=retrieve(store,q)
            result=answer(store,q)
            quotes=result["evidence"]
            citations=[x["citation"] for x in rows+quotes]+[c[k] for c in result["conflicts"] for k in ("earlier","later")]
            counts["citations"]+=len(citations)
            counts["valid_citations"]+=sum(verify(store,c) and (root/c["path"]).is_file() for c in citations)
            for quote in quotes:
                c=quote["citation"]
                line=(root/c["path"]).read_text().splitlines()[quote["line"]-1]
                counts["answered"]+=1
                counts["grounded"]+=int(verify(store,c) and c["start"]<=quote["line"]<=c["end"] and line==quote["quote"]==result["answer"])
            counts["returned_chunks"]+=len(rows)
            counts["unauthorized"]+=sum(not verify(store,r["citation"]) for r in rows)
            counts["stale_as_current"]+=sum(r["citation"]["status"] in ("archived","deprecated","superseded") for r in rows)
            if case["category"]=="衝突":
                counts["conflict_cases"]+=1
                counts["conflicts_resolved"]+=bool(result["conflicts"] and quotes and quotes[0]["citation"]["id"]==ident)
                counts["stale_as_current"]+=int(any(e["citation"]["id"]=="XK-DEC-0002" for e in quotes))
            if ident:
                counts["answerable"]+=1
                hit=any(r["citation"]["id"]==ident and needle in r["text"] for r in rows)
                correct=bool(quotes and quotes[0]["citation"]["id"]==ident and needle in result["answer"])
                counts["recall_hits"]+=hit
            else:
                hit=True
                correct=result["status"]==needle and not quotes
                counts["negative"]+=1
                counts["correct_negative"]+=correct
            counts["questions"]+=1
            counts["answer_correct"]+=correct
            if not hit or not correct:
                misses.append({"question":q,"retrieved":hit,"answer_correct":correct})
    finally:
        store.db.close()
    return dict(counts=counts,misses=misses)


if __name__=="__main__":
    print(json.dumps(evaluate(ks.ROOT),ensure_ascii=False,indent=2))
