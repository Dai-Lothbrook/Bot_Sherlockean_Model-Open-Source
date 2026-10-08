# Metaculus Forecasting Tools

| | |
|---|---|
| **Repository** | Metaculus/forecasting-tools (package v0.3.1) |
| **Author / owner** | Metaculus; copyright notice © 2024 CodexVeritas |
| **Link** | https://github.com/Metaculus/forecasting-tools |
| **Pinned commit reviewed** | `89e1d549fe2593f1ac7360ce0f78f3cdbbceee18` |
| **License status** | **MIT** (LICENSE file; `pyproject.toml` declares `license = "MIT"`). |
| **Reviewed** | 2026-09-30 (shallow clone of default-branch HEAD) |

## What it is

An open-source Python toolkit for building and running forecasting bots against the Metaculus platform: a platform API client, typed question and report data models, numeric-distribution handling, a LiteLLM-based model wrapper with cost tracking and rate limiting, and a `ForecastBot` orchestration framework.

## Why it matters to Sherlock

Source of components OS-001 (API client), OS-003 (numeric CDF), OS-006/OS-007 (LLM client and cost manager) and OS-012 (median baselines). Its `ForecastBot` orchestrator was judged incompatible with Sherlock's Runtime lifecycle and rejected as an orchestrator.

## Actual integration status

metaculus_forecasting_tools.md0

## Attribution

metaculus_forecasting_tools.md1
