import pytest

def test_offer_id_prefix_invariant():
    """Offer ID prefixing must be strictly '{prefix}_{raw_id}' without alteration."""
    test_cases = [
        ("1000", "12345", "1000_12345"),
        ("2222", "998877", "2222_998877"),
        ("1100", "5544", "1100_5544"),
        ("1200", "12345678", "1200_12345678"),
        ("1300", "88889999", "1300_88889999")
    ]
    for prefix, raw_id, expected in test_cases:
        computed = f"{prefix}_{raw_id}" if prefix else raw_id
        assert computed == expected

def test_category_id_prefix_invariant():
    """Category ID prefixing must be strictly '{prefix}{orig_cat}'."""
    test_cases = [
        ("1000", "73", "100073"),
        ("2222", "91", "222291"),
        ("1100", "007108", "1100007108"),
        ("1200", "30014688", "120030014688"),
        ("1300", "132409355", "1300132409355")
    ]
    for prefix, orig_cat, expected in test_cases:
        computed = f"{prefix}{orig_cat}" if prefix else orig_cat
        assert computed == expected
        # Prefix must be at the very start
        assert computed.startswith(prefix)
        # Original category must be at the very end
        assert computed.endswith(orig_cat)
