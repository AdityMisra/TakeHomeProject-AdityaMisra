"""
Configuration file for Census Income Analysis Project

Set SKIP_TRAINING flags here to control whether notebooks load pre-trained models
or retrain from scratch.

Usage:
    - SKIP_TRAINING = True  : Load existing models (fast, ~2 min total)
    - SKIP_TRAINING = False : Train models from scratch (slower, ~40 min total)
"""

# ============================================================================
# TRAINING CONFIGURATION
# ============================================================================

# Task 1: Income Prediction Model
# Set to True to load pre-trained LightGBM model from models/task1_artifacts/
# Set to False to run hyperparameter tuning from scratch (~20 minutes)
SKIP_TRAINING_TASK1 = True 

# Task 2: Customer Segmentation
# Set to True to load pre-trained K-Means model from models/task2_artifacts/
# Set to False to run clustering from scratch (~5 minutes)
SKIP_TRAINING_TASK2 = True 

# ============================================================================
# PATH CONFIGURATION
# ============================================================================

# Model artifact directories
TASK1_MODELS_DIR = 'models/task1_artifacts'
TASK2_MODELS_DIR = 'models/task2_artifacts'

# Data directory
DATA_DIR = 'data'
