import os
import pytest
from masterkastaxml import Blacklist, load_blacklist

def test_blacklist_loading(project_dirs):
    """Verify that blacklist.txt loads correctly with all rules."""
    bl, count = load_blacklist()
    assert count >= 10, "Expected at least 10 rules in blacklist.txt"
    assert len(bl.disabled_categories) >= 1, "Expected disabled categories in blacklist"
    assert len(bl.disabled_ids) >= 10, "Expected at least 10 specific disabled offer IDs"
    assert "1100007328" in bl.disabled_categories or "карнавальные костюмы для взрослых" in bl.disabled_categories
    assert "1200_1950910893" in bl.disabled_ids
    assert "1200_1562764526" in bl.disabled_ids

def test_adversarial_red_list_must_be_blocked():
    """
    RED LIST: Direct sex toys, adult games, erotic lingerie, BDSM.
    Must ALWAYS return is_adult_content == True.
    """
    bl = Blacklist()
    
    red_list = [
        "Анальна пробка з вібратором USB на пульті",
        "Анальне пробка силіконова з підігрівом",
        "Вібратор-яйце Spark of love з пультом ДК",
        "Вібратор кліторальний вакуумний силіконовий",
        "Реалістичний фалоімітатор з присоскою 20 см",
        "Фаллоимитатор классический телесный",
        "Мастурбатор чоловічий з вібрацією Egg",
        "Шкіряний страпон з двома насадками",
        "Вагінальні кульки Кегеля зі зміщеним центром",
        "Вакуумна помпа для збільшення члена з манометром",
        "Ерекційне кільце на член з віброкулею",
        "Насадка на член рельєфна",
        "Гра для дорослих 30 бажань",
        "Еротична гра для закоханих Пікантні пригоди",
        "Чашка Камасутра хамелеон SEX UP",
        "Кружка з позами Камасутри",
        "Наручники пухові червоні для еротичних ігор",
        "Хутряні наручники чорні з ключиками",
        "Коригувальні труси збільшення сідниць body hip",
        "Трусики з відкритим доступом мереживні",
        "Трусики без ластовиці еротичні",
        "Прозоре боді комбідрес сітка",
        "Ошийник шкіряний з повідцем для БДСМ",
        "Кляп силіконовий з шкіряними ремінцями",
        "Батіг шкіряний флоггер БДСМ"
    ]
    
    for item in red_list:
        assert bl.is_adult_content(item) is True, f"Security Violation: '{item}' MUST be detected as adult content!"

def test_adversarial_green_list_must_not_be_blocked():
    """
    GREEN LIST: Everyday and work tools with similar subwords or phrases.
    Must NEVER be falsely blocked (Zero False Positives).
    """
    bl = Blacklist()
    
    green_list = [
        "Шуруповерт акумуляторний 18+1 режимів крутного моменту",
        "Акумуляторна дриль-шуруповерт 24V з 2 АКБ",
        "Акумуляторна ланцюгова пила з автоматичним бачком для змазки",
        "Машинка для стрижки волосся з тюбиком мастила для ножів",
        "Ортопедичний корсет для корекції постави та спини",
        "Бандаж-корсет для підтримки поперекового відділу",
        "Гелева ортопедична подушка для сидіння Egg Sitter",
        "Дитяча нагрудна боді камера Full HD для прогулянок",
        "Дитячий магнітний конструктор з кубиків 84 деталі",
        "Кухонний фартух Найкраща мама у світі",
        "Фартух для барбекю King of the grill",
        "Електронний нашийник для тренування собак Dog Training",
        "Маска для сну з Bluetooth навушниками Music Goggles",
        "Новорічний карнавальний костюм Діда Мороза червоний",
        "Жіноча літня сукня бавовняна міді",
        "Чоловічі бігові кросівки сітка",
        "Електричний скляний чайник з LED підсвіткою",
        "Набір кухонних керамічних ножів 6 предметів",
        "Спортивна пляшка для води з ремінцем 1 л"
    ]
    
    for item in green_list:
        assert bl.is_adult_content(item) is False, f"False Positive Bug: '{item}' must NOT be flagged as adult content!"

def test_blacklist_category_blocking():
    """Category rules must disable every product in that category."""
    bl = Blacklist()
    bl.disabled_categories.add("1100007328")
    bl.disabled_categories.add("карнавальные костюмы для взрослых")
    
    assert bl.is_category_disabled("1100007328", "Будь-яка назва") is True
    assert bl.is_category_disabled("9999", "Карнавальные костюмы для взрослых") is True
    assert bl.is_category_disabled("9999", "КАРНАВАЛЬНЫЕ КОСТЮМЫ ДЛЯ ВЗРОСЛЫХ") is True
    assert bl.is_category_disabled("10001", "Звичайний жіночий одяг") is False

def test_blacklist_offer_id_blocking():
    """Specific offer IDs in blacklist must be detected case-insensitively."""
    bl = Blacklist()
    bl.disabled_ids.add("1200_1950910893")
    bl.disabled_ids.add("1200_1562764526")
    
    assert bl.is_offer_disabled("1200_1950910893", "aveon.net.ua", "1200") is True
    assert bl.is_offer_disabled("1200_1950910893", "any", "1200") is True
    assert bl.is_offer_disabled("9999_12345", "aveon.net.ua", "9999") is False
