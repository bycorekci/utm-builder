#!/usr/bin/env python3
"""Build UTM-tagged campaign URLs. Standard library only.

Example:
    python utm.py https://example.com/landing --source newsletter --medium email --campaign spring_sale
"""
import argparse
import sys
from urllib.parse import urlencode, urlparse, urlunparse, parse_qsl


def build_url(base: str, source: str, medium: str, campaign: str,
              content: str | None = None, term: str | None = None) -> str:
    parsed = urlparse(base)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError(f"not an absolute http(s) URL: {base!r}")

    params = [(k, v) for k, v in parse_qsl(parsed.query, keep_blank_values=True)
              if not k.startswith("utm_")]
    params += [("utm_source", source), ("utm_medium", medium), ("utm_campaign", campaign)]
    if content:
        params.append(("utm_content", content))
    if term:
        params.append(("utm_term", term))

    return urlunparse(parsed._replace(query=urlencode(params)))


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Build a UTM-tagged URL.")
    p.add_argument("url")
    p.add_argument("--source", required=True)
    p.add_argument("--medium", required=True)
    p.add_argument("--campaign", required=True)
    p.add_argument("--content")
    p.add_argument("--term")
    a = p.parse_args(argv)
    try:
        print(build_url(a.url, a.source, a.medium, a.campaign, a.content, a.term))
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
