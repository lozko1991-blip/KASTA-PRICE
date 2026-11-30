import pytest
from masterkastaxml import clean_description, fix_text, ru_to_ua

def test_clean_description_html_sanitization():
    """clean_description must strip scripts, styles and handle dirty markup for valid-length text."""
    dirty_html = "<div><p>Якісний фірмовий товар для дому та щоденного використання <b>Super</b></p><script>alert('xss');</script><style>.bad{}</style></div>"
    cleaned = clean_description(dirty_html, "Тестовий товар", "Виробник")
    
    assert "<script" not in cleaned
    assert "<style" not in cleaned
    assert "Якісний фірмовий товар" in cleaned

def test_clean_description_cdata_breaking_sequence():
    """clean_description must escape ']]>' sequence to avoid XML CDATA breaks."""
    breaking_text = "Опис з небезпечним текстом ]]> який може зламати CDATA і має більше 30 символів довжини"
    cleaned = clean_description(breaking_text, "Товар", "Бренд")
    
    assert "]]>" not in cleaned, "Raw ']]>' sequence found in description! This breaks XML CDATA."

def test_clean_description_none_and_empty():
    """clean_description must return safe fallback when description is empty or None."""
    fallback_empty = clean_description("", "Товар Назва", "Бренд")
    assert "Товар Назва" in fallback_empty
    assert "Бренд" in fallback_empty
    
    fallback_none = clean_description(None, "Товар Назва", "Бренд")
    assert "Товар Назва" in fallback_none

def test_fix_text_unicode_and_spaces():
    """fix_text must strip control chars, unescape html entities, and trim."""
    raw = "  Товар з назвою &amp; символами \x00 \t\n  "
    fixed = fix_text(raw)
    assert fixed == "Товар з назвою & символами"
    assert fix_text(None) == ""

def test_ru_to_ua_translation():
    """ru_to_ua must translate Russian cyrillic characters to Ukrainian."""
    assert ru_to_ua("Электроника") == "Електроника"
    assert ru_to_ua("Игрушка") == "Игрушка"
    assert ru_to_ua("") == ""
