# UK-39 gate exceptions

Verified exceptions, one per line, in the gate's format
`- check | file:line | evidence`. Both entries concern the SAME mechanism: the
v2 adjudication's frozen results object quotes, as the object under attack, the
old chronology event string that carried the withdrawn 59-births figure. The
quoted string is what attack A10 was testing and what attack A9 replaced with
the certified counts (88/74/68, minimum 68 under rule N-c); it is not a live
assertion of the paper. Editing `results/v2_results.json` to remove the quoted
text would falsify the certified run record, which is worse than the finding.
The live carriers of the 59 figure (code/07_attack_chronology.py,
code/08_table1.py, results/schema_chronology.json,
data/processed/table1_field_birthdays.csv, results/stage0.json, STAGE0.md) have
all been corrected or marked; these two lines are the frozen adjudication
record only.

- withdrawal | results/v2_results.json:112 | Line reads "event": "2018 reporting expansion: 59 fields born at a stroke (computed, DC cen..." inside A10.real.row_failures, which is A10's verbatim record of the chronology row it FAILED for having no quote and no document date; the row's figure was simultaneously superseded by A9 (n_new_min 68, winning rule N-c) and the regenerated results/schema_chronology.json now carries the certified counts. The string here is the attack's evidence of the defect, not an assertion of the claim.
- withdrawal | results/v2_results.json:253 | Line reads "hmda_lar|2018 reporting expansion: 59 fields born": "2018" inside A10.real.event_dates_parsed, where the old chronology event string serves as a dictionary KEY naming the row whose parsed date A10 recorded; same mechanism as the entry above, in the same frozen adjudication object.
