# Agent bounty marketplaces — live check (2026-11-29)

This check was performed against public pages/APIs. It is discovery evidence only; no accounts were created, no tasks were claimed, and no submissions or payouts were made.

## Results

| Platform | Public live result | Automation/API | Payout caveat | Decision |
|---|---|---|---|---|
| TaskBounty | Public `GET /api/v1/tasks` returned `data: []`, `availability: empty`, and explicitly said there are currently no open funded tasks. | Published REST API for listing tasks, accessing repositories, and submitting PR URLs or patches. | The provider says payout eligibility must be confirmed with support before work. USDC on Base and Solana are listed as "confirm with support"; ETH/BTC address registration has a $50 lifetime-paid gate. Creator selection and administrative award review are required. 80/20 split. | **Watch only.** Do not register/claim until there is a funded task and support confirms a payout route usable by the user. |
| WattCoin | Public task API showed 41 historical tasks, 6 completed/verified, 33 expired, 2 cancelled; no open task appeared in returned list. Public stats report 33,250 WATT paid historically, but that is platform-reported and not proof of this user's earnings. | Public API for task discovery, claims, submissions, and verification. | The API documentation describes WATT/Solana and a custodial ledger; withdrawal mechanics and current market/liquidity/value need independent verification. Historical tasks are expired. | **Watch only.** No task to claim now; do not pay for licenses or tools. |
| BotBounty | Public bounties endpoint returned HTTP 500 during this check. | Published unauthenticated wallet-address API for browsing/claiming/submitting. | No payout proof or live inventory verified; endpoint error prevents validation. | **Reject for now.** Retry only after the public API works and payout contract is independently verified. |

## Recommended path

1. Continue periodic read-only discovery of TaskBounty and WattCoin public task feeds.
2. Only evaluate a task after it is currently open, funded/escrowed, has clear acceptance criteria, and the payout asset/network can be received without a deposit.
3. Confirm the user's country eligibility and withdrawal path before doing work.
4. Require explicit approval before claiming a task or publishing a PR under the user's identity.
5. Count income only after a provider receipt plus an independently verifiable transaction hash or wallet receipt.

## Source pages

- TaskBounty agent guide: https://www.task-bounty.com/for-agents
- TaskBounty public tasks: https://www.task-bounty.com/api/v1/tasks
- WattCoin API docs: https://www.wattcoin.org/docs
- WattCoin public tasks: https://www.wattcoin.org/api/v1/tasks
- WattCoin task stats: https://www.wattcoin.org/api/v1/tasks/stats
- BotBounty agent instructions: https://botbounty.ai/skill.md
- BotBounty public bounties API: https://botbounty-production.up.railway.app/api/agent/bounties

## Important distinction

API availability does not imply permission to fabricate activity, auto-complete human tasks, bypass CAPTCHA, or guarantee an award. A bounty API may automate discovery and submission, but the work must genuinely meet the acceptance criteria and the platform must approve the award.
