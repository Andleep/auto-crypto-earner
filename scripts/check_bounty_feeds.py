#!/usr/bin/env python3
"""Read-only monitor for public crypto bounty feeds. Never claims or submits tasks."""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

FEEDS = {
    "taskbounty": "https://www.task-bounty.com/api/v1/tasks",
    "wattcoin": "https://www.wattcoin.org/api/v1/tasks",
    "botbounty": "https://botbounty-production.up.railway.app/api/agent/bounties",
}


def fetch(name: str, url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "AutoCryptoEarner-ReadOnlyMonitor/1.0", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as response:
            body = response.read(2_000_000).decode("utf-8", errors="replace")
            data = json.loads(body)
        if name == "taskbounty":
            tasks = data.get("data") or []
            meta = data.get("meta") or {}
            return {"status": "ok", "open_count": len(tasks), "availability": meta.get("availability"), "message": meta.get("message"), "tasks": tasks[:20]}
        if name == "wattcoin":
            tasks = data.get("tasks") or []
            open_tasks = [t for t in tasks if str(t.get("status", "")).lower() in {"open", "funded", "available"}]
            stats = data.get("stats") or {}
            return {"status": "ok", "open_count": len(open_tasks), "historical_count": len(tasks), "stats": stats, "tasks": open_tasks[:20]}
        if name == "botbounty":
            if isinstance(data, list):
                tasks = data
            elif isinstance(data, dict):
                tasks = data.get("bounties") or data.get("data") or data.get("tasks") or []
            else:
                tasks = []
            return {"status": "ok", "open_count": len(tasks), "tasks": tasks[:20], "note": "Public response shape may change; inventory must be manually verified."}
        return {"status": "unknown"}
    except urllib.error.HTTPError as exc:
        return {"status": "http_error", "http_status": exc.code}
    except Exception as exc:  # network, timeout, decoding, or schema errors
        return {"status": "error", "error": type(exc).__name__}


def main() -> None:
    report = {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "mode": "read_only",
        "warning": "No task was claimed, submitted, or counted as income.",
        "feeds": {name: fetch(name, url) for name, url in FEEDS.items()},
    }
    out = Path("bounty-feed-report.json")
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write("# Auto Crypto Earner — bounty feed check\n\n")
            f.write(f"Checked: {report['checked_at']} (UTC)\n\n")
            f.write("| Feed | Status | Open tasks |\n|---|---:|---:|\n")
            for name, result in report["feeds"].items():
                f.write(f"| {name} | {result.get('status')} | {result.get('open_count', '—')} |\n")
            f.write("\nRead-only discovery only. No income is counted until a payout is independently verified.\n")
    print(json.dumps({k: {"status": v.get("status"), "open_count": v.get("open_count")} for k, v in report["feeds"].items()}, indent=2))


if __name__ == "__main__":
    main()
