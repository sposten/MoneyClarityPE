# MoneyClarityPE — The "Pro Enough" Guide to Getting Your Money Organized: From Chaos to Clarity

A friendly, shame-free, hands-on manual for turning scattered accounts, unopened mail, forgotten subscriptions and scary letters into one calm, working money system.

## Files in This Repository

- **[`pro-enough-money-organized-guide.md`](pro-enough-money-organized-guide.md)** — Full Markdown source (with Mermaid diagrams, tables, checklists and exercises).
- **[`pro-enough-money-organized-guide.html`](pro-enough-money-organized-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-money-organized-guide.pdf`](pro-enough-money-organized-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, the script that draws them.
- **[`code/`](code/)** — The CSV categorizer and subscription finder (`money_summary.py`), the fictional sample bank exports and their generator (`make_sample_data.py`), hledger rules and journal (`hledger/`) and a Beancount example (`beancount/`).

## What's Inside

1. **Part 1: Chaos Is Normal (and Fixable)** — Why organized comes before optimized (and a 90-second history of keeping track of money), the shame-free reset (triage first, systems over willpower), the five layers of a clear money life, your toolkit, and the free help you can call (NFCC credit counselors, VITA/TCE, HUD housing counselors, legal aid, 211) versus the fake kind.
2. **Part 2: The Money Inventory** — The shoebox sort, the account register, credit reports as a treasure map (AnnualCreditReport.com, disputes), lost money (unclaimed property, old 401(k)s, savings bonds), the subscription and bill audit, and logins, policies, benefits and the one-page snapshot.
3. **Part 3: Triage: Putting Out the Fires** — Sorting fires by heat, calling creditors (scripts, hardship plans, the call log), your rights with debt collectors under the FDCPA and Regulation F, old and zombie debts and lawsuits, and the IRS catch-up (notices, transcripts, unfiled returns, payment plans).
4. **Part 4: Building the System** — Hub, bills and savings accounts; safe autopay and the bill calendar; closing old accounts; the paper and digital filing systems; what to keep and for how long; email, password managers, passkeys and 2FA; credit freezes and identity theft recovery; tracking with spreadsheets, apps or plain text; hledger and Beancount; and a Python CSV categorizer and subscription finder.
5. **Part 5: Jordan's 30 Days From Chaos to Clarity** — A running scenario: a shoebox of mail, 9 accounts at 6 institutions, a collection notice, an unfiled return and 14 subscriptions turned into a working system, week by week, with real script and hledger output.
6. **Part 6: Staying Clear** — Weekly, monthly, quarterly and annual routines; negotiating bills and cancelling subscriptions; irregular income and estimated taxes; couples and households; the "if something happens to me" file; life-change checklists; and the "It's falling apart again" troubleshooting playbook.
7. **Appendix A:** The "Pro Enough" Money Organizing Cheat Sheet, plus printable checklists (the 30-day plan, the account register, the call log).
8. **Appendix B:** A–Z glossary of every term, agency, tool and product in the guide.
9. **Appendix C:** Where to Learn More (books, official sources, help lines, tool docs, communities, practice).

Not financial, legal or tax advice; see the note at the top of the guide.

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-money-organized-guide.md
```

To regenerate the figures and try the code:

```bash
uv run --no-project --with matplotlib python figures/make_figures.py
python3 code/make_sample_data.py
python3 code/money_summary.py code/sample/*.csv --month 2026-11
cd code/hledger && hledger -f jordan.journal import --dry-run bignational_checking.csv.rules summit_card.csv.rules
uv run --no-project --with beancount bean-check code/beancount/jordan.beancount
```

All people, companies, accounts and numbers in the guide and the sample data are fictional.

## Read It Online

The latest edition of every guide in the series is at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-money-organized-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
