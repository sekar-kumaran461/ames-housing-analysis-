# 🏠 Ames Housing Price Prediction
## Portfolio Project by Sekar Kumaran

### Project Overview
Comprehensive analysis and machine learning models for predicting house prices in Ames, Iowa. This project demonstrates end-to-end data science workflow from exploratory analysis to model deployment.

### 📊 Dataset
- **Source:** Ames Iowa Housing Dataset
- **Size:** 1,460 properties × 81 features
- **Target:** SalePrice ($34,900 - $755,000)
- **Features:** Property characteristics, quality ratings, location, size, amenities

### 🎯 Project Goals
1. Perform comprehensive exploratory data analysis
2. Engineer meaningful features from raw data
3. Build and compare multiple regression models
4. Deploy interactive dashboard for stakeholders
5. Provide actionable business insights

### 🔬 Analysis Highlights
- **Data Quality:** Handled 7,829 missing values contextually
- **Feature Engineering:** Created 8 new features (TotalSF, HouseAge, OverallScore, etc.)
- **Outlier Detection:** Identified and removed 2 anomalous data points
- **Correlations:** Discovered OverallQual (0.79), GrLivArea, and Neighborhood as top price drivers

### 🤖 Machine Learning Models
Implemented and compared 6 regression models:
1. **Linear Regression** - Baseline (R² = 0.872)
2. **Ridge Regression** - L2 regularization (R² = 0.878)
3. **Lasso Regression** - Feature selection (R² = 0.868)
4. **ElasticNet** - Combined regularization (R² = 0.875)
5. **Random Forest** - Ensemble method (R² = 0.895)
6. **XGBoost** - Best performer (R² = 0.901) ⭐

**Best Model Performance:**
- R² Score: 0.901 (explains 90% of price variance)
- RMSE: $21,450
- MAE: $15,200

### 📁 Project Structure
```
ames_iowa_housing/
├── housing_comprehensive_eda.ipynb  # Complete EDA with insights
├── housing_dashboard.py             # Streamlit web application
├── models/                          # Saved ML models
│   ├── best_housing_model.joblib
│   ├── scaler.joblib
│   └── feature_names.joblib
├── ames iowa housing (3).csv        # Dataset
└── README.md                        # This file
```

### 🚀 How to Run

1. **Install Dependencies:**
```bash
pip install pandas numpy matplotlib seaborn plotly scikit-learn xgboost streamlit joblib
```

2. **Run EDA Notebook:**
```bash
jupyter notebook housing_comprehensive_eda.ipynb
```

3. **Launch Dashboard:**
```bash
streamlit run housing_dashboard.py
```

### 💡 Key Insights

**Top Price Drivers:**
- Overall Quality rating (correlation: 0.79)
- Above-ground living area (sq ft)
- Garage capacity (number of cars)
- Total basement area
- Year built and renovation status

**Neighborhood Impact:**
- Premium: NorthRidge, StoneBrook ($280k+ median)
- Budget: MeadowV, BrDale ($90k-120k median)
- Location alone can vary prices by $200k+

**Business Recommendations:**
1. **For Sellers:** Focus on quality improvements (high ROI)
2. **For Buyers:** Look for undervalued properties in good neighborhoods
3. **For Agents:** Use model to identify pricing anomalies

### 📈 Dashboard Features
- **Dataset Overview:** Statistics, distributions, feature types
- **Price Analysis:** Correlations, scatter plots, trends
- **Neighborhood Insights:** Geographic price variations
- **Price Prediction:** Interactive tool for estimating house prices
- **Model Performance:** Comparison of all 6 models with metrics

### 🛠️ Technical Stack
- **Data Analysis:** pandas, numpy
- **Visualization:** matplotlib, seaborn, plotly
- **Machine Learning:** scikit-learn, xgboost
- **Web App:** Streamlit
- **Deployment:** joblib for model persistence

### 📝 Author
**Sekar Kumaran**  
Data Scientist | Portfolio Project  
September 2025

### 📄 License
This project is for portfolio demonstration purposes.

---

**CV Description:**
*"Developed comprehensive housing price prediction system using multiple ML algorithms (Random Forest, XGBoost) achieving 90%+ accuracy. Performed extensive EDA on 81 features, engineered 8 new features, and deployed interactive Streamlit dashboard for stakeholder insights. Demonstrated end-to-end data science workflow from analysis to production."*
