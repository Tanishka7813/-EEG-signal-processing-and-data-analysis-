"""
spectrogram_analysis.py

Professional EEG Spectrogram Analysis

Generates a spectrogram of the first EEG channel.
"""

import os
import matplotlib.pyplot as plt
from scipy.signal import spectrogram

os.makedirs("plots", exist_ok=True)


def generate_spectrogram(df, fs=256):

    signal = df.iloc[:, 0].to_numpy()

    frequencies, times, Sxx = spectrogram(
        signal,
        fs=fs,
        nperseg=256,
        noverlap=128
    )

    plt.figure(figsize=(12, 6))

    plt.pcolormesh(
        times,
        frequencies,
        10 * (Sxx + 1e-12),
        shading="gouraud"
    )

    plt.title("EEG Spectrogram")

    plt.xlabel("Time (seconds)")

    plt.ylabel("Frequency (Hz)")

    plt.colorbar(label="Power")

    plt.tight_layout()

    output = "plots/spectrogram.png"

    plt.savefig(output, dpi=300)

    plt.close()

    print(f"Spectrogram saved to: {output}")


if __name__ == "__main__":

    print("Spectrogram Module Loaded Successfully.")