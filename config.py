"""
Configuration file for kgirls scraper.
Contains constants, paths, and HTTP headers.
"""

import os

# Base URL of the target website
BASE_URL = "https://www.kgirls.net"

# Download directory (absolute path)
DOWNLOAD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

# HTTP Headers to mimic a real browser and avoid blocking
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9,ko;q=0.8",
    # Remove Accept-Encoding to let requests handle compression automatically
    # "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}

# Request timeout in seconds
TIMEOUT = 10

# Database file path
DATABASE_FILE = os.path.join(DOWNLOAD_DIR, "database.json")
