# Source Catalog

Five external repositories were studied. Commit hashes are the exact revisions that were reviewed (retrieved 2026-09-30; component-level re-verification 2026-10-08).

| # | Repository | Author / owner | Link | Pinned commit | License status (as seen in repository files) | Sherlock use |
|---|---|---|---|---|---|---|
| 1 | Metaculus **forecasting-tools** (v0.3.1) | Metaculus (copyright notice: CodexVeritas, © 2024) | https://github.com/Metaculus/forecasting-tools | `89e1d549fe2593f1ac7360ce0f78f3cdbbceee18` | **MIT** (LICENSE file; `pyproject.toml` `license = "MIT"`) | Candidate dependency / adaptation source |
| 2 | **NoStream** (`nostreambot-metaculus-bot`) | No-Stream | https://github.com/No-Stream/nostreambot-metaculus-bot | `648928965a695f9d74430059e0bb0d14499f409a` | **MIT** (LICENSE, © 2026 No-Stream; README) — *lineage question open, see below* | Candidate adaptation source |
| 3 | Metaculus **Bot Template** (`metac-bot-template`) | Metaculus | https://github.com/Metaculus/metac-bot-template | `c16d91fd84d3a25e6cc0e440f2f8b2b750d94ada` | **No verified license** (no LICENSE file; no statement in README/pyproject) | Study only; nothing reusable |
| 4 | **Cassandra** (`cassandra-bot`) | FreddyDeWatersir | https://github.com/FreddyDeWatersir/cassandra-bot | `030c354db36e9d71d7ba906ea35443f72afe6086` | **No verified license**; derivative of the (unlicensed) Bot Template | Study only; ideas to be reimplemented independently |
| 5 | **Panshul42** (`Forecasting_Bot_Q2`) | Panshul42 | https://github.com/Panshul42/Forecasting_Bot_Q2 | `318499e284fba07396550677b152c35f7e47f255` | **GNU AGPL v3** (LICENSE; README) | Architectural reference only; no code |

## Open licensing question

NoStream describes itself as a fork of the Metaculus Bot Template, which has no verified license. The NoStream files evaluated for Sherlock do not appear in the template tree (no filename overlap at the pinned commits), but lineage is not proven. Until resolved, NoStream-derived components are treated as *licensing-uncertain* in addition to `TEST PENDING`.

See [`LICENSES_AND_ATTRIBUTION.md`](LICENSES_AND_ATTRIBUTION.md) and the per-repository pages in [`sources/`](sources/).
