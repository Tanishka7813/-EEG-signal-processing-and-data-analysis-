"""
visualization.py

Functions for visualizing EEG signals.

This module provides:
1. Raw EEG Signal
2. Filtered EEG Signal
3. Raw vs Filtered Comparison
"""

import os
import matplotlib.pyplot as plt


def plot_raw_signal(signal, output_folder="plots"):
    """
    Plot and save the raw EEG signal.
    """

    os.makedirs(output_folder, exist_ok=True)

    plt.figure(figsize=(14, 5))

    plt.plot(signal, color="blue")

    plt.title("Raw EEG Signal")

    plt.xlabel("Samples")

    plt.ylabel("Amplitude (µV)")

    plt.grid(True)

    plt.tight_layout()

    save_path = os.path.join(output_folder, "raw_signal.png")

    plt.savefig(save_path, dpi=300)

    plt.close()

    print(f"Raw EEG plot saved to: {save_path}")


def plot_filtered_signal(signal, output_folder="plots"):
    """
    Plot and save the filtered EEG signal.
    """

    os.makedirs(output_folder, exist_ok=True)

    plt.figure(figsize=(14, 5))

    plt.plot(signal, color="green")

    plt.title("Filtered EEG Signal")

    plt.xlabel("Samples")

    plt.ylabel("Amplitude (µV)")

    plt.grid(True)

    plt.tight_layout()

    save_path = os.path.join(output_folder, "filtered_signal.png")

    plt.savefig(save_path, dpi=300)

    plt.close()

    print(f"Filtered EEG plot saved to: {save_path}")


def plot_comparison(raw_signal, filtered_signal, output_folder="plots"):
    """
    Plot raw and filtered EEG signals together.
    """

    os.makedirs(output_folder, exist_ok=True)

    plt.figure(figsize=(14, 5))

    plt.plot(raw_signal, label="Raw Signal", alpha=0.6)

    plt.plot(filtered_signal, label="Filtered Signal", linewidth=2)

    plt.title("Raw vs Filtered EEG Signal")

    plt.xlabel("Samples")

    plt.ylabel("Amplitude (µV)")

    plt.legend()

    plt.grid(True)

    plt.tight_layout()

    save_path = os.path.join(output_folder, "comparison_signal.png")

    plt.savefig(save_path, dpi=300)

    plt.close()

    print(f"Comparison plot saved to: {save_path}")