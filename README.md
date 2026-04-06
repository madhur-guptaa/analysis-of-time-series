# Analysis of Time Series: Apple Health Step Count

This project performs a comprehensive time series analysis on personal step count data exported from Apple Health. It
was developed as part of the **Analysis of Time Series (1MS014)** course at the Master's level (10 credits).

The analysis explores seasonal patterns, identifies dominant frequencies using spectral estimation, and develops a
predictive model using the Box-Jenkins methodology.

## Course Context: Analysis of Time Series (1MS014)

The project applies several key concepts from the curriculum:

- **Stationary Time Series & ARIMA Processes:** Transforming raw data to achieve stationarity.
- **Box-Jenkins Method:** Systematic model identification, estimation, and diagnostic checking.
- **Seasonal Modeling:** Handling periodicities in daily activity data.
- **Spectral Theory:** Identifying dominant cycles (weekly, monthly) via periodograms and spectral density estimation.
- **Prediction:** Generating forecasts based on optimized SARIMA models.

## Overview

The analysis follows several key steps:

1. **Data Extraction:** Parsing the Apple Health XML export into a usable CSV format (`parse.py`).
2. **Exploratory Data Analysis (EDA):** Investigating rolling statistics, trends, and variance stabilization (Log
   transformation).
3. **Spectral Analysis:** Using periodograms and smoothing methods to identify dominant frequencies.
4. **Time Series Modeling:** Developing and optimizing a Seasonal AutoRegressive Integrated Moving Average (SARIMA)
   model.
5. **Model Diagnostics:** Exhaustive evaluation using residual analysis, ACF/PACF plots, Ljung-Box tests, and Q-Q plots
   to ensure the residuals behave as white noise.

## Repository Structure

- `parse.py`: Python script to parse `apple_health_export/export.xml` and aggregate data into `daily_steps.csv`.
- `Steps Analysis.ipynb`: Jupyter notebook containing the full time series analysis, visualization, and modeling.
- `daily_steps.csv`: The aggregated dataset used for analysis (dates and total step counts).
- `report/`: Folder containing the final report (`Report.tex`) and associated plots generated during the analysis.
- `pyproject.toml` & `uv.lock`: Dependency management files using [uv](https://github.com/astral-sh/uv).

## Getting Started

### Prerequisites

- [uv](https://github.com/astral-sh/uv) (recommended) or `pip`
- Python 3.12+

### Installation

If using `uv`, you can install dependencies and set up the environment with:

```bash
uv sync
```

### Running the Analysis

1. **Data Extraction:** If you have your own `export.xml` from Apple Health, place it in the `apple_health_export/`
   directory and run:
   ```bash
   uv run parse.py
   ```
   This will generate `daily_steps.csv`.

2. **Jupyter Notebook:** Open `Steps Analysis.ipynb` to view or rerun the analysis.
   ```bash
   uv run jupyter notebook "Steps Analysis.ipynb"
   ```

## Key Findings

- Identified a strong weekly seasonality in step counts.
- Successfully fitted a SARIMA model after log transformation and differencing to handle non-stationarity and variance.
- Validated the model through rigorous residual diagnostics, confirming that the residuals behave as white noise.
