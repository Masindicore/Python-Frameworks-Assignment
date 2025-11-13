import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re

# Set style for better visualizations
plt.style.use('default')
sns.set_palette("husl")

def load_and_explore_data():
    """Part 1: Data Loading and Basic Exploration"""
    print("=== PART 1: DATA LOADING AND BASIC EXPLORATION ===\n")
    
    # 1. Load the data
    try:
        df = pd.read_csv('data/metadata.csv', low_memory=False)
        print("✅ Dataset loaded successfully!")
    except FileNotFoundError:
        print("❌ Error: metadata.csv not found. Please place it in the 'data/' folder.")
        return None
    
    # 2. Dataset structure
    print(f"\nShape: {df.shape[0]} rows × {df.shape[1]} columns")
    
    display(df.head())  # show first few rows
    display(df.info())
    
    # 3. Summary statistics
    display(df.describe(include='all').transpose().head(10))
    
    # 4. Missing values overview
    missing_df = (
        df.isnull()
        .sum()
        .to_frame("Missing_Count")
        .assign(Missing_Percentage=lambda x: (x["Missing_Count"] / len(df) * 100))
        .sort_values("Missing_Percentage", ascending=False)
    )
    
    print("\nTop 10 columns with most missing values:")
    display(missing_df.head(10))
    
    # 5. Key columns analysis
    key_columns = ['title', 'abstract', 'journal', 'publish_time', 'authors']
    print("\nMissing value percentages for key columns:")
    for col in key_columns:
        if col in df.columns:
            missing_pct = (df[col].isnull().sum() / len(df)) * 100
            print(f"• {col}: {missing_pct:.2f}% missing")
    
    return df

# Run exploration
df = load_and_explore_data()

