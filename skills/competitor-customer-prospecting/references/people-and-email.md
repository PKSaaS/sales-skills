# People, the first email and sending

Load this before looking for people, before writing emails and before planning the sending.

## Who to write to

Up to 3 people per company, ranked:

1. The person who runs the thing the competitor's product does at that company. On a marketing tool that is the web, digital or social lead, not the head of all marketing.
2. Their manager or the person who owns the budget.
3. A close colleague who uses the tool day to day.

Smaller companies often have only one right person. Write to one. Do not fill three seats with people who have nothing to do with the tool.

## Finding them

1. Search by company domain and by job titles from the config, in whatever contact database the user has connected. Searching is usually free. Save candidates with name, title, country and profile link.
2. Tell the user how many emails need unlocking and what it costs. Unlock only after a yes.
3. Check every unlocked person:
   - still employed at the company today (not a former employee, not a student, not an agency)
   - works in the unit and country that runs the page with the competitor's product
   - the address is verified, and it belongs to the company's current domain (companies rebrand)
   - "verified" on a catch-all domain is not reliable: mark those rows
4. Drop everyone who fails. Put the reason in the log so the same person is not unlocked again.
5. If no person can be found for a good company, keep the company without a person. Do not write to info@.

Never build an address from a pattern (first.last@) and send to it.

## The first email

Template: `assets/first-email.md`. It has four parts and nothing else:

1. who is writing
2. what was seen, with the page
3. the offer to build a prototype from their real material
4. one question

Rules:

- Keep it under 60 words. Do not add benefits, features, a price, a calendar link or a second question.
- The observation must match the proof. "On your homepage" only if it is the homepage.
- Proof type `competitor_statement` or `own_statement` changes the second line: "I read that you use X" and name the source if asked. With candidates, no email at all.
- Write in the language the person works in. That is the language of their country and unit, not the language of the web address. Keep formal and informal address as that country expects in business.
- Plain text. The sender's normal signature. No tracking pixels unless the user's mailbox adds them by default.
- Person 2 and 3 get their own email, not a copy with the name changed: the first line can say what part of the page is theirs. Never mention that a colleague was also written to.
- Subject: names the competitor and the seller's product, nothing clever.

After writing, read every email against these rules and against the proof row of that company.

## Sending

- **Who sends.** A real person from their own mailbox. The agent schedules or sends only when the user has said yes for that batch and the mailbox tool is connected. Otherwise give a numbered list with one draft per person.
- **Caps.** Take them from the config. If the config has none, propose 1 a day for a mailbox the person also uses for customers, and up to 5 a day for a separate outreach mailbox on its own domain. The user decides. Warm-up, reputation and the provider's own limits are the user's call.
- **Order.** `scripts/plan_sends.py` plans person 1 everywhere first, never two emails to one company on one day and leaves working days between people at one company.

```bash
python3 scripts/plan_sends.py people.csv --mailbox main=1 --mailbox outreach=5 \
    --start <YYYY-MM-DD> --gap 3 --out send-plan.csv
```

- **Say how long it takes.** 100 companies with 3 people is up to 300 emails. At 6 a day that is about 10 weeks. Tell the user the last sending day before they approve. Offer the honest options: fewer people per company, fewer companies first, or more time.
- **Check the schedule in the mailbox.** After scheduling the first email, open the outbox and read the date and the recipient back. Date formats differ between tools and a wrong one moves an email by months without an error.
- **Before each sending day:** check replies first (see `replies-and-follow-up.md`) and cancel what must not go out.

## The reader's country

Add the country to every row of `people.csv`. Before the plan is approved, show the user the count per country and ask which countries to mail. Rules for unsolicited business email differ: some countries allow it with a clear sender and an easy way to say no, others require consent first, also for business addresses. The seller is responsible for this decision. Always:

- say who you are and which company you write for
- use a subject that matches the content
- stop for good when someone says no, in any wording
- keep the do-not-contact list for all later campaigns
- keep only the data the campaign needs, and delete a person's row if they ask
