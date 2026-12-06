# Main prompt used with Claude Code

> Build a single-page call list dashboard (plain HTML and JavaScript, opens by double-clicking, no server) for sales reps.
>
> Data: read every value from `ranked_call_list_q3_2026.csv` (our stage 3 ranked call list, 1,200 accounts). Never type a number in by hand. Use the Q3 workspaces file only for `converted_to_paid` (to flag paying accounts) and `student_signups`.
>
> The page must pass these 10 rep lookups from Daniel's doc:
> 1-3. Typing an ID (ACC-10001, ACC-10587, ACC-11200) shows rank out of 1,200, score 0-100, call priority band and the one-line reason.
> 4-5. Trim spaces and ignore case, so " ACC-10342" and "acc-10918" work.
> 6. An unknown ID like ACC-11347 shows a plain "not in this list" message, never a crash or blank page.
> 7. A dropdown to pick an account by workspace name (names repeat, so show the ID too).
> 8. A way to show the highest-ranked university or k12_school account.
> 9. A filter to one band, sorted by rank.
> 10. A clear "already paying" sign on paying accounts.
>
> On load, check that no account has a blank score or reason and say so on the page. Show bands exactly as the call list has them.

## Follow-up prompt (work queue)

> Add a "Work queue" view and make it the default: only P1 and P2 accounts that do not already pay, sorted by rank, numbered Call #1, #2..., each with score, band and reason. Hide paying, Do not contact, school, personal email and P3/P4 accounts, and say above the table how many of each were hidden. Re-run all 10 lookups afterwards.

## Notes on the prompt

- **Why I named the 10 lookups in the prompt:** they are the test. Listing them up front meant the page was built to pass them, including the messy ones (stray space, lower case, unknown ID).
- **Why "never type a number in by hand":** the reps read the reason out on calls, so every value has to match the Sheet. The page reads the CSV directly and a script rebuilds it when the list changes.
- **One decision I made:** Daniel's doc says Call now is 80-100, but our list uses 70+. I kept the list's bands so the page always matches the Sheet. It is one account different (ACC-10318, score 74).
- **Why the work queue:** 43 of the 73 P1/P2 accounts already pay. Without hiding them, reps would spend their first calls pitching current customers. The queue leaves 30 real prospects.
- **What I checked:** I ran all 10 lookups. All matched their rows in the call list, the page reported 1,200 accounts, 60 paying, and no blank scores or reasons.
