# RF Network Performance and Antenna Diversity Analysis

![MATLAB](https://img.shields.io/badge/MATLAB-RF_Analysis-E16737)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy)
![LTE](https://img.shields.io/badge/Wireless_Communication-LTE-blue)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)

## Statistical Analysis

### Empirical Cumulative Distribution Function (ECDF)

The empirical CDF represents the proportion of
measurement samples that are less than or equal
to a specified value.

$$
\hat{F}_n(x)=\frac{1}{n}\sum_{i=1}^{n}
\mathbf{1}(X_i\leq x)
$$

CDF analysis is used to compare throughput and
RF signal quality distributions across different
antenna diversity configurations.

### Mean Throughput

The average throughput is calculated as:

$$
\bar{T}=\frac{1}{N}\sum_{i=1}^{N}T_i
$$

Missing measurement values are excluded from
the statistical calculations.

### Antenna Diversity

Space diversity uses physically separated antenna
elements to exploit differences in received signals.

Polarization diversity uses differently polarized
antenna elements to reduce the impact of correlated
fading.

The effectiveness of diversity depends on antenna
correlation, propagation conditions, branch power
imbalance and receiver implementation.

## Overview

This project investigates the performance of antenna
diversity techniques in an indoor LTE network environment.

The analysis focuses on evaluating how space diversity,
polarization diversity and unequal antenna branch
attenuation affect wireless communication performance.

MATLAB and Python are used to process RF measurement
datasets, calculate statistical distributions and
visualize network performance metrics across seven
different measurement configurations.

## Academic Background

The project is based on work associated with the course
RF Equipment for Wireless Networks (COMM.SYS.510)
at Tampere University, Finland.

The original study focuses on diversity reception
in an indoor environment using LTE measurement data.

## Objectives

- Evaluate the performance of antenna diversity techniques
- Compare space and polarization diversity configurations
- Investigate the impact of antenna branch attenuation
- Analyse uplink and downlink throughput
- Evaluate RF signal strength and signal quality
- Perform empirical cumulative distribution analysis
- Compare statistical network performance metrics
- Visualize RF measurement results using MATLAB and Python

## Measurement Configuration

| Parameter | Configuration |
|---|---|
| Network technology | LTE FDD |
| Channel bandwidth | 5 MHz |
| Downlink MIMO | 2x2 |
| Measurement tool | QualiPoc |
| Measurement device | Xiaomi 11 |
| Environment | Indoor corridor |
| Diversity techniques | Space and polarization diversity |

## Measurement Scenarios

### Space Diversity

| Case | Configuration |
|---|---|
| 1a | Reference measurement without space diversity |
| 1b | Small antenna separation |
| 1c | Large antenna separation |
| 1d | Large separation with additional branch attenuation |

### Polarization Diversity

| Case | Configuration |
|---|---|
| 2a | Reference measurement without polarization diversity |
| 2b | Cross-polarization diversity |
| 2c | Polarization diversity with additional branch attenuation |

## RF Performance Metrics

| Metric | Description | Unit |
|---|---|---|
| RSRP | Reference Signal Received Power | dBm |
| RSRQ | Reference Signal Received Quality | dB |
| RSSI | Received Signal Strength Indicator | dBm |
| PDSCH | Downlink throughput | Mbps |
| PUSCH | Uplink throughput | Mbps |
| ECDF | Empirical Cumulative Distribution Function | Probability |

## Methodology

1. Import RF measurement datasets from Excel and CSV.
2. Extract relevant LTE performance metrics.
3. Convert measurement values to numeric format.
4. Handle missing and invalid observations.
5. Calculate empirical cumulative distributions.
6. Calculate mean uplink and downlink throughput.
7. Compare antenna diversity configurations.
8. Visualize and interpret network performance.

## Technologies

| Technology | Purpose |
|---|---|
| MATLAB | RF measurement analysis |
| Python | Statistical data processing |
| Pandas | Measurement data manipulation |
| NumPy | Numerical computation |
| Matplotlib | Scientific visualization |
| Jupyter Notebook | Exploratory data analysis |
| Excel and CSV | Measurement data storage |

## Results and Visualizations

### Original MATLAB Analysis

![Original MATLAB Figure 1](assets/matlab/Figure1.jpg)

![Original MATLAB Figure 2](assets/matlab/Figure2.jpg)

![Mean Downlink Throughput](assets/matlab/Figure3.jpg)

![Mean Uplink Throughput](assets/matlab/Figure4.jpg)

The original MATLAB CDF figures were labelled as uplink
throughput, although the script selected the downlink
throughput column. This is corrected in the updated
MATLAB implementation.

### Python-Based RF Analysis

#### Uplink Throughput CDF

![Uplink CDF Group 1](assets/python/output%201.png)

![Uplink CDF Group 2](assets/python/output%202.png)

#### Mean Uplink Throughput

![Mean Throughput Group 1](assets/python/output%203.png)

![Mean Throughput Group 2](assets/python/output%204.png)

#### RF Channel Conditions

![RSRP Analysis](assets/python/output%205.png)

![RSRQ Analysis](assets/python/output%206.png)

![RSSI Analysis](assets/python/output%207.png)

## Installation

Clone the repository:

```bash
git clone https://github.com/AnjumeeJeba/rf-network-performance-analysis.git
cd rf-network-performance-analysis
pip install -r requirements.txt
```

## Usage

### Python

```bash
python python/rf_analysis.py
```

### MATLAB

Open the repository folder in MATLAB and run:

```matlab
run('matlab/Finalcode.m')
```

MATLAB Statistics and Machine Learning Toolbox is
required for the ecdf function.

### Jupyter Notebook

```bash
jupyter notebook
```

Open the notebook inside the notebooks directory.

## Technical Skills

- RF engineering and wireless communications
- LTE network performance analysis
- Space and polarization diversity
- MIMO concepts
- RF measurement data processing
- Statistical performance evaluation
- MATLAB and Python programming
- Empirical cumulative distribution analysis
- Scientific data visualization
- Missing-value handling

## Limitations

The analysis is based on existing laboratory measurement
datasets rather than new physical measurements.

Performance comparisons are specific to the measured
environment and antenna configurations.

## Acknowledgements and Data Usage

This project is associated with university coursework.

The original measurement data and shared coursework
materials remain subject to their respective ownership
and redistribution permissions.

The repository contains adapted analysis code and
documents the original analytical approach.
