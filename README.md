# SpaceX Falcon 9 First-Stage Landing Prediction

IBM Data Science Professional Certificate — Applied Data Science Capstone

## Business problem

SpaceX advertises Falcon 9 launches at about **$62M**, while other providers charge **$165M+**. Most of that gap comes from **reusing the first stage**: when the booster lands, SpaceX recovers it and flies it again.

In this project I play a data scientist at **SpaceY**, a fictional competitor bidding against SpaceX for launch contracts. If we can predict whether the first stage will land, we can estimate SpaceX's real cost for a mission and price our bids accordingly.

**Goal:** predict the landing outcome (`Class` = 1 landed, 0 did not land) from mission features.

## Pipeline

| Step | Notebook | What it does |
|---|---|---|
| 1 | `01_data_collection_api` | Launch data from the SpaceX REST API, IDs resolved through helper functions |
| 2 | `02_data_collection_webscraping` | Falcon 9 launch table scraped from Wikipedia with BeautifulSoup |
| 3 | `03_data_wrangling` | Missing values handled, `Class` label built from the landing `Outcome` |
| 4 | `04_eda_sql` | Exploratory queries on a SQLite database |
| 5 | `05_eda_dataviz_v2` | Visual EDA (seaborn/matplotlib) and one-hot feature engineering |
| 6 | `06_folium_launch_sites` | Interactive maps: launch sites, outcomes, distances to proximities |
| 7 | `dashboard/07_interactive_dashboard_with_plotly_dash.py` | Interactive Plotly Dash dashboard |
| 8 | `08_machine_learning_prediction` | Logistic Regression, SVM, Decision Tree, KNN tuned with `GridSearchCV` (cv=10) |

> **Note on Lab 1:** during the project the SpaceX API was down (Cloudflare error 522). The helper-function code is kept as written, and the notebook falls back to IBM's reference dataset to complete the lab.

## Key results

**Launch sites**
- **KSC LC-39A** has both the largest share of successful launches (41.7%) and the highest success rate (76.9%).
- Launch sites sit close to the **coastline (~0.9 km)**, **highways (~0.6 km)** and **railways (~1.3 km)**, but far from **cities (~51 km)**: logistics nearby, safety buffer from populated areas.

**Mission features**
- Success rate rises steadily with **flight number** and over the **years (2013 → 2020)**: SpaceX learned to land.
- **LEO, ISS and SSO** orbits show high success. **GTO** is harder (~50%), since far orbits leave less fuel to land.
- Payloads between **~2,000 and 5,500 kg** have the best success rate. The **FT** booster version performs best, and **v1.1** the worst.

**Models** (90 launches, 18-sample test set)

| Model | CV accuracy | Test accuracy |
|---|---|---|
| Logistic Regression | 0.846 | 0.833 |
| SVM | 0.848 | 0.833 |
| **Decision Tree** | **0.875** | **0.944** |
| KNN | 0.848 | 0.833 |

- The **Decision Tree** (`random_state=42`) is the best model: **94.4% test accuracy** (17/18) and the highest cross-validation score.
- Logistic Regression, SVM and KNN tie at **83.3% test accuracy** (15/18). Their main weakness is **false positives**: they catch only half of the failed landings (class 0 recall = 0.50). For SpaceY this is the costly error, since it would underestimate SpaceX's launch cost.
- **Caveat: the tree is unstable.** Without a fixed seed, its test accuracy ranged from 72% to 94% across runs, while the other three models stayed at 83.3%. With only 18 test samples, one prediction moves accuracy by 5.6 points. **More launch data** would be the biggest improvement.

## Repository structure

```
├── notebooks/      labs 01 to 08, in pipeline order
├── dashboard/      Plotly Dash app + its dataset
└── presentation/   final report (PDF)
```

## How to run

```bash
git clone https://github.com/yelassoui-ai/spacex-falcon9-landing-prediction.git
cd spacex-falcon9-landing-prediction
python -m venv .venv
source .venv/Scripts/activate      # Windows Git Bash  (Linux/Mac: source .venv/bin/activate)
pip install pandas numpy matplotlib seaborn requests beautifulsoup4 ipython-sql prettytable folium plotly dash scikit-learn jupyter
```

- **Notebooks:** open them in Jupyter or VS Code and run them in order.
- **Dashboard:**
  ```bash
  cd dashboard
  python 07_interactive_dashboard_with_plotly_dash.py
  ```
  then open http://127.0.0.1:8050 in your browser.

> Folium maps don't render on GitHub. To explore them interactively, open the notebook through [nbviewer](https://nbviewer.org/github/yelassoui-ai/spacex-falcon9-landing-prediction/blob/main/notebooks/06_folium_launch_sites.ipynb).

## Tech stack

Python · pandas · NumPy · requests · BeautifulSoup · SQLite · matplotlib · seaborn · Folium · Plotly Dash · scikit-learn

## Author

**Yousra El Assoui** — Data Science student at INSEA, Rabat