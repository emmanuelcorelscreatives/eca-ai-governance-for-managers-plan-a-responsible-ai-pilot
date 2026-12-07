# Segment reporting: unknown is not zero

The original worksheet used IFERROR(numerator/denominator, ""). A blank numerator
with a positive denominator can evaluate as zero; IFERROR does not detect this
because division succeeds. This could misreport missing outcomes as a measured
0% quality/rejection rate or zero minutes per case.

Use the corrected formulas in the lesson resource or copy them from
[segment-formulas.tsv](segment-formulas.tsv) to K2/L2/M2 in your own sheet.
Retain A:N and the meaning of C:I from the original worksheet. Copy down with
relative references; format K/L as percentages and M as minutes.

The guards require known numeric inputs, positive measured denominators,
nonnegative integer case counts, measured counts no greater than eligible cases,
and outcome counts no greater than measured counts. Total minutes can be
fractional but not negative. Unknown input, a zero denominator or an impossible
count yields blank. Investigate and report why it is blank; do not score it as a
zero or silently exclude the row. Explicitly entered zero outcomes with a valid
positive denominator correctly produce zero. An inapplicable draft-rejection row
for a manual workflow stays blank; note not applicable separately.

## Worked checks — synthetic, not pilot results

For C:I = `10,8,6,7,2,9,45`, expect quality75%, rejection2/7≈28.57%,
mean staff minutes5. If E/G/I are unknown, leave them blank: all three derived
cells must stay blank. With E/G/I explicitly0 and the same denominators, all
three derived cells are0. With I=4.5 and H=9, mean minutes is0.5. A scored count
larger than eligible cases, passes larger than scored cases, negative minutes or
fractional case count is invalid, not a result.

The formulas were evaluated with HyperFormula3.1.0 on13synthetic input rows,
39outputs total, including the missing/zero/invalid cases above. This does not
establish evidence completeness, fair segment definitions, comparability, pilot
quality or approval. Preview the actual formulas in your spreadsheet environment
before relying on them; some locales require semicolon separators. Keep the
source records and explain any correction rather than rewriting the history.
