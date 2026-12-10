# Finding a competitor's customers and proving each one

Load this before picking competitors and before building the company list.

## Picking the competitors

Start from the seller's own material: comparison pages, "alternative to" pages, lost-deal notes, the names customers mention when they switch. Then check review sites and search results for the product category. Ask the user which names they hear most on calls.

For each candidate write down how its customers show up from the outside. Rank competitors by how provable their customers are, then by size.

| How customers show up | Proof it gives | Strength |
| --- | --- | --- |
| The product leaves code on the customer's public website (script, iframe, widget, tracking tag, chat bubble, "powered by" link) | The code in the live page source | Strong |
| The customer's public pages run on the competitor (hosted portal, status page, help centre, booking page, job board on a subdomain or a vendor host) | The page itself | Strong |
| The competitor publishes customer stories, logos or a customer directory | The competitor's statement, with a date | Medium: check that it is recent |
| The customer says so in public (job advert naming the tool, their own blog, a review they signed) | Their own statement | Medium |
| A sales database tags the company with the technology | A third party's guess | Weak: candidate only |

Products with no public footprint at all (internal tools) only reach "medium". Say so to the user before starting, because the opening line of the email has to change (see `people-and-email.md`).

## Method A: the product leaves code on customer sites

1. Open two or three sites you know use the competitor. Find what the embed loads: the host of the script or iframe, and a class name or attribute that is unique to the vendor. Write both into `competitors.csv`.
2. Run the script with one of those sites as the control:

```bash
python3 scripts/find_embeds.py --host <embed host> --own <competitor domain> \
    --signature "<text unique to the embed>" --control <a known customer page> \
    --out found-<competitor>.csv
```

3. Read the result. `confirmed` rows have the signature in the page source today. `not_in_source` rows loaded the script when scanned but do not show it in the plain HTML now: the embed may be added by JavaScript, sit on another page or be gone. Open a few in a browser before deciding. `unreachable` rows blocked the request: check by hand or leave them as candidates.
4. Exit code 2 means the search source has no scan with that host. Try the other hosts the vendor uses. Never report "no customers" from it.
5. The search source only knows pages somebody scanned in recent weeks. It is a sample. Run it again a week later for new rows, and use more than one host per competitor.

What the script does not see: embeds behind a login, embeds on pages nobody scanned and sites that block automated requests.

## Method B: the competitor names its customers

Read the competitor's customer stories, logo wall, directory and partner pages. For each name:

- note the page and the date of the story
- look for a second, current sign (Method A, or the customer's own site) before treating it as proof
- treat stories older than about a year as candidates: many of those customers have left

Partner and integration directories list companies that work with the competitor. They are a different kind of prospect (a partner, not a customer). Keep them in a separate file and do not send them the customer email.

## Method C: a sales database says so

Use it only to find where to look. Two traps:

- A technology name the database does not recognise returns zero rows and no error. Check that the filter came back with the database's own label for the technology before trusting any count.
- A recognised tag returns many companies that do not use the product. Verify each one with Method A or B. Unverified rows stay candidates and get no email that says "I saw you use".

## Before a company goes into `companies.csv`

- **One buyer, one row.** Many sites of one group, one chain or one university are one company. Keep the best page as proof.
- **Fit.** Drop companies the seller cannot serve (wrong size, wrong country, wrong language) using the buyer description in the config.
- **Other competitors.** If the check finds a different competitor's code on a site, keep the row under that competitor. It is a prospect nobody asked for.
- **Columns:** company, domain, competitor, proof_page, proof_type (source / page / competitor_statement / own_statement), checked_on, country, language, status (confirmed / candidate / unreachable), excluded_reason.

## Reporting the list

Per competitor: confirmed, candidates, unreachable and how many were removed as one-buyer duplicates or bad fit. If fewer than 100 confirmed companies exist, say the real number and offer the next step: another competitor, another host, or a second run later. Never fill the list with candidates to reach the target.
