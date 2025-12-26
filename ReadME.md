# Census Income Prediction & Customer Segmentation

## Overview
This project analyzes census data to:

0. **Exploratory Data Analysis**
1. **Task 1:** Predict income levels (>$50K) using LightGBM classification
2. **Task 2:** Segment customers into 5 marketing personas using K-Means clustering

---

## Setup and Installation

### Prerequisites
- **Python 3.12.2** (recommended)
- pip (Python package manager)

### Install Python 3.12.2 and pip (if you don't have them)

#### macOS
```bash
# Using Homebrew (recommended)
brew install python@3.12

# Verify installation
python3.12 --version
pip3.12 --version
```

### Prerequisites (macOS Users)
This project uses XGBoost, which requires the OpenMP library on macOS. If you encounter an `OSError` related to `libxgboost.dylib`, install `libomp` via Homebrew:

```bash
brew install libomp
```

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone git@github.com:AdityMisra/TakeHomeProject-AdityaMisra.git
   cd TakeHomeProject-AdityaMisra
   ```

2. **Open project folder in VSCode**

3. **In the VSCode terminal, create Virtual Environment**
   ```bash
   python3.12 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

4. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```


5. Install the **Jupyter** extension if not already installed

6. Open any `.ipynb` file (e.g., `notebooks/task1.ipynb`)

7. **Select the Kernel:**
   - Click the **"Select Kernel"** button in the top right of the notebook
   - Choose **"Python Environments"**
   - Select the `.venv` environment (it should show as `./venv` or `Python 3.12.2 (.venv)`)
   - If it doesn't appear, click **"Find"** and navigate to `.venv/bin/python`

8. VS Code will now use your virtual environment for the notebook
9. Click **"Run All"** or run cells individually with the play button


### Alternative: Jupyter Lab/Notebook in Terminal
If you prefer the classic Jupyter interface:
```bash
jupyter notebook
# or
jupyter lab
```
Then navigate to `http://localhost:8888` in your browser.

---

## Running the Code

The notebooks are pre-configured to **load existing trained models**, so you can quickly see results without waiting for training. If you want to **retrain models from scratch** to verify the code works end-to-end, simply change the config flags.

### Option 1: Quick Start (Load Pre-trained Models) ~2 minutes

**Best for:** First-time viewers who want to see results immediately.

1. Run the notebooks:
   ```bash
   jupyter notebook notebooks/ExploratoryAnalysis.ipynb
   jupyter notebook notebooks/task1.ipynb
   jupyter notebook notebooks/task2.ipynb
   ```
2. The models will load from `models/task1_artifacts/` and `models/task2_artifacts/` automatically.

### Option 2: Retrain Models from Scratch (Full Training) ~40 minutes

**Best for:** Verifying the code works end-to-end and that results are reproducible.

1. Open `config.py` in the root directory
2. Change the settings to:
   ```python
   SKIP_TRAINING_TASK1 = False   # Retrain the income prediction model
   SKIP_TRAINING_TASK2 = False   # Retrain the customer segmentation model
   ```
3. Run the notebooks:
   ```bash
   jupyter notebook notebooks/ExploratoryAnalysis.ipynb
   jupyter notebook notebooks/task1.ipynb   # Takes ~25 minutes
   jupyter notebook notebooks/task2.ipynb   # Takes ~10 minutes
   ```
4. The models will train from scratch and save new artifacts.

---


## Project Structure

```
.
├── config.py                          # Configuration flags for training/loading
├── requirements.txt                   # Python dependencies
├── ReadME.md                          # This file
│
├── data/
│   ├── census-bureau.columns          # Column names for dataset
│   └── census-bureau.data             # Raw census data
│
├── notebooks/
│   ├── ExploratoryAnalysis.ipynb      # Initial data exploration
│   ├── task1.ipynb                    # Income prediction (LightGBM)
│   └── task2.ipynb                    # Customer segmentation (K-Means)
│
└── models/
    ├── task1_artifacts/               # Task 1 trained models
    │   ├── lgbm_tuned_final.pkl       # LightGBM model
    │   ├── scaler.pkl                 # Feature scaler
    │   ├── target_encoder.pkl         # Target encoder
    │   ├── best_hyperparameters.json  # Optimal hyperparameters
    │   └── optimal_threshold.json     # Classification threshold
    │
    └── task2_artifacts/               # Task 2 trained models
        ├── kmeans_model.pkl           # K-Means clustering model
        ├── cluster_scaler.pkl         # Feature scaler
        ├── label_encoders.pkl         # Categorical encoders
        ├── segment_profiles.json      # Segment statistics
        └── cluster_assignments.csv    # Customer segment assignments
```

---

