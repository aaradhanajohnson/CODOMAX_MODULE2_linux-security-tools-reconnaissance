#!/usr/bin/env python3
"""Basic, non-invasive HTTP and DNS inspection for an explicitly supplied lab URL."""
import argparse
import socket
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from html.parser import HTMLParser

class TitleParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_title = False
        self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag.lower() == "title":
            self.in_title = True
    def handle_endtag(self, tag):
        if tag.lower() == "title":
            self.in_title = False
    def handle_data(self, data):
        if self.in_title:
            self.parts.append(data.strip())

def main():
    parser = argparse.ArgumentParser(description="Basic HTTP/DNS inspection; no exploitation or port scanning.")
    parser.add_argument("--url", required=True, help="URL of a system you own or are authorized to inspect.")
    args = parser.parse_args()
    parsed = urlparse(args.url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        parser.error("Provide a valid http:// or https:// URL.")
    host = parsed.hostname
    print("=== Target supplied by operator ===")
    print(f"URL: {args.url}")
    print(f"Hostname: {host}")
    print("\n=== DNS resolution ===")
    try:
        for item in sorted({entry[4][0] for entry in socket.getaddrinfo(host, None)}):
            print(f"Resolved address: {item}")
    except socket.gaierror as exc:
        print(f"DNS lookup failed: {exc}")
    print("\n=== HTTP response ===")
    request = Request(args.url, headers={"User-Agent": "Module02-Learning-Lab/1.0"})
    try:
        with urlopen(request, timeout=8) as response:
            body = response.read(250_000)
            print(f"Status: {response.status}")
            print(f"Final URL: {response.geturl()}")
            for key, value in response.headers.items():
                print(f"{key}: {value}")
            title_parser = TitleParser()
            title_parser.feed(body.decode("utf-8", errors="replace"))
            if title_parser.parts:
                print("Page title: " + " ".join(title_parser.parts))
    except HTTPError as exc:
        print(f"HTTP status: {exc.code} ({exc.reason})")
    except (URLError, TimeoutError, OSError) as exc:
        print(f"Could not retrieve HTTP response: {exc}")
        return 1
    print("\nCompleted. This script performs a DNS lookup and one HTTP request only.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
