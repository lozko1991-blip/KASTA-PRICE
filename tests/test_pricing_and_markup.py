import pytest
from masterkastaxml import CUSTOM_MARKUP, MIN_PRICE_THRESHOLD, MAX_PRICE_UAH, parse_price

def calculate_test_price(domain, base_price):
    """Replicates calculation according to CUSTOM_MARKUP config."""
    cfg = CUSTOM_MARKUP.get(domain)
    if not cfg:
        return base_price * 1.25 + 40
        
    tiers = cfg.get("markup_tiers", [])
    for max_p, mult, fixed in tiers:
        if base_price <= max_p:
            return base_price * mult + fixed
            
    # Default fallback
    return base_price * cfg.get("markup_percent", 1.25) + cfg.get("markup_fixed", 40)

def test_markup_config_completeness():
    """All 5 active suppliers must be defined in CUSTOM_MARKUP with required keys."""
    expected_domains = [
        "dropt.in.ua",
        "opt-drop.com",
        "forus.com.ua",
        "aveon.net.ua",
        "sonechko233.com.ua"
    ]
    for dom in expected_domains:
        assert dom in CUSTOM_MARKUP, f"Supplier {dom} missing from CUSTOM_MARKUP"
        cfg = CUSTOM_MARKUP[dom]
        assert "markup_percent" in cfg
        assert "markup_fixed" in cfg
        assert "markup_tiers" in cfg
        assert len(cfg["markup_tiers"]) > 0

def test_markup_price_monotonic_growth():
    """Higher wholesale price must strictly yield higher retail price."""
    domains = ["dropt.in.ua", "opt-drop.com", "forus.com.ua", "aveon.net.ua", "sonechko233.com.ua"]
    price_points = [100, 250, 500, 800, 1500, 3000, 6000, 10000]
    
    for dom in domains:
        prev_price = 0
        for p in price_points:
            final_p = calculate_test_price(dom, p)
            assert final_p > prev_price, f"Price monotonicity violation for {dom} at base price {p}: {final_p} <= {prev_price}"
            # Ensure profit margin exists (final > base)
            assert final_p > p, f"Zero margin or loss detected for {dom} at price {p}: final {final_p} <= base {p}"
            prev_price = final_p

def test_parse_price_handling():
    """parse_price must handle strings, floats, ints, whitespace, commas."""
    assert parse_price("1250") == 1250.0
    assert parse_price("1 250,50") == 1250.5
    assert parse_price("  499.99  ") == 499.99
    assert parse_price(799) == 799.0
    assert parse_price(799.5) == 799.5
    assert parse_price("0") == None  # parse_price returns None for <= 0

def test_price_bounds_invariants():
    """Enforce minimum threshold and extreme anomaly ceiling."""
    assert MIN_PRICE_THRESHOLD >= 100, "MIN_PRICE_THRESHOLD must prevent underpriced listings"
    assert MAX_PRICE_UAH <= 1_000_000, "MAX_PRICE_UAH must prevent absurd price errors"
