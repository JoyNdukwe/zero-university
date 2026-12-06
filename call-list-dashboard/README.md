# Call List Dashboard (Q3 2026)

A small web page where a sales rep types any account ID, or picks a workspace by name, and sees its rank (out of 1,200), call score (0-100), call priority band and the one-line reason. Built for Daniel Okafor's reps for the 15 December 2026 demo.

## Screenshot: a paying account

Design Studio (ACC-10264): rank 1 of 1,200, score 100, P1 Call now, flagged PAYING · Business.

![Paying account on the dashboard](screenshot.png)

## Work queue (opens first)

The page opens on **Work queue**: the accounts a rep should actually call, in rank order, numbered Call #1, #2, and so on. It keeps P1 Call now and P2 Email, then call, and hides:

- accounts that already pay (`converted_to_paid` = TRUE), so no rep pitches a current customer
- Do not contact accounts
- school and personal-email accounts
- P3/P4 accounts, which go to automated nurture

The line above the table counts what was hidden, so the numbers always add up to 1,200. Today that is 30 accounts to call.

![Work queue on the dashboard](screenshot-work-queue.png)

## How to open it

Double-click `index.html`. It opens in your browser. No install, no server, no internet needed.

## Where the numbers come from

Nothing on the page is typed in by hand.

- `data/ranked_call_list_q3_2026.csv` is the stage 3 ranked call list (the same rows as the Google Sheet). Rank, score, band and reason all come from here.
- `data/q3_workspaces_scored.csv` is the original Q3 file. The page reads only `converted_to_paid`, `converted_plan` and `student_signups` from it, to flag the 60 paying accounts and show school sign-ups.
- `build_data.py` wraps both CSVs, unchanged, into `data.js`, which the page loads. If the call list changes, replace the CSV and run `python build_data.py`.

When it loads, the page checks every row and says at the top how many accounts it read, how many already pay, and whether any score or reason is blank.

## What it does (the 10 rep lookups)

| # | Rep types or clicks | What the page does |
|---|---|---|
| 1-3 | `ACC-10001`, `ACC-10587`, `ACC-11200` | Shows rank of 1,200, score, band and reason. Works down to the last ID. |
| 4 | ` ACC-10342` (leading space) | Spaces are ignored. Same answer as `ACC-10342`. |
| 5 | `acc-10918` (lower case) | Case is ignored. Same answer as `ACC-10918`. |
| 6 | `ACC-11347` | Plain message: not in this list, no score yet, do not guess one. |
| 7 | Picks from the "Pick by workspace name" dropdown | Same card as typing the ID. Names repeat, so each option also shows the ID. |
| 8 | "Highest school account" button | Opens the top-ranked `university` / `k12_school` account (rank 615) with its student sign-ups. |
| 9 | "P1 Call now" button | Only P1 accounts, sorted from rank 1 down, each with score and reason. |
| 10 | Picks a paying account | Purple "Already a paying customer" banner plus a PAYING tag. |
| Extra | Opens the page | Work queue: who to call next, with paying and Do not contact accounts hidden. |

## Bands

The page shows the bands exactly as the Sheet has them: P1 Call now (70+), P2 Email, then call (40-69), P3 Nurture (15-39), P4 Not ready (0-14), plus Do not contact, Education and Personal email. The demo doc lists Call now as 80-100. We kept the Sheet bands so every answer matches the Sheet row. The only account this changes is ACC-10318 (score 74), which is P1 here.

## The main prompt

See [PROMPT.md](PROMPT.md).
