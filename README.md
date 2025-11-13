

# 🧩 CORD-19 Data Analysis Project

## 🧪 Project Overview

This project analyzes the **CORD-19 (COVID-19 Open Research Dataset)** metadata containing hundreds of thousands of COVID-19 research papers.
It implements a complete data analysis pipeline and an **interactive Streamlit dashboard**.

The workflow includes:

1. **Data Exploration** – understanding dataset structure and completeness
2. **Data Cleaning** – handling missing values and preparing fields
3. **Analysis & Visualization** – trends, journal analysis, and text insights
4. **Streamlit Application** – an interactive interface to explore results

This project demonstrates end-to-end skills in data cleaning, feature engineering, visualization, and dashboard development.

---

## 📁 Files Structure

```
project/
├─ app.py                      # Streamlit application
├─ data_exploration.py         # Part 1: loading & exploration
├─ data_cleaning.py            # Part 2: cleaning & prep
├─ analysis_visualization.py   # Part 3: analysis & plots
├─ requirements.txt            
└─ data/
      └─ metadata.csv          # CORD-19 dataset (download from Kaggle)
```

---

## ⚙️ Setup Instructions

### 1. (Recommended) Create and activate a virtual environment

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Download the dataset

Download **metadata.csv** from Kaggle:
[https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)

Place it here:

```
project/data/metadata.csv
```

---

## ▶️ Running the Project

### A) Run each part individually

```bash
python data_exploration.py
python data_cleaning.py
python analysis_visualization.py
```

### B) Launch the Streamlit App

```bash
streamlit run app.py
```

App will open at:

```
http://localhost:8501
```

---

## 🔍 Dataset Summary

| Metric                    | Value    |
| ------------------------- | -------- |
| **Total Papers**          | ~518,871 |
| **Papers with Abstracts** | ~415,585 |
| **Unique Journals**       | ~20,383  |
| **Title Completeness**    | 99.9%    |
| **Abstract Completeness** | 80.1%    |
| **Journal Completeness**  | 92.8%    |

This dataset provides a comprehensive view of global research output during the COVID-19 pandemic.

---

## 🧠 Methodology

Tools and libraries used:

* `pandas` & `numpy` — data manipulation
* `matplotlib` & `seaborn` — plotting
* `wordcloud` — text visualization
* `streamlit` — interactive web interface

Main steps:

1. Loaded and explored dataset structure
2. Cleaned missing values in key columns
3. Converted `publish_time` to datetime and extracted year
4. Added word-count features for titles and abstracts
5. Generated publication trends, journal stats, and word frequency insights
6. Built a multi-page Streamlit dashboard with sidebar filters

---

## 📊 Features Implemented

### **Part 1 — Data Loading & Exploration**

* Loaded `metadata.csv`
* Checked dataset shape, schema, missing values
* Generated descriptive statistics

### **Part 2 — Data Cleaning**

* Filled missing values (title, abstract, journal, authors)
* Converted date fields
* Extracted publication year
* Added title + abstract word counts
* Removed rows without valid year

### **Part 3 — Analysis & Visualization**

* Yearly publication trends
* Top journals
* Word frequency analysis
* Word cloud
* Distribution of abstract word count
* Saved combined visualizations as `visualizations.png`

### **Part 4 — Streamlit Dashboard**

Includes:

* Dataset Overview
* Publication Trends
* Journal Analysis
* Title Analysis
* Random data samples
* Search functionality
* Year range filtering (sidebar)
* Cached data loading for faster refresh

---

## 📈 Key Findings (Based on Your Output)

### **Publication Trends**

* Publication volume surged from **2019 to 2021**, reflecting global scientific response to COVID-19
* Declined after 2022 as pandemic urgency reduced

### **Journal Distribution**

Most frequent sources include:

* **bioRxiv**
* **Frontiers in Public Health**
* **BMJ Open**
* **PLoS One**
* **Scientific Reports**

Top 15 journals account for **~18%** of all papers.

### **Title & Language Insights**

Frequent keywords:

* *SARS*, *CoV*, *COVID*, *pandemic*, *infection*, *patient*, *impact*

Title lengths:

* Most titles have **10–20 words**, typical for scientific publications

Word cloud shows pandemic-related terminology dominates.

---

## 💡 Challenges & Learnings

* Installing scientific packages (numpy, matplotlib, wordcloud) on Windows 11 required **C++ Build Tools**
* Resolved environment conflicts between **Python 3.12 and Python 3.14**
* Learned practical workflow for:

  * EDA
  * data cleaning & transformation
  * constructing multi-page dashboards
* Improved understanding of:

  * date parsing
  * handling large CSV files
  * plotting complex datasets
  * structuring analysis into modular scripts

---

## 📦 Requirements

Pinned versions used:

```
streamlit==1.28.0
pandas==2.0.3
matplotlib==3.7.2
seaborn==0.12.2
wordcloud==1.9.2
numpy==1.24.3
```

Install with:

```bash
pip install -r requirements.txt
```

---

## 🛠 Troubleshooting

### ❌ `FileNotFoundError: data/metadata.csv`

Ensure the dataset is located at:

```
project/data/metadata.csv
```

### ❌ Missing packages

Run:

```bash
pip install -r requirements.txt
```

### ❌ Streamlit not opening

Try a different port:

```bash
streamlit run app.py --server.port 8502
```

---

## 📄 Suggested .gitignore

Add this file to keep your repo clean:

```
.venv/
__pycache__/
*.pyc
*.DS_Store
data/*.csv
```

---
