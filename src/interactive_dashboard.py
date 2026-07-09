"""
interactive_dashboard.py

Professional Interactive EEG Dashboard using Plotly.

Features
--------
1. Raw EEG Signal
2. Filtered EEG Signal
3. Power Spectral Density (PSD)
4. Brain Wave Power
"""

import os
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Create dashboard folder
os.makedirs("dashboard", exist_ok=True)


def create_dashboard(
    raw_signal,
    filtered_signal,
    frequencies,
    psd,
    band_powers,
):
    """
    Creates an interactive HTML dashboard.

    Parameters
    ----------
    raw_signal : numpy.ndarray

    filtered_signal : numpy.ndarray

    frequencies : numpy.ndarray

    psd : numpy.ndarray

    band_powers : dict
        {
            "Delta": value,
            "Theta": value,
            "Alpha": value,
            "Beta": value,
            "Gamma": value
        }
    """

    fig = make_subplots(
        rows=4,
        cols=1,
        subplot_titles=(
            "Raw EEG Signal",
            "Filtered EEG Signal",
            "Power Spectral Density",
            "Brain Wave Power",
        ),
        vertical_spacing=0.08,
    )

    # -------------------------------------------------------
    # Raw EEG
    # -------------------------------------------------------

    fig.add_trace(
        go.Scatter(
            y=raw_signal,
            mode="lines",
            name="Raw EEG",
        ),
        row=1,
        col=1,
    )

    # -------------------------------------------------------
    # Filtered EEG
    # -------------------------------------------------------

    fig.add_trace(
        go.Scatter(
            y=filtered_signal,
            mode="lines",
            name="Filtered EEG",
        ),
        row=2,
        col=1,
    )

    # -------------------------------------------------------
    # PSD
    # -------------------------------------------------------

    fig.add_trace(
        go.Scatter(
            x=frequencies,
            y=psd,
            mode="lines",
            name="PSD",
        ),
        row=3,
        col=1,
    )

    # -------------------------------------------------------
    # Brain Wave Power
    # -------------------------------------------------------

    fig.add_trace(
        go.Bar(
            x=list(band_powers.keys()),
            y=list(band_powers.values()),
            name="Band Power",
        ),
        row=4,
        col=1,
    )

    # -------------------------------------------------------
    # Dashboard Layout
    # -------------------------------------------------------

    fig.update_layout(

        title="Interactive EEG Signal Analysis Dashboard",

        template="plotly_white",

        height=1400,

        width=1300,

        hovermode="x unified",

        title_x=0.5,

        font=dict(size=14),

        showlegend=True,
    )

    output_path = "dashboard/eeg_dashboard.html"

    fig.write_html(
        output_path,
        include_plotlyjs="cdn",
    )

    print(f"Interactive Dashboard saved to: {output_path}")


if __name__ == "__main__":

    print("Interactive Dashboard Module Loaded Successfully.")