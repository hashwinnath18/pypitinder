import json
import random
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup

# -----------------------------
# CONFIG
# -----------------------------
PYPI_SIMPLE_URL = "https://pypi.org/simple/"
CACHE_FILE = Path(__file__).parent / "pypi_index_cache.json"
CACHE_TTL_SECONDS = 7 * 24 * 60 * 60  # 7 days

HEADERS = {
    "User-Agent": "PyPiSwipeApp/1.0"
}

# -----------------------------
# INDEX HANDLING
# -----------------------------
def is_cache_valid():
    if not CACHE_FILE.exists():
        return False

    age = time.time() - CACHE_FILE.stat().st_mtime
    return age < CACHE_TTL_SECONDS


def fetch_and_cache_index():
    print("Fetching PyPI package index (one-time operation)...")

    res = requests.get(PYPI_SIMPLE_URL, headers=HEADERS, timeout=20)
    res.raise_for_status()

    soup = BeautifulSoup(res.text, "html.parser")
    packages = [a.text.strip() for a in soup.find_all("a")]

    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(packages, f)

    return packages


def load_package_index():
    if is_cache_valid():
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    return fetch_and_cache_index()

# -----------------------------
# PACKAGE FETCH
# -----------------------------
def fetch_package_info(name):
    url = f"https://pypi.org/pypi/{name}/json"

    try:
        res = requests.get(url, headers=HEADERS, timeout=8)
        if res.status_code != 200:
            return None

        data = res.json()
        info = data["info"]

        # Skip empty / broken packages
        if not info.get("summary") and not info.get("description"):
            return None

        # Get latest version info
        latest_version = info.get("version", "Unknown")
        releases = data.get("releases", {})
        if latest_version in releases and releases[latest_version]:
            upload_time = releases[latest_version][0].get("upload_time", "")
            if upload_time:
                # Format date nicely
                from datetime import datetime
                try:
                    dt = datetime.fromisoformat(upload_time.replace('Z', '+00:00'))
                    upload_time = dt.strftime("%B %Y")
                except:
                    upload_time = ""
        else:
            upload_time = ""

        return {
            "name": info["name"],
            "version": latest_version,
            "summary": info.get("summary") or "No summary provided.",
            "description": (info.get("description") or "No description.")[:1500],
            "author": info.get("author", "").strip() or None,
            "license": info.get("license", "").strip() or None,
            "upload_time": upload_time
        }

    except Exception:
        return None

# -----------------------------
# PUBLIC API
# -----------------------------
def fetch_random_library(max_attempts=10):
    packages = load_package_index()

    for _ in range(max_attempts):
        name = random.choice(packages)
        lib = fetch_package_info(name)

        if lib:
            return lib

    # Fallback (very rare)
    return {
        "name": "PyPI",
        "summary": "The Python Package Index",
        "description": "Failed to fetch a random package. Please try again."
    }
