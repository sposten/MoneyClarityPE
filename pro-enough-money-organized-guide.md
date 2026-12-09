# The "Pro Enough" Guide to Getting Your Money Organized: From Chaos to Clarity

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! This guide is for the person with a drawer they don't open. Maybe it's a literal drawer stuffed with envelopes. Maybe it's an email folder full of "Your statement is ready" messages you never read, three banking apps you've forgotten the passwords to, a credit card that keeps charging you a late fee you can't explain, and a vague feeling that somewhere out there is a letter you really should have answered. If that sounds familiar, you're in very good company, and you're in the right place.

Most money advice assumes you already know what you have. It starts with "set a budget" or "max out your 401(k)," and that's great advice for someone whose money life is already tidy. But you can't budget money you can't see, and you can't optimize a system that doesn't exist yet. This guide is the step before all that: the hands-on manual for turning a pile of accounts, bills, letters and logins into one calm, boring, working system. Find everything, put out the fires, rebuild the plumbing, set up a place for every piece of paper, lock the doors, and then keep it all running with about fifteen minutes a week.

That's what **Pro Enough** means here. You don't need to become a finance nerd, read the tax code or track every coffee. You need to be organized enough that nothing surprises you: you know every account you own and every debt you owe, bills pay themselves on time, the important papers are findable in two minutes, a thief can't open credit in your name, and if a scary letter arrives you know exactly what to do with it. Calm and competent, not perfect.

The guide is laid out in the order you'd actually do the work. **Part 1** sets up the mindset (shame-free, triage first, systems over willpower), the map, your toolkit and the free help available. **Part 2** is the money inventory: the shoebox sort, finding every account, your credit reports, lost money, subscriptions and logins. **Part 3** is triage: sorting emergencies by heat, calling creditors, your rights with debt collectors, old debts and lawsuits, and catching up with the IRS. **Part 4** builds the system: account architecture, safe autopay, paper and digital filing, what to keep, security, and tracking (including spreadsheets, apps, plain-text accounting with hledger and Beancount, and a small Python script that reads your bank exports). **Part 5** is the running scenario, **"Jordan's 30 Days From Chaos to Clarity,"** where one fictional person with a shoebox of mail, 9 accounts at 6 institutions, a collection notice, an unfiled tax return and 14 subscriptions turns the mess into a working system, week by week. **Part 6** keeps it clear: routines, bill negotiation, irregular income, couples, the "if something happens to me" file, life changes, and a troubleshooting playbook for when it starts falling apart again.

This guide has a sibling. **The "Pro Enough" Guide to Personal Finance & Wealth Building** teaches the concepts: budgeting methods, credit scores, debt payoff math, taxes, retirement accounts and investing. This one is the organizing manual. Where a concept belongs over there, we'll point to it instead of re-teaching it, so the two guides work best together: get organized here, then grow there.

> [!IMPORTANT]
> **Not financial, legal or tax advice.** This guide is general education about organizing your own records and accounts in the United States. It can't know your state's laws, your tax situation or the details of your debts. For decisions with real consequences (a lawsuit, an old debt, a tax problem, a bankruptcy question), talk to a qualified professional or one of the free, legitimate help services in §5: nonprofit credit counselors, IRS-sponsored free tax help, HUD-approved housing counselors and legal aid. Rules and programs change; check the official source named next to each one.

*Last updated: December 2026. Tax thresholds, free-filing programs, consumer-protection rules (for example the FTC's subscription "click-to-cancel" rulemaking) and budgeting-app prices change every year, so check the official page before relying on any number here.*

---

## Part 1: Chaos Is Normal (and Fixable)

### 1. Why Organized Comes Before Optimized

#### Why This Matters

Here's a secret that financial planners know and rarely say out loud: a surprising number of money problems aren't math problems at all. They're **visibility** problems. The late fee happened because the bill went to an old email address. The overdraft happened because a yearly charge landed two days before payday. The collection account happened because a final utility bill was mailed to an apartment you'd already left. The "I'll never get ahead" feeling happens because you genuinely can't see where the money goes, so every month feels like a fog.

None of those problems is solved by picking a better index fund. All of them are solved by being organized: knowing what you have, where it lives, when it's due and where the letters go.

Being organized also pays in plain cash. Late fees, overdraft fees, monthly maintenance fees on forgotten accounts, interest on a card you meant to pay off, subscriptions you stopped using in the spring, a tax refund you never claimed: for a disorganized household these leaks can easily add up to hundreds of dollars a year, sometimes much more. In the running scenario in Part 5, Jordan's bank exports show \$195.77 in fees and interest in just six months, plus about \$85 a month in subscriptions Jordan no longer wants. That's a decent weekend away, lost to fog.

#### The Engineer's Way to Think About It

If you've ever cleaned up a messy codebase or a cluttered server, you already know the method:

1. **Inventory before you change anything.** You don't refactor code you haven't read. You don't reorganize money you haven't found.
2. **Stop the bleeding first.** If production is down, you fix the outage before you redesign the architecture. If the power is about to be shut off, you deal with that before you build a filing system.
3. **Build a simple architecture.** A few accounts with clear jobs beat a dozen accounts with fuzzy ones.
4. **Automate the boring parts, with monitoring.** Autopay is a cron job. A weekly money check is the alert that tells you the cron job failed.
5. **Document it.** The account register and the "if something happens to me" file are your README.

That's the whole guide in five lines. The rest is the details.

#### A 90-Second History of Keeping Track of Money

People have been writing down who owes what for about as long as people have been writing. Some of the oldest surviving writing anywhere is accounting: clay tablets tallying grain and livestock. Double-entry bookkeeping, where every transaction is recorded in two places so the books must balance, was being described in print in Italy by the late 1400s, and it's still how every bank and business keeps its books today (and how hledger and Beancount work in §26).

For most of the twentieth century, a household's "system" was a checkbook register: a little paper ledger where you wrote every check and deposit and did the subtraction yourself. Then came personal finance software on home computers in the 1980s (Quicken being the famous one), online banking in the late 1990s, and in the 2000s, apps that logged into your bank for you and categorized your spending automatically. The best known of those, Intuit's Mint, shut down in March 2024 and pointed its users toward Credit Karma, which sent millions of people hunting for a replacement (§25 covers what exists now).

The lesson from that history: tools come and go, but the **habits** (write it down, reconcile it against the bank, keep the paper you need, look at it regularly) haven't changed in five hundred years. That's why this guide teaches the habits first and treats every app as replaceable.

> **Try It Yourself (5 mins):** Without looking anything up, write down how many bank accounts, credit cards, loans and retirement accounts you think you have, and roughly what each holds or owes. Put the paper somewhere safe. In Part 2 you'll find the real numbers, and comparing the two is usually an eye-opener.

---

### 2. The Shame-Free Reset: Triage First, Systems Over Willpower

#### Why This Matters

The biggest obstacle to getting organized usually isn't time or knowledge. It's the feeling in your stomach when you think about opening the drawer. Avoidance is a completely normal response to things that feel threatening, and money mail feels threatening. The trouble is that avoidance makes the threat grow: unopened letters turn into missed deadlines, missed deadlines turn into fees and collections, and the drawer gets scarier.

So the first job is to make the drawer less scary.

#### Three Rules for the Reset

**Rule 1: No shame, no blame, no backstory.** You don't need to explain to anyone (including yourself) how it got this way. Job changes, moves, illness, grief, a breakup, a new baby, ADHD, depression, a busy semester, or just never being taught: any of these can scramble a money life. Everyone who's organized now was disorganized at some point. The only question that matters is "what's the next step?"

**Rule 2: Triage first.** In an emergency room, the person with the broken arm waits while the person who isn't breathing gets help. Your money is the same. A court summons with a response deadline matters more than a messy filing system. A shutoff notice matters more than finding your old 401(k). Part 3 shows you how to sort everything by heat, so you spend your first energy where it does the most good.

**Rule 3: Systems over willpower.** Willpower is a limited, unreliable resource, especially when you're tired, stressed or busy (which is always). A system works when you're not paying attention. "I'll remember to pay the electric bill" is willpower. "The electric bill autopays from an account that always has a buffer, and I glance at it every Sunday" is a system. Everything in Part 4 is about replacing willpower with systems.

#### Small, Timed Sessions Beat Heroic Weekends

Don't plan a twelve-hour "fix my whole life" Saturday. You'll burn out by hour three and avoid the drawer for another six months. Instead:

- **Work in 25- to 45-minute sessions** with a timer. When it rings, stop, even mid-pile. Put a sticky note on where you stopped.
- **End each session with one visible win**: one pile sorted, one call made, one account found. Write it on a running "done" list. Watching that list grow is the fuel.
- **Schedule the sessions** like appointments. Three short sessions a week will get you through Part 2 and Part 3 in a month, which is exactly the pace of Jordan's scenario in Part 5.
- **Bring a buddy if it helps.** A friend, partner or family member sitting in the room (even doing their own thing) makes avoidance much harder. This is sometimes called "body doubling," and lots of people swear by it.

> [!TIP]
> **Feeling stuck before you start?** Pick the smallest possible first action: "Open one envelope." That's it. Not "deal with the mail." One envelope. Starting is the hardest part, and tiny starts count.

#### When It's More Than Disorganization

If thinking about money brings on real panic, or if gambling, compulsive spending, a partner's control over your money, or depression is part of the picture, the organizing steps in this guide still help, but they're not the whole answer. A doctor or counselor is a legitimate part of a money plan. If someone is controlling your money or your access to it, that's a recognized form of abuse, and domestic-violence hotlines help with financial safety planning too. There's no shame in any of that either.

> **Try It Yourself (10 mins):** Put three 30-minute "money sessions" on your calendar for the next week, with reminders. Title them something low-key, like "Paper hour." Then write a one-line answer to "What's the smallest first step?" for the first session.

---

### 3. The Map: Five Layers of a Clear Money Life

#### Why This Matters

When everything feels like a mess, it helps to know what "done" looks like. A clear money life has five layers, and you build them roughly in order, because each one depends on the one before it.

![Five stacked layers, from bottom to top: Inventory (know every account, debt, bill and login), Triage (put out the fires), Plumbing (hub account, bill account, savings, safe autopay), Paper and locks (one inbox, a filing scheme, freezes, two-factor authentication), and Rhythm (weekly check, monthly close, annual money day)](figures/fig01_five_layers.svg)

*Figure 1. The five layers of a clear money life. You build from the bottom up; each layer stands on the one below.*

1. **Inventory (Part 2).** A complete list of every account, debt, recurring bill, subscription, insurance policy and login. Nothing else works until you know what exists. The output is one document, the **account register**.
2. **Triage (Part 3).** Anything with a deadline or a legal consequence gets handled, or at least gets a plan and a phone call. The output is a short "fires" list where every fire is either out or contained.
3. **Plumbing (Part 4, §17–19).** A small number of accounts with clear jobs: where income lands, where bills are paid from, where savings sit, and how credit cards get paid. Autopay set up so it can't overdraw you. Old accounts closed or consolidated.
4. **Paper and locks (Part 4, §20–24).** One inbox for all money mail and documents, a simple filing scheme on paper and on disk, a retention rule so you know what to shred, and security: a password manager, strong two-factor sign-in, and credit freezes.
5. **Rhythm (Part 4, §25–27, and Part 6).** A way to see what happened each month (spreadsheet, app or plain-text ledger) and the routines that keep the whole thing honest: a weekly 15-minute check, a monthly close, a quarterly review and an annual money day.

#### What "Done" Feels Like

You'll know you've arrived when:

- You can answer "What do I own and owe?" in five minutes, from one document.
- Every bill is on autopay or on a calendar, and you haven't paid a late fee in months.
- New mail is opened and sorted within a week, and there's no scary drawer.
- You can find last year's tax return, your lease, or your car title in two minutes.
- Your credit is frozen at the big three bureaus, and you know how to thaw it.
- Someone you trust could find everything if you were hit by a bus tomorrow.

That last one sounds grim, but it's actually the best test of whether a system exists. If only your memory knows where things are, you have a habit, not a system.

> **Try It Yourself (5 mins):** Score yourself on the six "done" statements above: 0 (not at all), 1 (sort of) or 2 (yes). Write the total down with today's date. You'll score yourself again at the end of Part 5. Most people start somewhere between 2 and 5 out of 12; that's normal.

---

### 4. Your Toolkit: Paper, a Spreadsheet, a Password Manager (and an Optional Terminal)

#### Why This Matters

You don't need to buy anything fancy to get organized. Most of the toolkit is free or already in your house. But having the right few tools ready before you start makes each session smoother.

#### The Physical Kit

| Item | What it's for | Notes |
| :--- | :--- | :--- |
| A big box or tray | The single **inbox** for all money mail and papers | One place. Not three. |
| A notebook | The call log and running "done" list | Paper is fine; a notes app works too |
| Sticky notes and a marker | Labeling piles during the shoebox sort | |
| A dozen folders, or an accordion file | The paper filing system (§20) | Hanging folders in a file box are cheap and durable |
| A fireproof, waterproof document bag or small safe | Originals you can't easily replace | Birth certificates, titles, passports |
| A cross-cut shredder | Destroying papers with account numbers or your SSN | Or a community shred day (§22) |
| Your phone | Scanning documents (built into most phone camera and notes apps) | No special app required |

#### The Digital Kit

- **A spreadsheet** (Google Sheets, Microsoft Excel, Apple Numbers or LibreOffice Calc, all of which work). This holds your account register, bill calendar and, if you like, your monthly tracking. *(The Pro Enough Guide to Spreadsheets goes much deeper on formulas, tables and charts.)*
- **A password manager.** This is the single most important security tool in the guide (§23). Reputable choices in 2026 include Bitwarden (has a free tier), 1Password (paid), Proton Pass, and the managers built into Apple devices (the Passwords app) and Google accounts. Pick one and use it for everything.
- **A dedicated folder in cloud storage or on your computer** for scanned documents, backed up (§21).
- **One email address for money.** Ideally the address every bank, card and biller already uses. If your money mail is split across an old school address, an old work address and your personal one, consolidating that is a Week 1 job.

#### The Optional Engineer's Kit

If you're comfortable in a terminal, Part 4 shows two extra tools that turn bank exports into clear reports:

- **Python 3** for the CSV categorizer and subscription finder in §27. It uses only the standard library, so any Python 3.9 or newer works.
- **hledger** or **Beancount** for plain-text accounting in §26.

On a Mac with Homebrew, or on Linux, setup looks like this:

```bash
# hledger (plain-text accounting; version 2.0 was current in December 2026)
brew install hledger            # macOS; on Debian/Ubuntu: sudo apt install hledger
hledger --version

# Beancount, run without installing anything permanently (uses uv)
uv run --no-project --with beancount bean-check --help

# Python for the CSV script (macOS and most Linux distros already have it)
python3 --version
```

None of this is required. Everything in this guide works with paper and a spreadsheet. The terminal tools are for people who'd enjoy them, and the scenario shows both paths. *(The Pro Enough New User's Guide to Linux covers terminals, package managers and `uv` if they're new to you.)*

> **Try It Yourself (15 mins):** Set up the inbox. Find a box or tray, put it somewhere you pass every day, and label it "MONEY INBOX." Then walk through your home and put every piece of financial paper you find (opened or not) into it. Don't read anything yet. You're just gathering.

---

### 5. Free Help You Can Call (and How to Spot the Fake Kind)

#### Why This Matters

You don't have to do this alone, and you shouldn't pay a fortune for help. There's a whole network of free or low-cost, legitimate help for exactly the problems this guide covers. There's also a whole industry of companies that charge desperate people large fees for things they could do themselves for free. Knowing the difference is part of being Pro Enough.

#### The Legitimate Free and Low-Cost Help

| Problem | Who helps | How to find them |
| :--- | :--- | :--- |
| Debts, budgeting, a plan to pay creditors | **Nonprofit credit counseling agencies**, especially members of the National Foundation for Credit Counseling (NFCC) | nfcc.org; counseling sessions are typically free or low-cost |
| Behind on rent or mortgage, avoiding foreclosure | **HUD-approved housing counseling agencies** | The HUD housing counselor search at hud.gov, or call HUD's housing counseling line |
| Filing a simple tax return or catching up | **VITA** (Volunteer Income Tax Assistance) and **TCE** (Tax Counseling for the Elderly), IRS-sponsored volunteers | IRS.gov "Free tax return preparation for qualifying taxpayers"; VITA generally serves people with moderate income (about \$69,000 or less in the 2026 season), people with disabilities and limited-English speakers |
| Filing your own federal return free online | **IRS Free File** guided software from IRS partners, plus Free File Fillable Forms for anyone | IRS.gov/FreeFile; the income limit for the guided software is set each year (it was an AGI of \$89,000 or less for returns filed in 2026) |
| A problem with the IRS you can't solve through normal channels | **Taxpayer Advocate Service** (an independent office within the IRS) | taxpayeradvocate.irs.gov |
| Sued over a debt, eviction, benefits issues | **Legal aid** organizations | LawHelp.org lists free legal aid by state |
| A bank, lender, card or collector treating you unfairly | **Consumer Financial Protection Bureau (CFPB)** complaints | consumerfinance.gov/complaint |
| Identity theft | **FTC's IdentityTheft.gov** recovery plans | identitytheft.gov |
| Utility bills, food, rent help in your area | **211**, a free referral line run by local United Ways and partners | Dial 2-1-1 or visit 211.org |

The IRS's free programs changed recently: the IRS's own Direct File tool was not offered for the 2026 filing season, which makes Free File and VITA the main free routes for most people. Check IRS.gov each January for the current year's options and income limits.

#### Red Flags: When "Help" Is the Problem

Be very careful with anyone who:

- **Charges large upfront fees** before doing anything, especially "debt relief" or "credit repair" companies. Under the FTC's rules, debt settlement companies that sell by phone generally can't charge fees before they actually settle a debt, and credit repair companies can't charge before they've performed the services they promised.
- **Promises to erase accurate negative information** from your credit report. Nobody can legally remove accurate, timely information. You can dispute errors yourself for free (§8).
- **Tells you to stop talking to your creditors** and send money to them instead.
- **Contacts you first** claiming to be from the IRS, your bank or a government agency and demands payment by gift card, wire, cryptocurrency or a payment app. The IRS generally first contacts people by mail, and no legitimate agency takes gift cards.
- **Pressures you to act today** "before it's too late."

> [!CAUTION]
> **The "debt relief" trap.** Some for-profit debt settlement programs tell you to stop paying your creditors and save into an account instead, then try to settle for less. Meanwhile late fees and interest pile up, your credit takes heavy damage, you can be sued, and forgiven debt can sometimes count as taxable income. Talk to a nonprofit credit counselor first. They'll tell you honestly whether a debt management plan, a hardship arrangement, settlement or a conversation with a bankruptcy attorney fits your situation.

#### How to Check a Credit Counselor

Ask: Are you a nonprofit? Are you a member of the NFCC or accredited by a recognized body? What are all your fees, in writing? Will you help me even if I can't afford a fee? Do you offer options besides a debt management plan? Good agencies answer all of these happily.

> **Try It Yourself (10 mins):** Look up and write down, in your notebook, the name and phone number of: one NFCC-member credit counseling agency near you (or one that works by phone), your nearest VITA site (the locator opens each tax season), and your state's legal aid site on LawHelp.org. You may never need them. Having them written down means you'll call instead of panic if you do.

---

## Part 2: The Money Inventory

### 6. The Shoebox Sort: Every Piece of Paper Into Five Piles

#### Why This Matters

Your money inbox (from §4) is now full of everything: statements, bills, offers, letters from agencies, receipts, tax forms, envelopes you're afraid of. The shoebox sort turns that heap into a handful of piles you can actually work with. It's the first real win, and it usually takes two or three sessions.

#### The Five Piles

Clear a table. Make five sticky-note labels:

1. **ACT** — anything with a deadline, a due date, a demand, or an official seal: bills, past-due notices, collection letters, anything from a court, the IRS or your state tax agency, jury duty, benefits letters, insurance renewals.
2. **INFO** — statements and records you'll file but don't need to act on: bank and card statements, pay stubs, explanation-of-benefits letters, annual privacy notices.
3. **TAX** — anything that looks like a tax form (W-2, 1099 of any kind, 1098 for mortgage or student loan interest, 1095 health coverage forms) or a receipt you might need for taxes.
4. **KEEP FOREVER** — originals that are hard to replace: birth and marriage certificates, Social Security card, passports, titles and deeds, wills, adoption or divorce papers, military discharge papers.
5. **TOSS** — credit card offers, ads, envelopes, duplicate copies, junk. If it has your name plus an account number or other personal details, it goes to a **SHRED** bag instead of the recycling.

```mermaid
flowchart LR
  A["One paper"] --> B{"Deadline?"}
  B -- Yes --> ACT["ACT"]
  B -- No --> C{"Tax form?"}
  C -- Yes --> TAX["TAX"]
  C -- No --> D{"Original?"}
  D -- Yes --> KEEP["KEEP FOREVER"]
  D -- No --> E{"Worth keeping?"}
  E -- Yes --> INFO["INFO"]
  E -- No --> F{"Personal info?"}
  F -- Yes --> SHRED["SHRED"]
  F -- No --> TOSS["Recycle"]
```

*Figure 2. The shoebox sort, one piece of paper at a time. "Deadline?" means any due date, demand or official seal; asking it first puts deadlines first.*

#### How to Actually Do It

- **Open everything.** Every envelope. That's the scary part, and it's also where you'll find most of your answers. Opening a letter doesn't make the problem worse; it just tells you what the problem is.
- **Don't solve anything yet.** When you open the scary letter, resist the urge to fix it on the spot. Put it in ACT. The sort is about seeing, not doing.
- **Newest on top.** Within each pile, sort by date with the newest on top. Old statements are often superseded by newer ones.
- **Staple or clip** multi-page letters together so they don't wander off.
- **Write the "from" and the date** on a sticky note on anything in ACT if it's not obvious at a glance.
- **Digital mail counts too.** Do the same sort for your email: search for words like "statement," "past due," "payment," "notice," "renewal," "invoice," "tax," "1099," "receipt" and "subscription," and drag messages into folders named the same as the piles. Unsubscribe from marketing as you go.

When you're done, the ACT pile is your raw material for Part 3, the INFO and TAX piles feed the account register and the filing system, and KEEP FOREVER goes straight into the fireproof bag.

> [!TIP]
> **The ACT pile looks huge?** That's normal on the first sort. Many items in it turn out to be duplicates (the same bill three months running) or already resolved. Triage in §12 will shrink it fast.

> **Try It Yourself (30 mins):** Do one timed session of the shoebox sort. Set a 30-minute timer, open and sort until it rings, then stop and write down how many items are in each pile. Don't try to finish in one go.

---

### 7. Finding Every Account: The Account Register

#### Why This Matters

The **account register** is the single most important document in this guide. It's one table that lists every financial account you have, with enough detail that you (or someone you trust) could find, log into and manage each one. Once it exists, a huge amount of the background anxiety goes away, because the unknowns become knowns.

#### What Goes In It

Every one of these, open or forgotten:

- Checking and savings accounts (banks, credit unions, online banks)
- Credit cards and store cards
- Loans: student loans, car loan, personal loans, mortgage, "buy now, pay later" plans, medical payment plans
- Retirement accounts: 401(k), 403(b), IRAs, pensions, from every job you've had
- Investment and brokerage accounts, crypto exchanges, HSAs
- Payment apps that hold a balance (PayPal, Venmo, Cash App and similar)
- Prepaid cards, gift card balances, payroll cards
- Insurance policies with cash value, savings bonds

#### The Register Columns

Here's a template. Keep it in a spreadsheet, and don't put passwords in it: those belong only in your password manager (§23).

| Institution | Account type | Last 4 | Owner(s) | Balance (date) | Interest rate | Autopay? From where? | Login in password manager? | Statements go to | Keep / close / consolidate |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Big National Bank (example) | Checking | XXXX-1234 | Me | \$502.37 (11/30) | 0% | n/a | Yes | Email (personal) | Keep: hub |
| Summit Card Services (example) | Credit card | XXXX-5678 | Me | \$454.56 owed (11/30) | 24.99% APR | Minimum only | Yes | Old school email! | Keep; fix autopay |

*(All names and numbers in this guide are fictional. "XXXX-1234" means "write only the last four digits.")*

#### Where to Look

Work through these sources in order. Each one usually turns up something the previous one missed:

1. **Your INFO and TAX piles** from the shoebox sort. Every statement is an account.
2. **Your email**: search for "statement," "account," "welcome to," "your new card," "e-statement."
3. **Your phone's apps** and your browser's saved logins or password manager. Every banking app is a clue.
4. **Your bank and card transactions**: transfers to other banks, payments to loan servicers, small recurring charges.
5. **Your credit reports** (§8). Every loan and credit card you've had recently shows up here, including ones you forgot.
6. **Your tax returns and tax forms**: a 1099-INT means a bank paid you interest, a 1099-DIV or 1099-B means an investment account exists, a 1098-E means a student loan servicer.
7. **Old pay stubs and benefits portals** for retirement plans and HSAs.
8. **Unclaimed property** searches (§9) for accounts that have already been handed over to the state.

#### Getting the Current Balance

For each account, log in (or call) and write down the current balance and the date. If you can't log in, use the "forgot password" flow or call the number on the back of a card or on a statement (never a number from an unexpected email or text). While you're logged in, check three things that cause most surprises:

- **Where statements and alerts go.** Update the email address and phone number if they're old.
- **Whether there's a monthly fee**, and what it takes to avoid it.
- **Whether any autopay is set up**, and from which account.

> [!NOTE]
> **Federal student loans** are listed in one place: log in to StudentAid.gov to see every federal loan you have, its balance and which servicer handles it. Private student loans don't appear there; they'll show up on your credit reports. *(The Pro Enough Guide to Personal Finance & Wealth Building covers repayment strategy.)*

> **Try It Yourself (30 mins):** Start your account register in a spreadsheet using the columns above. Add every account you already know about, even with blank balances. Count the rows and compare with the guess you wrote in §1.

---

### 8. Your Credit Reports as a Treasure Map

#### Why This Matters

Your credit reports are the most complete list of your borrowing history that exists anywhere, and you can get them free. Lenders, card issuers and many collectors report to the three nationwide credit bureaus (**Equifax**, **Experian** and **TransUnion**), so your reports will usually show every credit card, loan and collection account opened in your name in recent years. For an organizer, that's a treasure map: forgotten store cards, an old car loan you thought was closed, a collection account you didn't know about, or (worse) an account you never opened, which is a sign of identity theft.

#### Getting Them Free, Safely

- Go to **AnnualCreditReport.com**. It's the only official site for the free reports required by federal law. Since 2023 the three bureaus have made free **weekly** online reports permanent there.
- Be careful with look-alike sites and "free credit report" ads that sign you up for paid monitoring. Type the address yourself.
- You'll answer identity questions. If you can't verify online, you can request reports by mail through the same site's instructions.
- Pull all three. They're often different, because not every lender reports to every bureau.
- Save each report as a PDF in your digital filing system (§21).

Your free reports don't include a credit **score**; scores are a separate product, and many card issuers and banks show you one free. *(The Personal Finance guide explains how scores work and what moves them.)*

#### How to Read a Report

A credit report is long and boring on purpose. Focus on these sections:

| Section | What to look for |
| :--- | :--- |
| **Personal information** | Names, addresses and employers you don't recognize can be early signs of identity theft or a mixed file. |
| **Accounts (tradelines)** | Every account: creditor name, open date, balance, status (current, late, closed, charged off). Add any you'd forgotten to your register. |
| **Collections** | Debts sold or assigned to collection agencies, often under a name you won't recognize. Each one goes on your ACT list (§12). |
| **Public records** | Bankruptcies. (Most civil judgments and tax liens no longer appear on the big three reports.) |
| **Inquiries** | "Hard" inquiries are applications for credit. One you didn't make is a red flag. "Soft" inquiries (your own checks, prescreened offers) don't matter. |

#### Disputing Errors

If something is wrong (a debt that isn't yours, a balance that's paid, a late payment that wasn't late, an account that's someone else's), you have the right under the Fair Credit Reporting Act (FCRA) to dispute it for free:

1. **Gather evidence**: a statement showing payment, a letter, a receipt.
2. **Dispute with each bureau that shows the error**, online or by mail. Be specific about which item and why it's wrong, and attach copies (never originals).
3. **Also dispute with the company that reported it** (the "furnisher"), in writing.
4. The bureau generally has 30 days to investigate—up to **45 days** if you send additional information during the investigation or if the dispute follows a free annual report obtained under federal law—and must send you the written results within 5 business days after finishing. Keep copies of everything and note dates in your call log.
5. If an error isn't fixed, you can file a complaint with the CFPB.

Accurate negative information can't be removed early just because you ask, and nobody can legally do it for a fee. Most negative items, like late payments and collections, can generally stay for up to seven years; that's in the law, not up to anyone's discretion.

> [!NOTE]
> **Medical debt on credit reports** has been through a lot of changes. The three bureaus voluntarily stopped reporting paid medical collections and medical collections under \$500 in 2022–2023. A CFPB rule that would have removed most medical debt from reports was struck down by a federal court in July 2025. Some states have their own laws. If you see a medical collection, check whether it's accurate, whether insurance should have paid it, and whether you qualify for the hospital's financial assistance (many nonprofit hospitals must offer it).

> **Try It Yourself (20 mins):** Pull your free reports from all three bureaus at AnnualCreditReport.com. Highlight every account on them that isn't in your account register yet, and every item you don't recognize. Add the first group to the register and the second to your ACT list.

---

### 9. Lost and Forgotten Money: Unclaimed Property, Old 401(k)s and Savings Bonds

#### Why This Matters

This is the fun part of the inventory: money you didn't know you had. When a bank account goes untouched for years, a final paycheck is never cashed, a utility deposit isn't refunded, or an insurance policy pays out with nobody to collect, the money doesn't vanish. After a dormancy period set by state law (often a few years), the company has to hand it to the state's **unclaimed property** program, which holds it for the owner, usually indefinitely. Old retirement accounts can also drift out of sight when you change jobs.

#### Unclaimed Property

- Start at **unclaimed.org**, the site of the National Association of Unclaimed Property Administrators (NAUPA). It links to every state's official program.
- **MissingMoney.com** is a free multi-state search endorsed by NAUPA, but not every state participates fully, so also search each state you've lived or worked in directly.
- Search your name, any previous names (maiden or married names), common misspellings, and for deceased relatives whose estates you're handling.
- Claiming is **free**. The state will ask for proof of identity and sometimes proof of an old address.

> [!CAUTION]
> **"Finders" and fake notices.** You may get a letter offering to recover your unclaimed money for a percentage. Some are legal "heir finders," but you can almost always claim it yourself for free on the state's site. Never pay an upfront fee, and be wary of emails or texts claiming you have unclaimed money and asking you to click a link: go to unclaimed.org yourself.

#### Old 401(k)s and Pensions

If you've had more than one job with a retirement plan, it's easy to lose track:

1. **Check old pay stubs, W-2s** (Box 12 with code D usually means 401(k) contributions) and email for the plan's recordkeeper name.
2. **Call the old employer's HR or benefits office.**
3. **Search the Department of Labor's Retirement Savings Lost and Found** database at lostandfound.dol.gov. It was launched in December 2024 under the SECURE 2.0 Act to help people find retirement plans that may owe them benefits. You sign in through Login.gov with identity verification. Its records are incomplete and some are old, so treat a "no match" as "not found here," not "doesn't exist."
4. **Small balances may have been moved** out of the plan automatically into an IRA at another provider when you left. The plan administrator can tell you where it went.

Once found, add each one to the register. Whether to leave it, roll it into your current employer's plan, or roll it into an IRA is a decision for the Personal Finance guide; for organizing purposes, fewer accounts is usually easier to keep track of.

#### Savings Bonds

Paper U.S. savings bonds stop earning interest after 30 years but can still be cashed. Treasury's old Treasury Hunt search tool was retired on September 30, 2025; for matured, unclaimed savings bonds, Treasury now points people to state unclaimed property programs through unclaimed.org. For a lost, stolen or destroyed bond, use the claim forms on Treasury's savings bond site (TreasuryDirect.gov). Bonds bought electronically live in a TreasuryDirect account.

#### Other Places Money Hides

- Utility and rental **security deposits** from old apartments.
- **Payment apps** with old balances, and **gift cards** in drawers.
- **HSA** accounts from an old job's health plan.
- **Class action settlements** you were eligible for.
- **Tax refunds** you never claimed: generally you have three years from a return's due date to claim a refund (more on this in §16).

> **Try It Yourself (15 mins):** Search unclaimed.org (which links to your state's official site) and MissingMoney.com for your name and every state you've lived in. Then try the name of a parent or grandparent. Write down anything you find, and add it to your ACT list as "claim."

---

### 10. Every Recurring Charge: The Subscription and Bill Audit

#### Why This Matters

Subscriptions are designed to be easy to start and easy to forget. Each one is small enough not to notice, but ten or fifteen of them is a real bill. Recurring charges also include things that aren't subscriptions at all (rent, insurance, phone, loan payments), and you need a complete list of those too, because they're what autopay and your bill calendar are built from.

#### Finding Them All

1. **Go through 3 to 12 months of statements** for every checking account, credit card and payment app. Three months catches monthly charges; a year catches annual renewals (domain names, software licenses, warehouse club memberships, insurance premiums).
2. **Look in your app stores.** Apple (Settings, your name, Subscriptions) and Google Play (Payments & subscriptions) list subscriptions billed through them.
3. **Search email** for "receipt," "renewal," "your subscription," "trial," "membership."
4. **Check your PayPal or other payment app's** list of automatic payments; some merchants bill through those.
5. **Run the script.** If you have CSV exports, §27's Python script finds charges that repeat month after month and flags yearly renewals automatically.

Watch for **free trials that convert**, **"paused" subscriptions** that automatically restart, and **duplicates** (two music services, a cloud storage plan on two different accounts).

#### The Recurring-Charge List

Make a second tab in your spreadsheet:

| Merchant | Amount | How often | Next date | Paid from | Category | Keep / cancel / downgrade | Done? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Rent | \$1,325 | Monthly | 2nd | Bills checking | Housing | Keep | |
| Streaming service (example) | \$17.99 | Monthly | 3rd | Card | Subscription | Keep | |
| Language app (example) | \$12.99 | Monthly | 20th | Card | Subscription | Cancel | |
| Web hosting (example) | \$119.88 | Yearly | July 14 | Card | Subscription | Keep; calendar reminder 2 weeks before | |

Add a monthly-equivalent column (yearly amount divided by 12) and total it. That number, "what my recurring life costs per month," is one of the most useful in your whole system.

#### Decide, Then Act

For each subscription, ask: *Did I use this in the last month? Would I sign up for it again today at this price?* If not, cancel. If maybe, downgrade or rotate (keep one streaming service at a time and switch every few months). Cancelling and negotiating are covered in detail in §35, including your rights when a company makes cancelling difficult.

> **Try It Yourself (20 mins):** Pick your most-used card or checking account and go through the last three months of transactions with a highlighter (or a filter in the bank's site). List every charge that appears more than once. Total them per month. Is the number higher than you expected? It usually is.

---

### 11. Logins, Policies, Benefits and the One-Page Snapshot

#### Why This Matters

The account register covers money accounts. But your money life also includes insurance policies, workplace benefits, government accounts and the logins that open all of them. Finding these now saves you from the classic crisis moment: a claim to file or a deadline to meet, and no idea where the policy is or what the password was.

#### The "Everything Else" Inventory

Add a third tab to your spreadsheet:

| Category | Examples | What to record |
| :--- | :--- | :--- |
| **Insurance** | Health, dental, vision, auto, renters or homeowners, life, disability, pet, phone | Company, policy number (last 4), renewal date, premium, how it's paid, where the policy document is |
| **Workplace benefits** | Retirement plan, HSA or FSA, life and disability insurance through work, employee assistance program | Portal name, enrollment deadline, beneficiary on file? |
| **Government accounts** | IRS Online Account, Social Security (my Social Security at ssa.gov), StudentAid.gov, your state tax agency, unemployment or benefits portals, DMV | Do you have a login? Is it in the password manager? |
| **Utilities and housing** | Electric, gas, water, internet, phone, lease or mortgage | Account number (last 4), due date, autopay? |
| **Vehicles** | Title location, registration renewal date, loan | |
| **Identity documents** | Passport expiration, driver's license expiration, Social Security card location | |

#### The Login Inventory

You don't need a separate document for logins: the password manager **is** the login inventory. The job here is to make sure every account in your three spreadsheet tabs has an entry in it with a working password. As you work through the list:

- If an account has no entry, reset its password and save it.
- If it uses a password you've used anywhere else, change it now.
- Turn on the strongest sign-in protection the account offers (§23 explains which kinds are best).
- Update the email and phone on file if they're out of date.

#### The One-Page Snapshot

Now pull it together into a one-page snapshot you'll update every quarter:

- **What I own:** total of all cash accounts, retirement and investment accounts, and anything else of value you care to list.
- **What I owe:** total of all cards, loans and other debts.
- **Net worth:** own minus owe. (Negative is common and fine for people with student loans. It's a starting point, not a grade.)
- **Monthly recurring costs** from §10.
- **Fires:** the number of open items on your ACT list.

*(The Personal Finance guide explains net worth, cash flow and savings rate in depth and what to do with them. Here, the snapshot is just a dashboard: it tells you the system is complete and current.)*

> **Try It Yourself (20 mins):** Get into your IRS Online Account and your my Social Security account, creating them if needed (both use identity verification, and the IRS uses ID.me or Login.gov). Save the logins in your password manager. You'll need the IRS account in §16 and for an Identity Protection PIN in §24, and your Social Security statement shows your earnings record, which is worth checking for mistakes.

---

## Part 3: Triage: Putting Out the Fires

### 12. Sorting Fires by Heat

#### Why This Matters

Your ACT pile and the surprises from your credit reports are now a list of problems. Some are emergencies, some are chores, and the difference matters a lot. Triage means sorting them so your limited energy goes to the problems with the worst consequences and the nearest deadlines first. It also means you get to stop worrying about everything at once.

#### Two Questions for Every Item

For each item on your ACT list, ask:

1. **How bad is it if I ignore it?** Annoying (a fee), damaging (credit harm, a collection), or severe (losing your home, car, utilities, wages or a court case by default)?
2. **How soon does it bite?** Days, weeks or months? Look for a printed deadline. Court papers, shutoff notices and IRS letters almost always have one.

Plot them, mentally or on paper:

![A two-by-two chart with "how soon it bites" (days to months) on the horizontal axis and "how bad if ignored" (annoying to loses home, car or case) on the vertical. Court summons, shutoff or eviction notices, repossession warnings and IRS notices with response dates sit in the urgent top-left "do today" zone; collection letters and unfiled returns sit top-right; bills due this week and a card under 30 days past due sit bottom-left; forgotten subscriptions and unclaimed property sit bottom-right](figures/fig02_fire_heat_map.svg)

*Figure 3. Sorting fires by heat. Severe-and-soon goes first; annoying-and-later can wait until the system is built.*

#### The Usual Order

This is a typical ranking. Your situation can change it, and deadlines printed on the paper always win.

| Heat | Examples | First move |
| :--- | :--- | :--- |
| **Do today** | Court summons or lawsuit papers; eviction or foreclosure notice; utility shutoff notice; repossession warning; wage garnishment notice; IRS or state tax notice with a near deadline | Read the deadline. Call the number on the official notice (or legal aid, §5). Never ignore court papers (§15). |
| **This week** | Bills due in the next 7 days; anything already past due; a new collection letter (your 30-day dispute window is running, §14); a fraud alert or account you don't recognize (§24) | Pay what's due if you can, call if you can't (§13), send dispute letters. |
| **This month** | Unfiled tax returns (§16); old debts you're not sure about (§15); setting up payment plans; claiming unclaimed property; rolling up old 401(k)s | Gather documents and make a plan. |
| **When the system is built** | Cancelling subscriptions; closing extra accounts; negotiating bills | Part 4 and Part 6. |

#### Essentials First

If there isn't enough money to go around this month, think about which bills protect your ability to live and work: **housing, utilities, food, transportation to work, essential insurance and medications, and child support.** Unsecured debts like credit cards and medical bills matter too, but the consequences of falling behind on them (fees, credit damage, collections) are usually less immediate than losing your home, heat or car. Nonprofit credit counselors (§5) help people make exactly this kind of plan, for free, and can explain how it applies to you.

#### The Fires List

Make a short list, one line per fire: *what it is, who it's from, the deadline, the amount, the next action, and the date of that action.* Keep it on the first page of your notebook or the top of your spreadsheet. Cross items off as they go out. When the list is empty, triage is done, even if some debts remain, because "has a plan and is on schedule" counts as out.

> **Try It Yourself (15 mins):** Take your ACT pile and sort it into four smaller piles: do today, this week, this month, later. Then write the fires list for the first two piles only. Seeing that "do today" is usually just a few items is a relief.

---

### 13. How to Call a Creditor: Scripts, Hardship Plans and the Call Log

#### Why This Matters

The single most effective thing you can do with a bill you can't pay is call before it's late, or as soon as possible after. Creditors deal with this every day. Many have hardship programs, payment plans, due-date changes and fee waivers that they won't offer unless you ask. A ten-minute phone call can stop a shutoff, waive a late fee or turn an overwhelming balance into a manageable monthly payment.

#### Before You Dial

- **Use the number on your statement, bill or the company's official website.** Not a number from an unexpected text, email or voicemail.
- **Have the account number, your balance and the amount you can actually pay** in front of you. Know your number before the call. Don't let anyone talk you into a payment that leaves you short on rent or food.
- **Open your call log** to a fresh line.

#### A Script That Works

You don't need to tell your whole life story. Something like:

> "Hi, I'm calling about account ending in 1234. I've had a [job loss / medical bill / reduction in hours] and I can't make the full payment this month. I want to keep the account in good standing. What hardship options or payment plans do you have?"

Then **listen** and ask follow-ups:

- "Is there a hardship program, a temporary lower interest rate or a lower payment?"
- "Can you waive the late fee? This is the first time." (It's often granted for a first late payment, especially if you've otherwise paid on time.)
- "Can you move my due date to the [5th / 20th]?" (Great for matching bills to paydays, §18.)
- "Will this be reported to the credit bureaus as late?"
- "What happens at the end of the plan?" Some card hardship plans close or freeze the card while you're in them; know that going in.
- "Can you send me the terms in writing or by email?"

Be polite and persistent. If the first person says no, ask: "Is there someone else, or a hardship department, I can talk to?" Calling back on another day can also get a different answer.

#### The Call Log

Every call gets one entry:

| Date / time | Company | Number called | Rep name or ID | What I asked | What they agreed | Confirmation # | Follow-up date |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Dec 3, 2:10 pm | Summit Card Services | Number on card | "Dana," ID 4471 | Waive Aug late fee | Waived \$32; credit in 1–2 cycles | 88231 | Check Jan statement |

This log is gold. If a promise isn't kept, you have dates, names and confirmation numbers. If you later file a complaint with the CFPB or a state regulator, you have a record. And for an organizer, it means you never have to remember what anyone said.

#### Utilities, Landlords and Medical Bills

- **Utilities** often offer budget billing (the same amount each month), payment arrangements, and referrals to energy assistance programs such as the federal LIHEAP program, run through states and local agencies (211 can point you to them). Many states have rules that limit shutoffs in extreme weather or for medical needs; ask the utility what protections apply.
- **Landlords** usually prefer a plan to an eviction. Put any agreement in writing. Local rental assistance programs come and go; 211 and legal aid know what's currently available.
- **Medical bills**: ask for an itemized bill (errors are common), check what insurance processed, and ask about the hospital's financial assistance policy and interest-free payment plans.

> [!TIP]
> **Get it in writing.** Any agreement that changes what you owe or when (a settlement, a payment plan, a fee waiver) should be confirmed by letter or email before you rely on it. "We'll take care of it" on the phone isn't a contract.

> **Try It Yourself (10 mins):** Pick one bill with a late fee on your last statement and call to ask for a one-time waiver using the script above. Log the call. Whatever they say, you've practiced, and the next call will be easier.

---

### 14. Debt Collectors: Your Rights Under the FDCPA and Regulation F

#### Why This Matters

A collection letter is one of the scariest things in the shoebox, and that fear is exactly what bad collectors count on. The good news is that collectors work under clear federal rules: the **Fair Debt Collection Practices Act (FDCPA)** and the CFPB's **Regulation F**, which took effect in November 2021. Knowing the rules turns a scary letter into a process.

These rules apply to **third-party debt collectors**: collection agencies, debt buyers and collection law firms. They generally don't apply to the original creditor collecting its own debt (though many states have laws that do).

#### The Validation Notice

A collector must give you a **validation notice**, either in its first communication or within five days after it. It must include, among other things:

- The collector's name and mailing address, and the name of the creditor you owed.
- An itemization of the debt: what it was on a specific date, plus interest, fees, payments and credits since.
- The current amount.
- How to dispute the debt, and the **end date of your dispute period**.

#### The 30-Day Dispute Window

You have **30 days after you receive** the validation information to dispute the debt or ask for the name and address of the original creditor. Do it **in writing** (mail with tracking, or the collector's online portal if it offers one, and save a copy). If you dispute in writing within the window, the collector must **stop collecting** the disputed amount until it sends you verification. You can dispute later too, but the collector doesn't have to pause then.

A simple dispute letter (keep it short, don't admit the debt is yours, and don't give bank details):

```text
[Your name]
[Your mailing address]
[Date]

[Collector name and address from the validation notice]

Re: Reference number XXXX-1234

I am writing within the validation period to dispute this debt.
Please send verification of the debt, including the name and address
of the original creditor and documents showing the amount claimed.
Until you provide verification, please stop collection of this debt.

[Signature]
```

```mermaid
sequenceDiagram
  participant C as Collector
  participant You
  participant Bureaus as Credit bureaus
  C->>You: Validation notice (dispute end date)
  You->>C: Written dispute within 30 days
  Note over C: Must pause collection of the disputed amount
  C->>You: Verification (or stops collecting)
  You->>You: Check it against your records
  You->>Bureaus: Dispute the report if it is still wrong
```

*Figure 4. How a written dispute works. The pause starts when your written dispute arrives within the window.*

#### What Collectors Can't Do

- **Call at inconvenient times**: generally not before 8 a.m. or after 9 p.m. your local time, and not at work if they know your employer doesn't allow it.
- **Call too often**: Regulation F presumes a violation if a collector calls more than **seven times within seven days** about a particular debt, or calls within seven days after having a phone conversation with you about it (with some exceptions).
- **Harass, threaten, use obscene language**, or threaten actions they can't or won't take (like arrest).
- **Lie** about the amount, about being a lawyer or government official, or about what happens if you don't pay.
- **Discuss your debt with others**, like your employer, neighbors or family (with narrow exceptions, such as a spouse).
- **Sue or threaten to sue on a time-barred debt** (§15).

They can contact you by email, text and social media private messages under Regulation F, but they must offer an easy way to opt out of those channels. You can also send a written request that a collector **stop contacting you** entirely; after that they can generally only write to confirm they're stopping or to tell you about a specific action, like a lawsuit. Stopping contact doesn't erase the debt.

#### Before You Pay a Collector

1. **Confirm it's yours and the amount is right** against your own records.
2. **Check whether it's old** (§15); in some states a payment can restart the clock.
3. **Never give bank account access** to a collector you haven't verified. Pay by a method you control, such as a one-time card payment or a money order, and get a receipt.
4. **Get any settlement in writing first**: the amount, that it resolves the debt in full, and how it will be reported to the credit bureaus.
5. **Keep proof of payment forever.** Old debts sometimes get resold; your proof ends that conversation.

If a collector breaks the rules, you can submit a complaint to the CFPB and to your state attorney general, and you may have the right to sue under the FDCPA; legal aid or a consumer attorney can tell you more.

> **Try It Yourself (10 mins):** If you have a collection letter, find its dispute end date and write it on your fires list. If you don't, find the CFPB's sample debt collection letters on consumerfinance.gov and save them in your digital files for the day you might need one.

---

### 15. Old Debts, Zombie Debts and Lawsuits

#### Why This Matters

Debts can live long, strange lives. An unpaid credit card can be sold to a debt buyer, then resold, then resold again, each time to someone who paid pennies on the dollar and may have incomplete records. Years later, a letter arrives for a debt you'd forgotten, sometimes for the wrong amount or the wrong person. These "zombie debts" are where knowing two legal ideas, the **statute of limitations** and the **credit reporting period**, really pays off.

#### Two Different Clocks

| Clock | What it controls | How long | Set by |
| :--- | :--- | :--- | :--- |
| **Statute of limitations** | How long a creditor or collector can **sue** you to collect | Varies by state and type of debt; commonly a few years to several years | State law |
| **Credit reporting period** | How long a negative item can **appear on your credit report** | Generally up to 7 years from the original delinquency for most items | Federal law (FCRA) |

The two clocks are independent. A debt can be too old to sue on but still on your report, or off your report but still within the time to sue.

#### Time-Barred Debt

When the statute of limitations has run out, the debt is "time-barred." In most states, a collector can still **ask** you to pay it, but under Regulation F it **can't sue or threaten to sue** you over it.

Here's the trap: in some states, **making a payment, even a small one, or acknowledging the debt in writing can restart the statute of limitations**, giving the collector a fresh right to sue. That's why "just send \$20 as a good-faith payment" is a request to think carefully about. Before you pay anything on an old debt, find out how old it is (your credit report shows the date of first delinquency) and what your state's rules are. Legal aid or a consumer attorney can tell you in a short conversation.

#### Zombie Debt Red Flags

- You don't recognize the creditor or the amount.
- The debt is very old, or the letter has no itemization.
- It's for a debt you already paid or settled (find your proof).
- It's for a debt discharged in bankruptcy.
- It's from a company you can't find any legitimate information about, or it pressures you to pay right away by gift card, wire or crypto (that's a scam, not a collector).

In all these cases, **dispute in writing** (§14) and don't pay until you've verified.

#### If You're Sued

This is the most important paragraph in Part 3: **never ignore court papers.** If you're served with a summons and complaint for a debt:

1. **Find the deadline to respond.** It's on the summons, and it can be short (sometimes a few weeks or less).
2. **Respond by the deadline** by filing an answer with the court, even if you think you owe the money. If you don't respond, the collector usually gets a **default judgment**, which can lead to wage garnishment or a bank account levy.
3. **Call legal aid immediately** (LawHelp.org). Many debt lawsuits are filed by debt buyers who may not be able to prove the debt; defenses like the statute of limitations only work if you raise them.
4. **Go to every court date.** Many cases settle in the hallway on the court date, on better terms than you'd expect.

> [!WARNING]
> **A summons is not a collection letter.** Collection letters can wait for your dispute process. A summons has a hard legal deadline, and missing it usually means you lose automatically. If you have one, stop reading and call legal aid or a consumer attorney today.

#### Bankruptcy, Briefly

Bankruptcy is a legal process that can discharge many debts or set up a court-supervised repayment plan. It has serious long-term consequences and isn't the right fit for most people, but it exists for good reasons and isn't a moral failure. If your debts are truly unpayable, a free consultation with a bankruptcy attorney (many offer one) or a nonprofit credit counselor can tell you whether it's worth considering. Federal law requires a credit counseling session from an approved agency before filing.

> **Try It Yourself (10 mins):** Look at the collection accounts (if any) on your credit reports and note each one's date of first delinquency. Then search "[your state] statute of limitations debt" on your state attorney general's or court system's website. Write the answer in your notebook with the source.

---

### 16. The IRS Catch-Up: Notices, Transcripts and Unfiled Returns

#### Why This Matters

Tax problems are uniquely good at producing dread, and uniquely good at getting worse when ignored, because penalties and interest keep growing. But the IRS has well-worn paths for people who are behind, and walking into them voluntarily is almost always better than waiting for the IRS to come to you. Unfiled returns and unopened IRS letters are fixable.

*(This section is federal; most states with an income tax have their own notices and catch-up rules. The Personal Finance guide covers how taxes work. Here we just get you current.)*

#### Step 1: Read Every IRS Letter

Every IRS notice has a number in the top or bottom right corner (like CP14, a balance-due notice, or CP2000, a proposed change because income reported by employers or banks doesn't match your return). Search the notice number on IRS.gov ("Understanding your IRS notice or letter") to see what it means and what to do. Note any response date on your fires list.

> [!CAUTION]
> **IRS impersonation scams.** The IRS generally first contacts people by mail, not by surprise phone call, text, email or social media message. It doesn't demand immediate payment by gift card, wire transfer or cryptocurrency, and it doesn't threaten arrest. If you're unsure whether a letter or call is real, log in to your IRS Online Account yourself: real balances and many notices are visible there.

#### Step 2: Get Your Transcripts

Your **IRS Online Account** (from §11) is the best tool for catching up. In it you can see what you owe, payment history and your transcripts:

- **Wage and Income transcript:** the W-2s, 1099s and other forms employers, banks and others reported to the IRS under your Social Security number. It's available for the current year and nine prior years. This is how you rebuild a missing year when you've lost the paperwork.
- **Account transcript:** what's been filed, assessed and paid for a year, including penalties. Online it covers the current and nine prior years.
- **Return transcript:** a line-by-line summary of a return you filed, for the current and three prior years (lenders often ask for these).

Forms reported for the most recent year may not all appear until later in the spring, so for the latest year, also gather your own copies.

#### Step 3: File What's Missing

- **Figure out which years are missing.** Your account transcript for each year shows whether a return was filed.
- **File the most recent missing years first.** The IRS generally focuses its enforcement on the last six years of unfiled returns, and in practice catching up those years is often what's needed to be considered back in compliance. Very old years can be more complicated; ask a professional before deciding what to do about anything older.
- **Prior-year returns** generally have to be filed on that year's forms; many tax software products and tax professionals can prepare them, and VITA sites sometimes can. IRS Free File typically covers only the current year.
- **If you're owed a refund**, there's a deadline: generally three years from the return's original due date. After that, the refund is forfeited. Many people who haven't filed are actually owed money, especially from over-withheld paychecks or refundable credits.
- **If you owe**, file anyway, even if you can't pay. The penalty for not filing is generally much larger than the penalty for not paying.

```mermaid
flowchart TD
  A["IRS letter or a missing year"] --> B["Log in to IRS Online Account"]
  B --> C["Pull account and wage-and-income transcripts"]
  C --> D{"Return filed for that year?"}
  D -- No --> E["Prepare return from transcripts and your records"]
  E --> F["File, most recent years first"]
  D -- Yes --> G{"Balance due?"}
  F --> G
  G -- No --> H["Done: save copies"]
  G -- Yes --> I{"Can pay in full?"}
  I -- Yes --> J["Pay online, save the confirmation"]
  I -- No --> K["Set up a payment plan online"]
```

*Figure 5. The IRS catch-up path. Filing comes before paying; a payment plan is a normal outcome, not a failure.*

#### Step 4: If You Can't Pay

The IRS offers payment plans, which most individuals can set up online without calling. As of December 2026, the online thresholds are:

| Plan | Who qualifies online | Notes |
| :--- | :--- | :--- |
| **Short-term payment plan** | Owe less than \$100,000 in combined tax, penalties and interest | Pay in full within 180 days; penalties and interest keep accruing |
| **Long-term payment plan (installment agreement)** | Owe \$50,000 or less and have filed all required returns | Monthly payments; setup fees apply, lower for direct debit and reduced for low-income taxpayers |

Interest and some penalties continue until the balance is paid, so pay it down faster when you can. If paying would cause real hardship, other options exist (temporarily delaying collection, or an "offer in compromise" in specific situations); a VITA volunteer, a Low Income Taxpayer Clinic or the Taxpayer Advocate Service can help you judge which fits. Avoid companies advertising that they'll settle your tax debt "for pennies on the dollar" for a large upfront fee.

> **Try It Yourself (15 mins):** In your IRS Online Account, open your account transcripts for the last three tax years and confirm that a return was filed for each. Download the most recent wage and income transcript as a PDF and save it in your digital files. If a year is missing, add "file [year] return" to your fires list with a target date.

---

## Part 4: Building the System

### 17. Account Architecture: A Hub, a Bills Account and Savings

#### Why This Matters

Most money messes have too many accounts with unclear jobs: the checking account from college, the one from your first job's bank, the savings account you opened for a bonus, a store card, two payment apps with balances. Money ends up wherever it ends up, and you can't tell at a glance whether rent is covered. A good account architecture is like a good folder structure: a few places, each with one clear job, so the right answer is obvious.

#### The Hub-and-Spoke Setup

![Paychecks and side income flow into a hub checking account for everyday spending; from the hub, a fixed amount each payday goes to a bills checking account where autopay lives, an automatic transfer goes to savings for the emergency fund and sinking funds, and the credit card is paid in full by autopay; a buffer of about one week of spending stays in the hub](figures/fig03_hub_and_spoke.svg)

*Figure 6. A simple hub-and-spoke architecture. Each account has one job; money moves between them on a schedule.*

| Account | Its one job | Notes |
| :--- | :--- | :--- |
| **Hub checking** | Where all income lands; everyday spending (debit card, transfers) | Keep a small buffer so a surprise doesn't overdraw you. |
| **Bills checking** (optional but powerful) | Pays fixed bills by autopay: rent, utilities, phone, insurance, loans | Each payday, transfer a fixed amount (your monthly fixed bills ÷ number of paychecks, plus a little). Bills never compete with groceries. |
| **Savings** | Emergency fund and **sinking funds** (money set aside for predictable irregular costs: car registration, vet visits, holidays, annual subscriptions) | Many online banks let you create named sub-buckets inside one savings account. |
| **One or two credit cards** (optional) | Everyday purchases, paid **in full** each month by autopay | Only if you can pay in full; otherwise use debit while you fix it. |

*(The Personal Finance guide's banking chapter covers choosing banks, high-yield savings, and how much to keep in an emergency fund. This guide is about the shape.)*

#### Why a Separate Bills Account?

It turns "Can I afford this?" into a glance. If the bills account has what it needs for this month's autopays, everything in the hub (minus your buffer) is genuinely yours to spend. It also limits the damage of a mistake: if you overspend from the hub, rent still clears. Many people find this one change ends the overdraft cycle by itself.

#### Rules for Choosing Where Accounts Live

- **Insured.** Bank deposits should be at an FDIC-insured bank, and credit union deposits at an NCUA-insured credit union. Standard coverage is \$250,000 per depositor, per insured institution, per ownership category. Some apps and "fintech" companies aren't banks themselves; they hold your money at a partner bank, and insurance only protects you if that bank fails, not if the app company does. Check the app's disclosures for the partner bank's name, and confirm it with the FDIC's BankFind tool or the NCUA's credit union locator.
- **No monthly fees**, or fees you can easily avoid.
- **Free, instant or same-day transfers** between your accounts. Keeping the hub and bills account at the same institution makes this easy.
- **Good alerts** (§18) and a decent app.
- **Fewer institutions is easier.** Two or three institutions total is plenty for most people.

> **Try It Yourself (15 mins):** Draw your current accounts as boxes on paper with arrows showing how money actually moves between them. Then draw the hub-and-spoke version you want. Mark every current account as "becomes hub," "becomes bills," "becomes savings," or "close." That's your consolidation plan for §19.

---

### 18. Autopay Without Fear: The Bill Calendar

#### Why This Matters

Autopay is the best tool for never paying a late fee again, and also the fastest way to cause an overdraft if it's set up carelessly. The goal is autopay that's **safe**: it always draws from an account with enough money, at a time that matches your paydays, with alerts that tell you it happened.

#### Build the Bill Calendar

Take your recurring-charge list from §10 and put each bill on a calendar by due date. Then add your paydays. The picture usually explains a lot:

![Two timelines of a month. Before: paydays on the 1st and 15th, with rent on the 2nd, power on the 8th, phone on the 10th, a student loan on the 19th, a large card payment on the 21st and insurance on the 25th, leaving a crunch late in the month. After: power and phone moved to the 5th, loan and card to the 17th, and insurance to the 20th, so each bill lands shortly after a payday](figures/fig04_bill_calendar.svg)

*Figure 7. A bill calendar before and after. Moving due dates to just after paydays removes the late-month crunch.*

Look for **clusters** (several big bills just before payday) and **gaps**. Many creditors will move your due date if you ask (§13): credit cards, phone carriers, utilities and loan servicers commonly allow it.

#### Safe Autopay Rules

1. **Autopay from the bills account**, not the hub, for fixed bills.
2. **Credit cards: autopay the statement balance in full** if you can, or at least the **minimum** as a safety net so you're never late. Then pay more manually. A minimum-only autopay is better than no autopay, but it isn't a payoff plan.
3. **Keep a buffer** in every account that autopays: at least the largest single autopay it handles, or a week of spending in the hub.
4. **Variable bills** (utilities, card balances): set up an alert for the amount, so a surprisingly large bill doesn't surprise you after it's already drawn.
5. **Prefer "pull" autopay set up at the biller for fixed amounts, and "push" bill pay from your bank** for bills you want more control over. Your bank's bill pay lets you see and stop every scheduled payment in one place.
6. **Write every autopay into the register and recurring-charge list**: what, how much, from where, on what date.

#### Alerts: Your Monitoring System

Autopay is a cron job; alerts are the monitoring. Turn these on for every account:

| Alert | Why |
| :--- | :--- |
| Balance below a threshold (e.g. \$200) | Warns you before an overdraft |
| Any transaction over \$X | Catches fraud and surprise charges |
| Payment due in 3–5 days / payment posted | Confirms autopay ran |
| Card not present / online purchase | Fraud early warning |
| New payee or login from a new device | Account takeover warning |

Too many alerts and you'll ignore them, so tune the thresholds so you get a handful a week.

#### Overdraft Settings

Under federal rules, banks need your opt-in before charging overdraft fees on everyday debit card purchases and ATM withdrawals, but checks and automatic payments can still trigger fees. Look at your bank's overdraft settings: many banks now offer free low-balance alerts, small grace amounts or "decline instead of overdraft" options, and some have dropped overdraft fees entirely. Linking savings as overdraft protection can be cheaper than an overdraft fee. Choose the setting that fails safe for you.

> **Try It Yourself (20 mins):** Make your bill calendar for next month (a spreadsheet with days 1–31 down the side works fine). Mark paydays in green and bills in red. Circle any week where the bills total more than that week's pay, and call one creditor to move a due date.

---

### 19. Consolidating and Closing Old Accounts Safely

#### Why This Matters

Every extra account is another login, another statement, another fee schedule, another place for money to get lost, and another target for fraud. Consolidating to your hub-and-spoke design makes everything simpler. But closing accounts in the wrong order can bounce a payment or orphan a deposit, so do it with a checklist.

#### The Safe Closing Checklist (Bank Accounts)

| Step | What to do | Done? |
| :--- | :--- | :--- |
| 1 | Open the new account(s) first and confirm they work | |
| 2 | Download the last 12 months of statements (and any year-end tax forms) from the old account | |
| 3 | List every automatic deposit **into** the old account (paycheck, side income, benefits, refunds, payment apps) | |
| 4 | List every automatic payment **out** (autopays, bill pay, subscriptions, linked payment apps) | |
| 5 | Move each deposit and payment to the new account; wait for one full cycle to confirm each one landed | |
| 6 | Leave a small amount in the old account for one more month to catch stragglers | |
| 7 | Transfer the remaining balance; ask the bank to close the account and confirm in writing | |
| 8 | Destroy old checks and debit cards; update the register to "closed" with the date | |

#### Credit Cards Are Different

Closing a credit card can affect your credit score, because it can raise your credit utilization (the share of your available credit you're using) and, over time, shorten your average account age. Often the better move is to **keep an old no-annual-fee card open and quiet**: put one small recurring charge on it with autopay in full, so the issuer doesn't close it for inactivity, and lock the card in its app if you're worried about fraud. Close cards that have annual fees you don't want, or that you genuinely can't stop using. *(The Personal Finance guide explains utilization and credit scoring.)*

#### Old Retirement Accounts

Consolidating old 401(k)s into your current employer's plan or an IRA can make your life simpler. Do it as a **direct rollover** (money moves straight from one institution to the other) rather than taking a check made out to you, which can trigger tax withholding and, if not completed within 60 days, taxes and possible penalties. The receiving institution usually walks you through it. *(The Personal Finance guide covers whether and where to roll over.)*

#### Payment Apps and Prepaid Balances

Transfer leftover balances to your hub, then either delete the app's link to your bank and card or close the account. Unused payment-app accounts linked to your bank are a security risk.

> [!TIP]
> **Close accounts during a calm week**, not right before rent is due or while you're traveling. And never close the account your paycheck lands in until the first paycheck has arrived in the new one.

> **Try It Yourself (10 mins):** Pick the one account on your register you're most sure you want to close. Write its deposits-in and payments-out lists (steps 3 and 4 above) from its last three statements. That's 80% of the work of closing it.

---

### 20. The Paper System: One Inbox and a Few Folders

#### Why This Matters

A filing system's only job is to let you find something in two minutes and know what's safe to throw away. It doesn't need color coding or a label maker. Most good household systems are a single inbox, a dozen folders and a habit of emptying the inbox weekly.

#### The Document Lifecycle

```mermaid
flowchart LR
  A["Mail, email, downloads"] --> B["ONE inbox (box or folder)"]
  B --> C{"Weekly check: act, file or toss?"}
  C -- Act --> D["Pay, call, reply; then file"]
  C -- File --> E["Scan if useful, then paper file or digital file"]
  C -- Toss --> F["Shred or recycle"]
  E --> G["Annual purge by the retention rules"]
  G --> F
```

*Figure 8. Every document follows the same path: one inbox, a weekly decision, a home, and eventually the shredder.*

#### The Folders

Start with these. Use hanging folders in a file box or a drawer, one per topic, with the current year's items in front:

| Folder | What goes in it |
| :--- | :--- |
| **Action** | Things waiting on something (a refund, a dispute reply, a form to sign). Check it weekly. |
| **Banking** | Statements you're keeping, account opening and closing letters |
| **Credit cards and loans** | Statements, payoff letters, settlement letters (keep payoff and settlement letters for good) |
| **Taxes: current year** | W-2s, 1099s, 1098s and receipts as they arrive; this becomes next spring's tax pile |
| **Taxes: past years** | One envelope or folder per year: the return plus its supporting documents |
| **Income** | Pay stubs (until you've checked them against your W-2), offer letters, contracts |
| **Housing** | Lease or mortgage, rent receipts, renter's or homeowner's insurance, home improvement records |
| **Vehicles** | Title (or keep in the fireproof bag), loan, insurance, registration, repairs |
| **Insurance** | Health, life, disability policies, explanation-of-benefits letters for medical claims |
| **Medical** | Bills, receipts, records of payment plans |
| **Retirement and investments** | Annual statements, rollover confirmations, beneficiary confirmations |
| **Identity and legal** | Copies (not originals) of IDs; will, powers of attorney (originals in the fireproof bag or with your attorney) |

The **fireproof, waterproof bag or safe** holds originals of anything hard to replace: birth and marriage certificates, Social Security card, passports, vehicle titles, deeds, wills, and a USB drive with your encrypted backup (§21).

#### Three Rules That Keep It Working

1. **One inbox.** Everything financial goes in the same box. Not the kitchen counter, not your car, not your backpack.
2. **Empty it weekly** during your 15-minute money check (§34). Act, file or toss each item.
3. **Purge once a year** on your annual money day: move last year's folders to "past years," and shred what the retention rules (§22) say you no longer need.

> **Try It Yourself (30 mins):** Set up the folders above, even with just a few papers in each, and file your INFO and TAX piles from the shoebox sort. Put KEEP FOREVER items in the fireproof bag.

---

### 21. The Digital System: Scanning, Naming and Backups

#### Why This Matters

More and more of your financial life is already digital: e-statements, emailed bills, PDF tax forms, receipts in apps. A digital filing system mirrors the paper one, makes everything searchable, and (with backups) survives a flood or fire that paper wouldn't. It's also what makes the "if something happens to me" file (§38) work.

#### The Folder Structure

Mirror the paper folders, one top-level folder per topic, and one subfolder per year where it helps:

```text
Money/
  00-Action/
  01-Register/                 (account register, recurring charges, snapshot)
  Banking/2026/
  Cards-and-Loans/2026/
  Taxes/2025-return/           (return PDF + every form and receipt behind it)
  Taxes/2026-in-progress/
  Income/
  Housing/
  Vehicles/
  Insurance/
  Medical/
  Retirement-and-Investments/
  Identity-and-Legal/
  Exports/                     (bank CSV downloads for tracking, §25-27)
```

#### A Naming Convention That Sorts Itself

Name every file **date first**, in year-month-day order, then the institution, then what it is:

```text
2026-11-30_BigNational_checking-statement.pdf
2026-12-03_SummitCard_late-fee-waiver-confirmation.pdf
2026-01-31_ACME_W-2_2025.pdf
2026-12-10_ExampleRecovery_validation-notice.pdf
```

Year-month-day dates sort correctly in every file browser, so the folder becomes a timeline automatically. Avoid spaces and slashes in names if you'll ever use the command line.

#### Scanning

- **Your phone is a good enough scanner.** The built-in document scanner in your phone's notes app or camera app makes clean, cropped PDFs.
- **Scan what's useful digitally**: tax documents, receipts for things with warranties, letters you're disputing, important agreements.
- **Keep paper originals** of anything where the original itself matters (titles, certificates, wills, notarized documents).
- **Don't scan junk.** If you'd shred it, don't save it.

#### Backups: The 3-2-1 Rule

Your money folder is precious and full of personal data. Protect it with the classic **3-2-1** backup rule: **3** copies, on **2** different kinds of storage, with **1** copy off-site. For example: the folder on your computer, synced to a cloud storage service with two-factor sign-in, plus an encrypted USB drive updated quarterly and kept in the fireproof bag. Turn on the device encryption built into your computer (FileVault on a Mac, BitLocker or Device Encryption on Windows) and phone so a lost laptop isn't a lost identity.

> [!WARNING]
> **Your money folder is a jackpot for identity thieves.** Don't store it in a shared family folder, email it to yourself unencrypted, or leave it on a work computer. Protect the cloud account that holds it with your strongest sign-in method (§23).

> **Try It Yourself (20 mins):** Create the `Money/` folder structure in your cloud storage, then download your last statement from each account in your register and save it with the naming convention. You've just built the start of your digital file and tested every login at the same time.

---

### 22. What to Keep, for How Long, and How to Shred

#### Why This Matters

Without a retention rule, people either keep everything forever (and can't find anything) or throw away something they later need for taxes, a dispute or a loan application. The IRS publishes clear guidance on tax records, and general practice fills in the rest.

#### Tax Records: The IRS Periods

The IRS's guidance is to keep records that support an item of income, deduction or credit until the **period of limitations** for that return runs out:

| Situation | Keep records for |
| :--- | :--- |
| The usual case | **3 years** from the date you filed (or from the return's due date, if you filed early) |
| You file a claim for a credit or refund after filing | 3 years from filing, or 2 years after you paid the tax, whichever is later |
| You file a claim for a loss from worthless securities or a bad debt deduction | **7 years** |
| You didn't report income you should have, and it's more than 25% of the gross income shown on your return | **6 years** |
| You don't file a return, or you file a fraudulent one | Indefinitely |
| Employment tax records (if you have employees, such as a nanny) | At least **4 years** after the tax was due or paid, whichever is later |
| Records for property (a home, investments) | Until the period of limitations expires for the year you **sell or dispose** of it |

The IRS also recommends keeping copies of your filed returns, and many people keep the returns themselves forever (they're small, and helpful for loan applications, Social Security questions and estate matters).

![Horizontal bars showing how long to keep records: receipts for returns or warranties and routine monthly statements about a year; tax records in the usual case 3 years; employment tax records 4 years; unreported income over 25 percent, 6 years; bad debt or worthless securities, 7 years; home and investment cost basis until sold plus 3 years or more; birth certificates, deeds and wills for good](figures/fig05_retention.svg)

*Figure 9. How long to keep things. Tax periods come from the IRS; the other rows are common practice. When in doubt, scan it and keep the PDF.*

#### Everything Else: Common Practice

| Document | Keep | Why |
| :--- | :--- | :--- |
| Monthly bank and card statements | About a year, unless they support a tax item, a dispute or a business expense (then with that year's tax records) | Year-end statements and online access cover most needs |
| Pay stubs | Until you've matched them to your W-2 | Then the W-2 is the record |
| Utility bills | Until the next one shows the payment posted (longer if you deduct a home office) | |
| Receipts for big purchases | As long as the warranty or return window, or you own the item (for insurance claims) | |
| Loan and debt **payoff or settlement letters** | Forever | Proof that ends zombie-debt claims |
| Home purchase and improvement records | As long as you own the home, plus the tax period after you sell | Cost basis for taxes |
| Investment purchase records | Until sold, plus the tax period | Cost basis |
| Insurance policies | While active, plus any claim period | |
| Birth, marriage, divorce, death certificates; Social Security card; titles; deeds; wills; military discharge papers | Forever (originals, safely stored) | Hard to replace |

Lenders, insurers or other parties may ask for records longer than the IRS requires, so a mortgage application, for example, may want two years of statements and tax returns. *(The Pro Enough First-Time Home Buyer's Guide lists what lenders usually ask for.)*

#### Shredding

Shred anything with your Social Security number, full account numbers, signatures, or medical details. A **cross-cut or micro-cut** shredder is much better than a strip-cut one. For a big backlog, many towns, banks and credit unions hold free community shred days, and office supply and shipping stores often offer paid shredding by the pound. For digital files, "delete" is enough on an encrypted drive; for old computers and phones, use the built-in factory reset or erase function before you recycle them.

> **Try It Yourself (15 mins):** Go through your INFO pile and pull out anything older than a year that doesn't support a tax return or an open dispute. Put it in the shred bag. Write "next shred day" on your calendar.

---

### 23. Locking It Down: Email, Password Manager, Passkeys and 2FA

#### Why This Matters

Once your money is organized, it's also easier to steal: your accounts are findable, your documents are in one folder, and your email gets every statement. Security isn't a separate project; it's part of getting organized. The good news is that a few changes stop the vast majority of account takeovers. *(The Pro Enough Cybersecurity Primer goes deeper on threats and phishing.)*

#### Your Email Is the Master Key

Almost every financial account lets you reset its password by email. Whoever controls your email can reset everything. So:

- **Give your money email your strongest protection**: a unique long password and the best two-factor method it supports (a passkey or a security key if available).
- **Check its recovery settings**: recovery phone and recovery email should be ones you control today, not an old number.
- **Review forwarding rules and connected apps** in its settings. Attackers sometimes add a silent forwarding rule so they see your bank emails.

#### The Password Manager

A password manager generates and remembers a different strong password for every site, fills it in for you, and only fills it in on the real site (which quietly protects you from many phishing pages). Set one up and:

1. Protect it with a long **passphrase** you've never used anywhere else (several random words are easy to remember and hard to guess) and turn on its two-factor sign-in.
2. Move every account from your register into it, changing any reused passwords.
3. Turn on its breach or "watchtower" report, which flags weak, reused and leaked passwords.
4. Set up its **emergency access** or recovery feature, or write the recovery details into your "if something happens to me" file (§38).

#### Two-Factor Authentication, Ranked

Two-factor (or multi-factor) authentication means a password alone isn't enough to sign in. Not all second factors are equal:

| Method | Strength | Notes |
| :--- | :--- | :--- |
| **Passkey** | Strongest for everyday use | Replaces the password with a cryptographic key stored on your device or in your password manager; can't be phished or reused. Supported by a growing number of banks, email providers and app stores. |
| **Hardware security key** | Strongest | A small USB or NFC key; great for email and the password manager. Buy two and register both. |
| **Authenticator app** (time-based codes) | Strong | Much better than text messages. Back up or sync the app so a lost phone doesn't lock you out. |
| **Push notification approval** | Good | Never approve a sign-in you didn't start, even if it pops up repeatedly. |
| **Text message (SMS) or voice code** | Better than nothing | Vulnerable to SIM-swap scams. Use it where nothing else is offered. |

Also ask your **mobile carrier** to add a PIN or "port-out" protection to your account; carriers offer this to make SIM-swap attacks harder. Many banks only offer text codes; turn them on anyway, and lock down the carrier account.

#### The Habits That Matter Most

- **Never give a code to anyone who calls, texts or emails you**, even someone claiming to be your bank's fraud department. Real banks don't ask you to read them a one-time code.
- **Hang up and call back** using the number on your card or the bank's website when anyone contacts you about your accounts.
- **Don't click links in texts or emails** about your accounts; type the address yourself or use the app.
- **Update your phone and computer** when prompted.

> **Try It Yourself (30 mins):** Turn on the strongest two-factor option for your money email, your password manager and your hub bank account. Then add a PIN or port-out protection to your mobile carrier account. Note in your register which method each account uses.

---

### 24. Freezes, Alerts and Identity Theft Recovery

#### Why This Matters

A **credit freeze** (also called a security freeze) stops lenders from pulling your credit report to open a new account, which blocks most "new account" identity theft. It's free by federal law since 2018, it doesn't affect your credit score, and you can lift it temporarily in minutes when you apply for credit. For an organized person, there's almost no downside. Freezing is one of the highest-value fifteen-minute tasks in this entire guide.

#### Where to Freeze

![Six boxes fanning out from "You": Equifax, Experian and TransUnion (the big three credit bureaus, done first), Innovis (a lesser-known credit bureau), NCTUE (utility and phone accounts) and ChexSystems (bank accounts)](figures/fig08_where_to_freeze.svg)

*Figure 10. Where to freeze. Do the big three first; the others close smaller doors.*

- **The big three**: freeze at **Equifax**, **Experian** and **TransUnion** separately, on each bureau's own website (or by phone or mail). Each gives you a login or PIN to lift the freeze later; save it in your password manager.
- **Innovis**, a smaller fourth credit bureau, also offers free freezes.
- **ChexSystems** (a consumer reporting agency many banks check before opening checking accounts) and **NCTUE** (an exchange used for utility, phone and pay-TV accounts) offer security freezes too. A ChexSystems freeze can block a thief from opening a bank account in your name, but remember to lift it before you open one yourself.

#### Freeze vs. Fraud Alert vs. Monitoring

| Tool | What it does | Cost | How long |
| :--- | :--- | :--- | :--- |
| **Credit freeze** | Blocks access to your report for new credit (with exceptions for existing creditors and some others) | Free | Until you lift it |
| **Fraud alert** | Asks lenders to take extra steps to verify your identity before opening credit; placing it at one bureau notifies the other two | Free | 1 year (renewable) |
| **Extended fraud alert** | Same, for identity theft victims; requires an identity theft report | Free | 7 years |
| **Credit monitoring** | Tells you after something changes | Free versions exist; paid versions are often unnecessary | Ongoing |

A freeze is stronger than an alert. Monitoring tells you about problems after they happen; freezes prevent most of them.

#### More Locks

- **IRS Identity Protection PIN (IP PIN):** a six-digit number, new each year, that must be on any federal return filed with your Social Security number. It stops someone from filing a fake return to steal your refund. Anyone with an SSN or ITIN who can verify their identity can get one through the IRS Online Account.
- **my Social Security account:** creating one yourself means a thief can't create it in your name. You can also block electronic access if you need to.
- **Your mobile carrier** port-out PIN (§23).

#### If It Happens: Identity Theft Recovery

If you find an account you didn't open, a tax return you didn't file, or a collection for a debt that isn't yours:

1. **Go to IdentityTheft.gov**, the FTC's official site. It builds a personalized recovery plan and an **FTC Identity Theft Report**, which gives you specific legal rights (like getting fraudulent accounts blocked from your credit report and placing an extended fraud alert).
2. **Call the fraud department** of each company where an account was opened or misused. Close or freeze those accounts and ask for written confirmation.
3. **Freeze your credit** at all the bureaus above if you haven't.
4. **Change passwords** for affected accounts and your email, starting with email.
5. **Dispute** the fraudulent items on your credit reports, using your Identity Theft Report.
6. **Tax identity theft**: if the IRS says a return was already filed in your name, follow the instructions on the IRS notice; the IRS's Identity Theft Central page and Form 14039 cover the process. Get an IP PIN for future years.
7. **Log everything** in your call log. Identity theft recovery is paperwork, and the log is your best tool.

> **Try It Yourself (30 mins):** Freeze your credit at Equifax, Experian and TransUnion, saving each login or PIN in your password manager with a note about how to thaw it. If you're not opening a bank account soon, add ChexSystems. Then request an IP PIN in your IRS Online Account.

---

### 25. Tracking Options: Spreadsheet, Apps or Plain Text

#### Why This Matters

Tracking is how you see what actually happened each month, so the routines in Part 6 have something to look at. The right tool is the one you'll actually open. There are three broad families, and all of them work.

#### The Three Families

| Approach | Good for | Trade-offs |
| :--- | :--- | :--- |
| **Spreadsheet** with manual entry or CSV import | People who like control and want to learn where every number comes from; no subscription | Takes a little time each week; you build it yourself |
| **Budgeting and tracking apps** that connect to your banks | People who want it automatic, on a phone, with charts | Usually a subscription; bank connections break sometimes; you're trusting a company with your data |
| **Plain-text accounting** (hledger, Beancount, Ledger) | Engineers and tinkerers; anyone who wants their records in simple text files under their own control, versioned like code | Learning curve; no phone app by default; you import and categorize yourself |

#### The App Landscape in December 2026

When Intuit shut down Mint in March 2024, users scattered across several apps. These are well-established options as of late 2026; prices change often, many run promotions, and most offer free trials, so check current pricing before you subscribe:

| App | What it's known for | Rough cost (check current pricing) |
| :--- | :--- | :--- |
| **YNAB** (You Need A Budget) | A zero-based budgeting method: give every dollar a job | About \$15/month or about \$109/year |
| **Monarch Money** | Mint-style tracking with budgets, goals and shared household access | Around \$100/year, or more paid monthly |
| **Copilot Money** | Polished app with automatic categorization (Apple-first) | Roughly \$95/year |
| **Quicken Simplifi** | Spending plan and tracking from the Quicken family | A few dollars a month, often discounted the first year |
| **Empower Personal Dashboard** (formerly Personal Capital) | Free net-worth and investment tracking; the company also sells advisory services | Free dashboard |
| **Tiller** | Bank transactions fed daily into your own Google Sheets or Excel spreadsheet | About \$99/year |
| **Rocket Money** | Subscription finding and cancellation help, plus budgeting | Free tier; paid tiers for more features |

*(Your bank's own app often has free spending categories and alerts, too, and may be all you need.)*

#### Data Access and Your Privacy

Apps that connect to your bank usually do it through a data aggregator with your permission. Before you connect, read what data the app collects, whether it sells or shares it, and how to disconnect and delete your data. The CFPB's "personal financial data rights" rule (often called the open banking or Section 1033 rule), meant to give consumers the right to share their bank data safely with apps, was being reconsidered by the CFPB in 2025–2026, so the rules for this kind of access are still in flux. Use your password manager and two-factor sign-in on any app you connect, and revoke access from apps you stop using (most banks list connected apps in their security settings).

#### The Universal Input: CSV Exports

Whichever approach you choose, learn this trick: almost every bank and card website lets you **download transactions as a CSV file** (sometimes labeled "Export," "Download," or "Spreadsheet"). CSV files work in every spreadsheet, every plain-text accounting tool and every script. Even if an app goes away, your CSVs and your own spreadsheet don't.

```mermaid
flowchart LR
  A["Bank and card websites"] -->|"Download CSV"| B["Money/Exports folder"]
  B --> C["Spreadsheet (import tab)"]
  B --> D["hledger or Beancount (import rules)"]
  B --> E["Python script (summary and subscriptions)"]
  C --> F["Monthly close (§34)"]
  D --> F
  E --> F
```

*Figure 11. CSV exports are the universal input. Any of the three tools can turn them into a monthly close.*

#### A Simple Tracking Spreadsheet

If you go the spreadsheet route, three tabs are enough to start:

1. **Transactions**: paste CSV rows here (Date, Description, Amount, Account, Category). Add a Category column and fill it in, or use a lookup against a small "rules" table of keywords.
2. **Categories**: a summary using `SUMIFS` by category and month, for example `=SUMIFS(Transactions!C:C, Transactions!E:E, A2, Transactions!F:F, "2026-11")` where column F holds the month as text.
3. **Register and snapshot**: the account register and one-page snapshot from Part 2.

*(The Pro Enough Guide to Spreadsheets covers `SUMIFS`, tables, pivot tables and charts for exactly this kind of sheet.)*

> **Try It Yourself (15 mins):** Download last month's transactions as CSV from your hub account and your most-used card. Open them in a spreadsheet and look at the columns. Notice that the two banks almost certainly use different column names, date formats and sign conventions. That's the problem §26 and §27 solve.

---

### 26. Plain-Text Accounting with hledger (and Beancount)

#### Why This Matters

Plain-text accounting keeps your financial records in ordinary text files that you own, can read in any editor, can search with `grep`, and can version with Git. Tools like **hledger** and **Beancount** read those files and produce real accounting reports: balances, income statements, monthly breakdowns. For an engineer, it's money as code: repeatable imports, assertions that fail loudly when something doesn't match the bank, and no company that can shut down and take your history with it.

You don't need this to get organized. But if it sounds fun, it's a superb way to see your money clearly.

#### Double-Entry in Two Minutes

Every transaction moves money **from** at least one account **to** at least one other, and the amounts always sum to zero. Paying rent moves \$1,325 out of `assets:checking` and into `expenses:housing:rent`. Paying your credit card moves money out of checking and reduces `liabilities:summit-card`. Because every entry balances, a mistake shows up as a balance that doesn't match the bank. That's the same idea Italian merchants were printing about in the 1400s.

Account names are just paths: `assets:...`, `liabilities:...`, `income:...`, `expenses:...` and `equity:...`. You make up the rest.

#### A Starter Journal (hledger)

Here's the start of Jordan's journal from the scenario, with opening balances from the account register (all fictional; the files are in the repo's `code/hledger/` folder):

```text
; jordan.journal
2026-05-31 * Opening balances
    assets:checking:bignational           $112.18
    assets:savings:bignational            $212.40
    assets:savings:northside            $1,040.00
    assets:checking:hometown-cu            $38.00
    assets:savings:hometown-cu              $5.00
    assets:retirement:old-401k          $4,870.00
    liabilities:summit-card            $-3,180.00
    liabilities:summit-store-card        $-640.00
    liabilities:student-loan          $-18,940.00
    equity:opening-balances
```

The last line has no amount; hledger fills in whatever balances the entry.

#### Importing Bank CSVs with Rules

Typing every transaction by hand gets old fast. Instead, write a small **rules file** per bank that tells hledger how to read its CSV and how to categorize each line. Rules that come later win, so put general rules first and specific ones after:

```text
# bignational_checking.csv.rules
source ../sample/bignational_checking.csv
skip 1
fields date, description, amount
date-format %m/%d/%Y
currency $
account1 assets:checking:bignational
account2 expenses:unknown

if PAYROLL
  account2 income:salary
if RENT
  account2 expenses:housing:rent
if CARD SERVICES PAYMENT
  account2 liabilities:summit-card
if STUDENT LOAN
  account2 liabilities:student-loan
if OVERDRAFT FEE
  account2 expenses:fees:bank
```

The card's CSV has separate Debit and Credit columns, so its rules file says `fields date, description, amount-out, amount-in` instead. Preview the import, then do it for real:

```bash
cd code/hledger
hledger -f jordan.journal import --dry-run bignational_checking.csv.rules summit_card.csv.rules
hledger -f jordan.journal import bignational_checking.csv.rules summit_card.csv.rules
```

Real output (hledger 2.0, first lines of the preview):

```text
Would import 277 new transactions from bignational_checking.csv.rules, summit_card.csv.rules:

2026-06-01 ACME WIDGETS PAYROLL DIRECT DEP
    assets:checking:bignational               $1,684.20
    income:salary                            $-1,684.20

2026-06-01 FITCLUB GYM DUES
    assets:checking:bignational                 $-39.00
    expenses:subscriptions                       $39.00
```

hledger remembers the newest date it imported from each file (in a small `.latest` file), so next month's import only adds new transactions. Anything that lands in `expenses:unknown` is a cue to add a rule.

#### Reports

Balances of everything Jordan owns and owes:

```bash
hledger -f jordan.journal bal assets liabilities
```

```text
             $502.37  assets:checking:bignational
              $38.00  assets:checking:hometown-cu
           $4,870.00  assets:retirement:old-401k
             $212.40  assets:savings:bignational
               $5.00  assets:savings:hometown-cu
           $1,040.00  assets:savings:northside
         $-17,668.00  liabilities:student-loan
            $-454.56  liabilities:summit-card
            $-640.00  liabilities:summit-store-card
--------------------
         $-12,094.79  
```

That bottom line is Jordan's net worth from these accounts. A monthly breakdown of spending, biggest first:

```bash
hledger -f jordan.journal bal expenses -M -b 2026-09 --depth 2 --sort-amount
```

```text
Balance changes in 2026-09-01..2026-11-30:

                        ||       Sep        Oct        Nov 
========================++=================================
 expenses:housing       || $1,325.00  $1,325.00  $1,325.00 
 expenses:food          ||   $497.48    $549.15    $537.51 
 expenses:pets          ||   $612.00          0          0 
 expenses:subscriptions ||   $227.76    $167.82    $167.82 
 expenses:cash          ||   $180.00    $180.00    $180.00 
 expenses:shopping      ||    $88.44    $162.52    $268.04 
 expenses:car           ||   $121.33     $97.52    $146.34 
 expenses:insurance     ||   $118.40    $118.40    $118.40 
 expenses:utilities     ||    $94.95    $105.91    $108.69 
 expenses:phone         ||    $55.00     $55.00     $55.00 
 expenses:fees          ||    $85.06          0          0 
------------------------++---------------------------------
                        || $3,405.42  $2,761.32  $2,906.80 
```

September tells a story: a \$612 vet bill, \$85.06 in fees and interest, and a meal-kit subscription still running. Other useful commands: `hledger is -p 2026-11` (income statement for a month), `hledger reg checking -H` (a running balance like a check register) and `hledger check` (sanity checks on the journal).

#### Balance Assertions: Tests for Your Money

The best feature of plain-text accounting is the **balance assertion**: a line that says "the bank says this account held exactly this much on this date." If an import is missing a transaction or a rule is wrong, the tool refuses to run and tells you where. In hledger you write it as `= $502.37` after an amount; in Beancount it's a `balance` directive. Here's the Beancount version with a deliberate typo, run with `uv` so nothing is installed permanently (Beancount 3.2.3 was current in December 2026; the file is `code/beancount/jordan.beancount`):

```text
2026-11-05 balance Assets:Checking:BigNational   953.50 USD
```

```bash
uv run --no-project --with beancount bean-check jordan.beancount
```

```text
jordan.beancount:52: Balance failed for 'Assets:Checking:BigNational':
expected 953.50 USD != accumulated 953.32 USD (0.18 too little)
```

Eighteen cents off, caught instantly. Fix the typo to `953.32` and `bean-check` prints nothing, which means everything balances. That's the monthly close (§34) in one command.

> [!TIP]
> **hledger or Beancount?** hledger is a single binary with friendly CSV import rules and fast reports; Beancount is Python-based, stricter by default (accounts must be opened before use) and has a popular web interface called Fava. Both read plain text and both are free and open source. Pick hledger if you want to be running in ten minutes, Beancount if you want to write Python importers. Either way, put the journal in a private Git repository. *(The Pro Enough Guide to Git & GitHub covers that.)*

> **Try It Yourself (25 mins):** Install hledger, copy `code/hledger/` from this guide's repository, and run the import and the three reports above. Then add a `hometown_cu.csv.rules` file for the third CSV (its columns are `Posted,Payee,Withdrawal,Deposit`) and import it too. Point its `account1` at `assets:checking:hometown-cu` and send `MAINT FEE` to `expenses:fees:bank`, then rerun `bal assets liabilities`. The credit union checking account now shows \$8.00, but Jordan's register said \$38.00 on November 30. Which number in the journal is wrong, and how would a balance assertion have caught it? (Hint: when was that opening balance really measured?)

---

### 27. A Python CSV Categorizer and Subscription Finder

#### Why This Matters

If you'd rather write a little code than learn an accounting tool, a short Python script can do the two jobs that matter most for an organizer: turn every bank's differently shaped CSV into one categorized monthly summary, and **find recurring charges** you've forgotten about. This one uses only Python's standard library, so it runs anywhere Python 3.9 or newer is installed. It's in the repo at `code/money_summary.py`, with made-up sample data generated by `code/make_sample_data.py`.

#### How It Works

1. **Detect each bank's format** from the header row. Each bank gets a few lines of configuration: which column is the date, what date format, which column is the description, and whether amounts are one signed column or separate debit and credit columns.
2. **Normalize** every row into the same shape: date, account, description, amount (negative for money out), category.
3. **Categorize** with keyword rules, first match wins.
4. **Report**: a monthly summary, every fee and interest charge, a subscription finder and anything uncategorized.

The heart of it is small. Bank formats and rules are plain data you edit:

```python
FORMATS = [
    {"name": "Big National checking", "header": ["Date", "Description", "Amount"],
     "date": "Date", "fmt": "%m/%d/%Y", "desc": "Description", "amount": "Amount"},
    {"name": "Summit card", "header": ["Transaction Date", "Merchant", "Debit", "Credit"],
     "date": "Transaction Date", "fmt": "%Y-%m-%d", "desc": "Merchant",
     "amount": ("Debit", "Credit")},
]

RULES = [
    (r"PAYROLL|DIRECT DEP", "Income: paycheck"),
    (r"CARD SERVICES PAYMENT", "Transfer: card payment"),
    (r"RENT|APARTMENTS", "Housing"),
    (r"LATE FEE|OVERDRAFT|MAINT FEE|INTEREST CHARGE", "Fees & interest"),
    (r"MARKET\b|GROCERY|VALUEMART", "Groceries"),
    # ...more rules...
]
```

The subscription finder groups charges by a cleaned-up merchant name (store numbers and phone numbers stripped), then flags any merchant charged in at least three different months at a steady price (within 10%), marks ones that haven't appeared for 45 days as "stopped?", and flags one-off charges with words like ANNUAL or RENEWAL as possible yearly subscriptions:

```python
def subscriptions(txns, min_months=3):
    groups = defaultdict(list)
    for t in txns:
        if t["amount"] < 0 and not t["category"].startswith(("Transfer", "Housing")):
            groups[merchant_key(t["desc"])].append(t)
    newest = max(t["date"] for t in txns)
    found = []
    for key, ts in groups.items():
        months = {t["date"].strftime("%Y-%m") for t in ts}
        amounts = [-t["amount"] for t in ts]
        steady = max(amounts) <= min(amounts) * 1.10  # within 10%: looks like a fixed price
        if len(months) >= min_months and steady and len(ts) == len(months):
            stale = (newest - ts[-1]["date"]).days > 45
            found.append((key, amounts[-1], len(months), ts[-1]["date"],
                          "stopped?" if stale else "monthly", ts[-1]["category"]))
        elif len(ts) == 1 and ANNUAL_HINT.search(key):
            found.append((key, amounts[0], 1, ts[0]["date"], "yearly?", ts[0]["category"]))
    # ...sort and print...
```

#### Running It

```bash
python3 code/make_sample_data.py          # creates three fictional bank CSVs
python3 code/money_summary.py code/sample/*.csv --month 2026-11 --out all.csv
```

Real output on the sample data (trimmed only where marked):

```text
Loaded 283 transactions from 3 files, 2026-06-01 to 2026-11-28

== Summary for 2026-11 (46 transactions) ==
  Transfer: card payment   -1,611.06
  Housing                  -1,325.00
  Groceries                  -309.09
  Shopping                   -268.04
  Eating out                 -228.42
  Debt: student loan         -212.00
  Cash                       -180.00
  Subscriptions              -167.82
  Gas                        -146.34
  Insurance                  -118.40
  Utilities                  -108.69
  Phone                       -55.00
  Fees & interest              -5.00
  Income: side gig            450.00
  Income: paycheck          3,368.40
  ----------------------------------
  Money in                  3,818.40
  Money out (no transfers) -3,123.80
  Left over                   694.60

== Fees and interest found: 10 charges, 195.77 total ==
  2026-06-28  HOMETOWN CU MAINT FEE            -5.00  (Hometown CU)
  ...
  2026-08-28  LATE FEE                        -32.00  (Summit card)
  2026-09-22  OVERDRAFT FEE                   -34.00  (Big National checking)
  2026-09-28  INTEREST CHARGE PURCHASES       -51.06  (Summit card)
  ...

== Subscription finder: 18 recurring charges ==
  Merchant                    Amount  Seen  Last seen   Cadence   Category
  STUDENT LOAN SERVICER PMT   212.00     6  2026-11-19  monthly   Debt: student loan
  WEBHOST ANNUAL RENEWAL      119.88     1  2026-07-14  yearly?   Subscriptions
  AUTO INSURANCE CO           118.40     6  2026-11-25  monthly   Insurance
  MEALKIT CO WEEKLY            59.94     4  2026-09-16  stopped?  Subscriptions
  MOBILECO WIRELESS            55.00     6  2026-11-10  monthly   Phone
  FITCLUB GYM DUES             39.00     6  2026-11-01  monthly   Subscriptions
  STREAMFLIX.COM               17.99     6  2026-11-03  monthly   Subscriptions
  ...
  NEWSDAILY DIGITAL             4.00     6  2026-11-09  monthly   Subscriptions
  Still billing monthly: 558.22 = 6,698.64 a year, plus 119.88 in yearly renewals

== Uncategorized: 0 ==
```

Three design choices are worth noticing:

- **Card payments are transfers, not spending.** If you counted both the grocery charges on the card and the payment from checking to the card, you'd count groceries twice. That's the most common bug in homemade budgets.
- **Bills show up in the subscription finder on purpose.** The student loan, insurance and phone bill are recurring too; the Category column tells you which recurring charges are true subscriptions and which belong on the bill calendar.
- **The first rule that matches wins**, so order matters. An early version of this script filed "ONLINE MARKETPLACE" under Groceries because the rule `MARKET` matched it; the fix was `MARKET\b` (the `\b` means "word boundary"). Check your Uncategorized list and spot-check a few categories every month.

> [!CAUTION]
> **Your real bank CSVs are sensitive.** Keep them in your encrypted `Money/Exports` folder, never commit them to a public repository, and don't paste them into websites or chat tools you don't control. The sample data in this guide's repo is entirely made up.

> **Try It Yourself (20 mins):** Run the script on the sample data, then change the `ATM` rule so that `ATM WITHDRAWAL` is categorized as `Cash: walking-around money`, and rerun it. Then export one real month from your own bank, add its header to `FORMATS`, and run the script on it locally. How many subscriptions does it find?

---

## Part 5: Jordan's 30 Days From Chaos to Clarity

*Everything in this part is fictional: Jordan, every company, every account and every number. The bank exports are the sample CSVs in this guide's repository, so you can run the same commands and get the same output.*

### 28. Day 0: Meet the Mess

#### Who Jordan Is

Jordan is 27, a graphic designer at a mid-sized company (ACME Widgets, paid twice a month), with a freelance side gig designing logos and posters that pays through a payment app. Jordan rents an apartment with a roommate, Priya, a software engineer who has offered to help with "the nerd parts." Jordan isn't broke and isn't reckless. Jordan is just busy, moved twice in three years, changed jobs once, and never really set anything up on purpose. Things accumulated.

On the evening of Day 0 (the last day of November 2026), Jordan opened a late-fee notice, felt the familiar stomach drop, and decided this month would be different.

#### The Mess, Itemized

Here's what Jordan's money life looks like on Day 0. Jordan doesn't know most of this yet; Part 2 will find it.

| Area | The situation |
| :--- | :--- |
| **Paper** | A shoebox and two tote bags of mail, about a third unopened, going back eighteen months |
| **Accounts** | 9 accounts at 6 institutions: Big National Bank checking and savings; a Northside online savings account (forgotten since a sign-up bonus); Hometown Credit Union checking and savings from college (charging a \$5 monthly fee); a Summit rewards card and a Summit store card; federal student loans with a servicer; and an old 401(k) from Jordan's first job |
| **Fires** | A collection letter from "Example Recovery LLC" for \$287, an old electric bill from two apartments ago; a 2025 federal tax return that was never filed (Jordan meant to "do it after the freelance stuff calmed down") |
| **Leaks** | A \$32 card late fee and \$48.71 and \$51.06 in card interest over the summer; a \$34 overdraft fee in September when a \$612 vet bill landed right before the card payment; the \$5 credit union fee every month |
| **Subscriptions** | 14 of them: 12 monthly ones still billing, a meal kit Jordan "paused" in October, and a yearly web hosting renewal |
| **Security** | The same password on most money sites, texts as the only second factor, statements going to an old school email address that Jordan checks about twice a year, no credit freeze |
| **Retirement** | Never enrolled in ACME's 401(k) because the enrollment email went to that same old address |

#### The Plan

Jordan blocks out a 30-day plan on the calendar, with three or four short sessions a week, following this guide:

```mermaid
flowchart LR
  W1["Week 1: Gather and sort (inbox, shoebox, register, credit reports)"] --> W2["Week 2: Put out the fires (collector, IRS, fee waivers)"]
  W2 --> W3["Week 3: Plumbing and locks (hub and bills accounts, autopay, freezes)"]
  W3 --> W4["Week 4: Paper, files and numbers (folders, scanning, tracking)"]
  W4 --> C["Days 29-30: First monthly close"]
```

*Figure 12. Jordan's 30-day plan. Each week builds one layer from Figure 1.*

Jordan also scores the six "done" statements from §3: a 2 out of 12.

> **Try It Yourself (10 mins):** Write your own "Day 0" table using the rows above (paper, accounts, fires, leaks, subscriptions, security, retirement). Guess where you don't know yet. You'll correct it as you go, just like Jordan.

---

### 29. Week 1: Gather and Sort

#### Days 1–2: The Inbox and the Shoebox

Jordan sets up a money inbox (a plastic tray by the front door) and spends two 40-minute sessions on the shoebox sort from §6, with Priya working on her own laptop at the same table for company. Results: 31 items in ACT, 112 in INFO, 9 in TAX, 4 in KEEP FOREVER (birth certificate, Social Security card, car title, passport), and two full shred bags.

The ACT pile shrinks quickly once duplicates are stacked: it's really eight distinct things. Two are scary:

- The **collection letter** from Example Recovery LLC, dated November 20. It's a validation notice: original creditor Riverside Electric, itemized to \$287.00, and a dispute end date of **December 28, 2026**.
- A **CP59 notice** from the IRS, saying it has no record of Jordan's 2025 return. *(CP59 is the notice the IRS sends when it shows no return filed for a year.)* Jordan searches the notice number on IRS.gov, confirms what it means, and writes the response date on the fires list.

#### Days 3–4: The Account Register

Jordan builds the register in a spreadsheet using the §7 template, starting from statements in the INFO pile, then the email search, then the apps on the phone. Logging into each account (resetting four passwords along the way) turns up the real balances as of November 30:

| Institution | Account | Balance on Nov 30 | Notes |
| :--- | :--- | :--- | :--- |
| Big National Bank | Checking | \$502.37 | Where pay lands; overdrafted in September |
| Big National Bank | Savings | \$212.40 | Forgotten |
| Northside Online Bank | Savings | \$1,040.00 | Totally forgotten; earning interest at least |
| Hometown Credit Union | Checking | \$38.00 | \$5/month fee |
| Hometown Credit Union | Savings | \$5.00 | Membership share |
| Summit Card Services | Rewards card | \$454.56 owed | Autopay: minimum only; statements to old email |
| Summit Card Services | Store card | \$640.00 owed | High APR; paper statements Jordan never opened |
| Student loan servicer | Federal loans | \$17,668.00 owed | Autopay on; found on StudentAid.gov |
| Old employer's plan | 401(k) | \$4,870.00 | Found via an old W-2 and one phone call |

Nine accounts, six institutions. Jordan's guess in §1 had been "two bank accounts, two cards, the loans."

#### Day 5: Credit Reports and Lost Money

At AnnualCreditReport.com, Jordan pulls all three reports. They show both Summit cards, the student loans, an old card closed years ago, and the Example Recovery collection (on two of the three reports). Nothing Jordan doesn't recognize, which is a relief: no sign of identity theft. Jordan saves all three PDFs.

On unclaimed.org, Jordan searches the two states lived in and finds **\$63.40** held by one state: a refund from an old apartment's utility deposit. The claim takes ten minutes online.

#### Days 6–7: Subscriptions and Everything Else

Priya runs the §27 script on six months of CSV exports Jordan downloaded from Big National, Summit and Hometown. The subscription finder lists 18 recurring charges: the bills Jordan knew about plus 14 subscriptions. Two surprises: the "paused" meal kit (Jordan's account page shows the pause ends automatically in January, which would restart \$59.94 a month), and a \$119.88 web hosting renewal from July that Jordan had forgotten entirely but actually wants (it hosts the freelance portfolio).

Jordan fills in the recurring-charge tab and the "everything else" tab: renter's insurance (through a company Jordan had to look up from a bank charge), auto insurance, the ACME benefits portal (never logged in), and government accounts. Jordan creates an IRS Online Account and a my Social Security account and saves both logins in a brand-new password manager.

**End of Week 1:** the unknowns are known. Jordan's fires list has five items:

1. Dispute Example Recovery collection (deadline Dec 28)
2. File the 2025 tax return (CP59 response)
3. Ask Summit to waive the August late fee
4. Ask Big National to waive the September overdraft fee
5. Cancel the meal kit before January

> **Try It Yourself (15 mins):** Look at your own subscription and bill list. Find one "paused," "trial" or "free for now" item and check its account page for an automatic restart date. Put that date on your calendar or cancel it now.

---

### 30. Week 2: Put Out the Fires

#### Day 8: The Two Easy Calls

Jordan starts with the easiest fires to build momentum. Using the §13 script:

- **Summit Card Services** waives the \$32 August late fee as a one-time courtesy and, when asked, moves both cards' due dates to the 17th. Jordan also changes the statement email to the current address. Call log entry: rep ID, confirmation number, "check January statement for the credit."
- **Big National Bank** refunds the \$34 overdraft fee as a courtesy and turns on a low-balance alert at \$200.

Two fires out, \$66 back, under thirty minutes. Jordan writes both on the "done" list and notices that the dread is noticeably smaller.

#### Day 9: The Collection Letter

Jordan checks the debt against personal records. It's plausibly real (Jordan did live at that address and did have that utility), but Jordan remembers paying a \$150 deposit when the service started, and there's no credit for it on the itemization. Following §14, Jordan:

1. Sends a **written dispute** by certified mail, well inside the December 28 deadline, asking for verification and noting the missing \$150 deposit credit. No admission, no bank details.
2. Finds the original deposit receipt in an old email and saves it as `2023-08-14_RiversideElectric_deposit-receipt.pdf` in the digital Action folder.
3. Adds a follow-up date to the fires list.

Because the debt is only from 2025, it's nowhere near time-barred, so Jordan isn't worried about the statute of limitations, just about paying the right amount.

#### Days 10–12: The 2025 Tax Return

This is the one Jordan has been dreading for eight months. Steps, following §16:

1. **Transcripts.** In the IRS Online Account, Jordan downloads the 2025 wage and income transcript. It lists the ACME W-2, a 1099-INT from Northside for a few dollars of interest Jordan didn't know about, and a 1099-NEC from one freelance client.
2. **Records.** For freelance income that clients didn't report on a 1099, Jordan uses the payment app's 2025 transaction history, and gathers the receipts for a drawing tablet and software bought for the side gig.
3. **Filing.** Since it's a prior-year return, Jordan can't use this season's Free File. A VITA site would be an option in the spring, but Jordan wants it done now, so Jordan uses paid tax software's prior-year version and files in one long evening (with snacks).
4. **The result.** Between self-employment tax on the side income and the late filing, Jordan owes about \$640 including penalties and interest. Not a catastrophe, just a bill.
5. **Paying.** Jordan pays \$320 immediately through the IRS Online Account and sets up a short-term payment plan for the rest, to be paid in full by mid-January. The IRS's confirmation goes into `Taxes/2025-return/`.

Jordan also makes a note for §36: the side gig needs a tax set-aside from now on, so this doesn't happen again.

#### Days 13–14: The Rest of the Fires

- The meal kit: cancelled outright, not paused, with the cancellation confirmation email filed.
- The unclaimed \$63.40: claim submitted, waiting.
- The ACME 401(k): Jordan logs into the benefits portal for the first time, enrolls, and asks HR about rolling the old 401(k) in. *(How much to contribute is the Personal Finance guide's department; Jordan reads its retirement chapter that weekend.)*

**End of Week 2:** four of the five fires are out. The collection dispute is "contained": in writing, on time, with a follow-up date.

> [!NOTE]
> **Notice the pattern.** None of Jordan's fires needed money Jordan didn't have. They needed opening the envelope, a phone call, a letter and a few hours. That's true for many people, and it's why triage comes before budgeting.

> **Try It Yourself (10 mins):** Pick the item on your own fires list that you've been avoiding longest. Write down the very next physical action (not "deal with taxes" but "log into IRS Online Account and download the 2025 transcript"). Schedule it.

---

### 31. Week 3: Rebuild the Plumbing and Lock the Doors

#### Days 15–16: The Hub, the Bills Account and Savings

Jordan sketches the hub-and-spoke design from §17 and maps every existing account onto it:

| Old account | New role |
| :--- | :--- |
| Big National checking | **Hub**: paychecks land here; debit card for everyday spending |
| *(new)* Big National second checking | **Bills**: rent, utilities, phone, insurance, student loan, gym |
| Northside savings | **Savings**, with named buckets: Emergency, Vet & car, Annual subscriptions, Tax set-aside |
| Big National savings | Close; move \$212.40 to Northside |
| Hometown CU checking and savings | Close; move \$43.00 to Northside |
| Summit rewards card | Everyday card for groceries and gas; autopay **statement balance in full** |
| Summit store card | Paid down on a schedule, then kept open for credit history (Jordan reads the Personal Finance guide's credit chapter to decide) |
| Federal student loans | Keep; autopay moved to Bills checking |
| Old 401(k) | Direct rollover into the ACME plan (paperwork started) |

Jordan opens the second checking account at Big National (free, same login, instant transfers) **before** freezing ChexSystems, so the freeze doesn't get in the way.

The math for the bills account: rent \$1,325 + electric about \$110 + phone \$55 + insurance \$118.40 + student loan \$212 + gym \$39 = about \$1,860 a month. With two paychecks a month, Jordan sets an automatic transfer of **\$950 per payday** from the hub to the bills account, which covers everything with a small cushion that grows over time.

#### Day 17: Autopay and the Bill Calendar

Jordan builds the bill calendar from §18 and moves every bill's autopay to the bills account. After moving electric and phone to the 5th, Summit and the student loan to the 17th, and car insurance to the 20th, the new calendar has no late-month crunch (Figure 7 is Jordan's calendar). Alerts go on everywhere: low balance at \$200 on both checking accounts, any card charge over \$100, "payment due in 3 days," and new-device logins.

#### Days 18–19: Closing Extra Accounts

Following the §19 checklist: Jordan downloads a year of statements from Hometown Credit Union, confirms nothing deposits into or pays out of it except the \$5 fee, moves the \$43.00 to Northside, and asks the credit union to close both accounts with written confirmation. Jordan also moves the \$212.40 from Big National savings to Northside and closes that savings account. The register gets three "closed" dates.

#### Days 20–21: Locking the Doors

Following §23 and §24, in one long evening:

1. **Email first.** Jordan makes the current personal email the money email, updates every account to use it, turns on a passkey for the email account, and checks its forwarding rules (clean).
2. **Password manager.** All 31 money logins are in it now; the breach report flags 11 reused passwords, and Jordan changes them all.
3. **Two-factor.** Passkeys where offered (the email provider and one bank), an authenticator app for the password manager and investment logins, texts only where nothing else exists. A port-out PIN on the mobile carrier account.
4. **Freezes** at Equifax, Experian, TransUnion and ChexSystems, each PIN or login saved in the password manager with a note: "thaw here before applying for credit."
5. **IRS IP PIN** requested in the IRS Online Account.

**End of Week 3:** seven accounts are doing jobs on purpose, every bill autopays from an account that always has money for it, and Jordan's identity is locked.

> **Try It Yourself (10 mins):** Add up your own monthly fixed bills, divide by the number of paychecks you get per month, and round up. That's your per-paycheck transfer to a bills account, whether or not you open one yet.

---

### 32. Week 4: Paper, Files and Numbers

#### Days 22–23: The Paper System

Jordan buys a plastic file box and a pack of hanging folders, labels them using §20's list, and files the INFO and TAX piles. The four KEEP FOREVER originals go in a fireproof document bag in the closet. Following §22, about a year's worth of old statements that support nothing go into the shred bag; the bank's free shred day is in two weeks.

#### Days 24–25: The Digital System

Jordan creates the `Money/` folder from §21 in cloud storage, scans the tax documents, the collection dispute, the deposit receipt and the IRS letters with a phone, and names everything date-first. Priya sets up an encrypted USB drive as the third copy for the 3-2-1 rule; it goes in the fireproof bag and gets refreshed every quarter.

#### Day 26: The Collector Writes Back

Example Recovery sends verification: a copy of the final Riverside Electric bill showing \$287. Jordan calls Riverside Electric directly (number from its website), explains the missing deposit credit, and sends the receipt. Riverside confirms the \$150 deposit was never applied and notifies the collector. The balance drops to \$137.

Jordan asks Example Recovery for a **letter confirming that \$137 resolves the account in full** and how it will be reported to the bureaus, receives it by email, pays \$137 by a one-time card payment, and saves both the letter and the receipt in `Cards-and-Loans/` with a note in the register: *keep forever*. The last fire is out, and Jordan paid \$150 less than the original demand.

#### Days 27–28: Choosing a Tracking Method

Jordan tries a budgeting app's free trial for a week and finds it pleasant but doesn't want another subscription right after cancelling seven. Jordan settles on a **spreadsheet** (three tabs, as in §25) updated by downloading CSVs on the first of each month, with Priya's **script** (§27) for the subscription check. Priya, for fun, keeps the same data in an **hledger** journal (§26) and shows Jordan the monthly table.

Running the script for November gives Jordan the clearest picture of their spending they've ever had:

![Horizontal bars of Jordan's November 2026 spending: housing 1,325 dollars; groceries 309; shopping 268; eating out 228; student loan 212; cash from ATMs 180; subscriptions 168; gas 146; insurance 118; utilities 109; phone 55; fees 5. Money in was 3,818 dollars and money out 3,124](figures/fig06_jordan_november.svg)

*Figure 13. Jordan's November spending, from the script's output. Subscriptions, ATM cash and fees are highlighted as the easiest places to act.*

Jordan's reactions: housing is the big one, as expected. Shopping was higher than it felt. \$180 a month in ATM cash with no idea where it goes is worth watching. And the subscriptions line, \$167.82, is the easiest to cut. Jordan cancels seven subscriptions that night (the second streaming service, a game pass, an audiobook plan, a language app, a VPN that came free with something else anyway, a rideshare membership, and a photo app), keeping the gym, one streaming service, music, cloud storage and the news site, plus the yearly web hosting. Monthly subscriptions drop from \$167.82 to \$82.97: about \$1,018 a year back.

> **Try It Yourself (20 mins):** If you have CSV exports, run the script (or build the `SUMIFS` summary from §25) on your own last month. If not, total your last month's card and bank statements by hand into six rough buckets: housing, food, transport, subscriptions, debt payments, everything else. The rough version is plenty to start.

---

### 33. Days 29–30: The First Monthly Close

#### The Close

On Day 29, Jordan does a first **monthly close** (the full routine is in §34):

1. Download December's CSVs (month to date) from each account.
2. Check every account's balance against the register and update it.
3. Run the script; fix the two uncategorized lines with a new rule.
4. Confirm every autopay ran from the right account: yes.
5. Check the fires list: empty.
6. Look ahead to January: the IRS short-term plan payment, the store card payment, the first estimated tax set-aside transfer, the web hosting renewal in July (already on the calendar).
7. Update the one-page snapshot.

#### Before and After

![Four pairs of bars comparing Day 0 and Day 30: accounts went from 9 to 7; subscriptions from 14 to 6; subscriptions per month from 168 dollars to 83 dollars; average fees and interest per month from 33 dollars to zero](figures/fig07_jordan_before_after.svg)

*Figure 14. Jordan, Day 0 versus Day 30. Fewer accounts, fewer subscriptions, and no more fees.*

| Measure | Day 0 | Day 30 |
| :--- | :--- | :--- |
| Accounts / institutions | 9 at 6 (and no current-employer 401(k)) | 7 at 5 (credit union and Big National savings closed, old 401(k) rolling into the ACME plan, bills account added) |
| Fires | 5 (from 31 ACT items and a shoebox of mail, ~1/3 unopened) | 0 |
| Subscriptions | 14 total (12 billing at \$167.82/month, 1 paused, 1 yearly) | 6 total (5 at \$82.97/month, 1 yearly) |
| Fees and interest | \$195.77 over six months | \$0 in December; \$66 refunded |
| Money recovered | n/a | \$66 in fee refunds, \$150 deposit credit, \$63.40 unclaimed property |
| Security | Reused passwords, text codes, no freezes | Password manager, passkeys on email, four freezes, IP PIN |
| Tax status | 2025 unfiled, CP59 notice | Filed; balance on a short-term plan ending in January |
| "Done" score from §3 | 2 / 12 | 11 / 12 (the "if something happens to me" file is next month's project) |

#### What Actually Changed

The most important change doesn't fit in the table. On Day 0, Jordan's money was a source of background dread. On Day 30, it's a system that runs itself, with a fifteen-minute check every Sunday to make sure it's still running. Jordan didn't earn more, learn complicated finance or give up anything that mattered. Jordan just found everything, dealt with what was urgent, and built simple plumbing.

Next steps for Jordan, all in Part 6: keep the weekly routine going (§34), set up the side-gig tax set-aside properly (§36), have the "money talk" with Priya about shared household costs (§37), and build the "if something happens to me" file (§38). And then, with the fog gone, open the Personal Finance guide to decide what to do with that \$694.60 left over in November (plus the ~\$85/month saved on subscriptions).

> **Try It Yourself (10 mins):** Re-score yourself on the six "done" statements from §3. Compare it with your Day 0 score. Whatever moved, write down the one action that moved it most. That's your evidence that the method works for you.

---

## Part 6: Staying Clear

### 34. Routines: The Weekly Check, Monthly Close, Quarterly Review and Annual Money Day

#### Why This Matters

A system without maintenance slowly turns back into a mess. The mail piles up, an autopay fails, a new subscription sneaks in, a password leaks. Routines are what keep a one-time cleanup from becoming a once-every-three-years crisis. The trick is to make them short, scheduled and boring, so they survive busy months.

```mermaid
flowchart LR
  W["Weekly: 15 minutes"] --> M["Monthly close: 45 minutes"]
  M --> Q["Quarterly review: 1 hour"]
  Q --> A["Annual money day: half a day"]
  A -.->|"sets up next year"| W
```

*Figure 15. The four routines. Each one is short because the one below it keeps things current.*

#### The Weekly 15-Minute Check

Same day, same time, with a coffee. Sunday evening and Friday lunch are popular.

| Step | Done? |
| :--- | :--- |
| Empty the money inbox: act, file or toss each item | |
| Open every banking and card app: anything you don't recognize? | |
| Check the bills account has enough for the next two weeks of autopays | |
| Glance at the bill calendar: anything due that isn't on autopay? | |
| Check the fires list and call log for follow-ups due this week | |
| Move any extra money to savings buckets (or leave it for the monthly close) | |

That's it. If you skip a week, just do next week's. Don't "catch up" on two weeks; the second week is the same check.

#### The Monthly Close (45 Minutes)

Accountants "close the books" each month; this is the household version. Do it in the first few days of the month.

| Step | Done? |
| :--- | :--- |
| Download last month's CSVs (or let your app sync) | |
| Update every balance in the account register and check it against the bank | |
| Categorize the month (spreadsheet, app, hledger/Beancount, or the script) and look at the summary | |
| Check every autopay ran, from the right account, for the right amount | |
| Run the subscription finder or scan for new recurring charges | |
| Look for fees and interest: any at all is a fire to fix | |
| File or shred last month's statements per the retention rules | |
| Look ahead: next month's irregular bills, renewals and sinking-fund needs | |

#### The Quarterly Review (One Hour)

| Step | Done? |
| :--- | :--- |
| Update the one-page snapshot (own, owe, net worth, monthly recurring costs) | |
| Pull a free credit report from one bureau (rotate through all three) | |
| Review subscriptions and recurring bills: still worth it? Any price increases? | |
| Freelancers: make the quarterly estimated tax payment (§36) | |
| Refresh the encrypted backup drive | |
| Check your password manager's breach report | |

#### The Annual Money Day (Half a Day)

Pick a date and keep it every year (January works well because tax forms start arriving; your birthday works too).

| Step | Done? |
| :--- | :--- |
| Gather tax documents into the current-year tax folder; book VITA or a preparer if you use one | |
| Get your new IRS IP PIN when it becomes available | |
| Pull all three credit reports; confirm freezes are still on | |
| Review every beneficiary designation (retirement accounts, life insurance, POD/TOD accounts) | |
| Review insurance: coverage amounts, deductibles, shop renewals | |
| Check your Social Security earnings record at my Social Security | |
| Search unclaimed property again for yourself and family | |
| Purge files: move last year to "past years"; shred what's past its retention period | |
| Update the "if something happens to me" file (§38) and tell your trusted person where it is | |
| Review the whole account register: anything to close or consolidate? | |
| Read through the Personal Finance guide's annual checklist for the bigger decisions | |

> [!TIP]
> **Put all four routines on your calendar right now, as repeating events, with the checklists pasted into the event notes.** A routine that lives only in your head will be gone by March.

> **Try It Yourself (5 mins):** Create the four repeating calendar events. For the weekly one, set a reminder that's hard to ignore. Then do your first weekly check today, even if it's not the scheduled day.

---

### 35. Negotiating Bills and Cancelling Subscriptions

#### Why This Matters

Recurring bills creep. Introductory rates expire, "price adjustments" arrive, and the bill that was \$50 two years ago is \$75 now. Meanwhile companies make signing up one click and cancelling a maze. Twenty minutes of calls a year can save real money, and knowing your rights makes cancelling much less frustrating.

#### Bills Worth Negotiating

The best candidates are services with competitors and promotional pricing:

- **Internet and cable TV**: often the biggest win. Ask about current promotions, lower tiers and price-locked plans.
- **Mobile phone**: check whether a cheaper plan or a different carrier fits your actual usage.
- **Car and renter's or homeowner's insurance**: get quotes from other companies every year or two, and ask your current insurer about discounts (bundling, safe driving, paperless, autopay).
- **Credit card interest rates and annual fees**: ask for a lower APR or a waived annual fee, especially if you've paid on time.
- **Medical bills**: ask for an itemized bill, a prompt-pay discount, or financial assistance.

#### The Negotiation Script

1. **Do your homework.** Know what you pay now, what competitors charge for the same service, and how long you've been a customer.
2. **Ask for the retention department** (sometimes called "loyalty" or "cancellations"). They usually have the best offers.
3. **Be polite and specific:** "I've been a customer for four years and my bill went from \$55 to \$80. [Competitor] offers similar service for \$50. What can you do to keep me?"
4. **Be willing to leave**, and mean it. The offers that appear when you're actually about to cancel are often the best.
5. **Confirm the new price, how long it lasts, and any contract terms** in writing, and put the end date of the promotion on your calendar so you can renegotiate.

**Bill negotiation services** will do this for you, typically in exchange for a share of the savings or a subscription. Rocket Money's service, for example, moved in November 2026 from a success fee (a percentage of the first year's savings) to being included only in a paid premium tier. Read the terms: you're giving a company access to your accounts and often paying a meaningful fee for a phone call you could make yourself.

#### Cancelling Subscriptions: Your Rights

- **Federal law** (the Restore Online Shoppers' Confidence Act, ROSCA) requires online sellers of automatic renewals to clearly disclose terms, get your express consent before charging, and provide a simple way to stop recurring charges. The FTC enforces it.
- **The FTC's "click-to-cancel" rule**, which would have required cancelling to be as easy as signing up, was vacated by a federal appeals court in July 2025 before it fully took effect. In 2026 the FTC started a new rulemaking on the topic, so watch for changes.
- **Many states** have their own automatic-renewal laws requiring clear disclosures, reminders before renewal, and online cancellation for subscriptions bought online.

#### How to Cancel Without Getting Stuck

1. **Cancel the way you signed up**, if possible: in the app store's subscription settings for app subscriptions, or in the account settings online.
2. **Get a confirmation** (email or screenshot) and file it. If a charge appears after you cancelled, that confirmation is your evidence.
3. **Watch for "pause" vs. "cancel".** Pauses usually restart automatically.
4. **If a company won't let you cancel**, act through your bank or card issuer and report the company to the FTC at ReportFraud.ftc.gov and to your state attorney general. For a **credit card**, dispute the charge in writing within 60 days of the statement under the Fair Credit Billing Act (which covers credit cards, not debit cards). For recurring **debit card or bank-account (ACH)** charges, federal law (the Electronic Fund Transfer Act / Regulation E) gives you the right to **stop payment** on a preauthorized transfer by notifying your bank orally or in writing at least **3 business days** before the scheduled date (the bank may ask for written confirmation within 14 days of an oral request), and to revoke authorization for future debits.
5. **Cancel before free trials convert**: set a calendar reminder the day you sign up, a couple of days before the trial ends.
6. **Use virtual card numbers** (offered by some card issuers) for trials, so you can shut off the card number if a company won't stop billing.

> **Try It Yourself (20 mins):** Pick your most expensive service bill (internet, phone or insurance), find a competitor's current price for comparable service, and call your provider's retention department using the script. Log the call and the result.

---

### 36. Irregular Income, Side Gigs and Freelancers

#### Why This Matters

A steady paycheck makes organization easy: the same money arrives on the same days. Freelance, gig, commission, seasonal and tip income doesn't. Lumpy income needs two extra pieces of system: a way to smooth the lumps into a predictable "paycheck," and a way to set money aside for taxes, because nobody is withholding them for you.

#### Separate the Business Money

Even for a small side gig, open a **separate checking account** (a free personal account works; you don't need a business account for a sole proprietor side gig, though some people prefer one) and have every client payment go into it. Pay business expenses from it. Then:

- Your business records are one account's statements, not a hunt through your personal spending.
- At tax time, income and expenses are already separated.
- You can see at a glance whether the side gig actually makes money.

#### Pay Yourself a Salary

From the business account (or a "holding" savings account for lumpy income), transfer a **fixed amount** to your hub on a regular schedule, like a paycheck. In fat months, the extra stays in the holding account; in lean months, the holding account keeps the "paycheck" going. Base the fixed amount on a conservative month, not a great one.

#### Set Aside for Taxes

If you earn money without tax withheld, you're responsible for paying income tax and, for self-employment income, self-employment tax (Social Security and Medicare). In general, the IRS expects you to pay during the year through **quarterly estimated tax payments** if you expect to owe \$1,000 or more when you file.

- **Set aside a percentage of every payment** the day it arrives, into a "Tax" savings bucket. Many freelancers use something in the range of 25–30% of net self-employment income as a starting point; your real number depends on your total income, deductions and state. A tax professional or the IRS's estimated tax worksheet in Form 1040-ES can refine it.
- **Pay quarterly.** For 2026 income, the federal due dates are April 15, June 15 and September 15, 2026, and January 15, 2027. (Dates shift to the next business day when they fall on a weekend or holiday; check IRS.gov for each year's dates.) Pay through your IRS Online Account or IRS Direct Pay. Most states with an income tax have their own estimated payments too.
- **Safe harbor, in general terms:** you can generally avoid the underpayment penalty if your withholding plus estimated payments cover at least 90% of this year's tax or 100% of last year's tax (110% if last year's adjusted gross income was over \$150,000, or over \$75,000 if married filing separately). If you also have a W-2 job, increasing withholding on your W-4 is an easy alternative to quarterly payments, because withholding counts as if paid evenly through the year.

Put the four dates on your calendar as part of the quarterly review (§34).

#### Records for Self-Employment

Keep, in a `Side-Gig/` folder by year: invoices, 1099-NEC and 1099-K forms (payment apps and platforms may issue these), receipts for business expenses, mileage logs if you drive for the business, and the business account's statements. Retention follows the tax rules in §22.

*(How self-employment tax is calculated and which retirement accounts self-employed people can use are topics for the Personal Finance guide and IRS Publication 334, the Tax Guide for Small Business.)*

> **Try It Yourself (15 mins):** If you have any side income, total what you've received so far this year and multiply by 25%. Is that amount set aside somewhere? If not, open a savings bucket named "Tax" and start transferring a percentage of every payment into it today.

---

### 37. Couples and Households: Yours, Mine and Ours

#### Why This Matters

Money is a famously common source of tension for couples and roommates, and much of that tension is about visibility and fairness rather than amounts. One person handles everything and resents it; the other has no idea what's going on and feels shut out. Or nobody handles anything, and the electric bill falls through the cracks. Organizing a shared household is the same five layers as organizing your own money, plus a conversation.

#### Choose a Structure

There's no single right way. The three common patterns:

| Model | How it works | Works well when |
| :--- | :--- | :--- |
| **All ours** | Everything pooled into joint accounts | Long-term partners with similar money styles who want full transparency |
| **Yours, mine, ours** | Each person keeps a personal account; both contribute to a joint account that pays shared costs | Most couples; preserves independence and makes shared bills simple |
| **Split the bills** | Separate finances; shared costs split by an agreed rule | Roommates, newer couples, very different incomes or debts |

For "yours, mine, ours," decide how to split contributions: **50/50**, or **proportional to income** (if one person earns 60% of the household income, they contribute 60% of shared costs). Proportional often feels fairer when incomes differ a lot.

#### The Money Talk

Schedule it. Don't start it during a fight or right after a surprise bill. Cover:

1. **The inventory**: each person shares their account register and debts. Yes, all of it, including the embarrassing parts. No judgment; you're both starting from Day 0.
2. **Shared costs**: what counts as shared (rent, utilities, groceries, the dog?) and what doesn't.
3. **The structure** and the contribution rule.
4. **Who does what**: who runs the weekly check, who handles which bills, how you'll both stay informed even if one person does more of the work.
5. **A spending threshold**: "We talk before either of us spends more than \$X on one thing."
6. **Goals**: what each of you wants the money to do in the next year and five years.

#### Shared Visibility Without Losing Independence

- **Both partners should have their own login** to joint accounts, and know where the account register, password manager entries and the "if something happens to me" file are. A partner who has never logged into the household accounts is one emergency away from being locked out of their own life.
- **A monthly "money date"**: 30 minutes over a meal to do the monthly close together and talk about anything coming up.
- **Shared password manager vaults** let you share household logins without sharing everything.
- **Credit is individual.** Joint accounts appear on both people's credit reports, and both are responsible for the whole balance. Adding someone as an authorized user on a card is different from making them a joint owner. Think twice before co-signing a loan for anyone.

#### Roommates

Keep it simple: one person holds each utility account, a shared spreadsheet or bill-splitting app tracks who owes what, and everyone pays by the same day each month. Put the arrangement (including what happens if someone moves out) in a short written agreement.

> [!NOTE]
> **Financial control is not a money-management style.** If a partner restricts your access to money, hides accounts, runs up debt in your name or prevents you from working, that's financial abuse. Domestic violence hotlines help with financial safety planning, and IdentityTheft.gov covers debts opened in your name without permission.

> **Try It Yourself (15 mins):** If you share a household, write down three questions you'd want answered in a money talk, and suggest a date for one. If you live alone, write down who would need to know where your money is if you were in the hospital for a month, and move on to §38.

---

### 38. The "If Something Happens to Me" File

#### Why This Matters

If you were in a serious accident tomorrow, could someone you trust pay your rent, find your insurance, and stop your subscriptions? If you died, would your family know what accounts exist, or would money sit forgotten until it ends up as unclaimed property? The "if something happens to me" file is the gift of your organized system to the people who'd have to deal with it. It's also the best test of whether your system is complete.

#### What Goes in It

You've already built most of this. The file is mostly pointers to things that exist:

| Item | Where it comes from |
| :--- | :--- |
| A cover letter: who should read this, what to do first, who to call | Write it (one page) |
| The account register (all accounts, institutions, last 4 digits) | §7 |
| The recurring bills and subscriptions list, and which ones to stop | §10 |
| Insurance policies, workplace benefits, government accounts | §11 |
| How to get into the password manager (or its emergency access setup) | §23 |
| Where the paper files and fireproof bag are, and where the digital files and backup drive are | §20–21 |
| Beneficiary designations, and copies of confirmations | Below |
| Will, powers of attorney, health care directive: whether they exist and where the originals are | Below |
| Key contacts: employer HR, any attorney, accountant, financial advisor, landlord | Write it |
| Digital life: legacy contacts, what to do with email, photos and social media | Below |

#### Beneficiaries: The Most Overlooked Paperwork

Retirement accounts, life insurance, and many bank and brokerage accounts let you name a **beneficiary** directly. For bank accounts this is often called **payable-on-death (POD)**, and for investment accounts **transfer-on-death (TOD)**. These designations generally pass the money directly to the named person, outside of probate, and they generally **override what a will says** about that account. That's powerful and also dangerous: an ex-spouse or a deceased parent still listed as beneficiary from years ago may be who gets the money.

Check every account in your register that supports it. Name primary and contingent (backup) beneficiaries. Save the confirmation. Repeat after every big life change (§39) and on your annual money day.

#### Legal Documents, in General Terms

- **A will** says who gets what isn't covered by beneficiary designations or joint ownership, and, importantly, who would care for minor children. Without one, state law decides.
- **A durable financial power of attorney** lets someone you choose handle your finances if you can't.
- **A health care directive** (with a health care power of attorney or proxy) covers medical decisions.

Simple versions of these are affordable, and online services, legal aid and attorneys all make them. Rules for signing and witnessing vary by state, so use a method designed for your state. This is a "talk to a professional" area if your situation is anything but simple (children from different relationships, a business, property in more than one state, a family member with special needs).

#### Your Digital Estate

- **Apple** lets you add a **Legacy Contact** who can request access to your account data after your death, using an access key you share with them.
- **Google's Inactive Account Manager** lets you choose what happens after your account has been inactive for a period you set (from a few months to a year and a half): notify trusted contacts, share selected data with them, or delete the account.
- **Facebook** lets you choose a **legacy contact** to manage a memorialized profile, or choose to have the account deleted.
- Your **password manager**'s emergency access feature (if it has one) can give a trusted person access after a waiting period that you can cancel.

Settings and names change, so check each service's current help pages.

#### Store It and Share It

Keep the file in two places: a printed copy in the fireproof bag, and a digital copy in your encrypted `Money/` folder. **Tell your trusted person that it exists and where it is.** Don't put passwords in it; point to the password manager and its emergency access instead. Update it on your annual money day.

> [!IMPORTANT]
> **Not legal advice.** Wills, powers of attorney and beneficiary rules depend on state law and your circumstances. Legal aid organizations, many employers' legal benefit plans and estate planning attorneys can help you get the documents right.

> **Try It Yourself (20 mins):** Write the one-page cover letter for your file: who should read it, the first three things they should do, and where everything else is. Then log into your retirement account and check who's listed as beneficiary. Most people find at least one surprise.

---

### 39. When Life Changes: Job, Move, Baby, Divorce, Loss

#### Why This Matters

Big life changes are exactly when money systems break: addresses change, accounts multiply, deadlines are short, and you have no spare attention. A short checklist for each kind of change keeps the system intact while life is chaotic.

#### New Job

| Task | Done? |
| :--- | :--- |
| Set up direct deposit to the hub account; confirm the first paycheck arrives before changing anything else | |
| Fill out the W-4 carefully (especially with side income or a working spouse) | |
| Enroll in benefits within the new-hire window (health, retirement plan, life and disability insurance, HSA/FSA), and name beneficiaries | |
| Decide what to do with the old employer's retirement plan (§9, §19) | |
| Update health coverage: avoid a gap between plans | |
| Update the account register and bill calendar (new paydays may move your due-date plan) | |

#### Moving

| Task | Done? |
| :--- | :--- |
| File a change of address with the Postal Service (USPS.com or at a post office), and beware of look-alike sites that charge extra | |
| Update your address with every account in the register, plus the IRS (Form 8822 or when you file), your state tax agency, the DMV, voter registration, insurers and your employer | |
| Schedule final meter readings and final bills for old utilities, and give them your new address so the final bill reaches you (this is how Jordan's collection happened) | |
| Get security deposits back: give your landlord your forwarding address in writing | |
| Update insurance: renter's or homeowner's at the new address, auto if your garaging address changes | |
| Recheck the bill calendar for new utilities and due dates | |

#### New Baby or Adoption

| Task | Done? |
| :--- | :--- |
| Get a Social Security number for the child (often requested at the hospital with the birth certificate application) | |
| Add the child to health insurance within the plan's special enrollment window (often 30 days for employer plans, 60 days for Marketplace plans) | |
| Update beneficiaries and consider life and disability insurance | |
| Make or update a will that names a guardian | |
| Adjust your W-4 and note new tax credits for next year (the Personal Finance guide covers them) | |
| Add a "Kids" folder to the paper and digital files (birth certificate original goes in the fireproof bag) | |

#### Divorce or Separation

| Task | Done? |
| :--- | :--- |
| Get a full inventory of joint and individual accounts and debts, plus all three credit reports | |
| Open accounts in your own name if you don't have them; redirect your pay | |
| Change passwords and security questions; check for shared devices, location sharing and forwarding rules | |
| Work out (with your attorney or mediator) how joint accounts and joint debts are closed or refinanced; remember that a divorce decree doesn't remove you from a joint loan in the lender's eyes | |
| Update beneficiaries, will, powers of attorney and health care directive after the divorce is final (or sooner where allowed) | |
| Update the register, bill calendar and the "if something happens to me" file | |

#### Death of a Family Member

Grief and paperwork at the same time is hard. Go slowly, and don't let anyone rush you into paying debts. You generally aren't personally responsible for a deceased relative's debts unless you co-signed, held the account jointly, or your state's laws say otherwise; debts are usually paid from the estate.

| Task | Done? |
| :--- | :--- |
| Order several certified copies of the death certificate (many institutions want one) | |
| Find the will and the "if something happens to me" file, if one exists | |
| Notify Social Security (funeral homes often do this) and the person's employer, pension and insurers | |
| Ask each of the three credit bureaus to add a deceased notice to the person's report, to prevent identity theft | |
| Don't use the person's accounts or cards; secure their mail, home and vehicles | |
| Find life insurance and beneficiary-designated accounts; beneficiaries claim them directly | |
| If you're the executor, open an estate account and keep records of everything; a probate attorney or legal aid can explain your state's process | |
| Check unclaimed property in every state they lived in | |

> **Try It Yourself (5 mins):** Which of these changes is most likely in your life in the next two years? Copy that checklist into the notes of your annual money day calendar event, so it's waiting for you when the time comes.

---

### 40. "It's Falling Apart Again": The Troubleshooting Playbook

#### Why This Matters

Every system breaks sometimes. An autopay fails, a surprise bill hits, you fall off the routine for two months, your partner stops participating, or a fraud alert pops up. The difference between an organized person and a disorganized one isn't that things never break; it's having a playbook for when they do. Here's yours.

#### The Five-Step Loop for Any Breakage

1. **Stop the bleeding.** What's the immediate risk (a fee, a shutoff, fraud continuing)? Deal with that first.
2. **Look at the actual data.** Log in, read the transaction, read the letter. Don't guess.
3. **Make the call** (or send the message) to whoever can fix it, using your §13 script. Log it.
4. **Fix the system, not just the symptom.** Why did it happen? Change the setting, alert, account or routine that let it happen.
5. **Write it down** in your notebook: what broke, what you did, what you changed. Next time you'll be faster.

```mermaid
flowchart TD
  A["Something broke"] --> B{"Money leaving right now? (fraud, overdraft cascade)"}
  B -- Yes --> C["Call the bank or card, freeze or lock, then IdentityTheft.gov if fraud"]
  B -- No --> D{"Deadline or legal paper?"}
  D -- Yes --> E["Triage as a fire (§12-16)"]
  D -- No --> F{"System failed? (autopay, alert, routine)"}
  F -- Yes --> G["Fix the setting, add a buffer or alert"]
  F -- No --> H["Restart the weekly check this week"]
  C --> I["Log it; fix what let it happen"]
  E --> I
  G --> I
  H --> I
```

*Figure 16. The troubleshooting decision tree. Money actively leaving always comes first.*

#### Playbook 1: A Missed Autopay or Late Payment

- **Pay it now**, today, by the fastest method.
- **Call and ask** for the late fee to be waived; a first-time late payment often is. Ask whether it will be reported late (card issuers generally don't report a payment as late to the bureaus until it's at least 30 days past due).
- **Find out why it missed**: expired card on file? Account changed? Biller changed its system? Your bills account short?
- **Fix the cause** and add an alert: "payment due in 3 days" and "payment posted."

#### Playbook 2: The Overdraft Cascade

One overdraft triggers a fee, which makes the next payment overdraw too, and suddenly there are four fees.

- **Move money in immediately** (from savings) to bring the account positive.
- **Call the bank** and ask for the fees to be refunded as a courtesy, especially the second and later ones. Log the call.
- **Pause or reschedule** any autopays that will hit before your next paycheck, and call those billers if needed.
- **Fix the system**: a bigger buffer, a low-balance alert, overdraft settings that decline rather than charge (§18), a separate bills account (§17), or due dates that follow your paydays.

#### Playbook 3: A Surprise Bill

A car repair, a vet visit, a medical bill, an annual premium you forgot.

- **Check whether it's right** (itemized bill, insurance processed?) before paying.
- **Ask for a payment plan or a discount** if it's big. Medical providers and many others offer interest-free plans.
- **Pay from savings, not by bouncing other bills.** This is exactly what an emergency fund and sinking funds are for.
- **Fix the system**: if it was predictable (annual premium, car registration, a pet's yearly visit), add a sinking-fund bucket and a monthly transfer for it. Jordan's September vet bill became a "Vet & car" bucket.

#### Playbook 4: You Fell Off the Routine

You stopped doing the weekly check two months ago. The inbox is full again.

- **No shame** (§2). This happens to everyone, usually during a busy or hard stretch.
- **Do a mini-triage first**: open everything in the inbox and pull out anything with a deadline.
- **Then do one weekly check**, not a catch-up marathon. Then a monthly close for the most recent month only.
- **Fix the system**: was the routine too long? At a bad time? Shorten it, move it, or pair it with something you already do (Sunday laundry, Friday lunch). Ask a partner or friend to be your check-in buddy.

#### Playbook 5: Your Partner Isn't on Board

- **Start with the "why"**, not the spreadsheet: what each of you is worried about and wants.
- **Share the work in a way that fits**: one person runs the weekly check, both do the monthly money date.
- **Make the minimum non-negotiable**: both of you can log in to joint accounts and know where the "if something happens to me" file is.
- **Get help if it's stuck**: a nonprofit credit counselor can facilitate a budget conversation, and a couples counselor can help when money is standing in for something bigger. If one partner controls or hides money, see the note in §37.

#### Playbook 6: Fraud Alert or Suspicious Activity

A text says your card was used, an email says your password changed, or you see a charge you don't recognize.

- **Don't use links or numbers from the message.** Open the bank's app yourself or call the number on your card.
- **If it's real fraud**: lock or cancel the card, dispute the charges, and change passwords starting with email. Federal law caps unauthorized **credit card** liability at \$50 (Regulation Z; \$0 if only the card number was stolen), while **debit card** liability under Regulation E escalates with delay: up to \$50 if you report a lost or stolen card within **2 business days**, up to \$500 after 2 business days, and potentially unlimited for later unauthorized transfers if you don't report unauthorized charges within **60 days** of your statement.
- **If someone opened an account in your name**: follow the IdentityTheft.gov plan (§24), and make sure your freezes are still on.
- **If you gave someone a code or a password**: change that password immediately, sign out of all sessions, and call the company. Then tell yourself what everyone who's been scammed needs to hear: these scams are professionally designed to fool smart people, and you are not alone.

#### When to Escalate

If a problem isn't getting fixed through normal customer service: ask for a supervisor, then file a complaint with the CFPB (banks, cards, loans, collectors, credit reports), the FTC (scams, subscriptions), your state attorney general, or the Taxpayer Advocate Service (IRS problems). Complaints to the CFPB are forwarded to the company, and companies generally respond. Your call log will make your complaint specific and credible.

> **Try It Yourself (10 mins):** Pick the playbook that matches the last money problem you had. Write down the "fix the system" step you would apply now, and do it today: an alert, a buffer, a due-date change or a sinking-fund bucket.

---

## Appendix A: The "Pro Enough" Money Organizing Cheat Sheet

Grouped by job. The section number tells you where the full story lives. Numbers and programs are as of December 2026; check the official source.

### Find Everything

| I want to... | Go to | Note |
| :--- | :--- | :--- |
| See every credit account in my name | AnnualCreditReport.com | Free weekly from all three bureaus (§8) |
| See my federal student loans | StudentAid.gov | Private loans are on your credit reports instead (§7) |
| Find money held by a state | unclaimed.org, MissingMoney.com | Claiming is free; search every state you've lived in (§9) |
| Find an old 401(k) or pension | Old W-2s, old HR, lostandfound.dol.gov | Login.gov identity check required (§9) |
| Replace a lost savings bond | Claim forms on TreasuryDirect.gov | Treasury Hunt was retired Sept. 30, 2025 (§9) |
| See what the IRS has on me | IRS Online Account | Wage and income transcripts: current + 9 prior years (§16) |
| Check my earnings record | my Social Security at ssa.gov | Annual money day (§34) |
| Find forgotten subscriptions | 3–12 months of statements, app store subscriptions, the §27 script | Watch for "paused" and trials (§10) |

### Put Out Fires

| Situation | First move | Note |
| :--- | :--- | :--- |
| Court summons | Respond by the deadline; call legal aid (LawHelp.org) | Ignoring it usually means a default judgment (§15) |
| Shutoff or eviction notice | Call the company or landlord today; dial 211 for assistance programs | Get any agreement in writing (§13) |
| Collection letter | Find the dispute end date; dispute in writing within 30 days of receiving it | Collector must pause until it verifies (§14) |
| Very old debt | Check the date of first delinquency and your state's statute of limitations before paying anything | A payment can restart the clock in some states (§15) |
| IRS letter | Search the notice number on IRS.gov; check your IRS Online Account | The IRS generally first contacts you by mail (§16) |
| Unfiled returns | Pull transcripts, file most recent years first, file even if you can't pay | Refund claims generally expire 3 years after the due date (§16) |
| Can't pay the IRS | Online payment plan | Short-term: owe < \$100,000, pay within 180 days; long-term: owe ≤ \$50,000 (§16) |
| Late fee | Call and ask for a one-time waiver | Log the call (§13) |

### Your Rights With Debt Collectors (§14)

| Rule | What it means |
| :--- | :--- |
| Validation notice | In the first contact or within 5 days after; must show an itemization and a dispute end date |
| 30-day dispute window | Starts when you receive the notice; dispute in writing to pause collection |
| Call hours | Generally not before 8 a.m. or after 9 p.m. your time |
| Call frequency | More than 7 calls in 7 days about a debt is presumed a violation |
| Time-barred debt | Can't be sued on, or threatened with a suit |
| Stop contacting me | Send it in writing; it doesn't erase the debt |
| Complaints | consumerfinance.gov/complaint and your state attorney general |

### Build the System

| Job | Setup | Section |
| :--- | :--- | :--- |
| Income lands | Hub checking with a small buffer | §17 |
| Fixed bills | Bills checking; fixed transfer each payday = monthly fixed bills ÷ paychecks per month, rounded up | §17, §31 |
| Savings | Online savings with named buckets (emergency, sinking funds, tax set-aside) | §17 |
| Credit cards | Autopay statement balance in full (at least the minimum as a safety net) | §18 |
| No late-month crunch | Move due dates to just after paydays | §18 |
| Monitoring | Alerts: low balance, large charge, payment due, payment posted, new device | §18 |
| Close an account | Open new first, move every deposit and payment, wait a cycle, then close in writing | §19 |

### Lock It Down (§23–24)

| Task | Where |
| :--- | :--- |
| Freeze credit (free) | Equifax, Experian, TransUnion websites; also Innovis |
| Freeze bank-account and utility reports | ChexSystems, NCTUE (lift ChexSystems before opening a bank account) |
| Fraud alert | Any one bureau (it notifies the other two); 1 year, or 7 years extended for victims |
| Stop tax-refund fraud | IRS IP PIN in your IRS Online Account (new PIN every year) |
| Identity theft recovery | IdentityTheft.gov |
| Strongest sign-in | Passkey or security key > authenticator app > push > text message |
| Stop SIM swaps | Port-out PIN with your mobile carrier |

### Keep or Shred (§22)

| Document | Keep |
| :--- | :--- |
| Tax records, usual case | 3 years after filing (or the due date if filed early) |
| Unreported income > 25% of gross | 6 years |
| Worthless securities or bad debt claim | 7 years |
| Employment tax records | 4 years |
| Property and investment records | Until sold, plus the tax period for that year |
| Filed tax returns | Many people keep them forever |
| Routine statements | About a year unless they support taxes or a dispute |
| Payoff and settlement letters, certificates, titles, deeds, wills | Forever |

### Tracking Commands (§26–27)

| Task | Command |
| :--- | :--- |
| Preview a CSV import | `hledger -f jordan.journal import --dry-run bank.csv.rules` |
| Import for real | `hledger -f jordan.journal import bank.csv.rules` |
| What I own and owe | `hledger -f jordan.journal bal assets liabilities` |
| Monthly spending table | `hledger -f jordan.journal bal expenses -M --depth 2` |
| Running balance | `hledger -f jordan.journal reg checking -H` |
| Check a Beancount file | `uv run --no-project --with beancount bean-check file.beancount` |
| Monthly summary + subscriptions | `python3 code/money_summary.py exports/*.csv --month 2026-11` |

### Printable: Jordan's 30-Day Plan as Your Checklist

| Week | Task | Section | Done? |
| :--- | :--- | :--- | :--- |
| 1 | Set up the money inbox; gather all paper | §4 | |
| 1 | Shoebox sort into ACT, INFO, TAX, KEEP FOREVER, TOSS/SHRED | §6 | |
| 1 | Build the account register; log into every account; fix statement emails | §7 | |
| 1 | Pull all three credit reports | §8 | |
| 1 | Search unclaimed property; look for old 401(k)s | §9 | |
| 1 | List every recurring charge and subscription | §10 | |
| 1 | Insurance, benefits and government logins; one-page snapshot | §11 | |
| 2 | Sort the ACT pile by heat; write the fires list | §12 | |
| 2 | Make the calls: fee waivers, hardship plans, due-date changes | §13 | |
| 2 | Dispute collections in writing within the window | §14–15 | |
| 2 | IRS: transcripts, file missing returns, payment plan if needed | §16 | |
| 3 | Design hub and spoke; open a bills account if you want one | §17 | |
| 3 | Bill calendar, safe autopay, alerts | §18 | |
| 3 | Consolidate and close extra accounts | §19 | |
| 3 | Money email, password manager, two-factor, port-out PIN | §23 | |
| 3 | Credit freezes; IP PIN | §24 | |
| 4 | Paper folders and fireproof bag | §20 | |
| 4 | Digital folders, naming, scanning, 3-2-1 backup | §21 | |
| 4 | Shred by the retention rules | §22 | |
| 4 | Pick a tracking method and categorize one month | §25–27 | |
| 4 | Cancel or downgrade subscriptions | §35 | |
| Day 29–30 | First monthly close; schedule the four routines | §33–34 | |
| Next month | Build the "if something happens to me" file | §38 | |

### Printable: The Account Register

| Institution | Type | Last 4 | Owner(s) | Balance (date) | Rate | Autopay from | Login saved? | Statements to | Beneficiary? | Keep / close |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| &nbsp; | | | &nbsp; | | | | | | | |
| &nbsp; | | | &nbsp; | | | | | | | |
| &nbsp; | | | &nbsp; | | | | | | | |
| &nbsp; | | | &nbsp; | | | | | | | |
| &nbsp; | | | &nbsp; | | | | | | | |
| &nbsp; | | | &nbsp; | | | | | | | |

### Printable: The Call Log

| Date / time | Company | Number | Rep / ID | Asked | Agreed | Confirmation # | Follow-up |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| &nbsp; | | | | | | | |
| &nbsp; | | | | | | | |
| &nbsp; | | | | | | | |
| &nbsp; | | | | | | | |
| &nbsp; | | | | | | | |

---

## Appendix B: The "Pro Enough" Glossary

### Numbers and Symbols

- **211:** A free phone and web referral service (dial 2-1-1) that connects people with local help for utilities, food, housing and more.
- **3-2-1 backup rule:** Keep 3 copies of important files, on 2 kinds of storage, with 1 copy off-site.
- **401(k) / 403(b):** Employer-sponsored retirement savings plans (403(b) plans are for nonprofits and schools).
- **1098 / 1098-E:** Tax forms reporting mortgage interest (1098) or student loan interest (1098-E) you paid.
- **1099 (1099-INT, 1099-DIV, 1099-B, 1099-NEC, 1099-K):** Tax forms reporting income other than wages: interest, dividends, investment sales, freelance pay, and payments through payment apps and platforms.

### A

- **Account register:** This guide's name for your master list of every financial account, with balances, logins and jobs.
- **Account transcript:** An IRS record of what was filed, assessed and paid for a tax year.
- **AGI (Adjusted Gross Income):** Your total income minus certain adjustments; used for many tax thresholds.
- **Alert:** A text, email or app notification your bank sends when something happens on an account.
- **AnnualCreditReport.com:** The only official site for your free credit reports from Equifax, Experian and TransUnion.
- **Apple Legacy Contact:** An Apple account setting that lets a person you choose request access to your data after your death.
- **APR (Annual Percentage Rate):** The yearly interest rate on a loan or card, including some fees.
- **Authenticator app:** An app that generates short-lived sign-in codes for two-factor authentication.
- **Authorized user:** Someone allowed to use another person's credit card without being responsible for the debt.
- **Automatic renewal:** A subscription that renews and charges you unless you cancel.
- **Autopay:** An automatic payment of a bill from a bank account or card on a schedule.

### B

- **Balance assertion:** A line in a plain-text accounting file stating what an account should hold on a date; the tool errors if it doesn't match.
- **Bankruptcy:** A federal court process that can discharge many debts or set up a supervised repayment plan.
- **Beancount:** Free, open-source, Python-based plain-text accounting software; `bean-check` validates a file, and Fava is its web interface.
- **Beneficiary designation:** Naming who receives an account (retirement, life insurance, POD/TOD) when you die; generally overrides a will.
- **Bill calendar:** A calendar of every bill's due date alongside your paydays.
- **Bills account:** A separate checking account used only for fixed bills paid by autopay.
- **BitLocker:** Windows' built-in drive encryption.
- **Bitwarden, 1Password, Proton Pass, Apple Passwords:** Popular password managers (Apple's is built into its devices; Google accounts have one too).
- **Body doubling:** Working on a dreaded task with another person nearby for focus and accountability.
- **Budget billing:** A utility plan that charges the same amount every month based on average use.
- **Buffer:** Extra money left in an account so a surprise charge doesn't overdraw it.

### C

- **Call log:** A written record of every financial phone call: who, when, what was agreed, confirmation numbers.
- **CFPB (Consumer Financial Protection Bureau):** The federal agency that regulates consumer financial products and takes complaints.
- **Charged off:** An account the lender has written off as a loss; you still owe the debt, and it may be sold to a collector.
- **ChexSystems:** A consumer reporting agency many banks check before opening a checking account; offers a free security freeze.
- **Click-to-cancel rule:** An FTC rule requiring easy subscription cancellation; vacated by a federal appeals court in July 2025, with new FTC rulemaking started in 2026.
- **Collection account:** A debt that's been sent or sold to a collection agency.
- **Copilot Money:** A paid budgeting and tracking app.
- **Cost basis:** What you paid for an asset (like a home or stock), used to figure taxable gain when you sell.
- **CP14, CP2000, CP59:** IRS notice numbers: a balance due (CP14), a proposed change because reported income doesn't match your return (CP2000), and no return on file for a year (CP59).
- **Credit freeze (security freeze):** A free block on access to your credit report for new credit; you lift it when you apply.
- **Credit Karma:** A free credit-score and finance site, owned by Intuit, where Mint users were directed when Mint closed.
- **Credit monitoring:** A service that alerts you to changes on your credit reports.
- **Credit report:** A record of your credit accounts and payment history kept by a credit bureau.
- **Credit score:** A number summarizing a credit report's risk; not included in free reports.
- **Credit utilization:** The share of your available credit card limits you're using; affects scores.
- **Cross-cut shredder:** A shredder that cuts paper into small pieces rather than strips.
- **CSV (Comma-Separated Values):** A plain-text table format most banks offer for downloading transactions.

### D

- **Debt buyer:** A company that buys old debts, often cheaply, and tries to collect them.
- **Debt management plan:** A repayment plan arranged by a nonprofit credit counselor, often with reduced interest rates.
- **Debt settlement:** Negotiating to pay less than the full balance; for-profit programs carry fees and big risks.
- **Default judgment:** A court ruling against you because you didn't respond to a lawsuit.
- **Device encryption:** Built-in scrambling of a phone's or computer's storage so a lost device doesn't expose your files.
- **Direct File:** The IRS's own free online filing tool, not offered for the 2026 filing season.
- **Direct rollover:** Moving retirement money straight from one plan or IRA to another without a check made out to you.
- **Double-entry bookkeeping:** Recording every transaction as equal and opposite changes to at least two accounts, so the books balance.
- **Durable power of attorney:** A legal document letting someone you choose handle your finances if you can't.

### E

- **Emergency fund:** Savings set aside for unexpected expenses or income loss.
- **Empower Personal Dashboard:** A free net-worth and investment tracking tool (formerly Personal Capital).
- **Equifax, Experian, TransUnion:** The three nationwide credit bureaus.
- **Equity (accounting):** In plain-text accounting, the account that balances opening balances; in general, what you own minus what you owe.
- **Estimated tax payments:** Quarterly payments toward income and self-employment tax when not enough is withheld.
- **Extended fraud alert:** A seven-year fraud alert available to identity theft victims with an Identity Theft Report.

### F

- **Fair Credit Billing Act:** Federal law giving you the right to dispute billing errors on credit cards.
- **Fava:** A web interface for Beancount files.
- **FCRA (Fair Credit Reporting Act):** Federal law governing credit reports, including your right to dispute errors.
- **FDCPA (Fair Debt Collection Practices Act):** Federal law limiting how third-party debt collectors can act.
- **FDIC (Federal Deposit Insurance Corporation):** Insures deposits at member banks, generally up to \$250,000 per depositor, per bank, per ownership category.
- **FDIC BankFind:** The FDIC's free tool for confirming that a bank is FDIC-insured.
- **FileVault:** macOS's built-in disk encryption.
- **Fires list:** This guide's name for your short list of urgent money problems, each with a next action and date.
- **Form 1040-ES:** The IRS form and worksheet for estimated taxes.
- **Form 8822:** The IRS form to change your address.
- **Form 14039:** The IRS identity theft affidavit.
- **Fraud alert:** A free note on your credit report asking lenders to verify your identity; lasts one year.
- **Free File / Free File Fillable Forms:** IRS programs for filing a federal return free online; guided software has an income limit set each year.
- **FTC (Federal Trade Commission):** The federal agency that handles fraud, identity theft and many consumer-protection rules.
- **Furnisher:** A company that reports information about you to credit bureaus.

### G

- **Garnishment:** A court-ordered deduction from your wages or bank account to pay a debt.
- **Git:** Version-control software; useful for tracking changes to plain-text accounting files.
- **Google Inactive Account Manager:** A Google setting that decides what happens to your account after a period of inactivity.

### H

- **Hard inquiry:** A credit check from an application for credit; one you didn't make is a red flag.
- **Hardship plan:** A creditor's temporary arrangement (lower payment, lower rate, deferred payments) for customers in difficulty.
- **Health care directive:** A legal document stating your medical wishes and who can make medical decisions for you.
- **hledger:** Free, open-source plain-text accounting software with CSV import rules and reports.
- **Homebrew:** A package manager for macOS (and Linux) used in this guide to install hledger.
- **HSA / FSA (Health Savings Account / Flexible Spending Account):** Tax-advantaged accounts for medical costs.
- **Hub account:** The checking account where income lands and everyday spending happens.
- **HUD (Department of Housing and Urban Development):** The federal housing agency; approves housing counseling agencies.

### I

- **ID.me, Login.gov:** Identity-verification sign-in services used by the IRS and other federal agencies.
- **Identity Theft Report:** The official FTC report created at IdentityTheft.gov that gives victims specific rights.
- **IdentityTheft.gov:** The FTC's site for reporting identity theft and getting a recovery plan.
- **Innovis:** A smaller, fourth nationwide credit bureau that offers free freezes.
- **Installment agreement:** An IRS long-term monthly payment plan.
- **IP PIN (Identity Protection PIN):** A six-digit number, new each year, that the IRS requires on returns filed with your SSN or ITIN.
- **IRA (Individual Retirement Arrangement):** A retirement account you open yourself.
- **IRS Direct Pay:** A free IRS service for paying taxes from a bank account.
- **IRS Online Account:** The IRS's website account for balances, payments, transcripts, notices and IP PINs.
- **ITIN (Individual Taxpayer Identification Number):** A tax ID for people who aren't eligible for an SSN.

### J

- **Joint account:** An account owned by two or more people; each is generally responsible for the whole balance of a joint debt.

### L

- **LawHelp.org:** A directory of free legal aid organizations by state.
- **Ledger:** The original command-line plain-text accounting program that inspired hledger and Beancount.
- **Legacy contact:** A person you choose to manage or access an online account after your death.
- **Legal aid:** Free civil legal help for people with low to moderate income.
- **LIHEAP (Low Income Home Energy Assistance Program):** A federally funded program, run by states, that helps with heating and cooling bills.
- **Low Income Taxpayer Clinic:** An independent clinic that helps eligible people with IRS disputes.

### M

- **Mint:** Intuit's free budgeting app, shut down in March 2024.
- **MissingMoney.com:** A free multi-state unclaimed property search endorsed by NAUPA.
- **Mixed file:** A credit report that wrongly includes another person's information, often someone with a similar name.
- **Monarch Money:** A paid budgeting and tracking app.
- **Monthly close:** A monthly routine to reconcile balances, categorize spending and look ahead.
- **my Social Security:** The Social Security Administration's online account for your earnings record and benefit estimates.

### N

- **NAUPA (National Association of Unclaimed Property Administrators):** The association of state unclaimed property programs; runs unclaimed.org.
- **NCTUE (National Consumer Telecom & Utilities Exchange):** A reporting exchange for utility, phone and pay-TV accounts; offers freezes.
- **NCUA (National Credit Union Administration):** Insures deposits at federal credit unions and most state-chartered ones, generally up to \$250,000 per member, per credit union, per ownership category.
- **Net worth:** What you own minus what you owe.
- **NFCC (National Foundation for Credit Counseling):** A network of nonprofit credit counseling agencies.

### O

- **Offer in compromise:** An IRS agreement to settle a tax debt for less than the full amount in specific situations.
- **Open banking (Section 1033 rule):** The CFPB's personal financial data rights rule on sharing bank data with apps; under reconsideration in 2025–2026.
- **Overdraft:** Spending more than an account holds; banks may cover it and charge a fee.

### P

- **Passkey:** A phishing-resistant replacement for passwords that uses cryptographic keys stored on your devices or password manager.
- **Password manager:** An app that creates, stores and fills unique passwords for every account.
- **Payable-on-death (POD) / Transfer-on-death (TOD):** Beneficiary designations on bank (POD) and investment (TOD) accounts.
- **Payment apps (PayPal, Venmo, Cash App):** Apps for sending money between people and businesses; some hold balances and may issue 1099-K forms.
- **Period of limitations:** The time the IRS has to assess more tax (and you have to claim a refund); drives record-retention rules.
- **Phishing:** Fake messages or sites designed to steal passwords, codes or money.
- **Plain-text accounting:** Keeping financial records in ordinary text files processed by tools like hledger and Beancount.
- **Port-out PIN:** A mobile carrier PIN required to move your number to another carrier; helps stop SIM swaps.
- **Probate:** The court process for settling a deceased person's estate.
- **Python:** A popular programming language; used in §27 for the CSV script.

### Q

- **Quicken / Quicken Simplifi:** Long-running personal finance software and its newer subscription app.

### R

- **Regulation F:** The CFPB's rule implementing the FDCPA, in effect since November 2021.
- **ReportFraud.ftc.gov:** The FTC's site for reporting scams and bad business practices.
- **Retention department:** The part of a company's customer service authorized to offer deals to customers who want to cancel.
- **Retirement Savings Lost and Found:** The Department of Labor's database for finding old retirement plans, at lostandfound.dol.gov.
- **Return transcript:** An IRS summary of a filed return, for the current and three prior years.
- **Rocket Money:** An app for subscription tracking, cancellation help, budgeting and bill negotiation.
- **ROSCA (Restore Online Shoppers' Confidence Act):** Federal law requiring clear terms, consent and simple cancellation for online automatic renewals.

### S

- **Safe harbor (estimated tax):** Paying enough during the year (generally 90% of this year's tax or 100%/110% of last year's) to avoid an underpayment penalty.
- **SECURE 2.0 Act:** A 2022 federal retirement law; among other things, it created the Retirement Savings Lost and Found.
- **Security key:** A small hardware device used as a phishing-resistant second factor.
- **Self-employment tax:** Social Security and Medicare tax paid by self-employed people.
- **Short-term payment plan:** An IRS plan to pay in full within 180 days.
- **SIM swap:** A scam where a criminal moves your phone number to their device to receive your text codes.
- **Sinking fund:** Money saved monthly for a predictable irregular expense.
- **Soft inquiry:** A credit check that doesn't affect your score (your own checks, prescreened offers).
- **Spreadsheet apps (Google Sheets, Microsoft Excel, Apple Numbers, LibreOffice Calc):** Programs for tables and formulas; any of them can hold the account register and tracking sheet.
- **SSN (Social Security number):** Your nine-digit federal identification number; protect it like a password.
- **Statement balance:** What you owed on a credit card when the statement closed; paying it in full by the due date generally avoids interest on purchases.
- **Statute of limitations (debt):** The state-law time limit for suing to collect a debt.
- **StudentAid.gov:** The federal site listing your federal student loans and servicers.
- **Subscription finder:** A report (like the §27 script) that flags charges repeating month after month.
- **SUMIFS:** A spreadsheet function that adds up values matching several conditions, such as a category and a month.

### T

- **Taxpayer Advocate Service:** An independent office within the IRS that helps people with IRS problems not resolved through normal channels.
- **TCE (Tax Counseling for the Elderly):** IRS-sponsored free tax help focused on people 60 and older.
- **Tiller:** A paid service that feeds bank transactions into your own Google Sheets or Excel spreadsheet.
- **Time-barred debt:** A debt past the statute of limitations; collectors can't sue or threaten to sue on it.
- **Tradeline:** An individual account listed on your credit report.
- **TreasuryDirect:** The U.S. Treasury's site for buying and managing savings bonds and Treasury securities.
- **Treasury Hunt:** A former Treasury search tool for matured savings bonds, retired in September 2025.
- **Two-factor authentication (2FA):** Signing in with a second proof (code, key, passkey) besides a password.

### U

- **Unclaimed property:** Money from dormant accounts, uncashed checks, deposits and more, held by states for the owner.
- **USPS change of address:** The Postal Service's mail forwarding request when you move.
- **uv:** A fast Python package and project tool; `uv run --with` runs a tool without installing it permanently.

### V

- **Validation notice:** The required notice from a debt collector describing the debt and your dispute rights.
- **Verification:** A collector's response to your dispute showing the debt is valid.
- **Virtual card number:** A substitute card number some issuers offer for online purchases and trials.
- **VITA (Volunteer Income Tax Assistance):** IRS-sponsored free tax preparation, generally for people with moderate income.

### W

- **W-2:** The form employers send showing your wages and taxes withheld.
- **W-4:** The form you give your employer to set tax withholding.
- **Wage and income transcript:** An IRS record of the W-2s, 1099s and other forms reported under your SSN.
- **Will:** A legal document saying who receives your property and who cares for minor children.

### Y

- **YNAB (You Need A Budget):** A paid zero-based budgeting app.

### Z

- **Zombie debt:** An old, often resold debt that resurfaces, sometimes time-barred, paid or not yours.

---

## Appendix C: Where to Learn More

### Books

- ***Getting Things Done*** by David Allen (Penguin). The classic on inboxes, next actions and weekly reviews; the money inbox and weekly check in this guide borrow its spirit.
- ***Atomic Habits*** by James Clear (Avery). Why small, scheduled routines beat willpower, with practical ways to make habits stick.
- ***I Will Teach You to Be Rich*** by Ramit Sethi (Workman). Strong on automating your accounts and negotiating fees; a good bridge to the Personal Finance guide.
- ***The Index Card*** by Helaine Olen and Harold Pollack (Portfolio). Short, sensible money rules that fit on one card.
- ***The Psychology of Money*** by Morgan Housel (Harriman House). Why behavior beats cleverness with money; good for the shame-free mindset.
- ***Your Money or Your Life*** by Vicki Robin and Joe Dominguez (Penguin). The original "track every dollar and ask if it was worth it" book.
- ***Plain Text Accounting* (the website, below) and the hledger and Beancount manuals** are better than any print book for the engineer's path.

### Official Sources (Free, No Sales Pitch)

- **consumerfinance.gov**: Ask CFPB answers, sample debt collection letters, complaint portal, and the "Your Money, Your Goals" toolkit of worksheets.
- **consumer.ftc.gov** and **IdentityTheft.gov**: scams, subscriptions, credit freezes and identity theft recovery.
- **IRS.gov**: your Online Account, "Understanding your IRS notice or letter," Publication 552 (Recordkeeping for Individuals), Publication 505 (Tax Withholding and Estimated Tax), Publication 334 (Tax Guide for Small Business), Free File and the VITA/TCE locator.
- **taxpayeradvocate.irs.gov**: plain-language tax tips and help when IRS problems get stuck.
- **AnnualCreditReport.com**: your free credit reports.
- **unclaimed.org** and **lostandfound.dol.gov**: lost money and lost retirement plans.
- **StudentAid.gov**: every federal student loan you have.
- **FDIC BankFind** and the **NCUA credit union locator**: confirm an institution is insured.
- **MyMoney.gov**: the federal government's financial education hub.

### Help Lines and Directories

- **nfcc.org**: find a nonprofit credit counselor.
- **HUD housing counselor search** at hud.gov: rent, mortgage and foreclosure help.
- **LawHelp.org**: free legal aid by state.
- **211.org**: local help with bills, food and housing.

### Tools and Their Documentation

- **hledger.org**: the hledger manual, CSV import rules and tutorials.
- **plaintextaccounting.org**: a community hub comparing hledger, Beancount, Ledger and their importers.
- **Beancount documentation** (on the project's GitHub and docs site) and **Fava** for the web interface.
- **Python's `csv` module documentation** at docs.python.org: everything the §27 script uses.

### Communities

- **r/personalfinance** on Reddit: a large, generally careful community with a useful wiki for "where do I start" questions.
- **Bogleheads.org forum**: thoughtful, low-drama discussion, mostly about investing, with a helpful wiki.
- **r/plaintextaccounting** on Reddit: questions about hledger, Beancount and importers.

### Video

- **Two Cents** (PBS Digital Studios on YouTube): short, friendly explainers on money basics and money psychology.
- **The Financial Diet** (YouTube): approachable videos about real-life money habits and organization.

### Hands-On Practice

- **Your own 30-day plan** (Appendix A): the best practice is your actual money, one session at a time.
- **Become a VITA volunteer**: the IRS trains volunteers each fall through its free Link & Learn Taxes courses, and preparing other people's returns is the fastest way to understand your own.
- **The sample data in this guide's repository**: run `code/make_sample_data.py`, the script and the hledger rules, then break them on purpose and fix them.

### Sibling Guides in the Pro Enough Series

- **The "Pro Enough" Guide to Personal Finance & Wealth Building**: budgeting methods, credit, debt payoff, taxes, retirement and investing: the "what next" after this guide.
- **The "Pro Enough" Guide to Spreadsheets**: building the tracking sheet, `SUMIFS`, tables and charts.
- **The "Pro Enough" Cybersecurity Primer**: password managers, phishing and account security in depth.
- **The "Pro Enough" First-Time Home Buyer's Guide**: the documents a lender wants, and how this system makes buying a home easier.
- **The "Pro Enough" Guide to Emergency Preparedness**: the grab-and-go document kit and insurance documentation for disasters.
- **The "Pro Enough" Guide to Git & GitHub**: versioning your plain-text journal.
