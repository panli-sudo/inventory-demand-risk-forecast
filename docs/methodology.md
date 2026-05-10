
# Methodology

## Objective
The goal is to demonstrate a lightweight demand forecasting workflow for inventory planning.

## Dataset
Synthetic retail inventory data is generated with:
- Weekly demand
- Seasonal patterns
- Promotion effects
- Inventory levels
- Stockout indicators

## Baseline Method
A simple moving-average baseline predicts demand using the global training average.

## Improved Method
A Random Forest regressor models nonlinear relationships between:
- Time
- Inventory levels
- Promotion activity

## Evaluation
The following metrics are used:
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

## Visualization
The demo generates a forecast comparison chart for actual vs predicted demand.
