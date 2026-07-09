"""
channel_correlation.py

Professional EEG Channel Correlation Analysis

Generates:

1. Correlation Matrix CSV
2. Correlation Heatmap
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("plots", exist_ok=True)
os.makedirs("results", exist_ok=True)


# -------------------------------------------------------
# Correlation Analysis
# -------------------------------------------------------

def compute_channel_correlation(df):

    correlation = df.corr(method="pearson")

    output = "results/channel_correlation.csv"

    correlation.to_csv(output)

    print(f"Correlation Matrix saved to: {output}")

    return correlation


# -------------------------------------------------------
# Heatmap
# -------------------------------------------------------

def plot_correlation_heatmap(correlation):

    plt.figure(figsize=(10,8))

    plt.imshow(
        correlation,
        cmap="coolwarm",
        interpolation="nearest"
    )

    plt.colorbar(label="Correlation")

    plt.xticks(
        range(len(correlation.columns)),
        correlation.columns,
        rotation=90
    )

    plt.yticks(
        range(len(correlation.columns)),
        correlation.columns
    )

    plt.title("EEG Channel Correlation Heatmap")

    plt.tight_layout()

    output = "plots/channel_correlation_heatmap.png"

    plt.savefig(output,dpi=300)

    plt.close()

    print(f"Heatmap saved to: {output}")


# -------------------------------------------------------
# Complete Pipeline
# -------------------------------------------------------

def channel_correlation_analysis(df):

    correlation = compute_channel_correlation(df)

    plot_correlation_heatmap(correlation)

    return correlation


if __name__ == "__main__":

    print("Channel Correlation Module Loaded Successfully.")