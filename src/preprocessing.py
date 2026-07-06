import pandas as pd


def inspect_data(df: pd.DataFrame):
    """
    Print the first few rows and column names of the EEG dataframe.
    """
    print(df.head())
    print(df.columns)


def preprocess_data(df: pd.DataFrame):
    """
    Perform basic preprocessing on EEG data.
    """

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove rows containing missing values
    df = df.dropna()

    return df



"""
preprocessing.py

This module is responsible for preparing raw EEG signals before analysis.

Tasks:
1. Handle missing values
2. Remove unnecessary columns (if any)
3. Convert data into numerical format
4. Prepare the signal for visualization and feature extraction

Why?
Raw EEG data cannot always be analyzed directly.
Preprocessing improves data quality and ensures reliable analysis.

Advantages:
- Cleaner data
- Better visualization
- More accurate feature extraction
- Improved machine learning performance
Preprocessing =

✔ remove duplicates
✔ handle missing values
✔ remove noise (important in EEG)
✔ normalize data
✔ prepare data for model





Why are we not doing filtering yet?

Because we don't yet know:
How many EEG channels are there?
Column names?
Sampling frequency?
Signal format?

We'll inspect the data first, then apply EEG-specific preprocessing like filtering.
"""