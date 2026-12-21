# National Rail Data Analysis and Forecasting

Author: **Paul Akinpelu** (Burton, United Kingdom)

- Homepage: https://paulakinpelu.github.io/
- Google Scholar: https://scholar.google.com/citations?user=SHcDA0QAAAAJ&hl=en
- ORCID: https://orcid.org/0009-0007-4489-5642
- ResearchGate: https://www.researchgate.net/profile/Paul-Akinpelu
- Academia.edu: https://salford.academia.edu/PaulAkinpelu

## Overview

This project analyses and forecasts aspects of National Rail operations using machine learning. The dataset includes ticket purchases, journey details, delays and related features. Objectives include predicting journey delays, forecasting ticket sales and deriving insights from the dataset.

## Dataset (as stated)

| Item | Stated value |
|---|---|
| File | `railway.csv` |
| Records | 31,653 |
| Key columns | Transaction ID, Date of Purchase, Time of Purchase, Purchase Type, Payment Method, Railcard, Ticket Class, Ticket Type, Price, Departure Station, Arrival Destination, Date of Journey, Departure Time, Arrival Time, Actual Arrival Time, Journey Status, Reason for Delay, Refund Request |

## Repository structure

| Path | Description |
|---|---|
| `railway.csv` | Dataset |
| `requirements.txt` | Python dependencies |
| `CITATION.cff` | Citation metadata |
| `LICENSE` | MIT licence |
| `results/` | Results tables and figures (stated values only) |

## How to run

```bash
pip install -r requirements.txt
python -c "import pandas as pd; df = pd.read_csv('railway.csv'); print(df.shape); print(df.columns.tolist())"
```

## Methods named in this project

| Area | Stated methods |
|---|---|
| Exploratory analysis | Descriptive statistics, time-series plots, station heatmaps, correlation matrix |
| Delay prediction | Random Forest, Gradient Boosting, Logistic Regression; accuracy, precision, recall, F1-score, ROC-AUC |
| Ticket-sales forecasting | ARIMA, SARIMA, Prophet, LSTM; MAE, RMSE, MAPE |
| Clustering | K-Means, DBSCAN; silhouette score, Davies-Bouldin index |

## Results

| Item | Stated result |
|---|---|
| Dataset size | 31,653 records |
| Quantitative model results | _To be added — no metric values were stated in this README; none have been invented. Please supply the model outputs to populate this table and any charts/figures._ |

## Citation

Please cite this software using `CITATION.cff`, or:

```bibtex
@software{akinpelu_national_rail_forecasting,
  author = {Akinpelu, Paul},
  title = {National Rail Data Analysis and Forecasting},
  url = {https://github.com/Paulakinpelu/National-Rail-Data-Analysis-and-Forecasting}, doi = {10.5281/zenodo.25366733}
}
```

## Licence

MIT — see `LICENSE`.

## Open in Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Paulakinpelu/National-Rail-Data-Analysis-and-Forecasting/blob/main/National_Rail_Data_Analysis_and_Forecasting.ipynb)

This badge opens the latest notebook from GitHub in Google Colab. To save changes back, use **File → Save a copy in GitHub** in Colab and choose this repository, so GitHub remains the single source of truth and duplicate Drive copies are avoided.

## Publication

- Word count: 640 words
- Coding: included
- Visualisations: included
- Records analysed (stated data): 31,653

Word count visualisation (stated data only):

```text
640 words | ██████████████████████████████████████████████████
```

### Reference (APA 7th edition)

Akinpelu, P. (2026). *National Rail data analysis and forecasting: A reproducible analysis of 31,653 records* [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25366733

## ♥ Support

[![♥ Support](https://img.shields.io/badge/%E2%99%A5_Support-Paulakinpelu-ea4aaa?style=for-the-badge&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/Paulakinpelu)

If this project helps you, please consider sponsoring @Paulakinpelu on GitHub Sponsors.
