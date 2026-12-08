#!/usr/bin/env python3
"""Generate the SVG figures for The "Pro Enough" Guide to Getting Your Money Organized.

Run from the repo root:
    uv run --no-project --with matplotlib python figures/make_figures.py
All people, accounts and numbers are fictional (Jordan's numbers come from code/money_summary.py).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

OUT = Path(__file__).resolve().parent
BLUE, RED, GREEN, INK = "#2563eb", "#dc2626", "#16a34a", "#0f172a"
AMBER, MUTED, GRAY = "#d97706", "#475569", "#cbd5e1"
SOFT = {"blue": "#eff6ff", "red": "#fef2f2", "green": "#f0fdf4", "amber": "#fffbeb", "gray": "#f8fafc"}
plt.rcParams.update({
    "svg.fonttype": "none", "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 11,
    "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False,
})


def save(fig, name):
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", name)


def box(ax, x, y, w, h, text, edge=BLUE, face="blue", size=11, weight="normal", color=INK):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                linewidth=1.6, edgecolor=edge, facecolor=SOFT.get(face, face)))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size,
            weight=weight, color=color, linespacing=1.35)


def arrow(ax, x1, y1, x2, y2, color=INK):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.6, shrinkA=2, shrinkB=2))


# 1. The five layers --------------------------------------------------------
def fig_layers():
    fig, ax = plt.subplots(figsize=(6.8, 4.0))
    ax.set_xlim(0, 10); ax.set_ylim(0, 6.2); ax.axis("off")
    layers = [
        ("1  Inventory", "Know every account, debt, bill and login", BLUE, "blue"),
        ("2  Triage", "Put out the fires: shutoffs, collectors, the IRS", RED, "red"),
        ("3  Plumbing", "Hub account, bill account, savings, safe autopay", GREEN, "green"),
        ("4  Paper and locks", "One inbox, a filing scheme, freezes, 2FA", AMBER, "amber"),
        ("5  Rhythm", "Weekly check, monthly close, annual money day", INK, "gray"),
    ]
    for i, (title, desc, edge, face) in enumerate(layers):
        y = 0.2 + i * 1.18
        inset = i * 0.12
        box(ax, inset, y, 10 - 2 * inset, 1.0, "", edge, face)
        ax.text(0.85, y + 0.5, title, va="center", fontsize=12, weight="bold", color=edge)
        ax.text(3.6, y + 0.5, desc, va="center", ha="left", fontsize=10, color=INK)
    save(fig, "fig01_five_layers.svg")


# 2. Sorting fires by heat ----------------------------------------------------
def fig_heat():
    fig, ax = plt.subplots(figsize=(6.8, 4.4))
    ax.add_patch(Rectangle((0, 5), 5, 5, color=SOFT["red"], zorder=0))
    ax.add_patch(Rectangle((5, 5), 5, 5, color=SOFT["amber"], zorder=0))
    ax.add_patch(Rectangle((0, 0), 5, 5, color=SOFT["amber"], zorder=0))
    ax.add_patch(Rectangle((5, 0), 5, 5, color=SOFT["gray"], zorder=0))
    items = [
        (1.0, 9.3, "Court summons\n(answer deadline)", RED),
        (1.6, 8.3, "Shutoff or\neviction notice", RED),
        (2.6, 7.2, "Repossession\nwarning", RED),
        (3.3, 6.3, "IRS notice with\na response date", RED),
        (6.6, 7.4, "Collection letter\n(30-day dispute window)", AMBER),
        (8.2, 6.0, "Unfiled tax return", AMBER),
        (1.6, 3.4, "Bill due this week", AMBER),
        (3.4, 2.0, "Card past due\n< 30 days", AMBER),
        (7.4, 3.0, "Forgotten\nsubscriptions", MUTED),
        (8.0, 1.1, "Unclaimed property,\nold 401(k)", MUTED),
    ]
    for x, y, label, c in items:
        ax.plot(x, y, "o", color=c, ms=8, zorder=3)
        ax.text(x + 0.22, y, label, va="center", fontsize=9.2, color=INK, zorder=3)
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.set_xticks([0.4, 9.6]); ax.set_xticklabels(["Days", "Months"])
    ax.set_yticks([0.4, 9.6]); ax.set_yticklabels(["Annoying", "Loses home,\ncar, case"])
    ax.set_xlabel("How soon it bites")
    ax.set_ylabel("How bad if ignored")
    ax.text(0.15, 5.15, "DO TODAY", color=RED, weight="bold", fontsize=10)
    ax.text(5.15, 5.15, "THIS WEEK / MONTH", color=AMBER, weight="bold", fontsize=10)
    ax.text(0.15, 0.15, "THIS WEEK", color=AMBER, weight="bold", fontsize=10)
    ax.text(5.15, 0.15, "LATER / WHEN BUILT", color=MUTED, weight="bold", fontsize=10)
    save(fig, "fig02_fire_heat_map.svg")


# 3. Hub-and-spoke accounts ---------------------------------------------------
def fig_hub():
    fig, ax = plt.subplots(figsize=(6.8, 4.2))
    ax.set_xlim(0, 10); ax.set_ylim(0, 6.4); ax.axis("off")
    box(ax, 0.1, 2.7, 2.0, 1.0, "Paychecks\nand side income", GREEN, "green", 10)
    box(ax, 3.3, 2.5, 2.4, 1.4, "HUB\nchecking\n(everyday spending)", BLUE, "blue", 10.5, "bold")
    box(ax, 7.2, 4.8, 2.7, 1.2, "BILLS checking\nrent, utilities, loans\n(autopay lives here)", BLUE, "blue", 9.5)
    box(ax, 7.2, 2.6, 2.7, 1.2, "SAVINGS\nemergency fund +\nsinking funds", GREEN, "green", 9.5)
    box(ax, 7.2, 0.4, 2.7, 1.2, "CREDIT CARD\nautopay statement\nbalance in full", AMBER, "amber", 9.5)
    arrow(ax, 2.1, 3.2, 3.3, 3.2, GREEN)
    arrow(ax, 5.7, 3.6, 7.2, 5.3, BLUE)
    arrow(ax, 5.7, 3.2, 7.2, 3.2, GREEN)
    arrow(ax, 5.7, 2.8, 7.2, 1.0, AMBER)
    ax.text(6.0, 4.75, "fixed amount\neach payday", fontsize=8.8, color=MUTED, ha="center")
    ax.text(6.45, 3.4, "auto-transfer", fontsize=8.8, color=MUTED, ha="center")
    ax.text(6.2, 1.3, "pays card\nin full", fontsize=8.8, color=MUTED, ha="center")
    ax.text(3.2, 1.75, "Keep a buffer here\n(e.g. one week of spending)", fontsize=9, color=INK, ha="center",
            style="italic")
    save(fig, "fig03_hub_and_spoke.svg")


# 4. Bill calendar -----------------------------------------------------------
def fig_calendar():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.8, 3.9), sharex=True)
    bills = {2: ("Rent 1,325", 1325), 8: ("Power ~100", 100), 10: ("Phone 55", 55),
             19: ("Loan 212", 212), 21: ("Card ~1,500", 1500), 25: ("Insurance 118", 118)}
    for ax, title, moved in ((ax1, "Before: Jordan's due dates", False),
                             (ax2, "After: due dates moved to follow paydays", True)):
        ax.set_xlim(0.5, 31.5); ax.set_ylim(0, 1.6); ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        for day in (1, 15):
            ax.axvline(day, color=GREEN, lw=3, alpha=0.8)
            ax.text(day + 0.3, 1.42, "payday", color=GREEN, fontsize=9, weight="bold")
        for i, (day, (label, amt)) in enumerate(sorted(bills.items())):
            d = day
            if moved:
                d = {2: 2, 8: 5, 10: 5, 19: 17, 21: 17, 25: 20}[day]
            y = 0.25 + (i % 3) * 0.38
            ax.plot(d, y, "s", color=RED if amt > 300 else BLUE, ms=8)
            ax.text(d + 0.35, y, label, va="center", fontsize=8.8)
        ax.set_title(title, loc="left", fontsize=10.5, color=INK)
    ax2.set_xticks([1, 5, 10, 15, 20, 25, 30])
    ax2.set_xlabel("Day of the month")
    fig.tight_layout()
    save(fig, "fig04_bill_calendar.svg")


# 5. How long to keep it -----------------------------------------------------
def fig_retention():
    fig, ax = plt.subplots(figsize=(6.8, 3.9))
    rows = [
        ("Receipts for returns / warranties", 1, BLUE, "until the return or warranty window ends"),
        ("Monthly statements (no tax use)", 1, BLUE, "about a year, then shred"),
        ("Tax records: the usual case", 3, GREEN, "3 years after filing"),
        ("Employment tax records (if you employ)", 4, GREEN, "4 years"),
        ("Unreported income over 25%", 6, AMBER, "6 years"),
        ("Bad debt or worthless securities", 7, AMBER, "7 years"),
        ("Home and investment cost basis", 10, RED, "until sold + 3 years or more"),
        ("Birth certificate, deeds, wills", 10, RED, "keep for good"),
    ]
    for i, (label, yrs, c, note) in enumerate(rows):
        ax.barh(i, yrs, color=c, alpha=0.85, height=0.6)
        ax.text(min(yrs, 10) + 0.15, i, note, va="center", fontsize=9)
    ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows], fontsize=9.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 15.5); ax.set_xticks([0, 1, 3, 4, 6, 7, 10]); ax.set_xticklabels(
        ["0", "1", "3", "4", "6", "7", "10+"])
    ax.set_xlabel("Years to keep (IRS periods of limitation; general practice for the rest)")
    save(fig, "fig05_retention.svg")


# 6. Jordan's November spending (from code/money_summary.py output) ----------
def fig_spending():
    cats = [("Housing", 1325.00), ("Groceries", 309.09), ("Shopping", 268.04), ("Eating out", 228.42),
            ("Student loan", 212.00), ("Cash (ATM)", 180.00), ("Subscriptions", 167.82), ("Gas", 146.34),
            ("Insurance", 118.40), ("Utilities", 108.69), ("Phone", 55.00), ("Fees", 5.00)]
    fig, ax = plt.subplots(figsize=(6.8, 3.8))
    names = [c[0] for c in cats][::-1]; vals = [c[1] for c in cats][::-1]
    colors = [AMBER if n in ("Subscriptions", "Fees", "Cash (ATM)") else BLUE for n in names]
    ax.barh(names, vals, color=colors, height=0.65)
    for i, v in enumerate(vals):
        ax.text(v + 15, i, f"\\${v:,.0f}", va="center", fontsize=9)
    ax.set_xlim(0, 1550)
    ax.set_xlabel("Dollars, November 2026 (money in: \\$3,818; money out: \\$3,124)")
    save(fig, "fig06_jordan_november.svg")


# 7. Jordan before and after --------------------------------------------------
def fig_before_after():
    fig, axes = plt.subplots(1, 4, figsize=(6.8, 2.9))
    data = [("Accounts", 9, 7, ""), ("Subscriptions", 14, 6, ""),
            ("Subscriptions\n per month", 167.82, 82.97, "\\$"), ("Fees + interest\n per month (avg)", 32.63, 0, "\\$")]
    for ax, (title, before, after, unit) in zip(axes, data):
        ax.bar([0, 1], [before, after], color=[RED, GREEN], width=0.6)
        ax.set_xticks([0, 1]); ax.set_xticklabels(["Day 0", "Day 30"], fontsize=9)
        ax.set_yticks([]); ax.spines["left"].set_visible(False)
        ax.set_title(title, fontsize=9.5)
        top = max(before, after)
        for x, v in ((0, before), (1, after)):
            txt = f"{unit}{v:,.0f}" if unit else f"{v:g}"
            ax.text(x, v + top * 0.03, txt, ha="center", fontsize=9)
        ax.set_ylim(0, top * 1.2)
    fig.tight_layout()
    save(fig, "fig07_jordan_before_after.svg")


# 8. Where to freeze ---------------------------------------------------------
def fig_freezes():
    fig, ax = plt.subplots(figsize=(6.8, 3.4))
    ax.set_xlim(0, 10); ax.set_ylim(0, 5.6); ax.axis("off")
    box(ax, 3.6, 4.3, 2.8, 1.0, "You\n(one PIN or login each)", INK, "gray", 10, "bold")
    tiers = [("Equifax", "credit", BLUE, "blue"), ("Experian", "credit", BLUE, "blue"),
             ("TransUnion", "credit", BLUE, "blue"), ("Innovis", "credit", AMBER, "amber"),
             ("NCTUE", "utility,\nphone", AMBER, "amber"), ("ChexSystems", "bank\naccounts", GREEN, "green")]
    for i, (name, kind, edge, face) in enumerate(tiers):
        x = 0.1 + i * 1.65
        box(ax, x, 1.5, 1.5, 1.4, f"{name}\n({kind})", edge, face, 9, "bold" if edge == BLUE else "normal")
        arrow(ax, 5.0, 4.3, x + 0.75, 2.9, MUTED)
    ax.text(0.1, 0.9, "Blue: the big three credit bureaus (do these first).  Amber: lesser-known reports.",
            fontsize=9, color=INK)
    ax.text(0.1, 0.45, "Green: blocks new bank accounts in your name (lift it before you open one).",
            fontsize=9, color=INK)
    save(fig, "fig08_where_to_freeze.svg")


if __name__ == "__main__":
    fig_layers(); fig_heat(); fig_hub(); fig_calendar(); fig_retention()
    fig_spending(); fig_before_after(); fig_freezes()
