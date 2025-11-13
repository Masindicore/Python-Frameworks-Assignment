import pandas as pd
import numpy as np

def clean_and_prepare_data(df):
    """Part 2: Data Cleaning and Preparation"""
    print("\n=== PART 2: DATA CLEANING AND PREPARATION ===\n")
    
    # Create a copy to avoid modifying original
    df_clean = df.copy()
    
    # 1. Handle missing data
    print("1. Handling missing data...")
    
    # Key columns missing value handling
    df_clean['abstract'] = df_clean['abstract'].fillna('No abstract available')
    df_clean['title'] = df_clean['title'].fillna('Unknown Title')
    df_clean['journal'] = df_clean['journal'].fillna('Unknown Journal')
    df_clean['authors'] = df_clean['authors'].fillna('Unknown Authors')
    
    print(f"   After cleaning:")
    print(f"   - Titles missing: {df_clean['title'].isnull().sum()}")
    print(f"   - Abstracts missing: {df_clean['abstract'].isnull().sum()}")
    print(f"   - Journals missing: {df_clean['journal'].isnull().sum()}")
    
    # 2. Prepare data for analysis
    print("\n2. Preparing data for analysis...")
    
    # Convert publish_time to datetime
    df_clean['publish_time'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')
    
    # Extract year from publication date
    df_clean['year'] = df_clean['publish_time'].dt.year
    
    # Create abstract word count
    df_clean['abstract_word_count'] = df_clean['abstract'].apply(
        lambda x: len(str(x).split()) if pd.notnull(x) else 0
    )
    
    # Create title word count
    df_clean['title_word_count'] = df_clean['title'].apply(
        lambda x: len(str(x).split()) if pd.notnull(x) else 0
    )
    
    # Filter out papers without publication year
    original_count = len(df_clean)
    df_clean = df_clean[df_clean['year'].notna()]
    print(f"   Removed {original_count - len(df_clean)} rows without publication year")
    
    print(f"\n3. Data cleaning completed!")
    print(f"   Final dataset shape: {df_clean.shape}")
    
    # Show sample of cleaned data
    print("\n4. Sample of cleaned data:")
    sample_cols = ['title', 'journal', 'year', 'abstract_word_count']
    print(df_clean[sample_cols].head())
    
    return df_clean

if __name__ == "__main__":
    # This would be run after data exploration
    import data_exploration
    df = data_exploration.load_and_explore_data()
    if df is not None:
        df_clean = clean_and_prepare_data(df)
