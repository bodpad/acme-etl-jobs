import os

ORDERS_API = os.environ.get("ORDERS_API", "http://localhost:3001")
OUT_DIR = os.environ.get("OUT_DIR", "out")
PAGE_SIZE = int(os.environ.get("PAGE_SIZE", "200"))
