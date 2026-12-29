"""Validate the NIP-05 record for _@fipstr.com."""

import argparse
import http.client
import json
import re
from pathlib import Path

DOMAIN = "fipstr.com"
PATH = "/.well-known/nostr.json"
RECORDS = Path(__file__).parent / "public" / PATH.lstrip("/")


def root_key():
    names = json.loads(RECORDS.read_text(encoding="utf-8"))["names"]
    if not isinstance(names, dict) or set(names) != {"_"}:
        raise ValueError("The only NIP-05 name must be _")
    key = names["_"]
    if not isinstance(key, str) or not re.fullmatch(r"[0-9a-f]{64}", key):
        raise ValueError("Expected a lowercase hex public key for _")
    return key


def check_live(key):
    # http.client checks the TLS certificate and never follows redirects.
    conn = http.client.HTTPSConnection(DOMAIN, timeout=15)
    try:
        conn.request("GET", f"{PATH}?name=_", headers={"Origin": "https://example.org"})
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError(f"_@{DOMAIN} returned HTTP {response.status}")
        if response.getheader("Access-Control-Allow-Origin") != "*":
            raise ValueError("Expected Access-Control-Allow-Origin: *")
        if response.headers.get_content_type() != "application/json":
            raise ValueError("Expected Content-Type: application/json")
        if json.load(response)["names"] != {"_": key}:
            raise ValueError("Published names or key differ from the local record")
    finally:
        conn.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="also check HTTPS and CORS")
    args = parser.parse_args()
    try:
        key = root_key()
        if args.live:
            check_live(key)
        print(f"_@{DOMAIN} OK ({'live' if args.live else 'local'})")
    except (OSError, http.client.HTTPException, ValueError, KeyError) as error:
        raise SystemExit(f"NIP-05 check failed: {error}") from error
