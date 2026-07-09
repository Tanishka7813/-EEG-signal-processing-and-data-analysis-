"""
frequency_analysis.py

Professional EEG Frequency Analysis Module

Features
--------
1. Fast Fourier Transform (FFT)
2. Power Spectral Density (PSD)
3. Dominant Frequency Detection
4. Absolute Band Power
5. Relative Band Power
6. PSD Plot
7. FFT Plot
8. Band Power Plot
9. Save Frequency Results
"""

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from scipy.signal import welch
from scipy.fft import rfft, rfftfreq


# -----------------------------------------------------
# Create Output Folders
# -----------------------------------------------------

plots_folder = Path("plots")
plots_folder.mkdir(exist_ok=True)

results_folder = Path("results")
results_folder.mkdir(exist_ok=True)


# -----------------------------------------------------
# FFT Analysis
# -----------------------------------------------------

def compute_fft(signal, fs=256):

    samples = len(signal)

    fft_values = np.abs(rfft(signal))

    frequencies = rfftfreq(samples, d=1 / fs)

    return frequencies, fft_values


# -----------------------------------------------------
# Power Spectral Density
# -----------------------------------------------------

def compute_psd(signal, fs=256):

    frequencies, psd = welch(
        signal,
        fs=fs,
        nperseg=min(1024, len(signal))
    )

    return frequencies, psd


# -----------------------------------------------------
# Dominant Frequency
# -----------------------------------------------------

def dominant_frequency(frequencies, psd):

    return frequencies[np.argmax(psd)]
# -----------------------------------------------------
# EEG Band Power
# -----------------------------------------------------

def calculate_band_power(frequencies, psd):

    bands = {
        "Delta": (0.5, 4),
        "Theta": (4, 8),
        "Alpha": (8, 13),
        "Beta": (13, 30),
        "Gamma": (30, 50),
    }

    powers = {}

    for band, (low, high) in bands.items():

        mask = (frequencies >= low) & (frequencies < high)

        powers[band] = np.trapezoid(
            psd[mask],
            frequencies[mask]
        )

    return powers


# -----------------------------------------------------
# Relative Band Power
# -----------------------------------------------------

def calculate_relative_band_power(band_powers):

    total_power = sum(band_powers.values())

    relative = {}

    for band, power in band_powers.items():

        if total_power == 0:
            relative[band] = 0

        else:
            relative[band] = (
                power / total_power
            ) * 100

    return relative
# -----------------------------------------------------
# FFT Plot
# -----------------------------------------------------

def plot_fft(frequencies, fft_values):

    plt.figure(figsize=(12, 5))

    plt.plot(
        frequencies,
        fft_values,
        color="royalblue"
    )

    plt.title("Fast Fourier Transform (FFT)")

    plt.xlabel("Frequency (Hz)")

    plt.ylabel("Magnitude")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        plots_folder / "fft.png",
        dpi=300
    )

    plt.close()

    print("FFT plot saved successfully.")


# -----------------------------------------------------
# PSD Plot
# -----------------------------------------------------

def plot_psd(frequencies, psd):

    plt.figure(figsize=(12, 5))

    plt.semilogy(
        frequencies,
        psd,
        color="darkgreen"
    )

    plt.title("Power Spectral Density")

    plt.xlabel("Frequency (Hz)")

    plt.ylabel("Power / Frequency")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        plots_folder / "psd.png",
        dpi=300
    )

    plt.close()

    print("PSD plot saved successfully.")
    # -----------------------------------------------------
# EEG Band Power Plot
# -----------------------------------------------------

def plot_band_power(band_powers):

    plt.figure(figsize=(8, 5))

    plt.bar(
        list(band_powers.keys()),
        list(band_powers.values()),
        color=[
            "royalblue",
            "orange",
            "green",
            "red",
            "purple",
        ],
    )

    plt.title("EEG Frequency Band Power")

    plt.xlabel("Brain Waves")

    plt.ylabel("Power")

    plt.tight_layout()

    plt.savefig(
        plots_folder / "band_power.png",
        dpi=300
    )

    plt.close()

    print("Band Power plot saved successfully.")


# -----------------------------------------------------
# Save Frequency Results
# -----------------------------------------------------

def save_frequency_results(results):

    df = pd.DataFrame([results])

    df.to_csv(
        results_folder / "frequency_results.csv",
        index=False,
    )

    print("Frequency results saved successfully.")
    # -----------------------------------------------------
# Complete Frequency Analysis Pipeline
# -----------------------------------------------------

def frequency_analysis(df, sampling_frequency=256):

    signal = df.iloc[:, 0].to_numpy()

    # FFT
    fft_frequencies, fft_values = compute_fft(
        signal,
        sampling_frequency,
    )

    # PSD
    frequencies, psd = compute_psd(
        signal,
        sampling_frequency,
    )

    # Dominant Frequency
    dominant = dominant_frequency(
        frequencies,
        psd,
    )

    # Band Power
    band_powers = calculate_band_power(
        frequencies,
        psd,
    )

    # Relative Band Power
    relative_band_powers = calculate_relative_band_power(
        band_powers,
    )

    # Save Plots
    plot_fft(
        fft_frequencies,
        fft_values,
    )

    plot_psd(
        frequencies,
        psd,
    )

    plot_band_power(
        band_powers,
    )
        # -----------------------------------------------------
    # Prepare Results
    # -----------------------------------------------------

    results = {

        # Dashboard
        "frequencies": frequencies,
        "psd": psd,

        # FFT
        "fft_frequencies": fft_frequencies,
        "fft_values": fft_values,

        # Dominant Frequency
        "dominant_frequency": round(dominant, 2),

        # Absolute Band Power
        "delta": band_powers["Delta"],
        "theta": band_powers["Theta"],
        "alpha": band_powers["Alpha"],
        "beta": band_powers["Beta"],
        "gamma": band_powers["Gamma"],

        # Relative Band Power
        "delta_percent": relative_band_powers["Delta"],
        "theta_percent": relative_band_powers["Theta"],
        "alpha_percent": relative_band_powers["Alpha"],
        "beta_percent": relative_band_powers["Beta"],
        "gamma_percent": relative_band_powers["Gamma"],
    }

    save_frequency_results({

        "Dominant Frequency (Hz)": results["dominant_frequency"],

        "Delta Power": results["delta"],
        "Theta Power": results["theta"],
        "Alpha Power": results["alpha"],
        "Beta Power": results["beta"],
        "Gamma Power": results["gamma"],

        "Delta (%)": results["delta_percent"],
        "Theta (%)": results["theta_percent"],
        "Alpha (%)": results["alpha_percent"],
        "Beta (%)": results["beta_percent"],
        "Gamma (%)": results["gamma_percent"],

    })

    return results


if __name__ == "__main__":

    print("Professional Frequency Analysis Module Loaded Successfully.")




