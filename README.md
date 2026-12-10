# Sales Skills

Agent skills for sales people. Each skill is a folder with a `SKILL.md` that an AI coding agent (Claude Code or any agent that reads skill folders) loads and follows.

By Paul (Pawel) Krajewski. The methods come from real campaigns and from the corrections made during them.

## Skills

### competitor-customer-prospecting

Outbound prospecting to companies that visibly use a competitor's product.

You give it your product. It then:

1. works out what a prototype is for your product
2. proposes 5 to 6 competitors, ranked by how provable their customers are
3. finds about 100 companies and proves each one on the live page
4. removes your customers, partners, open deals and do-not-contact list
5. finds up to 3 relevant people per company
6. writes a short first email that asks one question: "Can I build you a prototype and send you the link?"
7. plans the sending inside daily limits per mailbox
8. handles replies, builds the prototype only for people who said yes and does one follow-up

It stops and waits for your yes before spending credits, before the emails are final and before anything is scheduled. Nothing is sent without you.

**What you need connected to your agent**

| For | With it | Without it |
| --- | --- | --- |
| Finding companies | Web access and `python3` | The skill cannot run |
| Exclusions | A CRM or customer database | You give it an export |
| People and emails | A contact database or email finder | It finds names and profile links only |
| Sending | A mailbox tool that can schedule | You get a numbered list of drafts |
| Prototypes | Access to your product and a way to build a page | You build them |

**What is in the folder**

- `SKILL.md`: the steps, the gates and the rules
- `references/the-prototype.md`: what the prototype is for each kind of product
- `references/finding-customers.md`: picking competitors and proving each company
- `references/people-and-email.md`: who to write to, the email rules, sending limits
- `references/replies-and-follow-up.md`: replies, the prototype, the follow-up
- `assets/first-email.md`: the email, the follow-up note and the reply to a yes
- `assets/prospecting-config.example.md`: the questions it asks you on first run
- `scripts/find_embeds.py`: finds sites that load a competitor's code and confirms it in the page source
- `scripts/plan_sends.py`: turns a list of people into a dated send plan

The scripts use only the Python standard library. `find_embeds.py` calls the public search of urlscan.io and fetches the public pages it finds. `plan_sends.py` works offline. Neither sends email.

## Install

Copy the skill folder into your agent's skills directory. For Claude Code:

```bash
git clone https://github.com/PKSaaS/sales-skills.git
cp -R sales-skills/skills/competitor-customer-prospecting ~/.claude/skills/
```

Then ask your agent: "Find customers of my competitors and prepare the outreach."

## Before you send anything

Rules for unsolicited business email differ by country and some require consent first. The skill shows you the country of every person and asks which countries to mail. That decision is yours. The skill gives no legal advice.

## Status

First public version, December 2026. The method has been run on one product. If you run it on yours, open an issue and say what was unclear.

## Licence

CC BY 4.0. Share and adapt for any purpose with credit. See `LICENSE`.
