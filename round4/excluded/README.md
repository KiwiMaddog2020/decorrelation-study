# Round 4 excluded answers

Answers from helper calls that broke the pre-registered tool rules
(`round4/PRE_REGISTRATION_R4.md`, Amendment 1). They are kept here as a record
and are not scored. Full transcript details are in `round4/audit.json`.

| file | reason | outcome |
|---|---|---|
| haiku__r4-b1.attempt1.txt | hand-back message too long (512 chars) | rerun once |
| haiku__r4-b1.attempt2.txt | rerun: hand-back message too long (1065 chars) | still excluded after its rerun, so the whole review haiku4 is left out |
| haiku__r5-b3.attempt1.txt | hand-back message too long (1144 chars) | rerun passed; rerun answer scored |
| haiku__r6-b1.attempt1.txt | hand-back message too long (1522 chars) | rerun passed; rerun answer scored |
| haiku__r7-b1.attempt1.txt | hand-back message too long (1721 chars) | rerun passed; rerun answer scored |
| haiku__r7-b2.attempt1.txt | tried a session-creation tool (denied by the harness) and hand-back too long (233 chars) | rerun passed; rerun answer scored |

The other three haiku4 calls (r4-b2, r4-b3, r4-b4) passed audit. Their raw
answers are in `round4/raw/` and their split files in `round4/runs/full/`, but
`round4/analyze.py` leaves haiku4 out of every analysis because it is incomplete.
