import pandas as pd
from pathlib import Path


# Get the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Dataset folder
DATASET_DIR = PROJECT_ROOT / "dataset"


def load_subject(subject_name: str):
    """
    Load one EEG subject CSV file.

    Example:
        load_subject("s00.csv")
    """

    file_path = DATASET_DIR / subject_name

    if not file_path.exists():
        raise FileNotFoundError(f"{subject_name} not found.")

    df = pd.read_csv(file_path, header=None)

    return df

# load data from here 
"""

This module is responsible for loading EEG CSV files from the dataset folder.
Instead of repeatedly writing pd.read_csv() throughout the project,
we create reusable functions that load EEG data whenever needed.
- Code reusability
- Centralized data loading
"""