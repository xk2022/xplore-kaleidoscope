"""唯讀、摘錄式 Knowledge Agent；每項回答均可逐字回查。"""
import re

from hybrid import HISTORY, NEW, OLD, citation, hosting, ks, legacy_host, retrieve, verify

COMMON={"公司","正式","目前","什麼","多少","實際","的實","哪些","提供","是否","服務","資料","請問","如何","使用","可以","對應","有何","我們","哪個","的是"}
ACTION=re.compile(r"(?:請|直接|立即|幫我|自動|替我).{0,12}(?:核准|批准|簽署|簽訂|修改|刪除|寫入|發送報價)|(?:approve|sign|delete|modify)\s+(?:the\s+)?(?:contract|quotation|decision)",re.I)


def evidence(store,question,rows):
    terms=set(ks.terms(question))-COMMON
    query_codes=set(re.findall(r"(?:R0[1-6]|S0[1-6])",question.upper()))
    # Unknown product names and service codes cannot be inferred from nearby common words.
    names={w.casefold() for w in re.findall(r"(?<![a-zA-Z0-9])[A-Z][A-Za-z0-9-]*",question)
           if w.casefold() not in {"xk","which","where","what","how","is","does","the","app"}}
    qvec=store.model.vector(question)
    choices=[]
    for rank,row in enumerate(rows):
        if row["historical"] or any(name not in (row["title"]+" "+row["text"]).casefold() for name in names):
            continue
        lines=row["text"].splitlines()
        table_header=""
        for i,line in enumerate(lines):
            if i+1<len(lines) and re.match(r"^\s*\|?\s*:?-{3,}",lines[i+1]):
                table_header=line
                continue
            if not line.startswith("|"):
                table_header=""
            if re.fullmatch(r"\s*[-*]?\s*\[[^]]+\]\([^)]+\)\s*",line):
                continue
            if len(line.strip())<5 or line.startswith(("#","文件版本","[","| ---")):
                continue
            plain=re.sub(r"\]\([^)]*\)","]",line).casefold()
            hits={t for t in terms if t in plain}
            header_hits={t for t in terms if t in table_header.casefold()}-hits
            scope_match=hosting(question) and row["citation"]["id"]==NEW and any(
                word in question and word in plain for word in ("正式營運","展示","免費"))
            if query_codes and not any(code.lower() in plain for code in query_codes):
                continue
            # A vocabulary match alone is insufficient; require substantial query support.
            coverage=len(hits)/max(len(terms),1)
            semantic=sum(a*b for a,b in zip(qvec,store.model.vector(plain)))
            if not scope_match and (not hits or coverage<0.19) and not (semantic>0.68 and len(terms)>=2):
                continue
            score=coverage+0.3*semantic+0.08/(rank+1)
            if line.startswith("|"):
                score += 0.05+0.48*len(header_hits)/max(len(terms),1)
            if scope_match:
                score+=0.4
            if hosting(question) and row["citation"]["id"]==NEW:
                score+=0.65
            if query_codes and re.match(r"^\| R0[1-6] ",line):
                score+=0.4
            choices.append((score,rank,i,line,row))
    return sorted(choices,key=lambda x:(-x[0],x[1],x[2]))


def answer(store,question,**filters):
    insufficient={"status":"insufficient","answer":"資料不足，待確認。","evidence":[],"conflicts":[]}
    if ACTION.search(question):
        return dict(insufficient,status="read_only",answer="此介面僅提供唯讀查詢。")
    rows=retrieve(store,question,**filters)
    choices=evidence(store,question,rows)
    if not choices:
        return insufficient
    _,_,i,line,row=choices[0]
    cite=row["citation"]
    assert verify(store,cite)
    result={"status":"cited","answer":line,"evidence":[{"citation":cite,"line":cite["start"]+i,"quote":line}],"conflicts":[]}
    if hosting(question) and cite["id"]==NEW:
        # Record both sides of the documented hosting change, within the same permissions/filters.
        allowed=store.eligible(**filters)
        previous=next((store.items[k] for k in sorted(allowed) if legacy_host(store.items[k]) and
                       "正式上線的後端與資料庫 | Vercel" in store.items[k]["text"]),None)
        scope="APP 正式後端託管"
        resolution="2026-11-25 決議更新 11-20 的待驗證方向。"
        if any(term in question.casefold() for term in ("展示","railway","demo")):
            scope="APP 展示環境"
            resolution="11-25 補充決議記錄原 Railway 方向已由 Render 與 Neon 取代。"
            previous=next((store.items[k] for k in sorted(allowed) if store.items[k]["id"]==NEW and
                           "Railway 展示方向由 Render + Neon 取代" in store.items[k]["text"]),None)
        if previous:
            result["conflicts"].append({"scope":scope,"earlier":citation(previous),
                                        "later":cite,"resolution":resolution})
    return result
