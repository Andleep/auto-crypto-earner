"""Read-only API surface. No claims, payouts, or account actions are exposed."""

from fastapi import FastAPI
from .db import connect

app = FastAPI(
    title="Auto Crypto Earner",
    version="0.1.0",
    description="Read-only MVP API. No income claims or automated reward actions.",
)

@app.get("/health")
def health():
    return {
        "status": "ok",
        "version": "0.1.0",
        "mode": "read-only",
        "storage": "ephemeral SQLite on Render free service",
        "automated_claims": False,
        "verified_earnings": "0 (no verified transactions recorded)",
    }

@app.get("/opportunities")
def opportunities():
    with connect() as conn:
        rows = conn.execute(
            """SELECT id,name,url,status,notes,country_eligible,payout_method,
                      minimum_withdrawal
               FROM opportunities ORDER BY id"""
        ).fetchall()
    return {"count": len(rows), "items": [dict(row) for row in rows]}
