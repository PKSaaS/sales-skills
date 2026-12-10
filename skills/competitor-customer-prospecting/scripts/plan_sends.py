#!/usr/bin/env python3
"""Turn a list of people into a dated send plan that respects the sending limits.

Usage:
  python3 plan_sends.py people.csv --mailbox main=1 --mailbox second=5 \
      --start 2030-01-07 --out send-plan.csv [--gap 3] [--skip 2030-01-01]

people.csv needs the columns: company, email. Optional: rank (1 = first person
to write to at that company; without it the row order inside a company is used).
Rows with an empty email are left out and counted.

--mailbox  name=daily_cap, repeatable. The cap is the most emails that mailbox
           sends on one day.
--start    first sending day (YYYY-MM-DD). Weekends are skipped.
--gap      working days between two people at the same company (default 3)
--skip     a date with no sending, repeatable (holidays)

Rules the plan keeps:
  * person 1 of every company is planned before anyone's person 2
  * one company never gets two emails on the same day
  * the next person at a company waits at least --gap working days
  * no mailbox goes over its daily cap
  * with two or more mailboxes, a company's people are spread over different
    mailboxes where the caps allow

The plan is a proposal. Nothing is sent by this script.
"""
import argparse
import csv
import sys
from collections import defaultdict
from datetime import date, timedelta


def workdays(start, skip):
    d = start
    while True:
        if d.weekday() < 5 and d not in skip:
            yield d
        d += timedelta(days=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("people")
    ap.add_argument("--mailbox", action="append", required=True)
    ap.add_argument("--start", required=True)
    ap.add_argument("--gap", type=int, default=3)
    ap.add_argument("--skip", action="append", default=[])
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    caps = {}
    for m in a.mailbox:
        name, _, cap = m.partition("=")
        caps[name] = int(cap)
        if caps[name] < 1:
            sys.exit("mailbox cap must be at least 1: %s" % m)
    skip = {date.fromisoformat(s) for s in a.skip}

    by_company, no_email = defaultdict(list), 0
    with open(a.people, newline="") as f:
        for i, row in enumerate(csv.DictReader(f)):
            if not (row.get("email") or "").strip():
                no_email += 1
                continue
            rank = int(row["rank"]) if (row.get("rank") or "").strip().isdigit() else None
            by_company[row["company"].strip()].append((rank, i, row))
    for c in by_company:
        by_company[c].sort(key=lambda t: (t[0] if t[0] is not None else 99, t[1]))

    # queue: every company's person 1, then every person 2, then person 3 ...
    queue, depth = [], 0
    while True:
        layer = [(c, p[depth][2]) for c, p in by_company.items() if len(p) > depth]
        if not layer:
            break
        queue.extend(layer)
        depth += 1

    days = []                      # list of working days opened so far
    gen = workdays(date.fromisoformat(a.start), skip)
    used = defaultdict(lambda: defaultdict(int))   # day index -> mailbox -> count
    on_day = defaultdict(set)                      # day index -> companies
    last_idx = {}                                  # company -> day index of last email
    boxes_used = defaultdict(set)                  # company -> mailboxes used
    plan = []

    for company, row in queue:
        i = 0 if company not in last_idx else last_idx[company] + a.gap
        while True:
            while len(days) <= i:
                days.append(next(gen))
            free = [m for m in caps if used[i][m] < caps[m]]
            if free and company not in on_day[i]:
                fresh = [m for m in free if m not in boxes_used[company]]
                box = (fresh or free)[0]
                break
            i += 1
        used[i][box] += 1
        on_day[i].add(company)
        last_idx[company] = i
        boxes_used[company].add(box)
        plan.append({"date": days[i].isoformat(), "mailbox": box, "company": company,
                     "email": row["email"].strip(),
                     "name": (row.get("name") or "").strip()})

    plan.sort(key=lambda r: (r["date"], r["mailbox"], r["company"]))
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["date", "mailbox", "company", "name", "email"])
        w.writeheader()
        w.writerows(plan)

    print("emails planned: %d for %d companies | left out, no email: %d"
          % (len(plan), len(by_company), no_email))
    if plan:
        print("first day: %s | last day: %s | sending days: %d"
              % (plan[0]["date"], plan[-1]["date"], len({r["date"] for r in plan})))
    print("written: %s" % a.out)


if __name__ == "__main__":
    main()
