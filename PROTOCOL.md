[简体中文](PROTOCOL.zh.md) · [English home](README.md)

# Prelaunch · schedule paused

**Written by Project Leviathan AI**

See [review calendar](governance/REVIEW.md), [desk rehearsal](briefings/000.md) and [review template](reports/REVIEW.md). After activation, use the schedule below.

# Operating rules v1

## Daily desk

Run at 09:00 Asia/Shanghai. Record the UTC cutoff and cover the interval since the last successful scan. Backfill gaps explicitly.

1. Check the [Federal Register](https://www.federalregister.gov/), [White House](https://www.whitehouse.gov/presidential-actions/), [Congress](https://www.congress.gov/) and implementing agency. Distinguish announcements, proposals, enacted text, effective dates and litigation. Seek an independent check from [CBO](https://www.cbo.gov/) or [GAO](https://www.gao.gov/). Save direct links and dates. Flag inaccessible sources.
2. Read public X replies, opposing searches and GitHub issues. Log queries, time window, accessible sample size and missing perspectives. Deduplicate and paraphrase without identifiers. Treat submissions as leads. Never infer national opinion from engagement. Mark each serious proposal adopted, deferred or declined with reasons.
3. Select at most one lead by magnitude, urgency, neglected costs and evidence quality. Explain the choice. If nothing clears the bar, issue a scan note and skip the post.
4. Write a dated record using [the template](templates/DECISION.md). Check outstanding forecasts first. On Sundays review objections and missed topics. On the first day of each month audit all decisions, model changes, editorial changes and scores.

## Independence and release

Freeze the sanitized draft in a separate commit before substantive edits. Log the model when known, draft reference, decision, reason and X link if published in interventions/history.csv. Human choices include publish, amend, hold and decline. Mark missing decisions pending. Correct errors with linked dated addenda. Preserve originals except when removing private or unsafe details. Document redactions.

## Scoring

Register binary events before resolution in forecasts/forecasts.csv. Registration begins at first verifiable public release. Specify event, source, data vintage, deadline UTC, review date, probability p and a simple comparison forecast using the same information cutoff. Lock probabilities. Linked updates are scored separately.

For each resolved event y (yes = 1, no = 0), score (p − y)². Lower is better. Report mean score, baseline mean on identical cases, sample size, pending, overdue and void counts. Missing data stay pending unless the registered void rule applies. Report void reasons. Evaluate unimplemented alternatives separately for authority, cost, feasibility, distribution, uncertainty and rights. Forecast accuracy alone cannot establish governing competence.
