"""
brain_wave_analysis.py

Professional EEG Brain Wave Analysis

This module computes overall brain-wave power
across all EEG channels.

Outputs
-------
1. Delta Power
2. Theta Power
3. Alpha Power
4. Beta Power
5. Gamma Power
6. Percentage Distribution
7. CSV Report
8. Bar Chart
9. Pie Chart
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from scipy.signal import welch


# -----------------------------------------------------
# Create folders
# -----------------------------------------------------

os.makedirs("plots", exist_ok=True)
os.makedirs("results", exist_ok=True)


# -----------------------------------------------------
# EEG Bands
# -----------------------------------------------------

EEG_BANDS = {

    "Delta": (0.5,4),

    "Theta": (4,8),

    "Alpha": (8,13),

    "Beta": (13,30),

    "Gamma": (30,50)

}


# -----------------------------------------------------
# Calculate Total Band Power
# -----------------------------------------------------

def analyze_brain_waves(df, fs=256):

    total_band_power = {

        "Delta":0,

        "Theta":0,

        "Alpha":0,

        "Beta":0,

        "Gamma":0

    }

    for column in df.columns:

        signal = df[column].to_numpy()

        frequencies, psd = welch(signal, fs=fs)

        for band,(low,high) in EEG_BANDS.items():

            mask = (frequencies>=low) & (frequencies<high)

            power = np.trapz(psd[mask], frequencies[mask])

            total_band_power[band] += power

    total = sum(total_band_power.values())

    percentages = {}

    for band in total_band_power:

        percentages[band] = (

            total_band_power[band]/total*100

            if total!=0 else 0

        )

    return total_band_power, percentages


# -----------------------------------------------------
# Save CSV
# -----------------------------------------------------

def save_brain_wave_results(power, percentage):

    df = pd.DataFrame({

        "Brain Wave": list(power.keys()),

        "Power": list(power.values()),

        "Percentage": list(percentage.values())

    })

    output = "results/brain_wave_analysis.csv"

    df.to_csv(output,index=False)

    print(f"Brain Wave Analysis saved to: {output}")

    return df


# -----------------------------------------------------
# Bar Plot
# -----------------------------------------------------

def plot_brain_wave_bar(df):

    plt.figure(figsize=(8,5))

    plt.bar(

        df["Brain Wave"],

        df["Power"]

    )

    plt.title("EEG Brain Wave Power")

    plt.xlabel("Brain Wave")

    plt.ylabel("Power")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(

        "plots/brain_wave_distribution.png",

        dpi=300

    )

    plt.close()

    print("Brain Wave Bar Plot Saved.")


# -----------------------------------------------------
# Pie Chart
# -----------------------------------------------------

def plot_brain_wave_pie(df):

    plt.figure(figsize=(7,7))

    plt.pie(

        df["Percentage"],

        labels=df["Brain Wave"],

        autopct="%1.1f%%",

        startangle=90

    )

    plt.title("Brain Wave Percentage Distribution")

    plt.tight_layout()

    plt.savefig(

        "plots/brain_wave_pie_chart.png",

        dpi=300

    )

    plt.close()

    print("Brain Wave Pie Chart Saved.")


# -----------------------------------------------------
# Complete Pipeline
# -----------------------------------------------------

def brain_wave_analysis(df):

    power, percentage = analyze_brain_waves(df)

    results = save_brain_wave_results(

        power,

        percentage

    )

    plot_brain_wave_bar(results)

    plot_brain_wave_pie(results)

    return results


if __name__ == "__main__":

    print("Brain Wave Analysis Module Loaded Successfully.")