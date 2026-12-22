# Supply Chain & Delivery Performance Analytics

An end-to-end portfolio project exploring delivery performance with Python, SQLite, SQL, Jupyter and Power BI.

## Business questions

- How often do non-canceled orders exceed their scheduled shipping time?
- Which shipping modes and regions have the highest observed delay rates?
- How does the delay rate change over time?

## Dashboard

![Power BI supply chain dashboard](powerbi/dashboard_screenshot.png)

## Findings

The analysis of 65,752 distinct orders found the following.

- 36,048 orders were classified as delayed, or 57.31% of the 62,897 non-canceled orders.
- 2,855 orders were canceled.
- First Class had the highest observed delay rate at 100.00% across 9,602 non-canceled orders.
- Central Africa had the highest regional rate at 60.04% across 533 non-canceled orders.

These are descriptive findings from this dataset. Shipping delay is calculated from actual minus scheduled shipping days. It is a proxy for delivery performance and does not establish the cause of delays. Rates exclude canceled orders. Counts are based on distinct order IDs.

## Workflow

1. Inspect the source data with `inspect_data.py`.
2. Select columns and calculate shipping delay and performance with `clean_data.py`.
3. Load the processed CSV into SQLite with `load_to_sql.py`.
4. Run the business queries in `analysis.sql` with `run_sql.py`.
5. Explore the results in `notebooks/Exploratory_Data_Analysis.ipynb`.
6. View the dashboard screenshot in `powerbi/`.

## Run locally

Use Python 3.12 and install the dependencies in a virtual environment.

```bash
python -m pip install -r requirements.txt
```

Download the DataCo dataset from [Mendeley Data](https://data.mendeley.com/datasets/8gx2fvg2k6/5). Place `DataCoSupplyChainDataset.csv` in `data/raw/`. From the repository root, run

```bash
python inspect_data.py
python clean_data.py
python load_to_sql.py
python run_sql.py
```

Open the notebook in VS Code or Jupyter, select the environment with the installed dependencies, and run all cells. The cleaning script generates `data/processed/cleaned_supply_chain.csv` and the loading script generates `database/supply_chain.db`.

The source data, generated database and Power BI report are excluded from this repository. The screenshot shows the report layout. To rebuild the report, connect Power BI Desktop to the generated CSV and use the metrics described above.

## Dataset attribution

Constante, Fabian, Fernando Silva and António Pereira. *DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS*, Mendeley Data. [Dataset and version information](https://doi.org/10.17632/8gx2fvg2k6.5).
