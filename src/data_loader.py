# src/data_loader.py

from sklearn.datasets import fetch_california_housing
import pandas as pd


def load_data():
    """
    Loads California Housing dataset
    Returns:
        X (features as DataFrame)
        y (target as Series)
    """
    data = fetch_california_housing()

    X = pd.DataFrame(data.data, columns=data.feature_names)
    y = pd.Series(data.target, name="House_Price")

    return X, y