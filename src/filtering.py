"""
filtering.py

Professional EEG Signal Filtering Module

This module performs preprocessing of EEG signals before
feature extraction and machine learning.

Pipeline
--------
1. Remove DC Offset
2. Remove Baseline Drift
3. Apply Butterworth Band-pass Filter
4. Apply 50 Hz Notch Filter
5. Normalize Signal
"""

import pandas as pd
import numpy as np
from scipy.signal import butter, filtfilt, iirnotch, detrend


# --------------------------------------------------------
# Remove DC Offset
# --------------------------------------------------------

def remove_dc_offset(df):
    """
    Remove DC Offset from every EEG channel.

    This centers every channel around zero.
    """

    return df - df.mean()


# --------------------------------------------------------
# Remove Baseline Drift
# --------------------------------------------------------

def remove_baseline_drift(df):
    """
    Remove slow baseline drift using linear detrending.
    """

    detrended = df.apply(lambda col: detrend(col))

    return pd.DataFrame(detrended, columns=df.columns)


# --------------------------------------------------------
# Butterworth Band-pass Filter
# --------------------------------------------------------

def bandpass_filter(df, lowcut=0.5, highcut=50, fs=256, order=4):
    """
    Apply Butterworth Band-pass Filter.

    Keeps only useful EEG frequencies.
    """

    nyquist = 0.5 * fs

    low = lowcut / nyquist
    high = highcut / nyquist

    b, a = butter(order, [low, high], btype="band")

    filtered = df.apply(lambda col: filtfilt(b, a, col))

    return filtered


# --------------------------------------------------------
# 50 Hz Notch Filter
# --------------------------------------------------------

def notch_filter(df, freq=50, fs=256, quality_factor=30):
    """
    Remove 50 Hz power-line interference.
    """

    b, a = iirnotch(freq, quality_factor, fs)

    filtered = df.apply(lambda col: filtfilt(b, a, col))

    return filtered


# --------------------------------------------------------
# Normalize EEG Signal
# --------------------------------------------------------

def normalize_signal(df):
    """
    Normalize every EEG channel.

    Mean = 0
    Standard Deviation = 1
    """

    normalized = (df - df.mean()) / df.std()

    return normalized


# --------------------------------------------------------
# Complete EEG Filtering Pipeline
# --------------------------------------------------------

def preprocess_signal_pipeline(df):
    """
    Complete professional EEG preprocessing pipeline.

    Steps
    -----
    1. Remove DC Offset
    2. Remove Baseline Drift
    3. Band-pass Filter
    4. Notch Filter
    5. Normalize Signal
    """

    df = remove_dc_offset(df)

    print("✓ DC Offset Removed")

    df = remove_baseline_drift(df)

    print("✓ Baseline Drift Removed")

    df = bandpass_filter(df)

    print("✓ Band-pass Filtering Completed")

    df = notch_filter(df)

    print("✓ 50 Hz Notch Filtering Completed")

    df = normalize_signal(df)

    print("✓ Signal Normalized")

    return df