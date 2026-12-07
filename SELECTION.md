# Paper selection

Quick depth: two candidates shortlisted, the first that passes the feasibility gate is taken. Checked 2026-12-02.

## Candidate 1: Ask not what AI can do, but what AI should do: Towards a framework of task delegability

- Venue and year: NeurIPS 2019 (33rd Conference on Neural Information Processing Systems).
- Authors: Brian Lubars, Chenhao Tan. Both listed at the University of Colorado Boulder on arXiv:1902.03245v2. The professor is the second and senior author of two.
- Open access: https://arxiv.org/abs/1902.03245 (v2, 1 Nov 2019, 19 pages).
- Code: no analysis code released. The statistics in Table 2 (Pearson correlations, Bonferroni over 25 tests) and the Krippendorff alpha values are short to reimplement.
- Data: https://github.com/delegability/data at commit d2a800a5d1cd87c7c849ddd91aba128dfc39d1c6. Two CSVs of anonymized Mechanical Turk survey responses: 495 personal-survey rows and 497 expert-survey rows, matching the counts in Section 4.1. The repository has no LICENSE file (checked the clone and raw.githubusercontent.com for both common default branch names, HTTP 404). The data stays in private/; public files carry only derived statistics and a link to the original repository.
- Feasibility gate:
  - Authorship: pass (professor is an author).
  - Access: pass (arXiv PDF).
  - Artifact: partial (data released, no code; the metric is reimplemented).
  - Data: pass with restriction (public and de-identified; no license, so not redistributed).
  - Compute fit: pass (992 rows, pip pandas and scipy, seconds on a CPU; well under the 15 minute budget per run).
  - Scale: full scale, the whole released dataset.
  - Result: PASS.
- Substance scores: scientific value 20/30, centrality 18/25, headroom 14/20, scale invariance 15/15, application and fit 8/10. Total 75/100. Human-AI decision making and the role of explanation (the interpretability component) sit inside the professor's human-centered AI line.

## Candidate 2: Hypothesis generation (ChicagoHAI/hypothesis-generation)

- Listed on the homepage under AI and scientific discovery: https://github.com/ChicagoHAI/hypothesis-generation
- Not assessed. Candidate 1 passed the gate first, and the speed rule says to take the first that passes. The project name suggests LLM generation, which the card rules out, but I did not verify this.

## Chosen paper

Chosen paper: Lubars and Tan, "Ask not what AI can do, but what AI should do: Towards a framework of task delegability", NeurIPS 2019. It was the first candidate to pass. The primary result to reproduce is Table 2 (Pearson correlation of each framework component with the delegability label, 14 personal and 11 expert components, Bonferroni over 25 tests), with the Krippendorff alpha values (0.063 personal, 0.174 expert) and the Figure 2a label distribution as secondary checks. Everything runs on released data with a small statistic.

## Ethics check

- People data: released by the authors, anonymized ("anon-cleaned" files; columns are task, gender, age, tech and education level, Likert answers and label). No names or worker IDs.
- No new participants, no hosted LLM calls, no attempt to re-identify anyone.
- No license on the data, so the raw rows are never copied into public files.
