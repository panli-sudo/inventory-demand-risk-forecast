
import pandas as pd
from sklearn.ensemble import RandomForestRegressor


def prepare_features(df):
    feature_cols = ["week", "inventory", "promotion"]
    X = df[feature_cols]
    y = df["demand"]
    return X, y


def moving_average_baseline(train_df, test_df):
    avg = train_df["demand"].mean()
    return [avg] * len(test_df)


def train_random_forest(X_train, y_train):
    model = RandomForestRegressor(
        n_estimators=50,
        max_depth=5,
        random_state=42
    )
    model.fit(X_train, y_train)
    return model
