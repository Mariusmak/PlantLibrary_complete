# FINDING — the hygiene checker reads two digits in a decision id (2026-12-31)

Written for: the operator's own session on the Repo Hygiene Template Kit. No session changes the Kit from here (`CLAUDE.md`, session
rule 9). Source: `F-SC1-P05-03`, then `F-SUP-12-27`; read at Kit `0.4.0` in step `SUP-13`.

- **What:** `_ENTRY_HEADING` in `repo_hygiene_check.py` (:164) takes `### D-YYYY-MM-DD-nn — <title>` with `nn` of two digits only. An
  entry with three digits is a `record` violation, "entry heading is not `### D-YYYY-MM-DD-nn — <title>`".
- **When it matters:** decision files of the packages and the entries of the seven `hygiene/HYGIENE_DECISIONS.md` share one sequence a day.
  On 2026-12-25 it went to 235, on 2026-12-30 to 164.
- **How this repository lives with it:** a decision file goes on with three digits; an entry takes a free number below 100 of its day
  (`CLAUDE.md`, session rule 7). The fullest day so far, 2026-12-25, still has 19 free ones.
- **What the Kit would change:** `\d{2,3}` in that one expression, the words "two digits" in the head of the record's template, and a test
  with an entry `-100`. An entry of today stays valid.
- **State:** open.
