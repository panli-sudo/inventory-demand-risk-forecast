
from pathlib import Path
import pandas as pd

from src.data_generator import generate_inventory_data
from src.model import (
    prepare_features,
    moving_average_baseline,
    train_random_forest,
)
from src.evaluation import evaluate_predictions
from src.visualization import plot_predictions


def main():
    df = generate_inventory_data()

    split_index = int(len(df) * 0.8)

    train_df = df.iloc[:split_index]
    test_df = df.iloc[split_index:]

    X_train, y_train = prepare_features(train_df)
    X_test, y_test = prepare_features(test_df)

    baseline_pred = moving_average_baseline(train_df, test_df)

    rf_model = train_random_forest(X_train, y_train)
    rf_pred = rf_model.predict(X_test)

    baseline_metrics = evaluate_predictions(
        y_test,
        baseline_pred,
        "MovingAverageBaseline",
    )

    rf_metrics = evaluate_predictions(
        y_test,
        rf_pred,
        "RandomForest",
    )

    results = pd.concat([baseline_metrics, rf_metrics])

    print("\n=== Evaluation Results ===")
    print(results)

    risk_rate = test_df["stockout_risk"].mean()

    print(f"\nEstimated stockout risk rate: {risk_rate:.2%}")

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    plot_predictions(
        y_test,
        baseline_pred,
        rf_pred,
        output_dir / "forecast_plot.png",
    )

    results.to_csv(output_dir / "metrics.csv", index=False)

    print("\nArtifacts saved in outputs/")


if __name__ == "__main__":
    main()
