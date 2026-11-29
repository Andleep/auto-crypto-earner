"""Eligibility and safety policy. Unknown facts are never treated as approval."""

from dataclasses import dataclass
from typing import Iterable

@dataclass(frozen=True)
class Opportunity:
    name: str
    url: str
    country_eligible: bool | None = None
    requires_deposit: bool = False
    requires_purchase: bool = False
    requires_subscription: bool = False
    requires_human_action: bool = False
    official_api: bool = False
    terms_url: str | None = None
    payout_method: str | None = None
    minimum_withdrawal: str | None = None

@dataclass(frozen=True)
class Assessment:
    eligible_for_review: bool
    automatable: bool
    reasons: tuple[str, ...]

def assess(opportunity: Opportunity) -> Assessment:
    reasons: list[str] = []
    if opportunity.country_eligible is not True:
        reasons.append("Country eligibility is unverified or unavailable")
    if opportunity.requires_deposit:
        reasons.append("Requires a deposit")
    if opportunity.requires_purchase:
        reasons.append("Requires a purchase")
    if opportunity.requires_subscription:
        reasons.append("Requires a subscription")
    if not opportunity.terms_url:
        reasons.append("Official terms URL is missing")
    if not opportunity.payout_method:
        reasons.append("Payout method is unverified")
    if not opportunity.minimum_withdrawal:
        reasons.append("Minimum withdrawal is unverified")

    blocked = (
        opportunity.country_eligible is not True
        or opportunity.requires_deposit
        or opportunity.requires_purchase
        or opportunity.requires_subscription
    )
    automatable = (
        not blocked
        and opportunity.official_api
        and not opportunity.requires_human_action
        and bool(opportunity.terms_url)
    )
    if opportunity.requires_human_action:
        reasons.append("Human action is required; automation is disabled")
    if not opportunity.official_api:
        reasons.append("No approved official API confirmed; browser automation disabled")
    return Assessment(
        eligible_for_review=not blocked,
        automatable=automatable,
        reasons=tuple(reasons),
    )

def filter_opportunities(items: Iterable[Opportunity]) -> list[tuple[Opportunity, Assessment]]:
    return [(item, assess(item)) for item in items]
