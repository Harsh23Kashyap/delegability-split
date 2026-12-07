# Data and licenses

## Survey data

- Source: https://github.com/delegability/data, commit d2a800a5d1cd87c7c849ddd91aba128dfc39d1c6, released with Lubars and Tan, NeurIPS 2019 (arXiv 1902.03245v2).
- Files used: the personal and expert survey CSVs (495 and 497 rows); sha256 values in FEASIBILITY.md.
- License: none found (no LICENSE file in the clone; raw.githubusercontent.com returned HTTP 404 for it on both common default branch names).
- Handling: not redistributed. It is cloned locally into private/src/delegability-data, which is excluded from the public release. Public files and the site carry only derived statistics (correlations, alpha, counts), with a link to the original repository.

## Paper

The paper PDF is read from a local cache and is not included. Cite it as: Brian Lubars and Chenhao Tan, "Ask not what AI can do, but what AI should do: Towards a framework of task delegability", NeurIPS 2019, arXiv:1902.03245.

## Our code

MIT (LICENSE).

## Dependencies

- Python: numpy 2.1.3 (BSD-3-Clause), pandas 2.2.3 (BSD-3-Clause), scipy 1.14.1 (BSD-3-Clause), pytest 8.3.4 (MIT), pinned in environment/uv.lock and installed from PyPI, not shipped.
- Site build: Vite and TypeScript (MIT), development dependencies only, not shipped in website/dist.

None of these licenses requires a change to the MIT license for our code.
