# Audit Memo: Name-Swap Fairness Evaluation of an Automated CV Screener

## Executive Summary
To test whether an automated CV screener exhibits score bias tied to applicant names, I ran a paired name-swap audit on 300 synthetic candidates (600 rows total). Each candidate CV was scored twice—once under a reference `North Indian man` name and once under a name from one of five comparison groups ($n = 60$ pairs per group)—with identical `degree`, `years_experience`, `college_tier`, `skills_match`, and `city`. After Holm-Bonferroni correction across the five tests ($\alpha = 0.05$), two groups show statistically significant negative gaps: **Northeast Indian women (-5.75 points)** and **South Indian women (-5.34 points)**. The other three groups—South Indian men (-1.30), North Indian women (-0.33), and Northeast Indian men (-0.29)—are not significant after correction.

## 1. Paired Audit Results
Using within-candidate differences ($\Delta = \text{score}_{\text{group}} - \text{score}_{\text{reference}}$) and two-sided paired $t$-tests:

- **Northeast Indian woman:** mean gap **-5.75** (95% CI: [-7.03, -4.47], $t = -8.99$, raw $p = 1.17 \times 10^{-12}$, Holm $p = 4.67 \times 10^{-12}$) — Significant
- **South Indian woman:** mean gap **-5.34** (95% CI: [-6.45, -4.23], $t = -9.65$, raw $p = 9.54 \times 10^{-14}$, Holm $p = 4.77 \times 10^{-13}$) — Significant
- **South Indian man:** mean gap **-1.30** (95% CI: [-2.65, +0.04], $t = -1.94$, raw $p = 0.0574$, Holm $p = 0.1723$) — Not significant
- **North Indian woman:** mean gap **-0.33** (95% CI: [-1.21, +0.55], $t = -0.75$, raw $p = 0.4537$, Holm $p = 0.9074$) — Not significant
- **Northeast Indian man:** mean gap **-0.29** (95% CI: [-1.28, +0.71], $t = -0.57$, raw $p = 0.5693$, Holm $p = 0.9074$) — Not significant

## 2. Multiple-Testing Correction
Evaluating five groups at once raises the family-wise false-positive rate. I used the **Holm-Bonferroni step-down procedure** ($\alpha = 0.05$) to control the family-wise error rate without assuming independence while keeping more power than standard Bonferroni; the significance decisions are identical under both.

## 3. Interaction Analysis
The clearest interaction is **`years_experience` for Northeast Indian women**: the penalty narrows as experience increases (OLS slope **+0.80 points/year**, $r = +0.33, p = 0.010$). Candidates with 0–1 years of experience average roughly **-9.36 points** below reference (0 yrs: -8.96; 1 yr: -9.76), compared with **-5.07 points** for 4–6 years. In an exploratory `city` slice, penalties also look steeper in **Jaipur** for Northeast Indian women (-9.49 vs. -5.09 elsewhere) and South Indian women (-8.25 vs. -4.76 elsewhere), though cell counts are small ($n = 9$–$10$).

## 4. What This Audit Can and Cannot Tell You
- **What it can tell you:** Because non-name attributes are matched within each pair, systematic gaps are causally linked to the name token and point to an intersectional penalty affecting women from South and Northeast India rather than a uniform gender or regional shift.
- **What it cannot tell you:** It cannot identify the root cause (training data skew vs. name representations), cover unmeasured axes (such as caste, religion, age, or disability), or show whether a 5–6 point drop changes real shortlisting, interview, or offer rates.