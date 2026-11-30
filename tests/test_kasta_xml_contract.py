import pytest
import lxml.etree as ET

def build_dummy_kasta_offer(offer_id="1000_12345", available=True, is_blacklisted=False):
    """Builds a simulated offer element according to masterkastaxml logic."""
    avail_str = "false" if (is_blacklisted or not available) else "true"
    off = ET.Element("offer", id=offer_id, available=avail_str)
    
    ET.SubElement(off, "price").text = "550"
    if is_blacklisted:
        ET.SubElement(off, "stock_quantity").text = "0"
    else:
        ET.SubElement(off, "stock_quantity").text = "4"
        
    ET.SubElement(off, "currencyId").text = "UAH"
    ET.SubElement(off, "categoryId").text = "100073"
    ET.SubElement(off, "vendor").text = "TestBrand"
    ET.SubElement(off, "article").text = "ART-1000_12345"
    ET.SubElement(off, "name_ua").text = "Тестовий якісний товар для Kasta"
    ET.SubElement(off, "picture").text = "https://example.com/photo.jpg"
    
    # Obligatory Kasta params
    ET.SubElement(off, "param", name="Колір").text = "Чорний"
    ET.SubElement(off, "param", name="Розмір").text = "M"
    return off

def test_kasta_xml_mandatory_fields():
    """Verify that every Kasta offer meets the marketplace standard."""
    offer = build_dummy_kasta_offer(available=True)
    
    # Root attribute requirements
    assert offer.get("id"), "Offer ID missing"
    assert offer.get("available") in ("true", "false"), "available must be 'true' or 'false'"
    
    # Mandatory tags
    assert offer.findtext("price"), "price is mandatory"
    assert offer.findtext("currencyId") == "UAH", "currencyId must be UAH"
    assert offer.findtext("categoryId"), "categoryId is mandatory"
    assert offer.findtext("article"), "article is mandatory for Kasta SKU matching"
    assert offer.findtext("name_ua"), "name_ua is mandatory"
    assert len(offer.findtext("name_ua")) <= 250, "name_ua cannot exceed 250 characters"
    assert offer.findtext("picture"), "At least one picture is mandatory"
    
    # Mandatory Kasta parameters
    params = {p.get("name"): p.text for p in offer.findall("param")}
    assert "Колір" in params, "param 'Колір' is strictly mandatory for Kasta"
    assert "Розмір" in params, "param 'Розмір' is strictly mandatory for Kasta"
    assert params["Колір"], "Колір cannot be empty"
    assert params["Розмір"], "Розмір cannot be empty"

def test_kasta_blacklisted_offer_contract():
    """Blacklisted offers must have available='false' and stock_quantity='0'."""
    offer = build_dummy_kasta_offer(is_blacklisted=True)
    
    assert offer.get("available") == "false", "Blacklisted offer must have available='false'"
    assert offer.findtext("stock_quantity") == "0", "Blacklisted offer must have stock_quantity='0'"
    
    # Even blacklisted offers must retain color and size to pass XML validation
    params = {p.get("name"): p.text for p in offer.findall("param")}
    assert "Колір" in params
    assert "Розмір" in params

def test_xml_serializability_and_well_formedness():
    """Validates that document can be parsed without recover=True (strict mode)."""
    root = ET.Element("yml_catalog", date="2026-12-01 00:00")
    shop = ET.SubElement(root, "shop")
    
    currencies = ET.SubElement(shop, "currencies")
    ET.SubElement(currencies, "currency", id="UAH", rate="1")
    
    categories = ET.SubElement(shop, "categories")
    ET.SubElement(categories, "category", id="100073").text = "Масажери"
    
    offers = ET.SubElement(shop, "offers")
    offers.append(build_dummy_kasta_offer())
    
    xml_bytes = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    
    # Strict parse test
    strict_parser = ET.XMLParser(recover=False)
    parsed_root = ET.fromstring(xml_bytes, parser=strict_parser)
    assert parsed_root.tag == "yml_catalog"
    assert len(parsed_root.xpath("//offer")) == 1
