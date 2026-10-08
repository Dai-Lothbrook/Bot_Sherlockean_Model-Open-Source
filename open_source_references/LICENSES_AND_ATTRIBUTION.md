# Licenses and Attribution

This document is a factual summary of license information visible in the external repositories' files at the pinned commits. **It is not legal advice.**

## Sherlock's own license

The original content of this repository is released under the **MIT License** — see [`../LICENSE`](../LICENSE).

> Note on authorship: much of Sherlock's design and drafting was produced with AI assistance and edited by the project maintainer. Copyright ownership of AI-assisted material is legally unsettled in some jurisdictions; the maintainer releases the repository under MIT to the extent they hold rights in it.

## Third-party code in this repository

**None.** No third-party source files, prompts, workflow files, test fixtures or data are redistributed here.

## External repositories (referenced, not redistributed)

| Repository | License facts | Obligations if code were ever reused | Policy |
|---|---|---|---|
| Metaculus/forecasting-tools | MIT, "Copyright (c) 2024 CodexVeritas" (`LICENSE`; `pyproject.toml: license = "MIT"`) | Keep copyright and permission notice | Prefer consuming as a pinned dependency over copying. Its test fixtures contain Metaculus-published data — never redistribute them. |
| No-Stream/nostreambot-metaculus-bot | MIT, "Copyright (c) 2026 No-Stream" (`LICENSE`; README "released under the MIT License") | Keep copyright and permission notice | Open question: self-described fork of an unlicensed template (see below). |
| Metaculus/metac-bot-template | **No LICENSE file; no license statement** | Absence of a license is **not** permission | Study only. No files, prompts or workflows copied. |
| FreddyDeWatersir/cassandra-bot | **No LICENSE file; no license statement**; derivative of the unlicensed template | Absence of a license is **not** permission | Study only. Ideas may be reimplemented independently from first principles. |
| Panshul42/Forecasting_Bot_Q2 | GNU AGPL v3 (`LICENSE`; README) | Derivatives must be AGPLv3; network use triggers source-availability obligations | Study only. No code, prompts or snippets taken. |

## Open questions

1. **NoStream lineage.** NoStream calls itself a fork of the Metaculus Bot Template. The template has no verified license. The specific NoStream files Sherlock evaluated (numeric pipeline, scoring, API preflight) do not exist in the template tree, but this does not prove clean lineage.
2. **Dependency licenses.** Licenses of third-party packages used by those projects (for example litellm, scipy, numpy, asknews) were not verified.
3. **GitHub-side metadata.** Only license files inside the cloned trees were checked; GitHub's license metadata and any license text outside the tree were not.

## Attribution requests

If you are an author of a referenced project and want a statement here changed, please open an issue.
