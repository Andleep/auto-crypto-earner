# Account model and anti-abuse boundary

FaucetPay's published terms specify one account per person and state that multi-account abuse can lead to suspension. Therefore this project will support only one FaucetPay destination account for this user.

The bot must not:
- Create, control, rotate, or aggregate multiple FaucetPay accounts for one person.
- Use relatives' or third parties' identities/accounts to multiply one person's rewards.
- Use shared/public SMS inboxes, proxies, VPNs, device spoofing, or IP changes to evade provider controls.
- Run the same offer or referral task repeatedly across accounts.

The bot may track multiple distinct reward providers, each with one legitimate account owned by the user, where that provider's current terms allow it. Separate household members may maintain their own accounts only for their own genuine activity, with their own consent and in compliance with each provider's rules; the bot will not coordinate identities to bypass anti-abuse systems.

Multiple payout wallets are not the same as multiple reward accounts. A payout destination may be added only when a provider officially supports it and ownership is verified.
