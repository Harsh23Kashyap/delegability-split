# Ideas

## Candidates
1. Between-task and within-task split of each Table 2 correlation (task means versus deviations from task means). Tests whether a component works as a task property or a respondent property. Chosen.
2. Joint ordinal model (ordered logit of the delegation level on all components at once). Tests whether value alignment adds anything once machine ability is in the model; the paper reports a 0.70 correlation between the two (Figure 2d), so the separate correlations in Table 2 may double count one signal.
3. Task-level prediction with held-out tasks: predict a task's mean delegation level from component means of other respondents. Tests whether the framework predicts for new tasks rather than only describing answers.

## Novelty check
Not searched (quick depth). Closest paper met in the reading: the source paper itself, Lubars and Tan, NeurIPS 2019 (https://arxiv.org/abs/1902.03245), which reports response-level correlations (Table 2) and per-task mean labels (Figure 2b) but no split of variance between tasks and respondents.

## Chosen hypothesis
- Mechanism: trust items ask about the respondent's own belief ("I trust the AI agent's ability"), so they carry each respondent's general disposition toward AI, which varies among respondents rating the same task. Social skills asks about the task ("This task requires social skills"), which respondents rating the same task should mostly agree on, so its link to the label should run through task differences.
- Prediction: within tasks, machine ability still correlates with the delegation level, while social skills does not. The primary endpoint D = within-task r(machine ability) minus within-task |r(social skills)| is positive, with the confidence interval above the equivalence margin.
- Outcomes that can be told apart: (a) D above the margin supports the mechanism; (b) D inside the margin around 0 means both components act the same way within tasks, against the mechanism; (c) D below minus the margin means social skills is the respondent-level one, the reverse of the prediction.
