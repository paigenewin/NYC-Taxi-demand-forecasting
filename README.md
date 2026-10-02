[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/rGQRVS1B)
# NYC Airport Taxi Demand Forecasting and Fleet Positioning

This project analyses and forecasts one-hour-ahead Yellow Taxi demand at John F. Kennedy International Airport (JFK) and LaGuardia Airport (LGA) using 2025 NYC TLC Yellow Taxi trip records and scheduled US Bureau of Transportation Statistics (BTS) flight data.

The analysis builds hourly airport-level pickup and drop-off demand, investigates relationships between scheduled flights and taxi activity, compares baseline, Ridge Regression, and Random Forest models, and derives a taxi-flow imbalance signal for short-term fleet positioning.

## Repository Structure

```text
.
├── data/
│   ├── raw/
│   │   ├── flights/          # 2025 BTS flight files (.csv.gz)
│   │   └── taxi/             # downloaded by script; not tracked by Git
│   └── taxi_zones/           # NYC taxi zone shapefile
├── notebook/
│   └── full_analysis_2025.ipynb
├── scripts/
│   └── download_taxi_data.py
├── requirements.txt
└── README.md
```

## Data Sources

- **NYC TLC Yellow Taxi Trip Records (2025):** monthly Yellow Taxi Parquet files from the NYC Taxi and Limousine Commission.
- **BTS Flight Data (2025):** monthly on-time reporting files used for scheduled arrival and departure information.
- **NYC Taxi Zones:** TLC taxi-zone shapefile used for airport-zone mapping and spatial visualisation.

The BTS flight files and taxi-zone shapefile are included in the repository. The larger NYC TLC Yellow Taxi files are downloaded separately using the provided script.

## Requirements

The project was developed using:

- Python 3.11.15
- Java 17.0.20
- PySpark 3.5.9

Install the required Python packages from the repository root:

```bash
pip install -r requirements.txt
```

PySpark requires a working Java installation. Java 17 is recommended.

## Download Taxi Data

From the repository root, run:

```bash
python scripts/download_taxi_data.py
```

This downloads the 12 monthly 2025 Yellow Taxi Parquet files into:

```text
data/raw/taxi/
```

Existing files are skipped automatically.

## Run the Analysis

After installing the requirements and downloading the taxi data, launch Jupyter from the repository root:

```bash
jupyter notebook
```

Then open:

```text
notebook/full_analysis_2025.ipynb
```

Run the notebook from top to bottom.

## Modelling Setup

The forecasting task predicts airport taxi demand one hour ahead.

- Training period: January–October 2025
- Hyperparameter validation: September–October 2025
- Final test period: November–December 2025
- Models: historical baselines, Ridge Regression, and Random Forest Regression
- Evaluation metrics: MAE and RMSE

Separate models are fitted for airport pickups and drop-offs. Their forecasts are then combined to estimate taxi-flow imbalance for fleet-positioning interpretation.

## Reproducibility Note

All notebook data paths are relative to the repository root. Run the taxi-data download script and launch Jupyter from the repository root so that the paths resolve correctly.

Scheduled flight features use the BTS fields available in the submitted data. Values recorded as `2400` are treated as midnight of the following day; other overnight arrival-date ambiguity is documented in the notebook.