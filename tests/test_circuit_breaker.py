import os
import pytest
from masterkastaxml import SOURCES

def test_sources_configuration_integrity():
    """All 5 critical suppliers must be present in SOURCES with unique prefixes."""
    assert len(SOURCES) == 5, f"Expected 5 suppliers in SOURCES, got {len(SOURCES)}"
    
    cat_prefixes = [s[0] for s in SOURCES]
    id_prefixes = [s[1] for s in SOURCES]
    urls = [s[2] for s in SOURCES]
    
    # Prefixes must be unique
    assert len(set(cat_prefixes)) == len(cat_prefixes), "Category prefixes must be strictly unique"
    assert len(set(id_prefixes)) == len(id_prefixes), "Offer ID prefixes must be strictly unique"
    
    # Required prefixes
    for expected_prefix in ["1000", "2222", "1100", "1200", "1300"]:
        assert expected_prefix in cat_prefixes, f"Prefix {expected_prefix} missing from SOURCES"
        
    for url in urls:
        assert url.startswith("http://") or url.startswith("https://"), f"Invalid source URL: {url}"

def test_circuit_breaker_blacklist_bounds():
    """Blacklist must be targeted and not disable the entire catalog accidentally."""
    from masterkastaxml import load_blacklist
    bl, count = load_blacklist()
    
    # If not explicitly in VACATION / ALL mode, total blacklisted items should be targeted (< 500)
    if not bl.disable_all:
        assert len(bl.disabled_ids) < 500, f"Dangerous over-blocking detected: {len(bl.disabled_ids)} disabled IDs"
        assert len(bl.disabled_categories) < 50, f"Dangerous category over-blocking: {len(bl.disabled_categories)} disabled categories"
        assert len(bl.disabled_suppliers) < 5, "All suppliers are disabled in non-vacation mode"

def test_live_feed_circuit_breaker_if_present(project_dirs):
    """If Masterkastanew.xml is generated locally, verify volume sanity."""
    feed_path = os.path.join(project_dirs["master_dir"], "Masterkastanew.xml")
    if os.path.exists(feed_path):
        size_mb = os.path.getsize(feed_path) / (1024 * 1024)
        # Feed must be at least 10 MB to prevent truncated exports
        assert size_mb >= 10.0, f"Circuit Breaker Triggered: Masterkastanew.xml is suspiciously small ({size_mb:.2f} MB < 10 MB)"
