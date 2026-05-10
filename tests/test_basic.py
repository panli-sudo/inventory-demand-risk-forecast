
from src.data_generator import generate_inventory_data
from src.model import prepare_features


def test_data_generation():
    df = generate_inventory_data()

    assert len(df) > 0
    assert "demand" in df.columns


def test_feature_preparation():
    df = generate_inventory_data()

    X, y = prepare_features(df)

    assert len(X) == len(y)
    assert "inventory" in X.columns
