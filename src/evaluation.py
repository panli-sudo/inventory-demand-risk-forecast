
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np


def evaluate_predictions(y_true, y_pred, model_name):
    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))

    return pd.DataFrame(
        {
            "model": [model_name],
            "MAE": [round(mae, 2)],
            "RMSE": [round(rmse, 2)],
        }
    )
