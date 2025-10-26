# Part 1: Data Loading and Exploration
import pandas as pd

# Load dataset
df = pd.read_csv('metadata.csv')

# Preview the data
print("🔹 First 5 rows:")
print(df.head())

# Check structure
print("\n🔹 DataFrame Info:")
print(df.info())

# Check dimensions
print(f"\n🔹 Shape of dataset: {df.shape}")

# Check missing values
print("\n🔹 Missing values:")
print(df.isnull().sum())

# Basic statistics for numeric columns
print("\n🔹 Basic statistics:")
print(df.describe())
