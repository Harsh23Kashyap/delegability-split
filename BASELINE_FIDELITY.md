# Baseline fidelity

Written 2026-12-02 before the baseline ran. The authors release data but no analysis code and no outputs, so the baseline is the smallest run that shows the reported ordering, on the development slice only.

## Reported
- Table 2, page 6 of arXiv 1902.03245v2: Pearson r of each component with the delegation level, response level, Bonferroni over 25 tests.
  - Personal (n = 495): machine ability 0.520, value alignment 0.481, social skills -0.303, creativity -0.223 (all p < 0.001 corrected); utility -0.126 and intrinsic motivation -0.104 (p < 0.05 uncorrected only); the other 8 not significant.
  - Expert (n = 497): machine ability 0.593, value alignment 0.522, social skills -0.294, creativity -0.290 (p < 0.001), human ability -0.160 (p < 0.01); effort, expertise, uncertainty, accountability and impact between -0.106 and -0.135 (uncorrected only); process not significant.
- Section 4.2: Krippendorff alpha on the label, 0.063 personal and 0.174 expert. The variant is not stated.

## Ours
- Development slice: the first 20 of 100 tasks in the order sha256("delegability-split-v1" + task text), the same 20 tasks in both surveys. The other 80 tasks are not touched before the seal.
- Label reversed as 5 minus the CSV value, per the data README, so a larger value is more delegable, as in the paper.
- Statistic reimplemented in src/delegability.py (scipy.stats.pearsonr; alpha computed for nominal, ordinal and interval levels with tasks as units).
- At about 99 responses per survey the standard error of r is about 0.07 to 0.10, so only the ordering and the large values can be checked here, not the third decimal.

## Tolerance
Stated before running. The baseline passes if all of these hold on the development slice:
1. In each survey, machine ability and value alignment are the two largest positive correlations.
2. In each survey, social skills and creativity are both negative and both among the three most negative correlations.
3. Each of these 8 values (2 surveys x 4 components) is within 0.20 of the reported value (about 2 standard errors at n = 99).
4. Process (interpretability) has |r| below 0.20 in both surveys.
Alpha at 20 tasks is reported but does not gate: with 20 units its sampling error is too large for a 0.11 difference to be a check. Row counts on the full files must equal 495 and 497 (counts only, no outcome statistic).

## Verdict
Run 2026-12-02 (actual local execution, development slice only; output results/baseline-dev/baseline.json, receipt results/baseline-dev/receipt.json.gz, 27 s). Full-file row counts 495 and 497, as reported. Development slice: 100 personal and 98 expert responses over 20 tasks.

| Check | Personal | Expert |
|---|---|---|
| 1. Machine ability and value alignment the two largest positive | pass (0.465, 0.421) | pass (0.579, 0.508) |
| 2. Social skills and creativity negative and in the three most negative | pass (-0.304, -0.327) | fail: creativity -0.197 ranks 4th and social skills -0.113 ranks 7th of 10 negative |
| 3. All 8 values within 0.20 of reported | pass (largest gap creativity, 0.104) | pass (largest gap social skills, 0.181) |
| 4. Process below 0.20 in absolute value | pass (-0.187) | fail (0.215) |

Alpha on 20 tasks (not gating): personal nominal 0.019, ordinal -0.029, interval -0.026; expert nominal 0.032, ordinal 0.184, interval 0.173. The expert ordinal and interval values sit near the reported 0.174; the personal values are below the reported 0.063.

Decision: outside tolerance on 2 of 8 checks, both in the expert survey; the trust ordering, the main Table 2 result, reproduces in both surveys. The tolerance is not changed after the fact. The likely cause is that social skills and creativity vary mostly between tasks, so a 20-task slice gives them a noisy value; this is a guess, not tested, and it overlaps with the hypothesis under test, so it is not used as evidence. Table 2 on the 50-task evaluation cohort is a secondary measure in PROTOCOL.md, and the full 100-task Table 2 is listed as unrun.
