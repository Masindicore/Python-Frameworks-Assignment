import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import numpy as np
from collections import Counter
import re

# Set page configuration
st.set_page_config(
    page_title="CORD-19 Data Explorer",
    page_icon="🔬",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        color: #2e86ab;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and cache the dataset"""
    try:
        df = pd.read_csv('data/metadata.csv', low_memory=False)
        return df
    except FileNotFoundError:
        st.error("❌ Dataset not found. Please ensure 'data/metadata.csv' exists.")
        st.info("📥 Download from: https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge")
        return None

def clean_data(df):
    """Clean the dataset"""
    df_clean = df.copy()
    
    # Handle missing values
    df_clean['abstract'] = df_clean['abstract'].fillna('No abstract available')
    df_clean['title'] = df_clean['title'].fillna('Unknown Title')
    df_clean['journal'] = df_clean['journal'].fillna('Unknown Journal')
    
    # Convert dates and extract year
    df_clean['publish_time'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')
    df_clean['year'] = df_clean['publish_time'].dt.year
    df_clean = df_clean[df_clean['year'].notna()]
    
    # Create word count features
    df_clean['abstract_word_count'] = df_clean['abstract'].apply(lambda x: len(str(x).split()))
    df_clean['title_word_count'] = df_clean['title'].apply(lambda x: len(str(x).split()))
    
    return df_clean

def main():
    # Header
    st.markdown('<h1 class="main-header">🔬 CORD-19 Data Explorer</h1>', unsafe_allow_html=True)
    st.write("Simple exploration of COVID-19 research papers metadata")
    
    # Load data
    with st.spinner('Loading dataset...'):
        df = load_data()
    
    if df is None:
        st.stop()
    
    # Clean data
    with st.spinner('Cleaning data...'):
        df_clean = clean_data(df)
    
    # Sidebar for navigation and filters
    st.sidebar.title("Navigation & Filters")
    
    sections = [
        "📊 Dataset Overview",
        "📈 Publication Trends", 
        "📚 Journal Analysis",
        "☁️ Title Analysis",
        "🔍 Data Sample"
    ]
    selected_section = st.sidebar.radio("Go to", sections)
    
    # Year filter in sidebar
    st.sidebar.markdown("---")
    st.sidebar.subheader("Filters")
    
    min_year = int(df_clean['year'].min())
    max_year = int(df_clean['year'].max())
    
    year_range = st.sidebar.slider(
        "Select year range",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year)
    )
    
    # Filter data based on year selection
    filtered_df = df_clean[
        (df_clean['year'] >= year_range[0]) & 
        (df_clean['year'] <= year_range[1])
    ]
    
    # Section 1: Dataset Overview
    if selected_section == "📊 Dataset Overview":
        show_dataset_overview(filtered_df, df_clean)
    
    # Section 2: Publication Trends
    elif selected_section == "📈 Publication Trends":
        show_publication_trends(filtered_df)
    
    # Section 3: Journal Analysis
    elif selected_section == "📚 Journal Analysis":
        show_journal_analysis(filtered_df)
    
    # Section 4: Title Analysis
    elif selected_section == "☁️ Title Analysis":
        show_title_analysis(filtered_df)
    
    # Section 5: Data Sample
    elif selected_section == "🔍 Data Sample":
        show_data_sample(filtered_df)

def show_dataset_overview(df, original_df):
    st.markdown('<h2 class="section-header">📊 Dataset Overview</h2>', unsafe_allow_html=True)
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Papers", f"{len(original_df):,}")
    
    with col2:
        st.metric("Filtered Papers", f"{len(df):,}")
    
    with col3:
        papers_with_abstract = original_df[original_df['abstract'] != 'No abstract available'].shape[0]
        st.metric("Papers with Abstracts", f"{papers_with_abstract:,}")
    
    with col4:
        unique_journals = original_df['journal'].nunique()
        st.metric("Unique Journals", f"{unique_journals:,}")
    
    # Data quality metrics
    st.subheader("Data Quality")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        complete_titles = (original_df['title'] != 'Unknown Title').sum()
        st.metric("Complete Titles", f"{(complete_titles/len(original_df)*100):.1f}%")
    
    with col2:
        complete_abstracts = (original_df['abstract'] != 'No abstract available').sum()
        st.metric("Complete Abstracts", f"{(complete_abstracts/len(original_df)*100):.1f}%")
    
    with col3:
        complete_journals = (original_df['journal'] != 'Unknown Journal').sum()
        st.metric("Complete Journals", f"{(complete_journals/len(original_df)*100):.1f}%")
    
    # Basic statistics
    st.subheader("Basic Statistics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("Abstract Word Count:")
        st.write(df['abstract_word_count'].describe())
    
    with col2:
        st.write("Title Word Count:")
        st.write(df['title_word_count'].describe())

def show_publication_trends(df):
    st.markdown('<h2 class="section-header">📈 Publication Trends</h2>', unsafe_allow_html=True)
    
    # Publications by year
    year_counts = df['year'].value_counts().sort_index()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Publications by Year")
        fig, ax = plt.subplots(figsize=(10, 6))
        year_counts.plot(kind='bar', ax=ax, color='skyblue', alpha=0.7)
        ax.set_title('Number of Publications by Year')
        ax.set_xlabel('Year')
        ax.set_ylabel('Number of Papers')
        plt.xticks(rotation=45)
        st.pyplot(fig)
    
    with col2:
        st.subheader("Yearly Statistics")
        st.dataframe(pd.DataFrame({
            'Year': year_counts.index,
            'Publications': year_counts.values,
            'Percentage': (year_counts.values / len(df) * 100).round(2)
        }))
    
    # Monthly trends for recent years
    st.subheader("Monthly Trends (if available)")
    
    # Check if we have month data
    if 'publish_time' in df.columns:
        df_monthly = df.copy()
        df_monthly['month'] = df_monthly['publish_time'].dt.to_period('M')
        monthly_counts = df_monthly['month'].value_counts().sort_index().tail(24)  # Last 24 months
        
        if len(monthly_counts) > 0:
            fig, ax = plt.subplots(figsize=(12, 6))
            monthly_counts.plot(kind='line', marker='o', ax=ax, color='green')
            ax.set_title('Monthly Publications (Last 24 months)')
            ax.set_xlabel('Month')
            ax.set_ylabel('Number of Papers')
            plt.xticks(rotation=45)
            st.pyplot(fig)

def show_journal_analysis(df):
    st.markdown('<h2 class="section-header">📚 Journal Analysis</h2>', unsafe_allow_html=True)
    
    # Top journals
    top_journals = df['journal'].value_counts().head(15)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Top 15 Journals")
        fig, ax = plt.subplots(figsize=(10, 8))
        top_journals.plot(kind='barh', ax=ax, color='lightgreen', alpha=0.7)
        ax.set_title('Top Journals by Publication Count')
        ax.set_xlabel('Number of Papers')
        plt.tight_layout()
        st.pyplot(fig)
    
    with col2:
        st.subheader("Journal Statistics")
        
        journal_stats = pd.DataFrame({
            'Journal': top_journals.index,
            'Count': top_journals.values,
            'Percentage': (top_journals.values / len(df) * 100).round(2)
        })
        st.dataframe(journal_stats)
        
        st.metric("Papers from Top 15 Journals", 
                 f"{(top_journals.sum() / len(df) * 100):.1f}% of total")

def show_title_analysis(df):
    st.markdown('<h2 class="section-header">☁️ Title Analysis</h2>', unsafe_allow_html=True)
    
    # Combine all titles
    all_titles = ' '.join(df['title'].astype(str))
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Word Cloud of Titles")
        
        if len(all_titles) > 0:
            # Generate word cloud
            wordcloud = WordCloud(
                width=600, 
                height=400, 
                background_color='white',
                colormap='viridis',
                max_words=100
            ).generate(all_titles)
            
            fig, ax = plt.subplots(figsize=(10, 8))
            ax.imshow(wordcloud, interpolation='bilinear')
            ax.axis('off')
            ax.set_title('Most Frequent Words in Titles', fontsize=16)
            st.pyplot(fig)
        else:
            st.info("No titles available for word cloud generation.")
    
    with col2:
        st.subheader("Top 20 Frequent Words")
        
        # Analyze word frequency
        words = re.findall(r'\b[a-zA-Z]{3,}\b', all_titles.lower())
        stop_words = {'the', 'and', 'for', 'with', 'using', 'based', 'from', 'this', 
                     'that', 'their', 'have', 'what', 'which', 'were', 'been', 'has', 
                     'will', 'than', 'using', 'study', 'analysis', 'covid', 'coronavirus'}
        filtered_words = [word for word in words if word not in stop_words]
        
        word_freq = Counter(filtered_words).most_common(20)
        
        words_df = pd.DataFrame(word_freq, columns=['Word', 'Frequency'])
        st.dataframe(words_df)
        
        # Title length distribution
        st.subheader("Title Length Distribution")
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.hist(df['title_word_count'], bins=30, color='orange', alpha=0.7)
        ax.set_title('Distribution of Title Word Count')
        ax.set_xlabel('Word Count')
        ax.set_ylabel('Frequency')
        st.pyplot(fig)

def show_data_sample(df):
    st.markdown('<h2 class="section-header">🔍 Data Sample</h2>', unsafe_allow_html=True)
    
    st.write(f"Showing 10 random samples from {len(df):,} papers:")
    
    # Select sample columns to display
    sample_cols = ['title', 'journal', 'year', 'abstract_word_count']
    available_cols = [col for col in sample_cols if col in df.columns]
    
    # Show random sample
    sample_df = df[available_cols].sample(min(10, len(df))).reset_index(drop=True)
    st.dataframe(sample_df)
    
    # Search functionality
    st.subheader("Search Papers")
    
    search_term = st.text_input("Enter search term (title or abstract):")
    
    if search_term:
        mask = (
            df['title'].str.contains(search_term, case=False, na=False) | 
            df['abstract'].str.contains(search_term, case=False, na=False)
        )
        search_results = df[mask][available_cols].head(20)
        
        st.write(f"Found {len(search_results)} papers matching '{search_term}':")
        st.dataframe(search_results)

if __name__ == "__main__":
    main()
