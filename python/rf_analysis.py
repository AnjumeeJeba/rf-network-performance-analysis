"""
RF Network Performance and Antenna Diversity Analysis.

Statistical analysis of original LTE measurement datasets
using empirical CDFs and mean throughput comparisons.
"""

from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# Measurement dataset directory
DATA_DIR = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "csv"
)

# Original measurement files
files = [
    "RF_lab__25Feb19_1(a).csv",
    "RF_lab__25Feb19_1(b).csv",
    "RF_lab__25Feb19_1(c).csv",
    "RF_lab__25Feb19_1(d).csv",
    "RF_lab__25Feb19_2(a).csv",
    "RF_lab__25Feb19_2(b).csv",
    "RF_lab__25Feb19_2(c).csv"
]

case_labels = [
    "1a", "1b", "1c", "1d",
    "2a", "2b", "2c"
]

# Original measurement groups
group1 = ["1a", "1b", "1c", "1d"]
group2 = ["2a", "2b", "2c"]

# Dictionaries for extracted measurements
uplink_data = {}
downlink_data = {}

rsrp_data = {}
rsrq_data = {}
rssi_data = {}


def extract_numeric(data, column):
    """Extract valid numeric measurement values."""

    return pd.to_numeric(
        data[column],
        errors="coerce"
    ).dropna().values


# Read original measurement datasets
for file, case in zip(files, case_labels):

    df = pd.read_csv(DATA_DIR / file)

    uplink_data[case] = extract_numeric(
        df, "PUSCH throughput"
    )

    downlink_data[case] = extract_numeric(
        df, "PDSCH throughput"
    )

    rsrp_data[case] = extract_numeric(
        df, "RSRP (LTE pcell)"
    )

    rsrq_data[case] = extract_numeric(
        df, "RSRQ (LTE pcell)"
    )

    rssi_data[case] = extract_numeric(
        df, "E-UTRAN carrier RSSI (LTE pcell)"
    )


def plot_cdf(data, cases, title, xlabel):
    """Plot empirical cumulative distributions."""

    plt.figure(figsize=(8, 6))

    for case in cases:

        if case in data and len(data[case]) > 0:

            data_sorted = np.sort(data[case])

            ecdf = (
                np.arange(1, len(data_sorted) + 1)
                / len(data_sorted)
            )

            plt.plot(
                data_sorted,
                ecdf,
                label=case,
                linewidth=2
            )

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("F(x)")
    plt.legend()
    plt.grid()
    plt.tight_layout()
    plt.show()


# Empirical CDF: space diversity
plot_cdf(
    uplink_data,
    group1,
    "Empirical CDF of PUSCH Throughput (1a-1d)",
    "Throughput (Mbps)"
)

# Empirical CDF: polarization diversity
plot_cdf(
    uplink_data,
    group2,
    "Empirical CDF of PUSCH Throughput (2a-2c)",
    "Throughput (Mbps)"
)


# Mean uplink throughput: Group 1
mean_uplink_group1 = [
    np.nanmean(uplink_data[case])
    for case in group1
]

plt.figure(figsize=(8, 6))

plt.bar(
    group1,
    mean_uplink_group1,
    color=["blue", "orange", "yellow", "purple"],
    edgecolor="black"
)

plt.title("Mean Values of PUSCH Throughput (1a-1d)")
plt.xlabel("Case")
plt.ylabel("Throughput (Mbps)")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.tight_layout()
plt.show()


# Mean uplink throughput: Group 2
mean_uplink_group2 = [
    np.nanmean(uplink_data[case])
    for case in group2
]

plt.figure(figsize=(8, 6))

plt.bar(
    group2,
    mean_uplink_group2,
    color=["green", "cyan", "red"],
    edgecolor="black"
)

plt.title("Mean Values of PUSCH Throughput (2a-2c)")
plt.xlabel("Case")
plt.ylabel("Throughput (Mbps)")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.tight_layout()
plt.show()


# RSRP channel condition analysis
plot_cdf(
    rsrp_data,
    case_labels,
    "CDF of RSRP (Channel Condition)",
    "RSRP (dBm)"
)

# RSRQ channel condition analysis
plot_cdf(
    rsrq_data,
    case_labels,
    "CDF of RSRQ (Channel Condition)",
    "RSRQ (dB)"
)

# RSSI channel condition analysis
plot_cdf(
    rssi_data,
    case_labels,
    "CDF of RSSI (Channel Condition)",
    "RSSI (dBm)"
)


# Numerical performance summary
summary = pd.DataFrame({
    "Case": case_labels,

    "Mean Uplink (Mbps)": [
        np.nanmean(uplink_data[case])
        for case in case_labels
    ],

    "Mean Downlink (Mbps)": [
        np.nanmean(downlink_data[case])
        for case in case_labels
    ],

    "Mean RSRP (dBm)": [
        np.nanmean(rsrp_data[case])
        for case in case_labels
    ],

    "Mean RSRQ (dB)": [
        np.nanmean(rsrq_data[case])
        for case in case_labels
    ],

    "Mean RSSI (dBm)": [
        np.nanmean(rssi_data[case])
        for case in case_labels
    ]
})

print("\nRF Performance Summary")
print(summary.round(3).to_string(index=False))
