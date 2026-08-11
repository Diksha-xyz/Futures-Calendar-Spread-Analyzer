# Futures Calendar Spread Analyzer

A beginner-level quantitative finance project that analyzes the relationship between near-month and far-month futures contracts.

## Objective

The project studies whether the difference between two futures contracts behaves around a historical average and identifies unusually wide or narrow spreads.

## Core Concept

Calendar Spread:

**Far-Month Price - Near-Month Price**

The project then calculates:

- Rolling spread mean
- Rolling standard deviation
- Z-score
- Spread volatility
- Wide/Narrow spread observations

## Features

- Futures contract comparison
- Calendar spread calculation
- Rolling statistical analysis
- Z-score based anomaly detection
- Interactive Streamlit dashboard
- Historical spread visualization

## Tech Stack

- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- SciPy

## Project Structure

```text
futures-calendar-spread-analyzer/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── sample_futures_data.csv
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── spread_analysis.py
│   ├── indicators.py
│   └── visualization.py
└── notebooks/
```

## Dataset

The included CSV is synthetic/demo data created for development and testing.

It should not be represented as actual historical exchange data.

For a real-market version, replace it with verified futures contract data from an appropriate data provider.

## Installation

```bash
pip install -r requirements.txt
```

## Run

From the project root:

```bash
streamlit run app.py
```

## Important Note

This project is an educational market-analysis tool. Wide/Narrow signals are statistical observations and should not be treated as trading recommendations.
