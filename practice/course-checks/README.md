# Original-lesson result checks — offline only

These checks support the independent original lesson examples. They do **not**
merge them with Harbor Support or prove a live pilot succeeded. A text editor
and spreadsheet are enough; optional Python 3.9+ checks require standard library
only, no installation, network, account, customer records or cloud access.

From repository root:

```sh
python3 -B practice/course-checks/check_materials.py
python3 -B -m unittest discover -s practice/course-checks -p 'test_*.py' -v
python3 -B practice/continuous-pilot/check_evidence.py
python3 -B -m unittest discover -s practice/continuous-pilot -p 'test_*.py' -v
```

The first script prints results and a final PASS only if supplied example values
and guarded-record cases reconcile. This is an arithmetic/reference check, not a
native spreadsheet runtime or automated grading of a learner's proposal.

## Spreadsheet setup and expected results

Use a local spreadsheet in a private exercise folder. Currency values are numeric;
format them, do not type text `$75` into a numeric input. Dates must be real
spreadsheet date/time serials in the same zone, not strings. Some locales need
semicolons instead of commas. Before adapting a workbook, test actual formulas
in that workbook. The Python record checks emulate the intended guards; they do
not execute a spreadsheet engine. A blank means investigate, never silently drop.

- **L7 baseline:** Copy the amended L/M formulas from the lesson. With eligibility
  Yes, received serial 45000, sent45000+30/1440, and phase minutes2,10,3,0,1,
  active=16 and elapsed=30. Clear one phase: active blank, not a partial16.
  Enter measured0 for all five phases: active0. Negative phase, missing timestamp
  or finish before receipt: corresponding result blank. Rounded serial arithmetic
  may have normal floating-point tolerances; do not misreport a negative duration.
- **L10 cost table:** Import [lesson10-costs.tsv](lesson10-costs.tsv) with tab
  separator into A1:J14. This copy deliberately has **no row-number column**.
  Check C2=12, E2=75, F2=1, J2=Staff time. Formula G2=C2*E2*F2 then fill down.
  G15 total5388.50; new spend406; staff time4982.50; correction-share40% gives
  12.8hours, cost768, revised total5676.50. All fictional estimates.
- **L11 value:** Five scenarios yield theoretical hours15,10,5,7.5,15;
  usable15,10,5,7.5,9; capacity values450,300,150,225,270;
  net estimates−270,−420,−570,−495,−450. Documented cash saving remains0.
- **L12 business case:** Baseline means12draft+4review+2rework=18minutes;
  first-review pass36/40=90%; extrapolated effort200*18/60=60hours.
  Cost range1480–2230 vs cap2500 leaves1020–270. Theoretical capacity hours
  low/central/high=3.3333/10/16.6667; usable=0/5/12.5 at0/50/75%.
  Forecasts are not the observed40-case baseline and are not cash savings.
- **L20 rubric:** Acceptance is total>=7/8 with source support, correctness and
  uncertainty all nonzero. Scores2,1,2,2 pass;2,2,0,2 fail;2,2,2,blank is
  unscored, not6/8. Preserve independent originals and adjudications.
- **L21 workflow:** Five full-effort phases2,3,0,0,1 give6; unknown/negative
  phase gives blank. Draft seconds alone never substitute for these minutes.
- **L22 segments:** For C:I=10,8,6,7,2,9,45 expect75%,28.5714%,5minutes.
  Unknown numerator remains blank; explicit numeric0 with a positive valid
  denominator yields0. Negative/fractional counts and passes>scored are invalid.
- **L24 rehearsal:** Parse the six supplied rows: manual score2=5/6; assisted4/6;
  totals53/50minutes; ratio94.3396%; one critical draft, zero critical released.
  Segment score2: routine3/3 vs3/3, complex1/2 vs0/2, out-of-scope1/1 vs1/1.
  This is incomplete against the60-case gate and already contains a critical
  draft. Do not call it a successful evaluation; containment and investigation
  may be needed independently of an inconclusive aggregate evidence decision.
- **L35 proposal score:** Weights25/25/25/20/5%, ratings3/3/3/3/4 produce76.25%.
  An unresolved stop-authority or other mandatory blocker still blocks readiness.

## Original example boundaries

L19 targets60eligible+12separate challenges; L20 illustrates57/60 acceptance under
its four-criterion rubric; L24 illustrates54/60 under a different0–2 rubric and
includes8out-of-scope cases in its declared60 denominator. Do not combine them.
L31 uses20new shadow and50reviewed live stage minima; L32 illustrates40scored
final cases. Each adapted proposal must have one authoritative, predeclared design.
A threshold, role name or forecast from one example cannot silently amend another.

## Material readiness self-check

Keep every exercise fictional/offline unless your organization separately grants
real authority. Complete open owners, permissions, access, retention and contacts
from evidence, not placeholders. Preserve source versions, original reviewer
scores, negative tests and unknowns. Test fallback and independent review before
real use; a document, calendar or passing rubric score never authorizes a stage.
See [the fullcourse practice map](../../MATERIAL-READINESS.md) for all36lessons.

The optional Python effort/timestamp reference functions reject boolean values and non-finite numeric sentinels (`NaN`, positive or negative infinity) as unknown/invalid, returning `None` rather than a measured duration. Preserve the input problem for investigation; do not include it in an average as zero. This is a Python input-validation rule, not a claim about native spreadsheet special-value handling.
