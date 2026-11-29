# Auto Crypto Earner

An independent, zero-capital, evidence-first tracker for legitimate crypto rewards. This project is separate from NADER and JAMAAL.

## Current stage: MVP foundation

- Stores opportunities and their eligibility evidence in SQLite.
- Rejects unknown country eligibility and deposit/purchase/subscription requirements.
- Allows automation only when an official API is confirmed and no human-only action is required.
- Records payout transaction IDs as **unverified** until independently checked.
- Does not store account passwords, OTPs, seed phrases, or private keys.

## Important reality check

This software does not create income by itself. It discovers and organizes opportunities; actual earnings depend on provider eligibility, terms, available tasks, minimum withdrawal thresholds, and successful payouts. No income is claimed until a real transaction is verified.

## FaucetPay integration boundary

FaucetPay's documented API is primarily for faucet owners to pay users from a funded faucet; it is not a general-purpose API that lets this project claim rewards from a user's personal FaucetPay account. Never provide this project with a FaucetPay password or faucet-owner API key. The user's existing FaucetPay account can be used as a payout destination only when a reward provider explicitly supports it. See the [official API documentation](https://faucetpay.io/api-docs).

## Install and use

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e . pytest
python -m pytest
ace add sources.example.json
ace list
```

Or run without installing the console script:

```bash
PYTHONPATH=src python -m ace.cli add sources.example.json
PYTHONPATH=src python -m ace.cli list
```

## Project boundaries

No deposits, purchases, subscriptions, gambling, account farming, public-SMS account access, CAPTCHA bypass, KYC/2FA bypass, ad-view automation, or fabricated balances. Manual registration and identity checks remain with the account owner. Only documented provider APIs with explicit permission may be automated.

See [SECURITY.md](SECURITY.md) for the full safety policy.
