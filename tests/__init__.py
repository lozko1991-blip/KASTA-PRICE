import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER_DIR = os.path.join(BASE_DIR, "MASTER_KASTA_XML")

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
if MASTER_DIR not in sys.path:
    sys.path.insert(0, MASTER_DIR)
