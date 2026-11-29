"""Small local CLI; no account credentials or private keys are stored."""

import argparse
import json
from .db import connect
from .policy import Opportunity, assess

def main() -> None:
    parser = argparse.ArgumentParser(prog="ace")
    parser.add_argument("--db", default="data/ace.sqlite3")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="Add a discovered opportunity from JSON")
    add.add_argument("json_file")

    sub.add_parser("list", help="List discovered opportunities")

    proof = sub.add_parser("proof", help="Record a payout transaction as unverified evidence")
    proof.add_argument("--opportunity-id", type=int, required=True)
    proof.add_argument("--asset", required=True)
    proof.add_argument("--amount", required=True)
    proof.add_argument("--txid", required=True)
    proof.add_argument("--network")
    proof.add_argument("--explorer-url")

    args = parser.parse_args()
    conn = connect(args.db)

    if args.command == "add":
        data = json.load(open(args.json_file, encoding="utf-8"))
        item = Opportunity(**data)
        assessment = assess(item)
        conn.execute(
            """INSERT OR IGNORE INTO opportunities
            (name,url,terms_url,country_eligible,requires_deposit,requires_purchase,
             requires_subscription,requires_human_action,official_api,payout_method,
             minimum_withdrawal,notes)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
            (item.name,item.url,item.terms_url,
             None if item.country_eligible is None else int(item.country_eligible),
             int(item.requires_deposit),int(item.requires_purchase),
             int(item.requires_subscription),int(item.requires_human_action),
             int(item.official_api),item.payout_method,item.minimum_withdrawal,
             " | ".join(assessment.reasons))
        )
        conn.commit()
        print(json.dumps({"saved": True, "assessment": assessment.__dict__}, ensure_ascii=False))
    elif args.command == "list":
        for row in conn.execute("SELECT id,name,url,status,notes FROM opportunities ORDER BY id"):
            print(json.dumps(dict(row), ensure_ascii=False))
    elif args.command == "proof":
        conn.execute(
            """INSERT INTO payout_evidence
            (opportunity_id,asset,amount,network,transaction_id,explorer_url,verified)
            VALUES (?,?,?,?,?,?,0)""",
            (args.opportunity_id,args.asset,args.amount,args.network,args.txid,args.explorer_url)
        )
        conn.commit()
        print("Evidence recorded as UNVERIFIED. It is not counted as earnings until independently checked.")

if __name__ == "__main__":
    main()
