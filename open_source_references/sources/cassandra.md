# Cassandra

| | |
|---|---|
| **Repository** | FreddyDeWatersir/cassandra-bot |
| **Author / owner** | FreddyDeWatersir |
| **Link** | https://github.com/FreddyDeWatersir/cassandra-bot |
| **Pinned commit reviewed** | `030c354db36e9d71d7ba906ea35443f72afe6086` |
| **License status** | **No verified license.** No LICENSE file and no license statement; a derivative of the unlicensed Metaculus Bot Template. |
| **Reviewed** | 2026-09-30 (shallow clone of default-branch HEAD) |

## What it is

A Metaculus bot that runs several forecast framings (outside view, inside view, devil's-advocate) at different temperatures and aggregates them. Its README documents known limitations openly.

## Why it matters to Sherlock

Its aggregation design — trimming extremes when at least five forecasts exist, averaging in log-odds space, and applying an extremization factor that shrinks with forecast horizon — is the only source of component OS-013. Sherlock's Constitution treats extremization and fixed aggregation rules as *deferred experimental principles*, so this is an experiment idea, not a default.

## Actual integration status

cassandra.md0

## Attribution

cassandra.md1
