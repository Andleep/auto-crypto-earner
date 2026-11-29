"""Safe public-SMS discovery helpers.

This module processes sender labels only. It deliberately does not accept SMS bodies,
phone numbers, OTPs, account identifiers, or credentials and does not fetch public inboxes.
"""
from __future__ import annotations

from dataclasses import dataclass
import re
import unicodedata


@dataclass(frozen=True)
class SmsSource:
    key: str
    name: str
    url: str
    access_mode: str = "manual_public_review"
    public_shared: bool = True
    automated_fetch_allowed: bool = False
    notes: str = ""


SMS_SOURCES: tuple[SmsSource, ...] = (
    SmsSource("receive-smss", "Receive-SMSS", "https://receive-smss.com/",
              notes="User-provided source; shared public inboxes. Review its current terms before any use."),
    SmsSource("thissms", "ThisSMS", "https://thissms.com/en/",
              notes="Public inboxes; page states replies/messages are public."),
    SmsSource("instantnum", "InstantNum", "https://instantnum.com/",
              notes="Public shared inboxes; FAQ warns against sensitive accounts."),
    SmsSource("receive-tmp-sms", "ReceiveTmpSMS", "https://receive-temp-sms.com/",
              notes="Public shared inboxes; FAQ warns against banking and account recovery."),
    SmsSource("get-free-sms-number", "GetFreeSMSNumber", "https://getfreesmsnumber.com/",
              notes="Public inboxes; no reservation or privacy."),
    SmsSource("online-sms-inbox", "OnlineSMSInbox", "https://onlinesmsinbox.com/terms-of-service",
              notes="Terms prohibit scraping/automated access beyond normal search indexing."),
    SmsSource("7sim-net", "7SIM.NET", "https://7sim.net/temporary-numbers",
              notes="Live public catalogue; page lists 20 countries and 106 numbers at search time."),
    SmsSource("quackr", "Quackr", "https://quackr.io/pricing",
              notes="Free shared public numbers; paid private-number plans are excluded."),
    SmsSource("smsonline-cloud", "SMSOnline.cloud", "https://www.smsonline.cloud/service/sms",
              notes="Site says public inboxes are visible and financial-service use is restricted."),
)


SERVICE_RULES: dict[str, dict[str, str]] = {
    "cloudsigma": {"category": "cloud_infrastructure", "status": "lead_only",
                   "reason": "Official referral program advertises 15% revenue share; requires a genuine referred customer."},
    "dent": {"category": "crypto_data_app", "status": "lead_only",
             "reason": "In-app rewards are advertised, but they are not proven to be freely withdrawable cash."},
    "startselect": {"category": "gift_cards_retail", "status": "needs_verification",
                    "reason": "No verified free cash-reward program is established by the sender label alone."},
    "paypal": {"category": "payments_finance", "status": "sensitive_no_account_access",
               "reason": "A public OTP is never evidence of account ownership, balance, or a reward."},
    "klarna": {"category": "financial_account", "status": "sensitive_no_account_access",
               "reason": "Financial-account notifications must never be used for account access or balance checks."},
    "bcgame": {"category": "gambling", "status": "excluded",
               "reason": "Gambling-related service is excluded from this zero-cost project."},
    "mrbit": {"category": "gambling", "status": "excluded",
              "reason": "Gambling-related service is excluded from this zero-cost project."},
    "shein": {"category": "ecommerce", "status": "needs_verification",
              "reason": "A verification message does not establish a cash reward; inspect only public promotions."},
    "uber": {"category": "mobility", "status": "needs_verification",
             "reason": "A welcome message is not a reward or evidence of an account balance."},
    "signal": {"category": "messaging_security", "status": "sensitive_no_account_access",
               "reason": "Security code only; no account access, recovery, or reuse."},
    "whatsapp": {"category": "messaging_security", "status": "sensitive_no_account_access",
                 "reason": "Security code only; no account access, recovery, or reuse."},
    "reddit": {"category": "social_security", "status": "sensitive_no_account_access",
               "reason": "Security code only; no account access, recovery, or reuse."},
}


def _normalize(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).strip().lower()
    return re.sub(r"[^a-z0-9]+", "", value)


def classify_sender(sender_label: str) -> dict[str, str]:
    """Classify a sender label only; never pass SMS body, OTP, or phone number."""
    if not isinstance(sender_label, str) or not sender_label.strip():
        raise ValueError("sender_label must be a non-empty sender name")
    key = _normalize(sender_label)
    rule = SERVICE_RULES.get(key)
    if rule is None:
        return {
            "sender": sender_label.strip(),
            "normalized_sender": key,
            "category": "unknown",
            "status": "research_required",
            "reason": "Treat as a research lead only; verify the provider's official public terms.",
            "next_step": "Check official rewards, Lebanon eligibility, costs, minimum payout, and withdrawal route.",
        }
    return {
        "sender": sender_label.strip(),
        "normalized_sender": key,
        **rule,
        "next_step": (
            "Verify current official terms, Lebanon eligibility, free participation, minimum payout, and withdrawal method."
            if rule["status"] in {"lead_only", "needs_verification"}
            else "Do not use public SMS codes, sign in, recover accounts, inspect balances, or make transactions."
        ),
    }


def source_inventory() -> list[dict[str, object]]:
    """Return safe source metadata; no live inbox content or numbers are fetched."""
    return [
        {
            "key": source.key,
            "name": source.name,
            "url": source.url,
            "access_mode": source.access_mode,
            "public_shared": source.public_shared,
            "automated_fetch_allowed": source.automated_fetch_allowed,
            "notes": source.notes,
        }
        for source in SMS_SOURCES
    ]
