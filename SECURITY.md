# Security and compliance rules

- Never store passwords, OTPs, seed phrases, private keys, or exchange API secrets in this repository or database.
- Never bypass CAPTCHA, KYC, 2FA, rate limits, geo-restrictions, or anti-abuse controls.
- Never create duplicate accounts or use public SMS inboxes to access accounts.
- Do not automate ad views, surveys, social engagement, referrals, or other tasks whose terms require genuine human participation.
- Only automate a provider workflow when its official API and terms explicitly permit it.
- Country eligibility must be confirmed from current provider terms; unknown means not eligible for automation.
- Deposits, purchases, subscriptions, and paid upgrades are excluded.
- Payout records remain unverified until the transaction is checked against a trusted explorer or provider API.
- Keep all provider credentials in the deployment platform's secret store, never in source control.
- Start in read-only/discovery mode. Require explicit human approval before enabling any claim or payout action.
