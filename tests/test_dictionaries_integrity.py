import os
import pytest
import openpyxl
from masterkastaxml import COLOR_RU_TO_UA, SONECHKO_CAT_TRANSLATIONS, load_kasta_colors

def test_kasta_colors_excel_integrity(project_dirs):
    """File 'кОЛЬОРИ КАСТА.xlsx' must exist, open cleanly, and contain valid Ukrainian colors."""
    excel_path = project_dirs["colors_xlsx"]
    assert os.path.exists(excel_path), f"File {excel_path} missing!"
    
    wb = openpyxl.load_workbook(excel_path, data_only=True)
    sheet = wb.active
    
    colors = set()
    for row in sheet.iter_rows(values_only=True):
        if row and row[0]:
            val = str(row[0]).strip()
            if val:
                colors.add(val)
                
    assert len(colors) >= 20, f"Expected at least 20 official Kasta colors, got {len(colors)}"
    
    # Must contain fundamental colors
    for c in ["Чорний", "Білий", "Червоний", "Синій", "Зелений"]:
        assert c in colors, f"Basic color '{c}' missing from кОЛЬОРИ КАСТА.xlsx"

def test_load_kasta_colors_function():
    """load_kasta_colors function must return valid color set."""
    colors = load_kasta_colors()
    assert len(colors) >= 20
    assert "Чорний" in colors
    assert "Білий" in colors

def test_color_ru_to_ua_dictionary():
    """COLOR_RU_TO_UA must properly map Russian color variants to capitalized Ukrainian."""
    sample_mappings = {
        'черный': 'Чорний',
        'белый': 'Білий',
        'красный': 'Червоний',
        'синий': 'Синій',
        'зеленый': 'Зелений',
        'серый': 'Сірий'
    }
    for ru, ua in sample_mappings.items():
        assert COLOR_RU_TO_UA.get(ru) == ua, f"Mapping failed for '{ru}' -> expected '{ua}', got '{COLOR_RU_TO_UA.get(ru)}'"

def test_sonechko_translations_dictionary():
    """SONECHKO_CAT_TRANSLATIONS must contain Ukrainian translations for Russian categories."""
    assert len(SONECHKO_CAT_TRANSLATIONS) >= 10
    assert SONECHKO_CAT_TRANSLATIONS["Товары для дома и сада"] == "Товари для дому та саду"
    assert SONECHKO_CAT_TRANSLATIONS["Красота и здоровье"] == "Краса та здоров'я"
