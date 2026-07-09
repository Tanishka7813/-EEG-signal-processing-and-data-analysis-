"""
main.py

Main entry point for the EEG Signal Processing and Data Analysis project.

Workflow
--------
1. Load Dataset
2. Inspect Dataset
3. Preprocess Dataset
4. Apply Band-pass Filter
5. Apply Notch Filter
6. Visualize EEG Signal
7. Frequency Analysis
8. Feature Extraction
9. Generate Dashboard
10. Generate PDF Report
11. Save Results

This file acts as the controller of the entire project.
"""

from pathlib import Path

from config import (
    DEFAULT_SUBJECT,
    PROJECT_NAME,
)

from logger import logger

from load_data import load_subject

from preprocessing import (
    inspect_data,
    preprocess_data,
)

from filtering import (
    bandpass_filter,
    notch_filter,
)

from visualization import (
    plot_raw_signal,
    plot_filtered_signal,
    plot_comparison,
)

from feature_extraction import (
    extract_features,
    save_features,
)

from frequency_analysis import (
    frequency_analysis,
    plot_psd,
    plot_band_power,
)

from interactive_dashboard import create_dashboard

from pdf_report import generate_pdf
def main():

    logger.info("Project Started")

    print("=" * 60)
    print(PROJECT_NAME)
    print("=" * 60)

    # ----------------------------------------------------
    # Step 1 : Load Dataset
    # ----------------------------------------------------
    df = load_subject(DEFAULT_SUBJECT)

    logger.info("Dataset Loaded Successfully")

    print("\nDataset Loaded Successfully!\n")

    # ----------------------------------------------------
    # Step 2 : Inspect Dataset
    # ----------------------------------------------------
    inspect_data(df)

    logger.info("Dataset Inspection Completed")

    # ----------------------------------------------------
    # Step 3 : Preprocess Dataset
    # ----------------------------------------------------
    df = preprocess_data(df)

    logger.info("Preprocessing Completed")

    print("\nPreprocessing Completed!")
        # ----------------------------------------------------
    # Step 4 : Store Raw Signal
    # ----------------------------------------------------
    raw_signal = df.iloc[:, 0].to_numpy()

    # ----------------------------------------------------
    # Step 5 : Apply Band-pass Filter
    # ----------------------------------------------------
    df = bandpass_filter(df)

    logger.info("Band-pass Filtering Completed")

    print("Band-pass Filtering Completed!")

    # ----------------------------------------------------
    # Step 6 : Apply Notch Filter
    # ----------------------------------------------------
    df = notch_filter(df)

    logger.info("50 Hz Notch Filtering Completed")

    print("50 Hz Notch Filtering Completed!")

    # ----------------------------------------------------
    # Step 7 : Store Filtered Signal
    # ----------------------------------------------------
    filtered_signal = df.iloc[:, 0].to_numpy()
        # ----------------------------------------------------
    # Step 8 : Visualization
    # ----------------------------------------------------
    plot_raw_signal(raw_signal)

    plot_filtered_signal(filtered_signal)

    plot_comparison(raw_signal, filtered_signal)

    logger.info("Signal Visualization Completed")

    print("\nEEG Signal Visualization Completed!")

    # ----------------------------------------------------
    # Step 9 : Frequency Analysis
    # ----------------------------------------------------
    frequency_results = frequency_analysis(df)

    logger.info("Frequency Analysis Completed")

    plot_psd(
        frequency_results["frequencies"],
        frequency_results["psd"]
    )

    band_powers = {
        "Delta": frequency_results["delta"],
        "Theta": frequency_results["theta"],
        "Alpha": frequency_results["alpha"],
        "Beta": frequency_results["beta"],
        "Gamma": frequency_results["gamma"],
    }

    plot_band_power(band_powers)

    print("\nFrequency Analysis Completed!")
        # ----------------------------------------------------
    # Step 10 : Feature Extraction
    # ----------------------------------------------------
    features = extract_features(df)

    logger.info("Feature Extraction Completed")

    print("\nExtracted Features:\n")
    print(features)

    # ----------------------------------------------------
    # Step 11 : Save Features
    # ----------------------------------------------------
    project_root = Path(__file__).resolve().parent.parent

    output_file = project_root / "dataset" / "features.csv"

    save_features(features, output_file)

    logger.info("Features Saved Successfully")

    print("\nFeatures saved at:")
    print(output_file)

    # ----------------------------------------------------
    # Step 12 : Interactive Dashboard
    # ----------------------------------------------------
    create_dashboard(
        raw_signal=raw_signal,
        filtered_signal=filtered_signal,
        frequencies=frequency_results["frequencies"],
        psd=frequency_results["psd"],
        band_powers=band_powers,
    )

    logger.info("Interactive Dashboard Generated")
        # ----------------------------------------------------
    # Step 13 : Generate PDF Report
    # ----------------------------------------------------
    generate_pdf()

    logger.info("PDF Report Generated")

    # ----------------------------------------------------
    # Step 14 : Project Summary
    # ----------------------------------------------------
    print("\n" + "=" * 60)
    print("PROJECT SUMMARY")
    print("=" * 60)

    print(f"Dataset           : {DEFAULT_SUBJECT}")
    print(f"Channels          : {df.shape[1]}")
    print(f"Samples           : {df.shape[0]}")

    print(
        f"Dominant Frequency: "
        f"{frequency_results['dominant_frequency']:.2f} Hz"
    )

    dominant_band = max(
        band_powers,
        key=band_powers.get
    )

    print(f"Dominant Brain Wave : {dominant_band}")

    print("\nGenerated Outputs")

    print("✓ Feature CSV")
    print("✓ EEG Plots")
    print("✓ PSD Plot")
    print("✓ Brain Wave Plot")
    print("✓ Interactive Dashboard")
    print("✓ PDF Report")

    logger.info("Project Completed Successfully")

    print("\nProject Completed Successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()


