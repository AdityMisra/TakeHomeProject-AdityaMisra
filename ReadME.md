# Execution Instructions

## Setup

### Prerequisites
- **Python 3.12.2** (recommended)
- pip (Python package manager)

### Installation Steps

1. **Create Virtual Environment**
   ```bash
   python3.12 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Code

### Quick Explanation

The notebooks are pre-configured to **load existing trained models**, so you can quickly see results without waiting for training. If you want to **retrain models from scratch** to verify the code works end-to-end, simply change the config flags.

### Option 1: Quick Start (Load Pre-trained Models) ~2 minutes

**Best for:** First-time viewers who want to see results immediately.


1. Run the notebooks:
   ```bash
   jupyter notebook notebooks/ExploratoryAnalysis.ipynb # Run all cells
   jupyter notebook notebooks/task1.ipynb   # Run all cells
   jupyter notebook notebooks/task2.ipynb   # Run all cells
   ```
2. The models will load from `models/task1_artifacts/` and `models/task2_artifacts/` instead of retraining.

### Option 2: Retrain Models from Scratch (Full Training) ~40 minutes

**Best for:** Verifying the code works end-to-end and that results are reproducible.

1. Open `config.py` in the root directory
2. Change the settings to:
   ```python
   SKIP_TRAINING_TASK1 = True   # Retrain the income prediction model
   SKIP_TRAINING_TASK2 = True   # Retrain the customer segmentation model
   ```
3. Run the notebooks:
   ```bash
   jupyter notebook notebooks/ExploratoryAnalysis.ipynb # Run all cells
   jupyter notebook notebooks/task1.ipynb   # Run all cells (~25 minutes)
   jupyter notebook notebooks/task2.ipynb   # Run all cells (~10 minutes)
   ```
4. The models will train from scratch and save new artifacts to `models/task1_artifacts/` and `models/task2_artifacts/`


## Input
- **Data:** `data/`

## Output

- **Task 1 Models:** `models/task1_artifacts/`
- **Task 2 Models:** `models/task2_artifacts/`
