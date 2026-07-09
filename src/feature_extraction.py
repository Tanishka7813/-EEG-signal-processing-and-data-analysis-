import pandas as pd
import numpy as np


def extract_features(df):
    """
    Extract statistical features from EEG data.
    """

    features = pd.DataFrame({
        "Mean": df.mean(),
        "Median": df.median(),
        "Variance": df.var(),
        "Std": df.std(),
        "Min": df.min(),
        "Max": df.max(),
        "RMS": np.sqrt((df ** 2).mean()),
        "Energy": (df ** 2).sum()
    })

    return features


def save_features(features, output_path):
    """
    Save extracted features to CSV.
    """

    features.to_csv(output_path)

    print("Features saved successfully.")