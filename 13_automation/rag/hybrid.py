"""合併全文與語意名次；引用由當次正式來源重建。"""
import re

from store import ks

HOST=re.compile(r"託管|部署|佈署|hosting|deploy|vercel|render|railway|vps|neon",re.I)
HISTORY=re.compile(r"歷史|原先|早期|舊版|historical|取代|衝突")
OLD="XK-DEC-0002"
NEW="XK-DEC-0003"


def hosting(question):
    return bool(HOST.search(question) and re.search(r"APP|後端|正式|展示|舊版|衝突|部署|託管",question,re.I))


def legacy_host(c):
    return c["id"]==OLD and any("官網與正式上線託管" in h or "技術決策狀態整理" in h for h in c["heading"])


def citation(c):
    return {k:c[k] for k in (*ks.CITATION,"start","end","heading")}


def verify(store, cite):
    item=store.items.get(f'{cite.get("id")}:{cite.get("start")}-{cite.get("end")}')
    return bool(item and citation(item)==cite)


def retrieve(store,question,limit=5,**filters):
    allowed=store.eligible(**filters)
    exact=re.fullmatch(r"XK-(?:DOC|PRJ|DEC|SVC)-\d{4}",question,re.I)
    if exact:
        keys=sorted((k for k in allowed if store.items[k]["id"]==question.upper()),key=lambda k:store.items[k]["start"])
    else:
        lexical=store.keyword_search(question,allowed)
        vectors=store.vector_search(question,allowed)
        ranks={}
        for rank,k in enumerate(lexical,1):
            ranks[k]=1/(12+rank)
        for rank,(k,similarity) in enumerate(vectors,1):
            if similarity>=0.16:
                ranks[k]=ranks.get(k,0)+1/(12+rank)
        for k in list(ranks):
            c=store.items[k]
            if c["text"].startswith("文件版本 ") or (hosting(question) and legacy_host(c) and not HISTORY.search(question)):
                del ranks[k]
                continue
            if c["status"]=="pending":
                ranks[k]*=0.7
            if c["kind"]=="decision" and (c["status"]=="confirmed" or "已核准" in c["text"]):
                ranks[k]*=1.04
            if hosting(question) and c["id"]==NEW:
                ranks[k]*=1.8
            for code in re.findall(r"\bR0[1-6]\b",question.upper()):
                if re.search(r"^\| "+code+r" ",c["text"],re.M):
                    ranks[k]*=1.65
        keys=sorted(ranks,key=lambda k:(-ranks[k],k))
    rows=[]
    for key in keys[:limit]:
        c=store.items[key]
        cite=citation(c)
        if not verify(store,cite):
            raise ValueError("引用驗證失敗")
        rows.append({"citation":cite,"text":c["text"],"kind":c["kind"],"title":c["title"],
                     "historical":bool(hosting(question) and legacy_host(c))})
    return rows
