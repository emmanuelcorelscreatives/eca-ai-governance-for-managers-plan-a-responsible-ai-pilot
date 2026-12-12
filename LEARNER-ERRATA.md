# Learner errata — unknown is not zero (lessons 7, 21, 22)

**Use these corrected worksheet instructions instead of the shorter formula
examples in existing lesson teaching.** The supplied current lesson cue/prompt
receipt still contains older formulas. This local erratum does **not** mean the
public downloads, video, audio or displayed formula pixels have been updated.
Until delivery is separately verified, compare your downloaded worksheet with the
exact formulas here. Pause a calculation if you cannot identify its version.

No sample below is customer evidence, an approval or an actual pilot result.
Do not delete incomplete records or improve an average by ignoring blanks. Blank
means missing/invalid/not yet established; explain it. Observed numeric zero means
that work or outcome was measured and found to be zero.

## Lesson 7 — baseline case log

The old SUM can add four known phase values while one is unknown. That is a
partial total, not valid completed-case effort. Use the following in L2/M2 and
copy down with relative references:

**L2**

```text
=IF(OR(C2<>"Yes",F2="",COUNT(G2:K2)<>5),"",IF(MIN(G2:K2)<0,"",SUM(G2:K2)))
```

**M2**

```text
=IF(COUNT(B2,F2)<>2,"",IF(F2<B2,"",ROUND((F2-B2)*1440,1)))
```

An eligible sent case needs all five numeric, nonnegative phase entries. Missing
phase → blank active total; five observed zeros →0. Eligibility No or unsent
case → blank active total. Elapsed time needs two numeric timestamps with finish
not before receipt. Active and elapsed records still require nonoverlapping phase
rules, the same time zone and source verification; formulas cannot establish these.

## Lesson 21 — matched workflow comparison

The old effort COUNT guard already protects missing phases; it was not the L7 partial-SUM defect. The successor additionally rejects negative phase minutes and reversed/non-numeric timestamps. Keep tool draft seconds separate.

**P2**

```text
=IF(COUNT(K2:O2)<>5,"",IF(MIN(K2:O2)<0,"",SUM(K2:O2)))
```

**T2**

```text
=IF(COUNT(I2,J2)<>2,"",IF(J2<I2,"",(J2-I2)*1440))
```

Keep all included cases visible until effort and independent quality evidence
are complete. A negative phase or finish before start is invalid, not fast work.
The formula guards do not determine matching, case eligibility or time-zone
consistency. Do not alter population definitions after seeing results.

## Lesson 22 — segment reporting

IFERROR alone does not detect an unknown numerator: a blank divided by a positive count can become a misleading0. Use known numeric inputs, valid whole case counts and a positive measured denominator. Outcomes cannot exceed measured cases; measured cases cannot exceed eligible cases. Minutes may be fractional, never negative.

**K2**

```text
=IF(COUNT(C2:E2)<>3,"",IF(AND(C2>=0,D2>0,E2>=0,MOD(C2,1)=0,MOD(D2,1)=0,MOD(E2,1)=0,D2<=C2,E2<=D2),E2/D2,""))
```

**L2**

```text
=IF(COUNT(C2,F2,G2)<>3,"",IF(AND(C2>=0,F2>0,G2>=0,MOD(C2,1)=0,MOD(F2,1)=0,MOD(G2,1)=0,F2<=C2,G2<=F2),G2/F2,""))
```

**M2**

```text
=IF(COUNT(C2,H2,I2)<>3,"",IF(AND(C2>=0,H2>0,I2>=0,MOD(C2,1)=0,MOD(H2,1)=0,H2<=C2,I2>=0),I2/H2,""))
```

Keep manual draft-rejection fields blank when no AI draft exists, with a separate
not-applicable explanation. Do not enter0 to imply reviewed drafts with no rejects.
A valid measured numerator0 returns0; unknown input remains blank for follow-up.
Positive denominator alone is insufficient. Retain exclusions and missingness
beside counts/rates, not hidden from the decision.

## Worked result checks and evidence limits

- L7: eligibilityYes, received45000, sent45000+30/1440, phases2/10/3/0/1 →
  active16 and elapsed30min. Clear the rework entry → active blank, not16.
- L21: phases2/3/0/0/1 →6min. Replace one with−1 or unknown →blank total;
  finish before start →blank elapsed result for investigation.
- L22: C:I=10,8,6,7,2,9,45 →75%,28.5714%,5min. Unknown E/G/I →blank
  respective results; measured E/G/I=0 with those valid denominators →0.

These expected values were checked in earlier bounded local evidence; no tests
were rerun for this erratum. Native spreadsheet UI/locale handling is not proven.
Use local spreadsheet numeric cells; some locales require semicolon separators.

See [calculation setup](practice/course-checks/README.md) and the corrected
worksheet in each lesson. Formulas are not pilot decision criteria or proof of
complete, representative evidence, demographic fairness, approval or safe release.
The Harbor synthetic track remains a separate example; its data and rubric do
not amend these lesson populations.
