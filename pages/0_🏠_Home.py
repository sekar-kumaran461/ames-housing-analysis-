"""
VIF Data Solutions Portal - Ames Housing Analytics
Home/Landing Page showcasing the problem statement and solutions
"""

import streamlit as st
import sys
from pathlib import Path

PAGES_DIR = Path(__file__).resolve().parent
ROOT_DIR = PAGES_DIR.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from theme import apply_theme, render_theme_toggle, render_navbar

st.set_page_config(
    page_title="VIF | Ames Housing Analytics",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for landing page
st.markdown("""
<style>
    [data-testid="stSidebar"] {display: none;}
    .main {
        background: linear-gradient(-45deg, #0a0a0a, #1a1a2e, #16213e, #0f3460);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .main .block-container {padding-top: 1rem; max-width: 100%;}
    
    .hero-section {
        background: linear-gradient(135deg, #1a1a2e 0%, #2a1a3e 100%);
        padding: 60px 40px;
        border-radius: 25px;
        margin: 30px 0;
        box-shadow: 0 15px 50px rgba(0,240,255,0.4);
        border: 3px solid #00f0ff;
        animation: fadeInUp 1s ease-out;
        text-align: center;
    }
    
    .vif-logo {
        font-size: 80px;
        font-weight: 800;
        background: linear-gradient(135deg, #00f0ff 0%, #b24bf3 50%, #ff00ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 10px;
        letter-spacing: 8px;
        text-shadow: 0 0 30px rgba(0,240,255,0.5);
    }
    
    .hero-title {
        font-size: 48px;
        color: #00f0ff;
        font-weight: 700;
        margin: 20px 0;
        text-transform: uppercase;
        letter-spacing: 3px;
    }
    
    .hero-subtitle {
        color: #ffffff;
        font-size: 20px;
        margin: 20px auto;
        max-width: 1000px;
        line-height: 1.8;
    }
    
    .problem-card {
        background: rgba(0,240,255,0.05);
        padding: 40px;
        border-radius: 20px;
        border: 2px solid #00f0ff;
        margin: 30px 0;
        box-shadow: 0 10px 30px rgba(0,240,255,0.2);
        transition: all 0.3s ease;
    }
    
    .problem-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(0,240,255,0.4);
    }
    
    .problem-card h2 {
        color: #00f0ff;
        font-size: 32px;
        margin-bottom: 20px;
        font-weight: 700;
    }
    
    .problem-card p {
        color: #ffffff;
        font-size: 17px;
        line-height: 1.9;
    }
    
    .insight-grid {
        display: grid;
        grid-template-columns: repeat(5, 1fr);
        gap: 25px;
        margin: 40px 0;
    }
    
    .insight-item {
        background: linear-gradient(135deg, #1a1a2e, #2a2a4e);
        padding: 30px 20px;
        border-radius: 15px;
        text-align: center;
        border: 2px solid #00f0ff;
        transition: all 0.3s ease;
        box-shadow: 0 8px 25px rgba(0,240,255,0.2);
    }
    
    .insight-item:hover {
        transform: translateY(-10px) scale(1.05);
        border-color: #b24bf3;
        box-shadow: 0 15px 40px rgba(178,75,243,0.4);
    }
    
    .insight-icon {
        font-size: 56px;
        margin-bottom: 15px;
        filter: drop-shadow(0 0 15px rgba(0,240,255,0.6));
    }
    
    .insight-label {
        color: #ffffff;
        font-size: 14px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 10px;
    }
    
    .insight-number {
        font-size: 36px;
        font-weight: 800;
        background: linear-gradient(135deg, #00f0ff 0%, #b24bf3 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 10px 0;
    }
    
    .nav-section {
        margin: 50px 0;
    }
    
    .section-title {
        text-align: center;
        font-size: 42px;
        font-weight: 700;
        background: linear-gradient(135deg, #00f0ff 0%, #b24bf3 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 40px;
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @media (max-width: 1200px) {
        .insight-grid { grid-template-columns: repeat(3, 1fr); }
    }
    
    @media (max-width: 768px) {
        .insight-grid { grid-template-columns: repeat(2, 1fr); }
        .hero-title { font-size: 32px; }
        .vif-logo { font-size: 50px; }
    }
</style>
""", unsafe_allow_html=True)

current_theme = render_theme_toggle()
apply_theme(current_theme)

st.markdown(
    render_navbar(
        active_id="home",
        mode=current_theme,
        current_path="/0_🏠_Home",
        cta_label="View Insights",
        cta_path="/3_📊_EDA_Insights",
    ),
    unsafe_allow_html=True,
)

# Hero Section
st.markdown("""
<div class='hero-section'>
    <div class='vif-logo'>⚡ VIF</div>
    <div class='hero-title'>VIF Data Solutions Portal</div>
    <div class='hero-subtitle'>
        <strong>Ames Housing Analytics</strong> | AI-Powered Real Estate Intelligence Platform
    </div>
</div>
""", unsafe_allow_html=True)

# Problem Statement Section
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class='problem-card'>
        <h2>📌 What Problem Are We Solving?</h2>
        <p>
            Determining accurate property values in a complex real estate market requires analyzing <strong>80+ variables</strong> 
            including structural quality, location factors, age, size, and amenities. 
            <br><br>
            Traditional valuation methods are:
            <br>• Time-consuming and resource-intensive
            <br>• Subjective and inconsistent across appraisers
            <br>• Unable to process large datasets efficiently
            <br>• Limited in identifying hidden value patterns
            <br><br>
            This creates significant challenges for investors, developers, lenders, and real estate professionals 
            who need <strong>instant, accurate, and data-driven insights</strong> for strategic decision-making.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='problem-card'>
        <h2>💡 Why This Dataset Matters</h2>
        <p>
            The <strong>Ames Housing Dataset</strong> provides comprehensive residential property data with 1,460 transactions 
            and 80+ features, enabling:
            <br><br>
            <strong>✓ Data-Driven Valuations:</strong> ML models achieve 91%+ accuracy
            <br><strong>✓ Cost Reduction:</strong> 70% lower than traditional appraisal methods
            <br><strong>✓ Instant Predictions:</strong> Real-time property valuations
            <br><strong>✓ Strategic Insights:</strong> Identify key value drivers and investment opportunities
            <br><strong>✓ Market Intelligence:</strong> Understand pricing patterns and trends
            <br><br>
            This platform transforms complex data into <strong>actionable business intelligence</strong> for 
            superior real estate decision-making across all stakeholder segments.
        </p>
    </div>
    """, unsafe_allow_html=True)

# 5 Key Insights Section
st.markdown("<div class='section-title'>5 Key Insights</div>", unsafe_allow_html=True)

st.markdown("""
<div class='insight-grid'>
    <div class='insight-item'>
        <div class='insight-icon'>📊</div>
        <div class='insight-number'>1,460</div>
        <div class='insight-label'>Properties<br>Analyzed</div>
    </div>
    <div class='insight-item'>
        <div class='insight-icon'>🎯</div>
        <div class='insight-number'>91.2%</div>
        <div class='insight-label'>Model<br>Accuracy</div>
    </div>
    <div class='insight-item'>
        <div class='insight-icon'>💰</div>
        <div class='insight-number'>$180K</div>
        <div class='insight-label'>Median<br>Value</div>
    </div>
    <div class='insight-item'>
        <div class='insight-icon'>🔍</div>
        <div class='insight-number'>80+</div>
        <div class='insight-label'>Features<br>Analyzed</div>
    </div>
    <div class='insight-item'>
        <div class='insight-icon'>⚡</div>
        <div class='insight-number'>235%</div>
        <div class='insight-label'>Quality<br>Premium</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Navigation Cards
st.markdown("<div class='section-title'>Explore The Platform</div>", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

nav_card_style = """
<div style='
    background: linear-gradient(135deg, #1a1a2e 0%, #2a2a4e 100%);
    padding: 35px 25px;
    border-radius: 18px;
    border: 2px solid #00f0ff;
    box-shadow: 0 10px 35px rgba(0,240,255,0.3);
    transition: all 0.4s ease;
    text-align: center;
    cursor: pointer;
    min-height: 320px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
'
onmouseover="this.style.transform='translateY(-12px) scale(1.05)'; this.style.borderColor='#b24bf3'; this.style.boxShadow='0 20px 50px rgba(178,75,243,0.5)';"
onmouseout="this.style.transform='translateY(0) scale(1)'; this.style.borderColor='#00f0ff'; this.style.boxShadow='0 10px 35px rgba(0,240,255,0.3)';"
>
    <div style='font-size: 72px; margin-bottom: 20px; filter: drop-shadow(0 0 20px rgba(0,240,255,0.6));'>{icon}</div>
    <div style='font-size: 22px; font-weight: 700; color: #00f0ff; margin: 15px 0; text-transform: uppercase; letter-spacing: 2px;'>{title}</div>
    <div style='color: #ffffff; font-size: 14px; line-height: 1.7; opacity: 0.9;'>{description}</div>
</div>
"""

with col1:
    st.markdown(nav_card_style.format(
        icon="📋",
        title="Dataset Summary",
        description="Complete table preview showing all 1,460 properties with 80+ features. Explore data types, missing values, and basic statistics."
    ), unsafe_allow_html=True)
    if st.button("Open Dataset →", key="btn_dataset", use_container_width=True):
        st.switch_page("pages/1_📋_Dataset_Summary.py")

with col2:
    st.markdown(nav_card_style.format(
        icon="🧹",
        title="Data Cleaning",
        description="Interactive data quality analysis with Simple/Technical views. See how missing values and outliers were handled professionally."
    ), unsafe_allow_html=True)
    if st.button("Open Cleaning →", key="btn_cleaning", use_container_width=True):
        st.switch_page("pages/2_🧹_Data_Cleaning.py")

with col3:
    st.markdown(nav_card_style.format(
        icon="📊",
        title="EDA Insights",
        description="Comprehensive market analysis with 15+ visualizations. Business insights and technical deep-dive into pricing patterns."
    ), unsafe_allow_html=True)
    if st.button("Open EDA →", key="btn_eda", use_container_width=True):
        st.switch_page("pages/3_📊_EDA_Insights.py")

with col4:
    st.markdown(nav_card_style.format(
        icon="📖",
        title="Key Findings",
        description="Executive summary with trend analysis, behavior patterns, and anomaly detection. Strategic insights for stakeholders."
    ), unsafe_allow_html=True)
    if st.button("Open Findings →", key="btn_findings", use_container_width=True):
        st.switch_page("pages/4_📖_Key_Findings.py")

st.markdown("<br>", unsafe_allow_html=True)

col5, col6, col7, col8 = st.columns(4)

with col5:
    st.markdown(nav_card_style.format(
        icon="🤖",
        title="ML Models",
        description="Machine learning model analysis with Random Forest achieving 91.2% accuracy. Feature importance, metrics, and correlation improvements."
    ), unsafe_allow_html=True)
    if st.button("Open Models →", key="btn_models", use_container_width=True):
        st.switch_page("pages/5_🤖_ML_Models.py")

with col6:
    st.markdown(nav_card_style.format(
        icon="🔮",
        title="Predictions",
        description="Interactive AI-powered pricing simulator with What-If analysis. Input property features for instant valuations with confidence intervals."
    ), unsafe_allow_html=True)
    if st.button("Open Predictions →", key="btn_pred", use_container_width=True):
        st.switch_page("pages/6_🔮_Predictions.py")

with col7:
    st.markdown(nav_card_style.format(
        icon="📄",
        title="Final Conclusion",
        description="Executive summary with key findings, recommendations, and future improvements. Complete project overview for stakeholders."
    ), unsafe_allow_html=True)
    if st.button("Open Conclusion →", key="btn_conclusion", use_container_width=True):
        st.switch_page("pages/7_📄_Final_Conclusion.py")

with col8:
    st.markdown(nav_card_style.format(
        icon="💼",
        title="Business Insights",
        description="ROI calculations, investment strategies, and stakeholder recommendations. Market segmentation and actionable intelligence."
    ), unsafe_allow_html=True)
    if st.button("Open Business →", key="btn_business", use_container_width=True):
        st.switch_page("pages/8_💼_Business_Insights.py")

# Footer
st.markdown("""
<div style='
    text-align: center;
    padding: 50px 30px;
    margin-top: 80px;
    background: linear-gradient(135deg, #1a1a2e 0%, #2a1a3e 100%);
    border-radius: 20px;
    border: 2px solid #b24bf3;
    box-shadow: 0 10px 40px rgba(178,75,243,0.3);
'>
    <div style='
        font-size: 36px;
        font-weight: 700;
        background: linear-gradient(135deg, #00f0ff 0%, #b24bf3 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 20px;
    '>VIF - Vision Innovate Forge</div>
    <div style='color: #ffffff; font-size: 15px; line-height: 2; opacity: 0.9;'>
        <strong>Professional Data Science Portfolio</strong><br>
        AI-Powered Real Estate Analytics | Machine Learning Excellence | Business Intelligence<br><br>
        <strong>Contact:</strong> visioninnovateforge@gmail.com<br>
        <strong>Developer:</strong> Sekar Kumaran | Data Scientist & ML Engineer<br><br>
        Transforming data into actionable insights for superior decision-making
    </div>
</div>
""", unsafe_allow_html=True)
