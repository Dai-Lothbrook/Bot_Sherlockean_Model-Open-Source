# Open-Source References

This folder is a **guide**, not a code vendor. It records which external forecasting repositories Sherlock studied, which components were evaluated for possible reuse, what their licenses allow, and what has — and has not — actually been integrated.

## Ground truth (read this first)

- **No third-party source code is included in this repository.** Nothing under `open_source_references/` is copied code; every file is original Sherlock documentation that *describes* external work.
- **No external component has been integrated into Sherlock.** Every candidate is `NOT INTEGRATED`.
- **No external component has been tested by this project.** Every candidate is `TEST PENDING`. Review decisions below are *proposals*, not validated results.
- External authorship and licenses are stated explicitly and are never presented as Sherlock work.
- Licensing statements describe what was visible in repository files at the pinned commits. They are not legal advice.

## Contents

| File | Purpose |
|---|---|
| [`SOURCE_CATALOG.md`](SOURCE_CATALOG.md) | The five external repositories: link, author, pinned commit, license status |
| [`COMPONENT_CATALOG.md`](COMPONENT_CATALOG.md) | The seven component groups evaluated (OS-001 … OS-016) |
| [`ADOPTION_STATUS.md`](ADOPTION_STATUS.md) | Honest integration / testing status per component |
| [`LICENSES_AND_ATTRIBUTION.md`](LICENSES_AND_ATTRIBUTION.md) | License facts, attribution, and open licensing questions |
| [`sources/metaculus_forecasting_tools.md`](sources/metaculus_forecasting_tools.md) | Reference page |
| [`sources/nostream.md`](sources/nostream.md) | Reference page |
| [`sources/metaculus_bot_template.md`](sources/metaculus_bot_template.md) | Reference page |
| [`sources/cassandra.md`](sources/cassandra.md) | Reference page |
| [`sources/panshul42.md`](sources/panshul42.md) | Reference page |

## How Sherlock intends to use external work

1. Study existing methods and open-source systems.
2. Adopt reliable components where a license verifiably allows it — preferably as pinned dependencies rather than copied files.
3. Adapt them to Sherlock's explicit requirements (schemas, Constitution, Runtime).
4. Test whether they genuinely improve performance before promoting them (see Constitution Article V, *Complexity Must Earn Promotion*).
