#!/usr/bin/env python3
"""Keyless web search adapter for the Serpent Expansion Engine.

Optional adapter, OFF by default: enable it only for an endpoint the owner
is allowed to use. It queries the DuckDuckGo Lite endpoint, which needs no
API key, using the standard library only. Hard limits: one query per run,
a small result cap, no paging, no following of result pages, no storing of
query text. On a block, a captcha or an unparseable page it reports the
channel as blocked and stops; it never retries on another channel and
never reports a block as "nothing exists". Never send case originals,
unpublished identities or internal keywords through it. Results are
leads, not findings: grade every source before relying on it.

Usage:
    python3 free_search.py "query text" [max_results]
Prints one block per result: title, URL, snippet.
"""
import html
import re
import sys
import urllib.parse
import urllib.request

ENDPOINT = "https://lite.duckduckgo.com/lite/"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"


def search(query: str, max_results: int = 8):
    data = urllib.parse.urlencode({"q": query}).encode()
    req = urllib.request.Request(ENDPOINT, data=data, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        page = resp.read().decode("utf-8", "replace")
    results = []
    # Lite markup puts attributes in either order, so scan whole anchor tags
    # and keep the ones carrying the result-link class.
    links = []
    for tag, inner in re.findall(r"(<a\b[^>]*>)(.*?)</a>", page, re.S):
        if "result-link" not in tag:
            continue
        m = re.search(r"href=['\"]([^'\"]+)['\"]", tag)
        if m:
            links.append((m.group(1), inner))
    snippets = re.findall(r"class=['\"]result-snippet['\"][^>]*>(.*?)</td>", page, re.S)
    for i, (url, title) in enumerate(links[:max_results]):
        url = html.unescape(url)
        m = re.search(r"uddg=([^&]+)", url)
        if m:
            url = urllib.parse.unquote(m.group(1))
        title = html.unescape(re.sub(r"<[^>]+>", "", title)).strip()
        snippet = ""
        if i < len(snippets):
            snippet = html.unescape(re.sub(r"<[^>]+>", "", snippets[i])).strip()
        results.append((title, url, snippet))
    return results


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    query = sys.argv[1]
    max_results = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    try:
        results = search(query, max_results)
    except Exception as exc:  # network blocked, captcha, endpoint change
        print(f"SEARCH BLOCKED: {exc.__class__.__name__}: {exc}")
        print("Record the channel status as blocked, and fall back to the host agent's built-in search.")
        return 2
    if not results:
        print("NO RESULTS PARSED: the endpoint may have changed or challenged the request.")
        print("Record the channel status as blocked, not as 'nothing exists'.")
        return 2
    for title, url, snippet in results:
        print(f"- {title}\n  {url}\n  {snippet}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
