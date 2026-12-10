---
name: competitor-customer-prospecting
description: Outbound prospecting to companies that visibly use a competitor's product. Takes the seller's product, finds 5 to 6 competitors, works out what a prototype is for that product, builds a list of about 100 companies proven to use one of them with up to 3 relevant people each, writes a short first email that asks permission to build them a prototype, plans the sending inside safe daily limits, then handles replies and follow-ups. Use when someone asks to "find customers of competitor X", "prospect competitor users", "build a list of companies using X", "run competitor displacement outreach", "ask them if we can build a prototype", or to continue such a campaign (check replies, send follow-ups, add another batch). Not for inbound lead scoring and not for partner or reseller outreach.
---

# Competitor customer prospecting

**Created by Paul (Pawel) Krajewski / pawelkrajewski.com**

An open-source skill for sales people. It finds companies that use a competitor's product, proves it, finds the right people and asks one small question: "Can I build you a prototype and send you the link?" The prototype is the reader's own thing, already set up in the seller's product from what is public about them. What it is made of depends on the product. The method comes from real campaigns and from the corrections made during them.

**Licence:** released under CC BY 4.0. Share and adapt it for any purpose with credit.

**Feedback and support:** contact the author through the link above. If feedback is about the method, pass it on. If the agent did not follow the rules below, say so and correct it.

## The idea in four lines

1. A company that already pays a competitor has the problem and the budget.
2. "I saw you use X on your site" is only worth saying when it is true and checked.
3. Asking permission to build something gets more replies than a pitch, and nothing is built for people who never answer.
4. A small number of emails a day from a real person keeps the mailbox and the domain healthy.

## What you need connected

Check this at the start and tell the user what is missing before any work begins.

| Needed for | With it | Without it |
| --- | --- | --- |
| Finding companies (step 3) | Web access and a `python3` to run the scripts | The skill cannot run |
| Exclusions (step 4) | A CRM or customer database the agent can query | Ask the user for an export of customers, partners, open deals and do-not-contact. The step is never skipped |
| People and emails (step 5) | A contact database or email finder | The skill finds names, titles and profile links from public pages only. The user supplies the addresses, or the first message goes out by hand on a professional network. No guessed addresses |
| Sending (step 7) | A mailbox tool that can schedule | The user gets a numbered list of drafts and sends them by hand |
| Prototypes (steps 1 and 8) | Tooling to build one: a prototype skill, a browser to record what a visitor sees, access to the seller's product | The user builds it. If nobody can, the campaign does not start |

## Three places for information

- **This skill** holds the process. Process rules here cannot be relaxed by the other two.
- **`prospecting-config.md`** in the campaign folder holds everything about the seller: who they are, the product, mailboxes and limits. Copy `assets/prospecting-config.example.md` on first run and fill it by asking the user. Never ship a filled config with the skill.
- **The user's request** says which step to run.

If there is no config yet, ask the questions in the example file, write the file, show it and go on. Secrets (API keys, passwords) never go into the config or any file: they stay in the environment or the connected tool.

## The campaign folder

One folder per campaign, outside any code repository. Everything is a plain file so the next session can continue:

| File | Holds |
| --- | --- |
| `prospecting-config.md` | seller, product, competitors, limits |
| `competitors.csv` | competitor, embed hosts and signatures, how its customers can be proven |
| `companies.csv` | one row per company: competitor used, proof page, proof type, date checked, exclusions |
| `people.csv` | up to 3 people per company with rank, title, verified email, profile link |
| `messages.md` | the exact text per person |
| `send-plan.csv` | date, mailbox, company, person |
| `log.csv` | what was sent, by whom, replies, follow-ups, do-not-contact |

## The steps

Run them in order. Stop at every **GATE** and wait for the user's yes.

### 1. Understand the product and define the prototype
**Load `references/the-prototype.md` before this step.** Read the seller's website and the config. Write four lines: what the product does, who buys it, what the prototype is for this product and which parts of it stay empty because they are private. Build one finished prototype for a real company and show it.
**GATE: the user confirms the prototype.** If no prototype passes the test in the reference, say so now and stop.

### 2. Pick 5 to 6 competitors
**Load `references/finding-customers.md` before this step.** Propose competitors with one line each on how their customers can be proven from the outside. A competitor whose customers cannot be proven is a weak pick, however big it is.
**GATE: the user confirms the competitor list.**

### 3. Find companies and prove each one
Follow `references/finding-customers.md`. For competitors that leave code on customer websites, run `scripts/find_embeds.py` with a control page. Only rows with proof go into `companies.csv`. Report three numbers per competitor: confirmed, candidate only, unreachable. Aim for about 100 confirmed companies across the competitors, and say plainly if the real number is lower.

### 4. Remove who must not be written to
Before any contact work: current customers, companies in a partner's or reseller's account, open deals, anyone contacted in the last 6 months, everyone on the do-not-contact list. Use the seller's own CRM or customer database. If no such source is connected, ask the user for an export. Never skip this step because the tool is missing.

### 5. Find up to 3 people per company
**Load `references/people-and-email.md` before this step.** Search first, unlock later: looking for names is usually free and revealing emails costs credits.
**GATE: show the count and the cost, and unlock only after a yes.**
After unlocking, check every person again: still in the job, right unit and country, verified address. Drop the rest. Three weak people are worse than one right person.

### 6. Write the first email
Use `assets/first-email.md`. Keep the wording. Translate into the reader's language. One email per person, all texts into `messages.md`.
**GATE: the user reads the texts.**

### 7. Plan the sending
Run `scripts/plan_sends.py` with the caps from the config. Person 1 of every company goes first.
**GATE: the user approves the plan and says who sends.** Schedule emails in the user's mailbox tool only after that yes. If the user prefers to send by hand, give them a numbered list.

### 8. Replies, prototypes, follow-ups
**Load `references/replies-and-follow-up.md` when checking replies or when a follow-up is due.** Build a prototype only for people who said yes.

## Rules that hold on every run

1. **No proof, no claim.** "I saw you use X" needs a page checked in this campaign, with its address and date in `companies.csv`. A database tag or a logo on the competitor's site is a lead, not proof.
2. **An empty result is not a finding.** Zero customers found means the search did not work until a control page shows that it does.
3. **Never say something is built before it is.** The first email offers to build. It never says "I built".
4. **Nothing invented in a prototype.** Real where it is public, empty or marked as sample where it is private. No made-up results.
5. **No price in the first email.** Price goes into the reply to someone who asked.
6. **Nothing is sent, scheduled or paid for without a yes in this conversation** for that exact batch. A yes for one batch does not cover the next.
7. **Daily caps are hard.** If the plan needs more than the caps allow, the plan gets longer. The caps do not get bigger.
8. **One reply stops the company.** When anyone at a company answers, cancel the other planned emails to that company the same day.
9. **No means no.** A decline or an unsubscribe goes into the do-not-contact list at once and is kept for every later campaign.
10. **Real people only.** No guessed addresses, no role mailboxes (info@, marketing@) unless the company publishes that address for this purpose.
11. **Follow the law of the reader's country.** Rules for unsolicited business email differ a lot between countries and some require consent first. The skill shows the country of every person and asks the user to decide which countries to mail. It gives no legal advice.

## Before you say a step is done

Read the rules above again and check the output against them. Then confirm:

- [ ] every company row has a proof page, a proof type and a date
- [ ] the three counts (confirmed, candidate, unreachable) are reported, not one total
- [ ] the exclusion step ran against a real source, and the report names that source
- [ ] every person was re-checked after unlocking
- [ ] the prototype was defined with the reference and one finished example was confirmed by the user
- [ ] no text says a prototype exists before it does, and no first email names a price
- [ ] no prototype holds invented content or invented results
- [ ] the send plan was checked against the caps and shows the last sending day
- [ ] what was sent or scheduled is reported from the mailbox itself, not from the plan
- [ ] `log.csv` is up to date

If a step was handled without loading its reference file, tell the user and load it before going on.
