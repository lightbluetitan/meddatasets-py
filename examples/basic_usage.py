"""
Basic usage example for meddatasets

Run:
    python basic_usage.py
"""

import meddatasets as md

print("=== meddatasets: Basic Usage Example ===\n")

# Load a dataset
print("Loading 'smoking_cancer_risk' dataset...")
smoking = md.load_dataset("smoking_cancer_risk")

# Show basic information
print("\nFirst 5 rows:")
print(smoking.head())

print("\nDataset shape:")
print(smoking.shape)

print("\nColumn names:")
print(list(smoking.columns))

# Load another dataset
print("\nLoading 'breast_cancer' dataset...")
cancer = md.load_dataset("breast_cancer")

print("\nFirst 5 rows:")
print(cancer.head())

# List all available datasets
print("Available datasets:")
print(md.list_datasets())

# Describe a dataset
print("\nDataset description:")
print(md.describe("smoking_cancer_risk"))

print("\nDone.")