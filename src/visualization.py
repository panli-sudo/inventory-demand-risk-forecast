
import matplotlib.pyplot as plt


def plot_predictions(y_true, baseline_pred, rf_pred, output_path):
    plt.figure(figsize=(10, 5))

    plt.plot(y_true.values[:50], label="Actual")
    plt.plot(baseline_pred[:50], label="Baseline")
    plt.plot(rf_pred[:50], label="RandomForest")

    plt.xlabel("Samples")
    plt.ylabel("Demand")
    plt.title("Demand Forecast Comparison")
    plt.legend()

    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
