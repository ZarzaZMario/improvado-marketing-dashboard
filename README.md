# Marketing Performance Dashboard (Power BI)

Take-home assignment for the **Improvado Junior Analyst** role: recreate a multi-channel marketing performance dashboard, starting from the final visual and working back to the data.

## What's inside
| File | Description |
|---|---|
| `Improvado_Marketing_Dashboard.pbix` | Power BI dashboard (open with Power BI Desktop) |
| `marketing_performance_2022_2023.csv` | Synthetic daily dataset, 11,680 rows (2022–2023) |
| `gen.py` | Python script (pandas + NumPy, seed 42) that generates the dataset |

## Data
The data is **synthetic**, generated with a Python script built with AI assistance. It covers:
- **4 channels:** Programmatic, Paid Search, Paid Social, Organic
- **8 data sources** with 2 campaigns each (16 campaigns)
- Daily metrics: impressions, clicks, spend, conversions, video views
- Realistic per-channel profiles (CTR, CPC, conversion rate, video-view rate), seasonality, a weekend dip and ~15% year-over-year growth in 2023

## Dashboard
- **Year slicer** (2022 / 2023)
- **KPI cards** with year-over-year deltas (▲/▼): Spend, CPM, CTR, CPC, Video Views, Impressions, Conversions, Conversion Rate
- **Spend by Channel** monthly line chart
- **Channel, Data Source and Campaign Performance** tables with Impressions, Impressions % Δ, CTR and CTR % Δ
- Cross-filtering between all visuals

## Key DAX measures
```DAX
CTR = DIVIDE([Total Clicks], [Total Impressions])
CPC = DIVIDE([Total Spend], [Total Clicks])
CPM = DIVIDE([Total Spend], [Total Impressions]) * 1000
Conversion Rate = DIVIDE([Total Conversions], [Total Clicks])
Spend Δ = [Total Spend] - CALCULATE([Total Spend], SAMEPERIODLASTYEAR('Calendar'[Date]))
Impressions % Δ = DIVIDE([Impressions Δ], CALCULATE([Total Impressions], SAMEPERIODLASTYEAR('Calendar'[Date])))
```
A `Calendar` table (`CALENDAR(DATE(2022,1,1), DATE(2023,12,31))`) is marked as the date table and related one-to-many to the fact table.

## Highlights (2023)
- Spend: **$161.37K** (+$22.58K vs 2022)
- CTR 1.62% · CPC 2.01 · CPM 32.49 · Conversion Rate 4.99%
- Impressions up ~15% year over year; Programmatic drives the most impressions with the lowest CTR, while Paid Search has the highest CTR and spend, peaking in summer.

---
Author: **Mario Zarza Zárraga** · [GitHub](https://github.com/ZarzaZMario)
