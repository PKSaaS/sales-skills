#!/usr/bin/env python3
"""Find websites that load a competitor's script, then confirm it in the page source.

Step 1 asks urlscan.io's public search (no account) for pages that loaded a
request from the competitor's embed host. Step 2 fetches each page and looks
for the signature in the HTML. A site only counts as a customer when step 2
confirms it.

Usage:
  python3 find_embeds.py --host widgets.competitor.com --own competitor.com \
      --signature "widgets.competitor.com" --out companies.csv \
      [--control https://a-site-you-know-uses-it.example/] [--pages 3]

--host       host the competitor's embed is served from (repeatable)
--own        the competitor's own domain(s), left out of the results (repeatable)
--signature  text that must appear in the page source (repeatable, any one matches);
             defaults to the --host values
--control    a page you already know carries the embed. If the confirm step does
             not find the signature there, the script stops: the check is broken.
--pages      how many result pages of 100 to read per host (default 3)

Output columns: domain, page, country, last_seen, status, matched
status is one of: confirmed, not_in_source, unreachable.

Exit codes: 0 ok, 2 the search returned nothing (treat as "source does not
know this host", not as "no customers"), 3 the control page failed.

Only the standard library is used. urlscan sees pages somebody scanned in the
last weeks, so the result is a sample, never the full customer list.
"""
import argparse
import csv
import json
import sys
import time
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (compatible; prospect-research/1.0)"
SEARCH = "https://urlscan.io/api/v1/search/"


def get(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(3_000_000).decode("utf-8", "replace")


def search(host, own, pages):
    q = "domain:%s" % host
    for o in own:
        q += " AND NOT page.domain:%s" % o
    rows, after = [], None
    for _ in range(pages):
        params = {"q": q, "size": "100"}
        if after:
            params["search_after"] = after
        try:
            data = json.loads(get(SEARCH + "?" + urllib.parse.urlencode(params), 30))
        except Exception as e:  # rate limit or network
            print("search stopped for %s: %s" % (host, e), file=sys.stderr)
            break
        res = data.get("results", [])
        rows.extend(res)
        if len(res) < 100 or not res[-1].get("sort"):
            break
        after = ",".join(str(x) for x in res[-1]["sort"])
        time.sleep(2)
    return rows


def norm(domain):
    d = (domain or "").lower().strip()
    return d[4:] if d.startswith("www.") else d


def confirm(url, signatures):
    try:
        html = get(url)
    except Exception:
        return "unreachable", ""
    low = html.lower()
    for s in signatures:
        if s.lower() in low:
            return "confirmed", s
    return "not_in_source", ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", action="append", required=True)
    ap.add_argument("--own", action="append", default=[])
    ap.add_argument("--signature", action="append", default=[])
    ap.add_argument("--control")
    ap.add_argument("--pages", type=int, default=3)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    signatures = a.signature or a.host

    if a.control:
        status, _ = confirm(a.control, signatures)
        if status != "confirmed":
            print("CONTROL FAILED: %s is %s. The confirm step cannot be trusted; "
                  "fix the signature before reading any result." % (a.control, status))
            sys.exit(3)
        print("control ok: %s" % a.control)

    seen = {}
    for host in a.host:
        for r in search(host, a.own, a.pages):
            page = r.get("page", {})
            d = norm(page.get("domain"))
            if not d or any(d == norm(o) or d.endswith("." + norm(o)) for o in a.own):
                continue
            t = (r.get("task", {}).get("time") or "")[:10]
            if d not in seen or t > seen[d]["last_seen"]:
                seen[d] = {"domain": d, "page": page.get("url", ""),
                           "country": page.get("country", ""), "last_seen": t}

    if not seen:
        print("SEARCH RETURNED NOTHING for %s. That means the source has no scan "
              "with this host, or the host is wrong. It does not mean the "
              "competitor has no customers." % ", ".join(a.host))
        sys.exit(2)

    counts = {"confirmed": 0, "not_in_source": 0, "unreachable": 0}
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["domain", "page", "country", "last_seen",
                                          "status", "matched"])
        w.writeheader()
        for d in sorted(seen):
            row = seen[d]
            row["status"], row["matched"] = confirm(row["page"], signatures)
            counts[row["status"]] += 1
            w.writerow(row)
            time.sleep(0.3)

    print("domains found: %d | confirmed: %d | not in source: %d | unreachable: %d"
          % (len(seen), counts["confirmed"], counts["not_in_source"], counts["unreachable"]))
    print("written: %s" % a.out)


if __name__ == "__main__":
    main()
