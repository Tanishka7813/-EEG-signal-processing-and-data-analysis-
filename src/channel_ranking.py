"""
channel_ranking.py

Professional EEG Channel Ranking

Ranks EEG channels according to
their signal strength and quality.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("plots", exist_ok=True)
os.makedirs("results", exist_ok=True)


# -------------------------------------------------------
# Ranking
# -------------------------------------------------------

def rank_channels(feature_df):

    df = feature_df.copy()

    # Simple ranking score
    df["Score"] = (
        df["RMS"] * 0.4 +
        df["Variance"] * 0.4 +
        df["Energy"] / df["Energy"].max() * 20
    )

    df["Channel"] = df.index

    ranking = df.sort_values(
        "Score",
        ascending=False
    )

    ranking.insert(
        0,
        "Rank",
        range(1, len(ranking)+1)
    )

    output = "results/best_channels.csv"

    ranking.to_csv(output,index=False)

    print(f"Ranking saved to: {output}")

    return ranking


# -------------------------------------------------------
# Plot
# -------------------------------------------------------

def plot_channel_ranking(ranking):

    plt.figure(figsize=(12,6))

    plt.bar(
        ranking["Channel"].astype(str),
        ranking["Score"]
    )

    plt.title("EEG Channel Ranking")

    plt.xlabel("Channel")

    plt.ylabel("Quality Score")

    plt.grid(True)

    plt.tight_layout()

    output="plots/channel_ranking.png"

    plt.savefig(output,dpi=300)

    plt.close()

    print(f"Ranking Plot saved to: {output}")


# -------------------------------------------------------
# Complete Pipeline
# -------------------------------------------------------

def channel_ranking(feature_df):

    ranking = rank_channels(feature_df)

    plot_channel_ranking(ranking)

    return ranking


if __name__ == "__main__":

    print("Channel Ranking Module Loaded Successfully.")