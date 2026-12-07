# Gap analysis

Paper: Lubars and Tan, "Ask not what AI can do, but what AI should do: Towards a framework of task delegability", NeurIPS 2019 (arXiv 1902.03245v2).

## Demonstrated
- Data: two Mechanical Turk surveys over the same 100 tasks, 495 personal and 497 expert responses after cleaning, about 5 responses per task. Each respondent rated one task on 5-point Likert items (14 components personal, 11 expert) and chose one of 4 delegation levels.
- Table 2: Pearson correlation of each component with the delegation level, computed on individual responses, Bonferroni over 25 tests. Trust components lead (machine ability 0.520 personal and 0.593 expert; value alignment 0.481 and 0.522). Social skills (-0.303, -0.294) and creativity (-0.223, -0.290) are the strongest negative ones. 4 of 14 personal and 5 of 11 expert components pass the corrected threshold.
- Krippendorff alpha on the label is low: 0.063 personal, 0.174 expert. The paper reads this as task delegability being subjective.
- Assumption behind Table 2: responses are treated as independent, and the correlation pools between-task and within-task variation.

## Reproducible here
- Table 2 and the alpha values from the released CSVs (commit d2a800a5), with a reimplemented statistic. No analysis code is released, so the alpha variant (nominal, ordinal, interval) is unknown; all three are computed.
- Everything runs on a CPU in seconds.

## Weakness
- Each task has about 5 responses, and each respondent saw one task. A response-level correlation therefore mixes two sources: tasks that differ (between-task) and respondents who differ on the same task (within-task). The paper names this limit itself (individual bias toward AI "cannot be measured", Section 5) but does not split the variance.
- The low alpha says most label variance is within task. If a component's correlation comes mostly from within-task variance, it describes respondents, not tasks, and the framework's claim that the component characterises a task is weaker for it.

## Prior work
- The paper itself reports response-level correlations only (Table 2) and task-level means only as a distribution (Figure 2b); it does not relate task-level means of components to the label.
- No novelty search was run at quick depth (see IDEAS.md). The between/within split is a standard multilevel decomposition; the novelty, if any, is only in applying it to this dataset.

## Outcomes
- Useful: the within-task correlation of machine ability stays large while the within-task correlation of social skills is small, so trust behaves as a respondent-level factor and task properties as task-level factors.
- Tie: the two within-task correlations differ by less than the equivalence margin fixed in PROTOCOL.md.
- Failure: the design cannot resolve the difference at the cohort size, or the Table 2 baseline does not reproduce on the development slice.
