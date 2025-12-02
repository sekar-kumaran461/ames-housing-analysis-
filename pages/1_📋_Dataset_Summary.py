"""
Dataset Summary Page - Ames Housing Analytics
Table Preview, Column Descriptions, and Data Types
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path
import sys

PAGES_DIR = Path(__file__).resolve().parent
ROOT_DIR = PAGES_DIR.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from theme import apply_theme, render_theme_toggle, render_navbar

st.set_page_config(
    page_title="VIF | Dataset Summary",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
<style>
    [data-testid="stSidebar"] {display: none;}
    .main {
        background: linear-gradient(-45deg, #0a0a0a, #1a1a2e, #16213e, #0f3460);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
    }
    
    .hero {
        background: linear-gradient(135deg, #1a1a2e 0%, #2a1a3e 100%);
        padding: 50px 40px;
        border-radius: 25px;
        margin: 30px 0;
        box-shadow: 0 15px 50px rgba(0,240,255,0.4);
        border: 3px solid #00f0ff;
        text-align: center;
    }
    
    .hero h1 {
        font-size: 48px;
        background: linear-gradient(135deg, #00f0ff 0%, #b24bf3 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 15px;
    }
    
    .hero p {
        color: #ffffff;
        font-size: 18px;
        line-height: 1.8;
    }
    
    .stat-card {
        background: linear-gradient(135deg, #1a1a2e, #2a2a4e);
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        border: 2px solid #00f0ff;
        box-shadow: 0 8px 25px rgba(0,240,255,0.3);
        transition: all 0.3s ease;
    }
    
    .stat-card:hover {
        transform: translateY(-5px) scale(1.05);
        border-color: #b24bf3;
        box-shadow: 0 15px 40px rgba(178,75,243,0.4);
    }
    
    .stat-value {
        font-size: 42px;
        font-weight: 800;
        background: linear-gradient(135deg, #00f0ff 0%, #b24bf3 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 10px;
    }
    
    .stat-label {
        color: #00f0ff;
        font-size: 14px;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .section-header {
        text-align: center;
        font-size: 36px;
        font-weight: 700;
        background: linear-gradient(135deg, #00f0ff 0%, #b24bf3 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 40px 0 30px 0;
    }
    
    .diamond-card {
        background: linear-gradient(135deg, #1a1a2e, #2a2a4e);
        padding: 30px;
        border-radius: 20px;
        border: 2px solid #00f0ff;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0,240,255,0.3);
        transition: all 0.3s ease;
        min-height: 200px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    
    .diamond-card:hover {
        transform: scale(1.05);
        border-color: #b24bf3;
        box-shadow: 0 15px 40px rgba(178,75,243,0.4);
    }
    
    .diamond-icon {
        font-size: 56px;
        margin-bottom: 15px;
    }
    
    .diamond-title {
        color: #00f0ff;
        font-size: 18px;
        font-weight: 700;
        margin: 10px 0;
        text-transform: uppercase;
    }
    
    .diamond-value {
        font-size: 32px;
        font-weight: 800;
        background: linear-gradient(135deg, #00f0ff 0%, #b24bf3 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .info-box {
        background: rgba(0,240,255,0.1);
        padding: 25px;
        border-radius: 15px;
        border-left: 5px solid #00f0ff;
        margin: 20px 0;
        color: #ffffff;
        font-size: 16px;
        line-height: 1.8;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
</style>
""", unsafe_allow_html=True)

current_theme = render_theme_toggle()
apply_theme(current_theme)

st.markdown(
    render_navbar(
        active_id="dataset",
        mode=current_theme,
        current_path="/1_📋_Dataset_Summary",
        cta_label="View Insights",
        cta_path="/3_📊_EDA_Insights",
    ),
    unsafe_allow_html=True,
)

# Load data
@st.cache_data
def load_data():
    csv_path = ROOT_DIR / 'ames iowa housing (3).csv'
    return pd.read_csv(csv_path)

df = load_data()

# Hero Section
st.markdown("""
<div class='hero'>
    <h1>📋 Dataset Summary</h1>
    <p>
        Comprehensive overview of the Ames Housing dataset with 1,460 residential properties and 80+ features.
        Explore data structure, column descriptions, and statistical summaries for informed analysis.
    </p>
</div>
""", unsafe_allow_html=True)

# Table Preview Section
st.markdown("<div class='section-header'>Table Preview</div>", unsafe_allow_html=True)

# Key Stats Cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class='stat-card'>
        <div class='stat-value'>{len(df):,}</div>
        <div class='stat-label'>Total Records</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class='stat-card'>
        <div class='stat-value'>{len(df.columns)}</div>
        <div class='stat-label'>Total Columns</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class='stat-card'>
        <div class='stat-value'>${df['SalePrice'].median()/1000:.0f}K</div>
        <div class='stat-label'>Median Price</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    missing_pct = (df.isnull().sum().sum() / (len(df) * len(df.columns)) * 100)
    st.markdown(f"""
    <div class='stat-card'>
        <div class='stat-value'>{missing_pct:.1f}%</div>
        <div class='stat-label'>Missing Values</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Interactive Data Table
st.markdown("""
<div class='info-box'>
    <strong>💡 Interactive Table:</strong> Browse through all 1,460 properties with complete feature details. 
    Use the search and filter functionality to explore specific records.
</div>
""", unsafe_allow_html=True)

st.dataframe(
    df,
    use_container_width=True,
    height=500
)

# Column Descriptions Section
st.markdown("<div class='section-header'>Column Descriptions</div>", unsafe_allow_html=True)

# Create diamond grid for column categories
col1, col2, col3, col4 = st.columns(4)

numeric_cols = df.select_dtypes(include=[np.number]).columns
categorical_cols = df.select_dtypes(include=['object']).columns

with col1:
    st.markdown(f"""
    <div class='diamond-card'>
        <div class='diamond-icon'>📊</div>
        <div class='diamond-title'>Total Records</div>
        <div class='diamond-value'>{len(df):,}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class='diamond-card'>
        <div class='diamond-icon'>🔢</div>
        <div class='diamond-title'>No. of Features</div>
        <div class='diamond-value'>{len(df.columns)}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class='diamond-card'>
        <div class='diamond-icon'>📈</div>
        <div class='diamond-title'>Time Range</div>
        <div class='diamond-value'>{df['YrSold'].min()}-{df['YrSold'].max()}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class='diamond-card'>
        <div class='diamond-icon'>⚠️</div>
        <div class='diamond-title'>Missing %</div>
        <div class='diamond-value'>{missing_pct:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Data Type Analysis
st.markdown("### 📊 Data Type Distribution")

col1, col2 = st.columns(2)

with col1:
    # Pie chart for data types
    dtype_counts = df.dtypes.value_counts()
    fig_dtype = go.Figure(data=[go.Pie(
        labels=[str(x) for x in dtype_counts.index],
        values=dtype_counts.values,
        hole=0.4,
        marker=dict(
            colors=['#00f0ff', '#b24bf3', '#ff00ff', '#00ff88'],
            line=dict(color='#ffffff', width=2)
        )
    )])
    fig_dtype.update_layout(
        title='Data Types Distribution',
        template='plotly_dark',
        paper_bgcolor='#1a1a2e',
        plot_bgcolor='#0a0a0a',
        font=dict(color='#ffffff', size=14),
        height=400
    )
    st.plotly_chart(fig_dtype, use_container_width=True)

with col2:
    # Bar chart for numeric vs categorical
    type_data = pd.DataFrame({
        'Type': ['Numeric Features', 'Categorical Features'],
        'Count': [len(numeric_cols), len(categorical_cols)]
    })
    
    fig_types = go.Figure(data=[go.Bar(
        x=type_data['Type'],
        y=type_data['Count'],
        marker=dict(
            color=['#00f0ff', '#b24bf3'],
            line=dict(color='#ffffff', width=2)
        ),
        text=type_data['Count'],
        textposition='outside'
    )])
    fig_types.update_layout(
        title='Feature Categories',
        template='plotly_dark',
        paper_bgcolor='#1a1a2e',
        plot_bgcolor='#0a0a0a',
        font=dict(color='#ffffff', size=14),
        height=400,
        yaxis_title='Count',
        showlegend=False
    )
    st.plotly_chart(fig_types, use_container_width=True)

# Column Details
st.markdown("### 📋 Detailed Column Information")

col_info = []
for col in df.columns:
    col_info.append({
        'Column Name': col,
        'Data Type': str(df[col].dtype),
        'Non-Null Count': df[col].count(),
        'Missing': df[col].isnull().sum(),
        'Missing %': f"{(df[col].isnull().sum() / len(df) * 100):.1f}%",
        'Unique Values': df[col].nunique()
    })

col_df = pd.DataFrame(col_info)

st.dataframe(
    col_df.style.background_gradient(subset=['Missing'], cmap='Reds'),
    use_container_width=True,
    height=500
)

# Key Column Descriptions
st.markdown("### 🔍 Key Feature Descriptions")

st.markdown("""
<div class='info-box'>
    <strong>🏠 Target Variable:</strong><br>
    <strong>SalePrice:</strong> The property's sale price in dollars. This is the prediction target for our ML models.
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class='info-box' style='border-left-color: #00f0ff;'>
        <strong>📐 Size Features:</strong><br>
        • GrLivArea: Above grade living area (sq ft)<br>
        • TotalBsmtSF: Total basement area (sq ft)<br>
        • 1stFlrSF: First floor area (sq ft)<br>
        • LotArea: Lot size (sq ft)<br>
        • GarageArea: Garage size (sq ft)
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='info-box' style='border-left-color: #b24bf3;'>
        <strong>⭐ Quality Features:</strong><br>
        • OverallQual: Overall material/finish (1-10)<br>
        • OverallCond: Overall condition (1-10)<br>
        • KitchenQual: Kitchen quality<br>
        • ExterQual: Exterior material quality<br>
        • BsmtQual: Basement height quality
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='info-box' style='border-left-color: #00ff88;'>
        <strong>📍 Location Features:</strong><br>
        • Neighborhood: Physical location<br>
        • MSZoning: General zoning classification<br>
        • Street: Type of road access<br>
        • LotShape: General shape of property<br>
        • LandContour: Flatness of property
    </div>
    """, unsafe_allow_html=True)

# Statistical Summary
st.markdown("<div class='section-header'>Statistical Summary</div>", unsafe_allow_html=True)

st.markdown("""
<div class='info-box'>
    <strong>📊 Descriptive Statistics:</strong> Key statistical measures for numeric features including 
    mean, median, standard deviation, and quartiles.
</div>
""", unsafe_allow_html=True)

summary_stats = df.describe().T
summary_stats = summary_stats.round(2)
summary_stats.insert(0, 'Feature', summary_stats.index)

st.dataframe(
    summary_stats.style.background_gradient(subset=['mean', '50%'], cmap='Blues'),
    use_container_width=True,
    height=500
)

# Footer
st.markdown("""
<div style='
    text-align: center;
    padding: 40px;
    margin-top: 60px;
    background: linear-gradient(135deg, #1a1a2e 0%, #2a1a3e 100%);
    border-radius: 20px;
    border: 2px solid #00f0ff;
    box-shadow: 0 10px 40px rgba(0,240,255,0.3);
'>
    <div style='font-size: 28px; font-weight: 700; color: #00f0ff; margin-bottom: 15px;'>
        VIF - Vision Innovate Forge
    </div>
    <div style='color: #ffffff; font-size: 14px; line-height: 1.8;'>
        Professional Data Science Portfolio | visioninnovateforge@gmail.com
    </div>
</div>
""", unsafe_allow_html=True)
