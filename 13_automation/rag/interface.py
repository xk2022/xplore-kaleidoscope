"""本機 CLI 與日後 MCP adapter 共用的唯讀工具入口。"""
import argparse
import json
import re
import sqlite3
import sys

from jsonschema import Draft202012Validator

from agent import answer
from hybrid import retrieve
from store import Store, build, ks

SPEC=ks.ROOT/"13_automation/rag/tools.json"


def invoke(store,name,args):
    schemas={t["name"]:t["inputSchema"] for t in json.loads(SPEC.read_text())["tools"]}
    if name not in schemas or not Draft202012Validator(schemas[name]).is_valid(args):
        raise ValueError("未知工具或參數不符合規格")
    if name=="search_knowledge":
        return retrieve(store,**args)
    if name=="lookup_service":
        code=args["code"]
        rows=retrieve(store,"XK-DOC-0030",limit=len(store.items))
        return [{"text":line,"citation":r["citation"]} for r in rows for line in r["text"].splitlines() if line.startswith("| "+code+" ")]
    kind={"lookup_project":"project","lookup_decision":"decision"}.get(name)
    return retrieve(store,args["id"],limit=len(store.items),kind=kind)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest="command",required=True)
    sub.add_parser("build")
    p=sub.add_parser("ask")
    p.add_argument("question")
    for key in ("kind","status","tag","decision","document"):
        p.add_argument("--"+key)
    p=sub.add_parser("tool")
    p.add_argument("name")
    p.add_argument("arguments",help="JSON 物件")
    args=ap.parse_args()
    if args.command=="build":
        return build(ks.ROOT)
    store=Store(ks.ROOT)
    try:
        if args.command=="tool":
            return invoke(store,args.name,json.loads(args.arguments))
        return answer(store,args.question,**{k:v for k,v in vars(args).items() if k not in {"command","question"}})
    finally:
        store.db.close()


if __name__=="__main__":
    try:
        print(json.dumps(main(),ensure_ascii=False,indent=2))
    except (ValueError,OSError,sqlite3.Error) as exc:
        print(str(exc),file=sys.stderr)
        sys.exit(2)
