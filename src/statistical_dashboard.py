"""
statistical_dashboard.py

Professional EEG Statistical Dashboard

Creates a statistical summary of
the complete EEG analysis.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("plots", exist_ok=True)
os.makedirs("results", exist_ok=True)


# -------------------------------------------------------
# Statistical Summary
# -------------------------------------------------------

def generate_dashboard(features, signal_quality, brain_wave, artifacts):

    summary = {

        "Metric": [

            "Total Channels",
            "Average RMS",
            "Average Variance",
            "Average Energy",
            "Average SNR (dB)",
            "Dominant Brain Wave",
            "Artifact Channels"

        ],

        "Value": [

            len(features),

            round(features["RMS"].mean(),2),

            round(features["Variance"].mean(),2),

            round(features["Energy"].mean(),2),

            round(signal_quality["Estimated SNR (dB)"].mean(),2),

            brain_wave.loc[
                brain_wave["Power"].idxmax(),
                "Brain Wave"
            ],

            len(
                artifacts[
                    artifacts["Status"]=="Artifact Detected"
                ]
            )

        ]

    }

    dashboard = pd.DataFrame(summary)

    output="results/statistical_summary.csv"

    dashboard.to_csv(output,index=False)

    print(f"Dashboard saved to: {output}")

    return dashboard


# -------------------------------------------------------
# Dashboard Plot
# -------------------------------------------------------

def plot_dashboard(dashboard):

    plt.figure(figsize=(10,6))

    plt.axis("off")

    table = plt.table(

        cellText=dashboard.values,

        colLabels=dashboard.columns,

        loc="center"

    )

    table.auto_set_font_size(False)

    table.set_fontsize(11)

    table.scale(1.2,2)

    plt.title("EEG Statistical Dashboard")

    output="plots/statistical_dashboard.png"

    plt.savefig(output,dpi=300)

    plt.close()

    print(f"Dashboard Plot saved to: {output}")


# -------------------------------------------------------
# Complete Pipeline
# -------------------------------------------------------

def statistical_dashboard(

        features,

        signal_quality,

        brain_wave,

        artifacts

):

    dashboard = generate_dashboard(

        features,

        signal_quality,

        brain_wave,

        artifacts

    )

    plot_dashboard(dashboard)

    return dashboard


if __name__ == "__main__":

    print("Statistical Dashboard Module Loaded Successfully.")