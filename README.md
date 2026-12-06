# Data Analytics

A small sales-analysis project built with Python and Pandas. It uses a generated sample dataset so the analysis can be run without access to private or customer data.

## What's included

- `data/sales_data.csv` — 500 synthetic sales records
- `scripts/analyze_sales.py` — data checks, summary tables and charts
- `reports/` — generated CSV summaries (created when the script runs)
- `visualizations/` — generated charts (created when the script runs)

## Run it

Python 3.9+ is recommended.

```bash
pip install -r requirements.txt
python scripts/analyze_sales.py
```

The script reads `data/sales_data.csv`, prints a short overview and writes the summaries and charts to the folders above.

## Dataset

The dataset is fictional and was created for practice. It contains order dates, regions, products, quantities, unit prices, revenue and customer type. It does not represent a real company or actual customer transactions.

## Questions to explore

- Which products generate the most revenue?
- Which regions have the highest sales?
- How does revenue change over time?
- Do returning customers account for a larger share of orders?

## Notes

This is a learning project and can be extended with additional datasets, SQL queries or dashboard work.
