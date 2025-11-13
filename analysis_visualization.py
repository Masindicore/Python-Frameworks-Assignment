import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from collections import Counter
import re

def analyze_and_visualize(df_clean):
    """Part 3: Data Analysis and Visualization"""
    print("\n=== PART 3: DATA ANALYSIS AND VISUALIZATION ===\n")
    
    # 1️⃣ Basic Analysis
    print("1. Performing basic analysis...")
    year_counts = df_clean['year'].value_counts().sort_index()
    print("\nPublications by Year:")
    display(year_counts)
    
    top_journals = df_clean['journal'].value_counts().head(10)
    print("\nTop 10 Journals by Publication Count:")
    display(top_journals)
    
    all_titles = ' '.join(df_clean['title'].dropna().astype(str))
    words = re.findall(r'\b[a-zA-Z]{3,}\b', all_titles.lower())
    stop_words = {'the','and','for','with','using','based','from','this','that','their',
                  'have','what','which','were','been','has','will','than','study','analysis',
                  'covid','coronavirus'}
    filtered_words = [w for w in words if w not in stop_words]
    word_freq = Counter(filtered_words).most_common(20)
    
    print("\nTop 20 Frequent Words in Titles:")
    for word, freq in word_freq[:10]:
        print(f"• {word}: {freq}")
    
    # 2️⃣ Visualizations
    print("\n2. Creating visualizations...")
    plt.rcParams['figure.figsize'] = (15, 12)
    fig, axes = plt.subplots(2, 2)
    
    # Plot 1: Publications by Year
    axes[0, 0].bar(year_counts.index, year_counts.values, color='skyblue', alpha=0.7)
    axes[0, 0].set_title("Publications by Year", fontsize=14, fontweight='bold')
    axes[0, 0].set_xlabel("Year")
    axes[0, 0].set_ylabel("Number of Papers")
    
    # Plot 2: Top Journals
    axes[0, 1].barh(top_journals.index[::-1], top_journals.values[::-1], color='lightgreen', alpha=0.7)
    axes[0, 1].set_title("Top 10 Journals", fontsize=14, fontweight='bold')
    axes[0, 1].set_xlabel("Number of Papers")
    
    # Plot 3: Word Cloud
    try:
        wc = WordCloud(width=400, height=300, background_color='white', max_words=100, colormap='viridis')
        wc.generate(all_titles)
        axes[1, 0].imshow(wc, interpolation='bilinear')
        axes[1, 0].set_title("Word Cloud of Paper Titles", fontsize=14, fontweight='bold')
        axes[1, 0].axis('off')
    except Exception as e:
        axes[1, 0].text(0.5, 0.5, f"Word Cloud Error: {e}", ha='center', va='center')
        axes[1, 0].axis('off')
    
    # Plot 4: Source Distribution or Abstract Word Count
    if 'source_x' in df_clean.columns and df_clean['source_x'].notnull().any():
        source_counts = df_clean['source_x'].value_counts().head(10)
        axes[1, 1].pie(source_counts.values, labels=source_counts.index, autopct='%1.1f%%')
        axes[1, 1].set_title("Top 10 Data Sources", fontsize=14, fontweight='bold')
    else:
        axes[1, 1].hist(df_clean['abstract_word_count'], bins=30, color='orange', alpha=0.7)
        axes[1, 1].set_title("Distribution of Abstract Word Counts", fontsize=14, fontweight='bold')
        axes[1, 1].set_xlabel("Word Count")
        axes[1, 1].set_ylabel("Frequency")
    
    plt.tight_layout()
    plt.savefig("visualizations.png", dpi=300, bbox_inches='tight')
    plt.show()
    
    print("✅ Visualizations saved as 'visualizations.png'")
    
    # 3️⃣ Summary Stats
    print("\n3. Summary Insights:")
    print(f"   Total papers analyzed: {len(df_clean):,}")
    print(f"   Publication range: {df_clean['year'].min()} – {df_clean['year'].max()}")
    print(f"   Avg abstract length: {df_clean['abstract_word_count'].mean():.1f} words")
    print(f"   Avg title length: {df_clean['title_word_count'].mean():.1f} words")
    
    return {
        'year_counts': year_counts,
        'top_journals': top_journals,
        'word_freq': word_freq
    }

# Run Part 3 using cleaned data
results = analyze_and_visualize(df_clean)

