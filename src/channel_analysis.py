"""
channel_analysis.py

Professional EEG Channel-wise Analysis

This module analyzes every EEG channel individually.

Outputs:
---------
1. Channel Statistics
2. Dominant Frequency
3. Dominant Brain Wave
4. CSV Report
5. Bar Chart of Dominant Frequencies
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import welch


# ----------------------------------------------------
# Create Output Folders
# ----------------------------------------------------

os.makedirs("plots", exist_ok=True)
os.makedirs("results", exist_ok=True)


# ----------------------------------------------------
# EEG Band Detection
# ----------------------------------------------------

def get_band(freq):

    if 0.5 <= freq < 4:
        return "Delta"

    elif 4 <= freq < 8:
        return "Theta"

    elif 8 <= freq < 13:
        return "Alpha"

    elif 13 <= freq < 30:
        return "Beta"

    elif 30 <= freq <= 50:
        return "Gamma"

    else:
        return "Unknown"


# ----------------------------------------------------
# Analyze All EEG Channels
# ----------------------------------------------------

def analyze_channels(df, fs=256):

    results = []

    for column in df.columns:

        signal = df[column].to_numpy()

        frequencies, psd = welch(signal, fs=fs)

        dominant_frequency = frequencies[np.argmax(psd)]

        results.append({

            "Channel": column,

            "Mean": np.mean(signal),

            "Median": np.median(signal),

            "Std": np.std(signal),

            "Variance": np.var(signal),

            "Minimum": np.min(signal),

            "Maximum": np.max(signal),

            "RMS": np.sqrt(np.mean(signal ** 2)),

            "Dominant Frequency (Hz)": round(dominant_frequency,2),

            "Dominant Brain Wave": get_band(dominant_frequency)

        })

    return pd.DataFrame(results)


# ----------------------------------------------------
# Save CSV
# ----------------------------------------------------

def save_channel_results(results):

    output = "results/channel_analysis.csv"

    results.to_csv(output,index=False)

    print(f"Channel Analysis saved to: {output}")


# ----------------------------------------------------
# Plot Dominant Frequency
# ----------------------------------------------------

def plot_channel_frequencies(results):

    plt.figure(figsize=(14,6))

    plt.bar(

        results["Channel"].astype(str),

        results["Dominant Frequency (Hz)"]

    )

    plt.title("Dominant Frequency of Every EEG Channel")

    plt.xlabel("EEG Channel")

    plt.ylabel("Frequency (Hz)")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig("plots/channel_frequencies.png",dpi=300)

    plt.close()

    print("Channel Frequency Plot Saved.")


# ----------------------------------------------------
# Complete Pipeline
# ----------------------------------------------------

def channel_analysis(df):

    results = analyze_channels(df)

    save_channel_results(results)

    plot_channel_frequencies(results)

    return results


if __name__ == "__main__":

    print("Channel Analysis Module Loaded Successfully.")