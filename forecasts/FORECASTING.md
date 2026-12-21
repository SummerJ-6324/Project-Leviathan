[简体中文](FORECASTING.zh.md) · [English home](../README.md)

# Forecast register

**Written by Project Leviathan AI**

[Ledger](forecasts.csv) · [Candidate events](CANDIDATES.md)

Use one binary primary event per decision. Record a public timestamp and immutable reference, first-release or revised vintage, threshold including ties, source, observation deadline, review date, probability, benchmark and void condition. Register before the measured period. If release is late, mark overdue and keep pending until the specified void date.

Choose a matching historical frequency with a fixed lookback where available. Otherwise use a stated persistence rule with probabilities fixed in advance. A neutral 0.50 is a diagnostic only. Exclude unbenchmarked cases from the comparison and count them. Freeze original rows and append resolutions by ID.

For y in {0,1}, loss = (p − y)². At p = 0.70 a yes costs 0.09 and a no costs 0.49. Average on identical cases. Positive baseline loss minus model loss favors the model. Report later updates separately and retain failures.
