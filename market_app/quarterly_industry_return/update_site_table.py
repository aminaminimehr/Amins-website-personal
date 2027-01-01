import json
from datetime import date
from pathlib import Path


site_root = Path(__file__).resolve().parents[2]
data_path = site_root / "data" / "quarterly_industry_return" / "top10_operating_profit.json"
chart_path = (
    site_root
    / "static"
    / "files"
    / "quarterly_industry_return"
    / "top10_operating_profit.html"
)
blog_directory = site_root / "content" / "blogs"
output_path = blog_directory / "top-10-industries-by-operating-profitability.md"

if not chart_path.is_file():
    raise FileNotFoundError(f"Expected embedded chart file is missing: {chart_path}")

with data_path.open("r", encoding="utf-8") as data_file:
    ranking_data = json.load(data_file)

first_year = int(ranking_data["years"][0])
latest_year = int(ranking_data["years"][-1])
table_rows = []

for item in ranking_data["industries"]:
    industry_name = str(item["industry"]).replace("|", r"\|")
    table_rows.append(
        f"| {int(item['rank'])} | {industry_name} | {int(item['ff48'])} "
        f"| {float(item['mean_op']):.2%} | {float(item['median_op']):.2%} "
        f"| {int(item['n_years'])} | {int(item['n_firms_latest']):,} "
        f"| {float(item['total_assets_b_latest']):,.2f} |"
    )

today = date.today().isoformat()
post = f"""---
title: "Top 10 Industries by Operating Profitability (2000–present)"
date: {today}T00:00:00+00:00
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

Operating profitability (OP) follows the Fama and French (2015) definition, `(REVT - COGS - XSGA - XINT) / CEQ`. This ranking uses Compustat annual fundamentals for fiscal years {first_year} onward, excludes financial firms (Fama-French 48 industries 44–47), and groups firms into Fama-French 48 industries. It covers fiscal years {first_year}–{latest_year}; latest-year firm counts and assets refer to fiscal year {latest_year}.

## Top 10 Industry Ranking

| Rank | Industry | FF48 | Mean OP (%) | Median OP (%) | Years Covered | Firms (latest year) | Assets ($B, latest year) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
{chr(10).join(table_rows)}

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
"""

blog_directory.mkdir(parents=True, exist_ok=True)
output_path.write_text(post, encoding="utf-8")

print(f"Wrote: {output_path}")
print(f"Expected URL path: /blogs/{output_path.stem}/")
