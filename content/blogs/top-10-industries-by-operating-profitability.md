---
title: "Top 10 Industries by Operating Profitability (2000–present)"
date: 2027-01-01T00:00:00+00:00
draft: false
author: "Amin Aminimehr"
tags:
  - Asset Pricing
  - Compustat
  - Fama-French
  - Operating Profitability
description: "A year-by-year ranking of Fama-French 48 industries by Compustat operating profitability."
toc: true
---

Operating profitability (OP) follows the Fama and French (2015) definition, `(REVT - COGS - XSGA - XINT) / CEQ`. This ranking uses Compustat annual fundamentals for fiscal years 2000 onward, excludes financial firms (Fama-French 48 industries 44–47), and groups firms into Fama-French 48 industries. It covers fiscal years 2000–2026; latest-year firm counts and assets refer to fiscal year 2026.

## Top 10 Industry Ranking

| Rank | Industry | FF48 | Mean OP (%) | Median OP (%) | Years Covered | Firms (latest year) | Assets ($B, latest year) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Shipping Containers | 39 | 44.99% | 44.17% | 25 | 2 | 5.69 |
| 2 | Candy & Soda | 3 | 26.73% | 26.15% | 26 | 0 | 0.00 |
| 3 | Coal | 29 | 26.64% | 26.44% | 22 | 0 | 0.00 |
| 4 | Printing & Publishing | 8 | 26.05% | 24.85% | 24 | 1 | 15.54 |
| 5 | Business Supplies | 38 | 25.96% | 24.47% | 26 | 3 | 49.53 |
| 6 | Restaurants & Hotels | 43 | 25.15% | 24.19% | 26 | 9 | 20.21 |
| 7 | Rubber & Plastics | 15 | 24.93% | 26.19% | 26 | 0 | 0.00 |
| 8 | Automobiles & Trucks | 23 | 24.64% | 26.10% | 26 | 5 | 14.58 |
| 9 | Chemicals | 14 | 24.13% | 25.01% | 26 | 7 | 73.00 |
| 10 | Retail | 42 | 23.78% | 24.41% | 27 | 18 | 114.53 |

The ranking is sorted by the mean of each industry's yearly median OP values.[^methodology]

## Year-by-Year Operating Profitability

<div style="width: 100%; max-width: 100%; margin: 1.5rem 0; overflow: hidden; border: 1px solid var(--academic-line); background: var(--academic-surface);">
  <iframe
    src="/files/quarterly_industry_return/top10_operating_profit.html"
    title="Top 10 Fama-French industries by operating profitability, year by year"
    loading="lazy"
    style="display: block; width: 100%; max-width: 100%; height: 1300px; border: 0; background: var(--academic-bg);">
  </iframe>
</div>

[^methodology]: OP is `(REVT - COGS - XSGA - XINT) / CEQ`. Firm-level OP is winsorized at the 1st and 99th percentiles. Within each industry-year, OP is aggregated as the median across firms; industries are ranked by the mean of their yearly medians. Financial firms in FF48 industries 44–47 are excluded, and each industry-year must have at least 10 firms. Industry assignment uses the canonical Kenneth French 48-industry SIC mapping applied to Compustat `sich`.
