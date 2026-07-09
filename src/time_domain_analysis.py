"""
time_domain_analysis.py

Professional EEG Time-Domain Analysis

This module extracts advanced time-domain features
from every EEG channel.

Outputs
-------
1. Mean
2. Standard Deviation
3. Variance
4. Skewness
5. Kurtosis
6. Zero Crossing Rate
7. Hjorth Activity
8. Hjorth Mobility
9. Hjorth Complexity

Results are saved in:
results/time_domain_analysis.csv
"""

import os
import numpy as np
import pandas as pd
from scipy.stats import skew, kurtosis

os.makedirs("results", exist_ok=True)


# ----------------------------------------------------
# Zero Crossing Rate
# ----------------------------------------------------

def zero_crossing_rate(signal):

    return np.sum(np.diff(np.sign(signal)) != 0) / len(signal)


# ----------------------------------------------------
# Hjorth Parameters
# ----------------------------------------------------

def hjorth_parameters(signal):

    first_derivative = np.diff(signal)

    second_derivative = np.diff(first_derivative)

    activity = np.var(signal)

    mobility = np.sqrt(
        np.var(first_derivative) / activity
    ) if activity != 0 else 0

    complexity = np.sqrt(
        np.var(second_derivative) /
        np.var(first_derivative)
    ) / mobility if mobility != 0 else 0

    return activity, mobility, complexity


# ----------------------------------------------------
# Analyze All Channels
# ----------------------------------------------------

def analyze_time_domain(df):

    results = []

    for channel in df.columns:

        signal = df[channel].to_numpy()

        activity, mobility, complexity = hjorth_parameters(signal)

        results.append({

            "Channel": channel,

            "Mean": np.mean(signal),

            "Std": np.std(signal),

            "Variance": np.var(signal),

            "Skewness": skew(signal),

            "Kurtosis": kurtosis(signal),

            "Zero Crossing Rate": zero_crossing_rate(signal),

            "Hjorth Activity": activity,

            "Hjorth Mobility": mobility,

            "Hjorth Complexity": complexity

        })

    return pd.DataFrame(results)


# ----------------------------------------------------
# Save CSV
# ----------------------------------------------------

def save_time_domain_results(results):

    output = "results/time_domain_analysis.csv"

    results.to_csv(output, index=False)

    print(f"Time Domain Analysis saved to: {output}")


# ----------------------------------------------------
# Complete Pipeline
# ----------------------------------------------------

def time_domain_analysis(df):

    results = analyze_time_domain(df)

    save_time_domain_results(results)

    return results


if __name__ == "__main__":

    print("Time Domain Analysis Module Loaded Successfully.")