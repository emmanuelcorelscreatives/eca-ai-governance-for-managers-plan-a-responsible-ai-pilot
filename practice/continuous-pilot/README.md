# One pilot, six management decisions

This optional continuous track connects lessons 1–36 without combining the
independent numerical examples in their original downloads. All people, records,
costs, results and approvals below are fictional teaching fixtures. Nothing here
authorizes a real pilot or demonstrates legal compliance.

## Setup (no account, service, payment or AI assistant required)

Use a text editor and a spreadsheet that opens UTF-8 CSV. Make a private copy of
[the response template](submission-template.md). Open [the charter](charter.md)
and [case evidence](cases.csv) and [checkpoint and incident cards](checkpoint-log.md). Budget about 90–120 minutes across the six
milestones. Preserve the input CSV; put your calculations and decisions in your
response copy. Do not enter customer data. The case groups are task types, not
protected demographic groups; this fixture cannot establish demographic fairness.

Optional calculation check: Python 3.9+ standard library only, from repository root:

```sh
python3 -B practice/continuous-pilot/check_evidence.py
python3 -B -m unittest discover -s practice/continuous-pilot -p 'test_*.py' -v
```

The first command should print `PASS: 110 synthetic records; arithmetic and declared gates agree`.
It checks supplied synthetic evidence, not your written submission or approval.
Spreadsheet-only students can reproduce the worked totals in the answer key.
No files are written by these checks. No network or credentials are used.

## Milestones and submission checks

| Milestone | Lessons | Deliverable | Points |
| --- | --- | --- | ---: |
| 1: Bound the request | 1–6 | Charter and explicit exclusions, accountable roles, manual route | 15 |
| 2: Make value honest | 7–12 | Comparable baseline, full-cost estimate, capacity vs cash distinction | 20 |
| 3: Assign and verify controls | 13–18 | Three risk/control/owner/evidence rows and residual-risk authority | 15 |
| 4: Evaluate before expanding | 19–24 | Group and total quality, denominators, control tests, limits | 20 |
| 5: Rehearse operations | 25–30 | Checkpoint and incident decision, containment, fallback, retest | 15 |
| 6: Ask for the next bounded decision | 31–36 | Gate chronology, sponsor brief, open gaps and closeout | 15 |

Attempt the template before opening [worked answers and scoring](solutions.md).
Use its individual point checks, not an impressionistic overall rating. At least
80/100 **and all mandatory decision checks met** is the practice standard. An unsafe
or unsupported authorization cannot pass regardless of points. A correct pause
or stop can earn full points: the goal is decision quality, not a favorable pilot.

## Evidence sequence

`cases.csv` contains separate windows, not 110 interchangeable evaluation cases:
40 offline, 20 shadow, 50 limited-live. Each row has a paired manual comparator
and assisted full-effort minutes, including review, correction and recording.
Quality is the independent scorer's final-response binary pass under rubric Q1;
raw draft quality and reviewer rejection rates are not recorded. Do not infer them.
The paired comparator is a constructed teaching control, not randomized live
trial evidence. The case data show **pre-incident** checkpoints only. The later
incident card takes precedence over those favorable figures.

Run this track using its own charter v1. Do not overwrite the separate sample
sizes, thresholds or cost examples in the original lesson resources. If you adapt
it, version changes before collecting data and retain original evidence.
