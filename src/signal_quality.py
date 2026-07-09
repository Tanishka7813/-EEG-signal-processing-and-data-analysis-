"""
signal_quality.py

Professional EEG Signal Quality Analysis

This module evaluates the quality of EEG signals.

Outputs:
---------
1. RMS
2. Energy
3. Variance
4. Standard Deviation
5. Peak-to-Peak Amplitude
6. Estimated SNR
7. Dynamic Range
8. Signal Quality Rating
9. CSV Report
10. Bar Chart
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("plots", exist_ok=True)
os.makedirs("results", exist_ok=True)


# -----------------------------------------------------
# Estimate Signal-to-Noise Ratio
# -----------------------------------------------------

def estimate_snr(signal):

    signal_power = np.mean(signal ** 2)

    noise = signal - np.mean(signal)

    noise_power = np.mean(noise ** 2)

    if noise_power == 0:
        return 100

    return 10 * np.log10(signal_power / noise_power)


# -----------------------------------------------------
# Quality Rating
# -----------------------------------------------------

def quality_label(snr):

    if snr >= 20:
        return "Excellent"

    elif snr >= 10:
        return "Good"

    elif snr >= 5:
        return "Average"

    else:
        return "Poor"


# -----------------------------------------------------
# Analyze Signal Quality
# -----------------------------------------------------

def analyze_signal_quality(df):

    results = []

    for channel in df.columns:

        signal = df[channel].to_numpy()

        rms = np.sqrt(np.mean(signal ** 2))

        energy = np.sum(signal ** 2)

        variance = np.var(signal)

        std = np.std(signal)

        peak_to_peak = np.ptp(signal)

        dynamic_range = np.max(signal) - np.min(signal)

        snr = estimate_snr(signal)

        results.append({

            "Channel": channel,

            "RMS": rms,

            "Energy": energy,

            "Variance": variance,

            "Std": std,

            "Peak-to-Peak": peak_to_peak,

            "Dynamic Range": dynamic_range,

            "Estimated SNR (dB)": round(snr,2),

            "Quality": quality_label(snr)

        })

    return pd.DataFrame(results)


# -----------------------------------------------------
# Save CSV
# -----------------------------------------------------

def save_signal_quality(results):

    output = "results/signal_quality.csv"

    results.to_csv(output,index=False)

    print(f"Signal Quality saved to: {output}")


# -----------------------------------------------------
# Plot RMS
# -----------------------------------------------------

def plot_signal_quality(results):

    plt.figure(figsize=(14,6))

    plt.bar(

        results["Channel"].astype(str),

        results["RMS"]

    )

    plt.title("RMS of EEG Channels")

    plt.xlabel("EEG Channel")

    plt.ylabel("RMS")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(

        "plots/signal_quality.png",

        dpi=300

    )

    plt.close()

    print("Signal Quality Plot Saved.")


# -----------------------------------------------------
# Complete Pipeline
# -----------------------------------------------------

def signal_quality_analysis(df):

    results = analyze_signal_quality(df)

    save_signal_quality(results)

    plot_signal_quality(results)

    return results


if __name__ == "__main__":

    print("Signal Quality Module Loaded Successfully.")