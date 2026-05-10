
# Inventory Demand Risk Forecast

## Narrow Project Angle
A lightweight research prototype for forecasting short-term retail demand spikes and identifying inventory stockout risk using synthetic supply-chain time series data.

## Repository Description
This project demonstrates a focused demand forecasting workflow inspired by modern supply-chain analytics research. It compares a simple moving-average baseline against a Random Forest regressor for predicting next-week product demand and estimating stockout risk.

The repository is intentionally small, reproducible, and runnable on a normal laptop.

## Features
- Synthetic retail inventory dataset generation
- Baseline forecasting model
- Improved machine learning forecasting model
- Evaluation metrics
- Visualization of prediction quality
- Simple stockout risk scoring

## Quick Start

```bash
pip install -r requirements.txt
python experiments/run_demo.py
```

## Output
The demo produces:
- Evaluation metrics table
- Demand forecast plot
- Stockout risk summary

## Repository Structure

```text
inventory-demand-risk-forecast/
  README.md
  requirements.txt
  LICENSE
  .gitignore
  src/
    data_generator.py
    model.py
    evaluation.py
    visualization.py
  experiments/
    run_demo.py
  docs/
    methodology.md
  tests/
    test_basic.py
```
