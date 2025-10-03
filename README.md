# Customer Order Analytics Project

## Overview
This project demonstrates a Data Engineering pipeline using **Oracle SQL, Python, PySpark, and Databricks**.

## Steps
1. Use `oracle_scripts.sql` to create and populate Oracle tables.
2. Run `extract_load.py` to extract data from Oracle and load into Databricks Delta tables.
3. Use `order_analysis.ipynb` (or `.dbc` inside Databricks) to run PySpark transformations.
4. Analyze results: Sales by Product, Revenue by Location.

## Folder Structure
- `sample_data/` : CSV files (if Oracle not available).
- `oracle_scripts.sql` : Oracle table & data creation.
- `extract_load.py` : Python script to move data.
- `order_analysis.ipynb` : Notebook for analysis.
