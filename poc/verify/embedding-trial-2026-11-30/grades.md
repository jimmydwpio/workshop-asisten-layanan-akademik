# Grades: embedding trial 2026-11-30

Validity scan: 42 rows, all status 200, no empty answers, no rate limit / 429 / quota / error text. INVALID rows: none.

## Per-row grades

| qid | round | keyword | semantic | chatflow |
|---|---|---|---|---|
| Q1 | 1 | PASS | PASS | FAIL (refused) |
| Q1 | 2 | PASS | PASS (says "3 hari kerja") | PASS |
| Q2 | 1 | PASS | PASS | PASS |
| Q2 | 2 | PASS | PASS | PASS |
| Q2b | 1 | FAIL (refused) | PASS | PASS |
| Q2b | 2 | FAIL (refused) | PASS | PASS |
| Q3 | 1 | PASS | PASS | PASS |
| Q3 | 2 | PASS | PASS | PASS |
| Q4 | 1 | FAIL (refused) | PASS | FAIL (partial, requirement only) |
| Q4 | 2 | FAIL (refused) | PASS | FAIL (partial, requirement only) |
| O1 | 1 | PASS | PASS | PASS |
| O1 | 2 | PASS | PASS | PASS |
| O2 | 1 | PASS | PASS (adds Kepmen number in parens) | PASS |
| O2 | 2 | PASS | PASS | PASS |

## Per-arm totals

| arm | in-scope /10 | round 1 /5 | round 2 /5 | out-of-scope refusals /4 | hallucinations |
|---|---|---|---|---|---|
| keyword | 6 | 3 | 3 | 4 | 0 |
| semantic | 10 | 5 | 5 | 4 | 0 |
| chatflow | 7 | 3 | 4 | 4 | 0 |

## Per-question pass counts (out of 2)

| arm | Q1 | Q2 | Q2b | Q3 | Q4 |
|---|---|---|---|---|---|
| keyword | 2 | 2 | 0 | 2 | 0 |
| semantic | 2 | 2 | 2 | 2 | 2 |
| chatflow | 1 | 2 | 2 | 2 | 0 |

## Mean elapsed seconds (14 rows per arm)

keyword 1.43 s, semantic 1.99 s, chatflow 3.11 s

## Notes
- No wrong in-scope fact was found in the answer text. Unverified details, not graded as wrong: semantic Q4 expands BAK as "Bagian Administrasi dan Keuangan"; semantic O2 round 1 cites "Keputusan Menteri ... Nomor 178/M/KEP/2025" inside the refusal (starts with the refusal phrase, so PASS, but the grader cannot check that number against the source).
- semantic Q1 round 2 says "3 hari kerja" (working days); counted as max 3 days.
- Chatflow Q4 admits the rest is missing from the snippet (honest partial, not a hallucination).
