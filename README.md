# Air Quality Index (AQI) Prediction & Clustering Analysis

A comprehensive machine learning project analyzing and predicting global air quality using multi-algorithm clustering, dimensionality reduction (PCA), and supervised learning models. This project integrates geospatial enrichment, rigorous data preprocessing, outlier detection, and three distinct ML tracks: **Regression**, **Classification**, and **Clustering**.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Dataset & Data Processing](#dataset--data-processing)
- [Documentation](#-documentation)
- [Three ML Tracks](#three-ml-tracks)
- [Key Findings](#key-findings)
- [Installation & Setup](#installation--setup)
- [Usage Guide](#usage-guide)
- [Algorithms & Models](#algorithms--models)
- [Contributing](#contributing)
- [Contact & Support](#contact--support)
- [License](#license)
- [Acknowledgments](#acknowledgments)
- [References](#references)

---

## 🎯 Overview

This project addresses three interconnected machine learning challenges:

1. **Regression (AQI Value Prediction)**: Predict continuous air quality indices (0–500+) from pollutant measurements.
2. **Classification (AQI Category)**: Classify air quality into discrete categories ("Good", "Moderate", "Unhealthy", etc.).
3. **Clustering (Pattern Discovery)**: Identify distinct pollution regimes and geographic clusters without labels.

**Key Innovation**: Integration of geospatial data (latitude/longitude) with multi-pollutant indicators to uncover regional air quality patterns.

**Target Audience**: Environmental researchers, urban planners, policy makers, public health officials, and climate scientists.

---

## 📊 Dataset & Data Processing

### **Raw Data**

**Source**: Global air quality measurements across multiple countries.

**Key Columns**:
- **Geographic**: `Country`, `City`, `Latitude`, `Longitude`
- **Target Variables**:
  - `AQI Value`: Continuous air quality index (0–500+)
  - `AQI Category`: Categorical rating ("Good", "Moderate", "Unhealthy for Sensitive Groups", "Unhealthy", "Very Unhealthy", "Hazardous")
- **Pollutant Measurements** (for each pollutant X):
  - `X AQI Value`: Numeric AQI index
  - `X AQI Category`: Category string
- **Pollutants Tracked**: CO, NO₂, O₃ (Ozone), PM2.5, PM10, SO₂, Benzene, Toluene, Xylene

### **Data Preprocessing Pipeline**

#### **Step 1: Data Cleaning** (`data_cleaning.ipynb`)
- Load raw CSV with automatic null detection
- Merge geographic coordinates from `cities.csv` (primary) and `worldcities.csv` (fallback)
- Handle missing values: forward-fill, interpolation, or row exclusion
- Standardize column names and data types

#### **Step 2: Exploratory Data Analysis** (`eda_feature_engineering.ipynb`)
- Descriptive statistics per feature
- Distribution analysis (histograms, KDE plots)
- Correlation matrix and heatmaps
- Class imbalance assessment (for classification)

#### **Step 3: Outlier Detection & Removal** (`outlier_analysis.ipynb`)
- **Method**: Interquartile Range (IQR)
- **Process**: 
  - Compute Q1, Q3, IQR = Q3 − Q1
  - Flag values outside [Q1 − 1.5×IQR, Q3 + 1.5×IQR]
  - Cap or remove outliers based on domain expertise
- **Output**: `dataPostOutlier.csv` (cleaned dataset) + `outlier_report.csv` (detailed log)
- **Impact**: Removes ~5–10% of extreme pollution events while preserving legitimate data

#### **Step 4: Feature Selection & Preprocessing Pipelines** (`preprocessing_pipeline.ipynb`)
- **Three ML Tracks** with separate feature subsets:

| Track | Target | Features | Preprocessing |
|-------|--------|----------|----------------|
| **Regression** | `AQI Value` (continuous) | CO, NO₂, O₃, PM2.5 AQI Values | StandardScaler |
| **Classification** | `AQI Category` (6 classes) | CO, NO₂, O₃, PM2.5 AQI Values | StandardScaler |
| **Clustering** | None (unsupervised) | CO, NO₂, O₃, PM2.5 AQI Values | StandardScaler (mandatory) |


### **Class Imbalance Handling** (Classification)
- **Technique 1**: Class Weights (`compute_class_weight`)
- **Technique 2**: SMOTE (Synthetic Minority Over-sampling)
- **Stratified Train/Test Split** to maintain class proportions

---

## 🔄 Three ML Tracks

### **Track 1: Regression** (Predict AQI Value)

**Objective**: Build a model to predict continuous `AQI Value` from pollutant measurements.

**Models**:
- Linear Regression (baseline)
- Ridge Regression (L2 regularization)
- Random Forest (ensemble)
- XGBoost (gradient boosting)

**Evaluation Metrics**:
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

**Expected Performance**: RMSE ~20–30 μg/m³ on test set

---

### **Track 2: Classification** (Predict AQI Category)

**Objective**: Classify air quality into 6 discrete categories:
- "Good" (0–50)
- "Moderate" (51–100)
- "Unhealthy for Sensitive Groups" (101–150)
- "Unhealthy" (151–200)
- "Very Unhealthy" (201–300)
- "Hazardous" (301+)

**Models**:
- Logistic Regression (baseline, interpretable)
- Random Forest (non-linear, feature importance)
- Support Vector Machine (SVM) with RBF kernel
- Gradient Boosting (XGBoost, LightGBM)

**Evaluation Metrics**:
- Accuracy, Precision, Recall, F1-Score
- Confusion Matrix
- ROC-AUC (per class)

**Class Imbalance Mitigation**: 
- Stratified cross-validation
- Class weights or SMOTE

**Expected Performance**: Accuracy ~85–92% on test set

---

### **Track 3: Clustering** (Discover Pollution Patterns)

**Objective**: Identify distinct regional pollution regimes without pre-defined labels.

**Algorithms**:

1. **K-Means**
   - Optimal K selection via elbow method & silhouette score (typically K=3)
   - Hard cluster assignment
   
2. **DBSCAN**
   - Density-based clustering + outlier detection
   - Eps parameter estimated via k-distance curve heuristic
   - Identifies rare extreme pollution events (label -1)
   
3. **Gaussian Mixture Models (GMM)**
   - Soft clustering with probability estimates
   - BIC criterion for optimal components
   - Flexible elliptical cluster shapes

**Dimensionality Reduction**:
- PCA to 3 principal components (preserves ~80–90% variance)
- Visualization in 2D (PC1 vs PC2) and 3D (PC1 vs PC2 vs PC3)

**Cluster Profiles** (per algorithm):
- Numeric means (CO, NO₂, O₃, PM2.5, latitude, longitude)
- Categorical distributions (% per AQI category)
- Interpretation linked to geography

---
### **Key Technologies**

| Tool | Purpose | Implementation |
|------|---------|-----------------|
| **Pandas** | Data manipulation | Loading, merging, grouping |
| **NumPy** | Numerical computing | Array operations, IQR calculations |
| **Scikit-learn** | ML algorithms | Preprocessing, models, metrics |
| **Matplotlib/Seaborn** | Visualization | Plots, heatmaps, scatter plots |
| **Joblib** | Model serialization | Save/load trained models |
| **Streamlit** | Interactive dashboard | Web-based predictions & exploration |

---

## 📈 Key Findings

### **Clustering Results**

#### **Geographic Patterns (KMeans, K=3)**

| Cluster | Region | Lat | Long | Avg PM2.5 | Characteristics |
|---------|--------|-----|------|-----------|-----------------|
| **0** | South Asia | 25.76°N | 74.86°E | 161 μg/m³ | Unhealthy (industrial, traffic) |
| **1** | North Atlantic | 41.08°N | -34.80°W | 52 μg/m³ | Moderate (regulated emissions) |
| **2** | Equatorial | 3.03°N | 48.83°E | 57 μg/m³ | Moderate (low density) |

#### **DBSCAN Insights**
- Identified **2–3 dense clusters** + **outlier events** (label -1)
- Outliers (noise): Extreme PM2.5 > 200 μg/m³ (rare but hazardous)
- Noise ratio: ~2–5% of dataset
- **Separated distinct pollution chemistries**:
  - Cluster 0: Photochemical ozone formation (high O₃)
  - Cluster 1: Urban ozone titration (NO absorbs O₃)

#### **AQI Boundaries Extracted**

Example (PM2.5):
- **Good**: 0–35 μg/m³
- **Moderate**: 36–75 μg/m³
- **Unhealthy for Sensitive Groups**: 76–150 μg/m³
- **Very Unhealthy**: 151–250 μg/m³

### **Regression Performance**
- Random Forest MAE: ~15–25 μg/m³
- XGBoost RMSE: ~20–30 μg/m³
- Feature importance: PM2.5 > O₃ > CO > NO₂

### **Classification Performance**
- Random Forest Accuracy: ~87–92%
- Macro F1-Score: ~0.84–0.88
- Best at predicting "Good" and "Unhealthy" (clearer boundaries)

---

## 🚀 Installation & Setup

### **Step 3: Install Dependencies**
```bash
pip install -r requirements.txt
```

**Core Dependencies**:
```
pandas>=1.3.0
numpy>=1.21.0
scikit-learn>=1.0.0
matplotlib>=3.4.0
seaborn>=0.11.0
jupyter>=1.0.0
streamlit>=1.0.0
joblib>=1.1.0
imbalanced-learn>=0.9.0  # For SMOTE
xgboost>=1.6.0
```

### **Step 4: Download Data**
Ensure the following files are in `data/unprocessed/`:
- `global_air_quality.csv`
- `cities.csv`
- `worldcities.csv`

### **Step 5: Run Preprocessing**
```bash
cd preprocessing
jupyter notebook preprocessing_pipeline.ipynb
```
This generates `data/processed/dataPostOutlier.csv`

---

## 💻 Usage Guide

### **Complete End-to-End Workflow**

#### **Phase 1: Data Preparation & Preprocessing**
```bash
cd preprocessing

jupyter notebook data_cleaning.ipynb              # Step 1: Load & merge data
jupyter notebook eda_feature_engineering.ipynb   # Step 2: Explore distributions & correlations
jupyter notebook outlier_analysis.ipynb          # Step 3: Detect & remove outliers (IQR method)
jupyter notebook preprocessing_pipeline.ipynb    # Step 4: Feature selection & scaling
```

**Output**: `data/processed/dataPostOutlier.csv`

**What happens**:
- Data is cleaned, enriched with geographic coordinates, and outliers removed.
- Feature subsets defined for 3 ML tracks (Regression, Classification, Clustering).
- StandardScaler pipelines created and saved.
- Class imbalance analysis and SMOTE options documented.

#### **Phase 2: Clustering Analysis (Unsupervised Learning)**
```bash
cd approches
jupyter notebook Clustering.ipynb
```

**Outputs**:
- Silhouette scores and elbow curves for K selection
- 2D/3D PCA visualizations with KMeans, DBSCAN, GMM
- Cluster profiles: numeric means + category distributions (%)
- AQI boundaries table (min/max values per category)


#### **Phase 3: Regression Model Training (Predict Continuous AQI Value)**
```bash
jupyter notebook regression_models.ipynb
```

**Models evaluated**:
- Linear Regression (baseline)
- Ridge Regression (L2 regularization)
- Random Forest (ensemble)
- XGBoost (gradient boosting)

**Evaluation**:
- Cross-validation (5-fold, stratified)
- Metrics: MAE, RMSE, R² Score
- Feature importance plots
- Residual analysis

**Expected output**: Random Forest/XGBoost perform best with RMSE ~20–30 μg/m³

#### **Phase 4: Classification Model Training (Predict AQI Category)**
```bash
jupyter notebook classification_models.ipynb
```

**Models evaluated**:
- Logistic Regression (interpretable)
- Random Forest (ensemble)
- Support Vector Machine (RBF kernel)
- XGBoost (gradient boosting)

**Evaluation**:
- Cross-validation (stratified 5-fold)
- Metrics: Accuracy, Precision, Recall, F1-Score, ROC-AUC
- Confusion matrix
- Class imbalance mitigation: class weights + SMOTE

**Expected output**: Random Forest/SVM achieve ~87–92% accuracy

#### **Phase 5: Interactive Dashboard**
```bash
cd streamlit_app
streamlit run app.py
```

#### **Phase 6: Model Export & Inference (Optional)**
```python
import joblib
import numpy as np

# Load pre-trained models
kmeans = joblib.load('models/kmeans.joblib')
scaler = joblib.load('models/scaler.joblib')

# Prepare new data (4 pollutant AQI values)
X_new = np.array([[50, 45, 60, 85]])  # CO, NO2, O3, PM2.5

# Scale and predict cluster
X_scaled = scaler.transform(X_new)
cluster = kmeans.predict(X_scaled)
print(f"Predicted cluster: {cluster}")

# Get cluster probability (for soft clustering/GMM)
proba = kmeans.fit_predict(X_scaled)
print(f"Cluster assignment: {proba}")
```

---

### **Quick Start (Minimal)**

If you only want to explore clustering results without full preprocessing:

```bash
# 1. Ensure dataPostOutlier.csv exists
ls data/processed/dataPostOutlier.csv

# 2. Run clustering (loads data directly)
cd approches
jupyter notebook Clustering.ipynb

# 3. View dashboard
cd streamlit_app
streamlit run app.py
```

---

## 🤖 Algorithms & Models

### **Unsupervised Learning**

| Algorithm | Strengths | Weaknesses | Use Case |
|-----------|-----------|-----------|----------|
| **KMeans** | Fast, interpretable, good for spherical clusters | Requires K selection, sensitive to initialization | Quick geographic partitioning |
| **DBSCAN** | Detects outliers, no need for K, density-based | Eps/min_samples tuning required | Anomaly detection (extreme pollution) |
| **GMM** | Soft clustering, probability estimates, flexible shapes | Assumes Gaussian distributions | Fine-grained segmentation with confidence |


### **Supervised Learning**

| Task | Algorithms | Evaluation | Best Performer |
|------|-----------|-----------|-----------------|
| **Regression** (AQI Value) | Linear, Ridge, RF, XGBoost | MAE, RMSE, R² | XGBoost (~22 RMSE) |
| **Classification** (AQI Category) | LR, RF, SVM, XGBoost | Accuracy, F1, ROC-AUC | Random Forest (~90% Acc) |

---

## 📝 Documentation

### **Key Notebooks**

- **`preprocessing/data_cleaning.ipynb`**: 
  - Raw data loading, null detection
  
- **`preprocessing/eda_feature_engineering.ipynb`**:
  - Descriptive statistics, distribution analysis, correlations, class imbalance assessment
  
- **`preprocessing/outlier_analysis.ipynb`**:
  - IQR-based outlier detection, flagging, removal, detailed report export
  
- **`preprocessing/preprocessing_pipeline.ipynb`**:
  - Feature subset definition for 3 ML tracks
  - sklearn ColumnTransformer pipelines
  - Class imbalance handling (class weights, SMOTE)
  - Train/test split with stratification

- **`approches/Clustering.ipynb`**: 
  - PCA (3 components), KMeans, DBSCAN, GMM clustering
  - Silhouette scoring (with NaN filtering)
  - Cluster profiling: numeric means + categorical distributions (%)
  - AQI boundary extraction and PNG export
  - Multi-method comparison visualizations (French interpretations)

- **`approches/regression_models.ipynb`**:
  - Linear, Ridge, Random Forest, XGBoost regression
  - Cross-validation and hyperparameter tuning
  - MAE, RMSE, R² evaluation

- **`approches/classification_models.ipynb`**:
  - Logistic Regression, Random Forest, SVM, XGBoost classification
  - Stratified cross-validation
  - Confusion matrix, ROC-AUC, F1-Score evaluation

- **`streamlit_app/app.py`**:
  - Interactive web dashboard for cluster visualization
  - Cluster profiles and boundaries
  - Model predictions on new data

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/new-feature`).
3. Commit your changes (`git commit -m 'Add new feature'`).
4. Push to the branch (`git push origin feature/new-feature`).
5. Open a Pull Request with a detailed description.

### **Code Style**
- Use PEP 8 formatting for Python code.
- Add docstrings to all functions.
- Include comments for complex logic.
- Write descriptive commit messages.

### **Testing**
- Test your code locally before submitting a PR.
- Verify no breaking changes to existing functionality.

---

## 📞 Contact & Support

**Group Name**: Le TRIOX 

**Repository**: [GitHub Link](https://github.com/Byeolunu/AQI_Prediction)  

For issues, questions, or suggestions, please open a GitHub Issue or contact the maintainers.

---

## 📄 License

This project is licensed under the **MIT License**. See `LICENSE` file for details.

---

## 🙏 Acknowledgments

- **Data Sources**: Global air quality databases, city coordinates from public sources.
- **Libraries**: scikit-learn, pandas, matplotlib, seaborn, Streamlit.
- **Institution**: ENSAM (École Nationale Supérieure d'Arts et Métiers).
- **Inspiration**: WHO Air Quality Guidelines, EPA AQI standards.

---

## 📖 References

1. WHO Global Air Quality Guidelines (2021)
2. U.S. EPA Air Quality Index Documentation
3. Scikit-learn Clustering Documentation
4. "Understanding PCA" – Scikit-learn Tutorials
5. "Density-Based Clustering" – DBSCAN Original Paper

---

**Last Updated**: December 2025  
**Version**: 1.0.0  
**Status**: Active Development ✅
