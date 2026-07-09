"""
config.py

Central configuration file for the EEG Signal Processing Project.

All project constants are defined here.
"""

# ==========================================
# Dataset Configuration
# ==========================================

DATASET_FOLDER = "dataset"

DEFAULT_SUBJECT = "s00.csv"


# ==========================================
# EEG Sampling Configuration
# ==========================================

SAMPLING_FREQUENCY = 256      # Hz


# ==========================================
# Band-pass Filter
# ==========================================

LOWCUT = 0.5                 # Hz

HIGHCUT = 50                 # Hz

FILTER_ORDER = 4


# ==========================================
# Notch Filter
# ==========================================

NOTCH_FREQUENCY = 50         # Hz

QUALITY_FACTOR = 30


# ==========================================
# Output Folders
# ==========================================

PLOTS_FOLDER = "plots"

RESULTS_FOLDER = "results"

REPORT_FOLDER = "report"


# ==========================================
# Brain Wave Frequency Bands
# ==========================================

DELTA = (0.5, 4)

THETA = (4, 8)

ALPHA = (8, 13)

BETA = (13, 30)

GAMMA = (30, 50)


# ==========================================
# Visualization Settings
# ==========================================

FIGURE_WIDTH = 12

FIGURE_HEIGHT = 6

IMAGE_DPI = 300


# ==========================================
# Machine Learning Settings
# ==========================================

TEST_SIZE = 0.2

RANDOM_STATE = 42


# ==========================================
# Console
# ==========================================

PROJECT_NAME = "EEG Signal Processing and Data Analysis"

VERSION = "1.0"