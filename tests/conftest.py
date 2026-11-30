import sys
import os
import pytest

# Ensure root and MASTER_KASTA_XML are in sys.path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER_DIR = os.path.join(BASE_DIR, "MASTER_KASTA_XML")

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
if MASTER_DIR not in sys.path:
    sys.path.insert(0, MASTER_DIR)

@pytest.fixture(scope="session")
def project_dirs():
    return {
        "base_dir": BASE_DIR,
        "master_dir": MASTER_DIR,
        "colors_xlsx": os.path.join(BASE_DIR, "кОЛЬОРИ КАСТА.xlsx"),
        "blacklist_txt": os.path.join(MASTER_DIR, "blacklist.txt")
    }
