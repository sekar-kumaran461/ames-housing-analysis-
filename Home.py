"""
Ames Housing Analytics - Professional Dashboard
VIF Data Science Portfolio - Client Presentation Ready
"""

import streamlit as st
import pandas as pd
import numpy as np
import os

from theme import apply_theme, render_theme_toggle, render_navbar, build_theme_url

# Page configuration
st.set_page_config(
    page_title="VIF | Ames Housing Analytics",
    page_icon="VIF",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Enhanced CSS with Bootstrap-inspired design and animations
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Hide default sidebar */
    [data-testid="stSidebar"] {
        display: none !important;
    }
    
    /* Main container with animated gradient */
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
    
    .main .block-container {
        padding-top: 1rem;
        max-width: 100%;
    }
    
    /* VIF Header with pulse animation */
    .vif-main-header {
        text-align: center;
        padding: 60px 40px;
        background: linear-gradient(135deg, #1a1a2e 0%, #2a1a3e 100%);
        border-radius: 25px;
        margin-bottom: 40px;
        box-shadow: 0 15px 50px rgba(0,240,255,0.4);
        border: 3px solid #00f0ff;
        animation: fadeInUp 1s ease-out, pulse 3s ease-in-out infinite;
        position: relative;
        overflow: hidden;
    }
    
    .vif-main-header::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(0,240,255,0.1) 0%, transparent 70%);
        animation: rotate 20s linear infinite;
    }
    
    @keyframes rotate {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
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
    
    @keyframes pulse {
        0%, 100% {
            box-shadow: 0 15px 50px rgba(0,240,255,0.4);
        }
        50% {
            box-shadow: 0 20px 60px rgba(178,75,243,0.6);
        }
    }
    
    .main-title {
        font-size: 72px;
        font-weight: 700;
        background: linear-gradient(135deg, #00f0ff 0%, #b24bf3 50%, #ff00ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 20px;
        letter-spacing: 3px;
        position: relative;
        z-index: 1;
        animation: titleGlow 2s ease-in-out infinite;
    }
    
    @keyframes titleGlow {
        0%, 100% { filter: brightness(1); }
        50% { filter: brightness(1.3); }
    }
    
    .main-subtitle {
        color: #00f0ff;
        font-size: 26px;
        letter-spacing: 5px;
        margin-bottom: 25px;
        text-transform: uppercase;
        position: relative;
        z-index: 1;
        animation: fadeIn 1.5s ease-out;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    .main-description {
        color: #ffffff;
        font-size: 18px;
        line-height: 1.9;
        margin-top: 25px;
        max-width: 1000px;
        margin-left: auto;
        margin-right: auto;
        position: relative;
        z-index: 1;
    }
    
    /* Navigation Cards - Card component inspired */
    .nav-card-container {
        background: linear-gradient(135deg, #1a1a2e 0%, #2a2a4e 100%);
        padding: 40px;
        border-radius: 20px;
        border: 2px solid #00f0ff;
        box-shadow: 0 10px 40px rgba(0,240,255,0.3);
        transition: all 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        text-align: center;
        position: relative;
        overflow: hidden;
        animation: cardEntry 0.8s ease-out backwards;
    }
    
    @keyframes cardEntry {
        from {
            opacity: 0;
            transform: scale(0.8) translateY(50px);
        }
        to {
            opacity: 1;
            transform: scale(1) translateY(0);
        }
    }
    
    .nav-card-container:nth-child(1) { animation-delay: 0.1s; }
    .nav-card-container:nth-child(2) { animation-delay: 0.2s; }
    .nav-card-container:nth-child(3) { animation-delay: 0.3s; }
    .nav-card-container:nth-child(4) { animation-delay: 0.4s; }
    
    .nav-card-container::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        transition: left 0.5s ease;
    }
    
    .nav-card-container:hover::before {
        left: 100%;
    }
    
    .nav-card-container:hover {
        transform: translateY(-15px) scale(1.05);
        border-color: #b24bf3;
        box-shadow: 0 20px 60px rgba(178,75,243,0.5);
    }
    
    .nav-icon {
        font-size: 72px;
        margin-bottom: 20px;
        filter: drop-shadow(0 0 20px rgba(0,240,255,0.6));
        animation: iconFloat 3s ease-in-out infinite;
    }
    
    @keyframes iconFloat {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }
    
    .nav-title {
        font-size: 24px;
        font-weight: 700;
        color: #00f0ff;
        margin: 20px 0 15px 0;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .nav-description {
        color: #ffffff;
        font-size: 15px;
        line-height: 1.7;
        opacity: 0.9;
    }
    
    /* Stats Grid - Bootstrap card grid inspired */
    .stats-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
        gap: 25px;
        margin: 40px 0;
        animation: fadeInUp 1.2s ease-out;
    }
    
    .stat-card {
        background: linear-gradient(135deg, rgba(0,240,255,0.1) 0%, rgba(178,75,243,0.1) 100%);
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        border: 2px solid #00f0ff;
        box-shadow: 0 8px 25px rgba(0,240,255,0.2);
        transition: all 0.4s ease;
        animation: statEntry 0.6s ease-out backwards;
    }
    
    @keyframes statEntry {
        from {
            opacity: 0;
            transform: scale(0.5);
        }
        to {
            opacity: 1;
            transform: scale(1);
        }
    }
    
    .stat-card:nth-child(1) { animation-delay: 0.1s; }
    .stat-card:nth-child(2) { animation-delay: 0.2s; }
    .stat-card:nth-child(3) { animation-delay: 0.3s; }
    .stat-card:nth-child(4) { animation-delay: 0.4s; }
    
    .stat-card:hover {
        transform: scale(1.1) rotate(2deg);
        border-color: #b24bf3;
        box-shadow: 0 12px 35px rgba(178,75,243,0.4);
    }
    
    .stat-value {
        font-size: 48px;
        font-weight: 700;
        background: linear-gradient(135deg, #00f0ff 0%, #b24bf3 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 10px;
        animation: numberCount 2s ease-out;
    }
    
    @keyframes numberCount {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .stat-label {
        color: #00f0ff;
        font-size: 14px;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-weight: 600;
    }
    
    /* Quote Box with animation */
    .quote-box {
        background: linear-gradient(135deg, #2a1a3e 0%, #1a1a2e 100%);
        padding: 30px;
        border-radius: 18px;
        border-left: 5px solid #b24bf3;
        font-style: italic;
        font-size: 17px;
        color: #ffffff;
        margin: 30px 0;
        box-shadow: 0 8px 30px rgba(178,75,243,0.3);
        animation: slideInLeft 0.8s ease-out;
        line-height: 1.8;
    }
    
    @keyframes slideInLeft {
        from {
            opacity: 0;
            transform: translateX(-50px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    /* Feature Section - Bootstrap grid inspired */
    .feature-section {
        background: linear-gradient(135deg, #1a1a2e 0%, #2a2a4e 100%);
        padding: 50px 40px;
        border-radius: 20px;
        margin: 40px 0;
        border: 2px solid #00f0ff;
        box-shadow: 0 10px 40px rgba(0,240,255,0.2);
        animation: fadeInUp 1s ease-out;
    }
    
    .feature-title {
        text-align: center;
        font-size: 36px;
        font-weight: 700;
        background: linear-gradient(135deg, #00f0ff 0%, #b24bf3 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 40px;
        animation: slideDown 0.8s ease-out;
    }
    
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 30px;
        margin-top: 30px;
    }
    
    .feature-item {
        background: rgba(0,240,255,0.05);
        padding: 30px;
        border-radius: 15px;
        border: 2px solid rgba(0,240,255,0.3);
        transition: all 0.4s ease;
        animation: fadeIn 1s ease-out backwards;
    }

    .feature-item:nth-child(1) { animation-delay: 0.1s; }
    .feature-item:nth-child(2) { animation-delay: 0.2s; }
    .feature-item:nth-child(3) { animation-delay: 0.3s; }
    .feature-item:nth-child(4) { animation-delay: 0.4s; }
    .feature-item:nth-child(5) { animation-delay: 0.5s; }
    .feature-item:nth-child(6) { animation-delay: 0.6s; }

    .feature-item:hover {
        transform: translateY(-10px);
        border-color: #b24bf3;
        box-shadow: 0 10px 30px rgba(178,75,243,0.3);
        background: rgba(178,75,243,0.1);
    }
    
    .feature-item p {
        color: #ffffff;
        font-size: 15px;
        line-height: 1.7;
        opacity: 0.9;
    }
    
    /* Footer with animation */
    .vif-footer {
        text-align: center;
        padding: 50px 30px;
        margin-top: 60px;
        background: linear-gradient(135deg, #1a1a2e 0%, #2a1a3e 100%);
        border-radius: 20px;
        border: 2px solid #b24bf3;
        box-shadow: 0 10px 40px rgba(178,75,243,0.3);
        animation: fadeInUp 1s ease-out;
    }
    
    .footer-title {
        font-size: 32px;
        font-weight: 700;
        background: linear-gradient(135deg, #00f0ff 0%, #b24bf3 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 20px;
    }
    
    .footer-text {
        color: #ffffff;
        font-size: 15px;
        line-height: 2;
        opacity: 0.9;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .main-title { font-size: 42px; }
        .main-subtitle { font-size: 18px; }
        .nav-icon { font-size: 52px; }
        .feature-grid { grid-template-columns: 1fr; }
        .stats-grid { grid-template-columns: repeat(2, 1fr); }
    }
</style>
""", unsafe_allow_html=True)

current_theme = render_theme_toggle()

apply_theme(current_theme)

st.markdown(
    render_navbar(
        active_id="home",
        mode=current_theme,
        current_path="/Home",
        cta_label="Launch Assistant",
        cta_path="/Predictions",
    ),
    unsafe_allow_html=True,
)

# Header
st.markdown("""
<div class='vif-main-header'>
    <div class='main-title'>AMES HOUSING ANALYTICS</div>
    <div class='main-subtitle'>AI-Powered Real Estate Intelligence</div>
    <div class='main-description'>
        Enterprise-grade property valuation platform leveraging advanced machine learning and 
        comprehensive market analytics. Delivering institutional-quality insights for data-driven 
        real estate decisions across investment, development, lending, and sales domains.
    </div>
</div>
""", unsafe_allow_html=True)

# Stats Dashboard
st.markdown("""
<div class='stats-grid'>
    <div class='stat-card'>
        <div class='stat-value'>1,460</div>
        <div class='stat-label'>Properties Analyzed</div>
    </div>
    <div class='stat-card'>
        <div class='stat-value'>91.2%</div>
        <div class='stat-label'>Model Accuracy</div>
    </div>
    <div class='stat-card'>
        <div class='stat-value'>$180K</div>
        <div class='stat-label'>Median Value</div>
    </div>
    <div class='stat-card'>
        <div class='stat-value'>80+</div>
        <div class='stat-label'>Features Analyzed</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Quote
st.markdown("""
<div class='quote-box'>
    "Data is the new oil, but analytics is the combustion engine that transforms it into actionable 
    business intelligence. Our AI-powered platform delivers precision valuations and strategic insights 
    that empower stakeholders to make confident, data-driven decisions in real estate investment."
</div>
""", unsafe_allow_html=True)

# Navigation Cards
st.markdown("<br><h2 style='text-align: center; color: #00f0ff; margin: 40px 0;'>EXPLORE THE PLATFORM</h2>", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

eda_link = build_theme_url("/EDA_Insights", current_theme)
model_link = build_theme_url("/Model_Analysis", current_theme)
pred_link = build_theme_url("/Predictions", current_theme)
biz_link = build_theme_url("/Business_Insights", current_theme)

with col1:
    st.markdown(
        f"""
    <a href='{eda_link}' target='_self' style='text-decoration: none;'>
        <div class='nav-card-container'>
            <div class='nav-icon'>EDA</div>
            <div class='nav-title'>Market Analysis</div>
            <div class='nav-description'>
                Comprehensive statistical analysis with 12+ interactive visualizations. 
                Explore price distributions, quality correlations, neighborhood rankings, 
                and temporal trends.
            </div>
        </div>
    </a>
    """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        f"""
    <a href='{model_link}' target='_self' style='text-decoration: none;'>
        <div class='nav-card-container'>
            <div class='nav-icon'>AI</div>
            <div class='nav-title'>AI Model Analysis</div>
            <div class='nav-description'>
                Advanced Random Forest ensemble achieving 91.2% accuracy. Feature importance 
                rankings, prediction validation, and model architecture deep-dive.
            </div>
        </div>
    </a>
    """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        f"""
    <a href='{pred_link}' target='_self' style='text-decoration: none;'>
        <div class='nav-card-container'>
            <div class='nav-icon'>VAL</div>
            <div class='nav-title'>Price Predictor</div>
            <div class='nav-description'>
                Interactive AI-powered pricing engine. Input property characteristics 
                for instant valuations with confidence intervals and market positioning.
            </div>
        </div>
    </a>
    """,
        unsafe_allow_html=True,
    )

with col4:
    st.markdown(
        f"""
    <a href='{biz_link}' target='_self' style='text-decoration: none;'>
        <div class='nav-card-container'>
            <div class='nav-icon'>CXO</div>
            <div class='nav-title'>Business Insights</div>
            <div class='nav-description'>
                Executive dashboard with ROI calculations, investment strategies, 
                and stakeholder recommendations. Market segmentation and risk assessment.
            </div>
        </div>
    </a>
    """,
        unsafe_allow_html=True,
    )

# Features Section
st.markdown("""
<div class='feature-section'>
    <div class='feature-title'>Platform Capabilities & Technical Excellence</div>
    <div class='feature-grid'>
        <div class='feature-item'>
            <h4>Advanced ML Pipeline</h4>
            <p>Random Forest ensemble with 500 decision trees, hyperparameter tuning, 
            and 5-fold cross-validation ensuring production-grade reliability.</p>
        </div>
        <div class='feature-item'>
            <h4>80+ Feature Engineering</h4>
            <p>Comprehensive data preprocessing, categorical encoding, outlier treatment, 
            and feature scaling for optimal model performance.</p>
        </div>
        <div class='feature-item'>
            <h4>Interactive Visualizations</h4>
            <p>Plotly-powered dynamic charts, correlation heatmaps, scatter plots, 
            and business intelligence dashboards for data exploration.</p>
        </div>
        <div class='feature-item'>
            <h4>Real-Time Predictions</h4>
            <p>Instant property valuations with confidence intervals, price breakdowns, 
            and market positioning analysis in milliseconds.</p>
        </div>
        <div class='feature-item'>
            <h4>Business Intelligence</h4>
            <p>ROI calculations, investment scenario modeling, risk assessment frameworks, 
            and strategic recommendations for all stakeholders.</p>
        </div>
        <div class='feature-item'>
            <h4>Professional Design</h4>
            <p>Client-ready presentation with VIF branding, gradient aesthetics, 
            responsive layout, and intuitive navigation architecture.</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Use Cases
st.markdown("""
<div class='feature-section'>
    <div class='feature-title'>Stakeholder Applications & Use Cases</div>
    <div class='feature-grid'>
        <div class='feature-item'>
            <h4>For Investors</h4>
            <p>Identify undervalued properties, calculate renovation ROI, optimize portfolio 
            allocation, and maximize returns through data-driven investment strategies.</p>
        </div>
        <div class='feature-item'>
            <h4>For Developers</h4>
            <p>Optimal development specifications, market timing analysis, feature prioritization, 
            and competitive positioning for new construction projects.</p>
        </div>
        <div class='feature-item'>
            <h4>For Lenders</h4>
            <p>Instant collateral valuations, risk assessment automation, portfolio monitoring, 
            and loan approval acceleration with 70% cost reduction.</p>
        </div>
        <div class='feature-item'>
            <h4>For Real Estate Professionals</h4>
            <p>Competitive pricing strategies, market trend analysis, client confidence building, 
            and listing optimization for faster sales cycles.</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("""
<div class='vif-footer'>
    <div class='footer-title'>VIF - Vision Innovate Forge</div>
    <div class='footer-text'>
        <strong>Professional Data Science Portfolio</strong><br>
        AI-Powered Real Estate Analytics | Machine Learning Excellence | Business Intelligence<br><br>
        <strong>Contact:</strong> visioninnovateforge@gmail.com<br>
        <strong>Developer:</strong> Sekar Kumaran | Data Scientist & ML Engineer<br><br>
        Transforming data into actionable insights for superior decision-making
    </div>
</div>
""", unsafe_allow_html=True)
