from ace.sms_discovery import classify_sender, source_inventory


def test_classifies_cloudsigma_as_research_lead():
    result = classify_sender("CloudSigma")
    assert result["category"] == "cloud_infrastructure"
    assert result["status"] == "lead_only"


def test_excludes_gambling_services():
    assert classify_sender("BCGAME")["status"] == "excluded"
    assert classify_sender("MrBit")["status"] == "excluded"


def test_financial_and_messaging_codes_never_authorize_account_access():
    for sender in ("PayPal", "Klarna", "Signal", "WhatsApp", "Reddit"):
        result = classify_sender(sender)
        assert result["status"] == "sensitive_no_account_access"
        assert "Do not use public SMS codes" in result["next_step"]


def test_unknown_sender_is_only_a_research_lead():
    result = classify_sender("NewSender")
    assert result["status"] == "research_required"


def test_source_inventory_never_enables_automated_fetch():
    inventory = source_inventory()
    assert len(inventory) >= 5
    assert all(item["public_shared"] for item in inventory)
    assert all(item["automated_fetch_allowed"] is False for item in inventory)


def test_empty_sender_is_rejected():
    try:
        classify_sender(" ")
    except ValueError:
        return
    raise AssertionError("empty sender labels must be rejected")
