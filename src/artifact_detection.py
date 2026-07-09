"""
artifact_detection.py

Professional EEG Artifact Detection

This module detects possible EEG artifacts
based on signal amplitude.

Outputs
-------
1. Artifact Report
2. Artifact Plot
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("plots", exist_ok=True)
os.makedirs("results", exist_ok=True)


# ----------------------------------------------------
# Artifact Classification
# ----------------------------------------------------

def classify_artifact(max_amp, threshold=100):

    if max_amp < 60:
        return "Excellent"

    elif max_amp < threshold:
        return "Good"

    else:
        return "Artifact Detected"


# ----------------------------------------------------
# Analyze Channels
# ----------------------------------------------------

def detect_artifacts(df, threshold=100):

    results = []

    for channel in df.columns:

        signal = df[channel].to_numpy()

        maximum = np.max(np.abs(signal))

        peak_to_peak = np.ptp(signal)

        status = classify_artifact(maximum, threshold)

        results.append({

            "Channel": channel,

            "Maximum Amplitude": maximum,

            "Peak-to-Peak": peak_to_peak,

            "Threshold": threshold,

            "Status": status

        })

    return pd.DataFrame(results)


# ----------------------------------------------------
# Save Report
# ----------------------------------------------------

def save_artifact_report(results):

    output = "results/artifact_report.csv"

    results.to_csv(output,index=False)

    print(f"Artifact Report saved to: {output}")


# ----------------------------------------------------
# Plot
# ----------------------------------------------------

def plot_artifacts(results):

    plt.figure(figsize=(14,6))

    plt.bar(

        results["Channel"].astype(str),

        results["Maximum Amplitude"]

    )

    plt.axhline(

        y=100,

        color="red",

        linestyle="--",

        label="Threshold"

    )

    plt.title("Artifact Detection")

    plt.xlabel("EEG Channel")

    plt.ylabel("Maximum Amplitude")

    plt.legend()

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(

        "plots/artifact_detection.png",

        dpi=300

    )

    plt.close()

    print("Artifact Plot Saved.")


# ----------------------------------------------------
# Complete Pipeline
# ----------------------------------------------------

def artifact_detection(df):

    results = detect_artifacts(df)

    save_artifact_report(results)

    plot_artifacts(results)

    return results


if __name__ == "__main__":

    print("Artifact Detection Module Loaded Successfully.")