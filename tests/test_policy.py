from ace.policy import Opportunity, assess

def base(**kwargs):
    values = dict(
        name="Example", url="https://example.org",
        country_eligible=True, requires_deposit=False,
        requires_purchase=False, requires_subscription=False,
        requires_human_action=False, official_api=True,
        terms_url="https://example.org/terms",
        payout_method="FaucetPay", minimum_withdrawal="unverified"
    )
    values.update(kwargs)
    return Opportunity(**values)

def test_unknown_country_is_not_eligible():
    result = assess(base(country_eligible=None))
    assert not result.eligible_for_review
    assert not result.automatable

def test_deposit_blocks_opportunity():
    result = assess(base(requires_deposit=True))
    assert not result.eligible_for_review
    assert not result.automatable

def test_human_action_blocks_automation():
    result = assess(base(requires_human_action=True))
    assert result.eligible_for_review
    assert not result.automatable

def test_no_official_api_blocks_automation():
    result = assess(base(official_api=False))
    assert result.eligible_for_review
    assert not result.automatable
