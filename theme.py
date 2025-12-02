"""Shared theming utilities for the Ames Housing dashboard."""

from __future__ import annotations

from textwrap import dedent

import streamlit as st

NAV_ITEMS = [
    {"id": "home", "label": "Executive Home", "path": "/"},
    {"id": "eda", "label": "EDA Insights", "path": "/EDA_Insights"},
    {"id": "model", "label": "Model Analysis", "path": "/Model_Analysis"},
    {"id": "predictions", "label": "Price Assistant", "path": "/Predictions"},
    {"id": "business", "label": "Business Outcomes", "path": "/Business_Insights"},
]

THEMES = {
    "violet": {
        "body_bg": "linear-gradient(120deg, #1a0931 0%, #2f0c54 60%, #12041f 100%)",
        "main_bg": "linear-gradient(160deg, rgba(32,10,54,0.97), rgba(12,6,26,0.98))",
        "text_primary": "#f6f2ff",
        "text_muted": "rgba(247,240,255,0.78)",
        "nav_bg": "rgba(25,6,45,0.92)",
        "nav_border": "rgba(214,175,255,0.35)",
        "nav_text": "#cebdf0",
        "nav_active": "#ffffff",
        "nav_brand": "#f4e8ff",
        "cta_bg": "linear-gradient(135deg,#fbc6ff,#8f5bff)",
        "cta_text": "#1a0930",
        "cta_border": "#f4d4ff",
        "hero_bg": "linear-gradient(135deg, rgba(122,63,242,0.45), rgba(28,7,53,0.95))",
        "hero_border": "rgba(244,212,255,0.45)",
        "pill_border": "rgba(244,212,255,0.65)",
        "pill_text": "#f8e9ff",
        "card_bg": "linear-gradient(135deg, rgba(46,17,72,0.95), rgba(22,8,41,0.95))",
        "card_border": "rgba(244,212,255,0.25)",
        "card_shadow": "0 18px 45px rgba(5,0,21,0.55)",
        "panel_bg": "linear-gradient(135deg, rgba(52,16,78,0.9), rgba(20,6,38,0.95))",
        "panel_border": "rgba(199,141,255,0.35)",
        "section_bg": "linear-gradient(135deg, rgba(37,12,63,0.95), rgba(16,5,31,0.98))",
        "section_border": "rgba(199,141,255,0.45)",
        "quote_bg": "linear-gradient(135deg, rgba(57,23,92,0.94), rgba(19,6,35,0.95))",
        "quote_border": "#c78dff",
        "callout_bg": "linear-gradient(135deg, rgba(147,84,205,0.4), rgba(28,12,52,0.95))",
        "callout_border": "rgba(244,212,255,0.4)",
        "icon_bg": "linear-gradient(135deg,#fbc6ff,#8f5bff)",
        "icon_text": "#1c0c2e",
        "accent": "#fbc6ff",
        "metric_value": "#fff3ff",
    },
    "light": {
        "body_bg": "#fdfaff",
        "main_bg": "linear-gradient(180deg,#ffffff 0%,#f5edff 60%,#ede3ff 100%)",
        "text_primary": "#1f1147",
        "text_muted": "#4d3f6b",
        "nav_bg": "rgba(255,255,255,0.9)",
        "nav_border": "rgba(149,108,214,0.35)",
        "nav_text": "#5c3b8a",
        "nav_active": "#2a0f4f",
        "nav_brand": "#5721a8",
        "cta_bg": "linear-gradient(135deg,#7d49ff,#f39bff)",
        "cta_text": "#ffffff",
        "cta_border": "transparent",
        "hero_bg": "linear-gradient(135deg, rgba(255,255,255,0.95), rgba(233,218,255,0.92))",
        "hero_border": "rgba(149,108,214,0.45)",
        "pill_border": "rgba(122,63,242,0.45)",
        "pill_text": "#5c2fbf",
        "card_bg": "#ffffff",
        "card_border": "rgba(122,63,242,0.15)",
        "card_shadow": "0 15px 35px rgba(76,23,158,0.12)",
        "panel_bg": "linear-gradient(135deg,#ffffff,#f4ebff)",
        "panel_border": "rgba(122,63,242,0.2)",
        "section_bg": "linear-gradient(135deg,#ffffff,#efe4ff)",
        "section_border": "rgba(122,63,242,0.25)",
        "quote_bg": "linear-gradient(135deg,#f6eeff,#ffffff)",
        "quote_border": "rgba(122,63,242,0.35)",
        "callout_bg": "linear-gradient(135deg,#f3ebff,#ffffff)",
        "callout_border": "rgba(122,63,242,0.3)",
        "icon_bg": "linear-gradient(135deg,#7d49ff,#f39bff)",
        "icon_text": "#ffffff",
        "accent": "#7a3ff2",
        "metric_value": "#2a0f4f",
    },
}


def _get_query_params() -> dict[str, list[str]]:
    try:
        return st.experimental_get_query_params()
    except AttributeError:
        return {}


def _set_query_params(**params: str) -> None:
    try:
        st.experimental_set_query_params(**params)
    except AttributeError:
        return


def render_theme_toggle(_: str | None = None) -> str:
    """Resolve the active theme mode using URL query parameters."""
    params = _get_query_params()
    requested = params.get("theme", ["violet"])
    mode = requested[0] if requested else "violet"
    if mode not in THEMES:
        mode = "violet"
    if "theme" not in params:
        merged = {k: v for k, v in params.items()}
        merged["theme"] = [mode]
        cleaned = {k: vals if len(vals) > 1 else vals[0] for k, vals in merged.items()}
        _set_query_params(**cleaned)
    st.session_state["theme_mode"] = mode
    return mode


def build_theme_url(path: str, mode: str) -> str:
    """Append the active theme query parameter to a page path."""
    if not path:
        path = "/"
    if not path.startswith("/"):
        path = f"/{path}"
    separator = "&" if "?" in path else "?"
    return f"{path}{separator}theme={mode}"


def render_navbar(
    *,
    active_id: str,
    mode: str,
    current_path: str,
    cta_label: str,
    cta_path: str,
) -> str:
    """Return consistent navbar markup with theme links applied."""
    if not current_path:
        current_path = "/"
    links_html = []
    for item in NAV_ITEMS:
        href = build_theme_url(item["path"], mode)
        active_class = " active" if item["id"] == active_id else ""
        links_html.append(
            f"<a class='nav-link{active_class}' href='{href}' target='_self'>{item['label']}</a>"
        )
    links_markup = "".join(links_html)

    cta_href = build_theme_url(cta_path, mode)
    next_mode = "light" if mode == "violet" else "violet"
    toggle_text = "Light Mode" if next_mode == "light" else "Violet Mode"
    toggle_href = build_theme_url(current_path, next_mode)

    return dedent(
        f"""
        <div class='nav-shell'>
            <div class='nav-bar'>
                <div class='nav-brand'>VIF CONSULTING</div>
                <div class='nav-links'>
                    {links_markup}
                </div>
                <div class='nav-actions'>
                    <a class='theme-toggle-btn' href='{toggle_href}' target='_self'>
                        {toggle_text}
                    </a>
                    <a class='cta-btn' href='{cta_href}' target='_self'>{cta_label}</a>
                </div>
            </div>
        </div>
        """
    )


def apply_theme(mode: str) -> None:
    """Inject CSS overrides for the selected theme."""
    palette = THEMES.get(mode, THEMES["violet"])
    css = dedent(
        f"""
        <style>
            body, .stApp, [data-testid="stAppViewContainer"] {{
                background: {palette['body_bg']} !important;
                color: {palette['text_primary']} !important;
            }}
            .main, [data-testid="stAppViewContainer"] > .main {{
                background: {palette['main_bg']} !important;
                color: {palette['text_primary']} !important;
                min-height: 100vh;
                padding-top: 0 !important;
            }}
            .main .block-container {{
                padding-top: 0 !important;
            }}
            .nav-shell {{
                position: sticky;
                top: 0;
                z-index: 1200;
                width: 100%;
                background: {palette['nav_bg']} !important;
                border-bottom: 1px solid {palette['nav_border']} !important;
                box-shadow: 0 8px 24px rgba(2,0,22,0.45);
                margin-bottom: 1.5rem;
            }}
            .nav-bar, .navbar {{
                margin: 0 auto;
                max-width: 1200px;
                padding: 18px 32px;
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 24px;
                background: transparent;
            }}
            .nav-links {{
                display: flex;
                gap: 18px;
                text-transform: uppercase;
                letter-spacing: 2px;
                font-size: 12px;
            }}
            .nav-actions {{
                display: flex;
                align-items: center;
                gap: 12px;
            }}
            .theme-toggle-btn {{
                padding: 8px 18px;
                border-radius: 999px;
                border: 1px solid {palette['nav_border']};
                color: {palette['nav_text']};
                text-transform: uppercase;
                font-size: 11px;
                letter-spacing: 2px;
                text-decoration: none;
                background: transparent;
            }}
            .nav-brand, .navbar-brand {{
                color: {palette['nav_brand']} !important;
            }}
            .nav-link {{
                color: {palette['nav_text']} !important;
            }}
            .nav-link.active {{
                color: {palette['nav_active']} !important;
            }}
            .cta-btn {{
                background: {palette['cta_bg']} !important;
                color: {palette['cta_text']} !important;
                border-color: {palette['cta_border']} !important;
            }}
            .hero {{
                background: {palette['hero_bg']} !important;
                border-color: {palette['hero_border']} !important;
                color: {palette['text_primary']} !important;
            }}
            .hero .pill {{
                border-color: {palette['pill_border']} !important;
                color: {palette['pill_text']} !important;
            }}
            .hero p {{
                color: {palette['text_muted']} !important;
            }}
            .hero h1, .hero h2, .hero h3 {{
                color: {palette['text_primary']} !important;
            }}
            .metric-card, .metric-box, .roi-metric, .analysis-card, .visual-card,
            .highlight-card, .insight-box, .strategy-card, .stat-card, .feature-item,
            .key-insight, .prediction-box, .budget-card, .usage-card, .model-card,
            .risk-card, .shap-card, .performance-card, .form-section {{
                background: {palette['card_bg']} !important;
                border-color: {palette['card_border']} !important;
                box-shadow: {palette['card_shadow']} !important;
                color: {palette['text_primary']} !important;
            }}
            .nav-card, .nav-card-container, .story-card, .outcome-card,
            .recommendation-card, .callout-card {{
                background: {palette['panel_bg']} !important;
                border-color: {palette['panel_border']} !important;
                color: {palette['text_primary']} !important;
            }}
            [class*='card'] {{
                background: {palette['panel_bg']} !important;
                border-color: {palette['panel_border']} !important;
                color: {palette['text_primary']} !important;
            }}
            .section, .feature-section {{
                background: {palette['section_bg']} !important;
                border-color: {palette['section_border']} !important;
                color: {palette['text_primary']} !important;
            }}
            .section h2, .section h3 {{
                color: {palette['text_primary']} !important;
            }}
            .section p, .story-card p, .nav-text, .metric-description {{
                color: {palette['text_muted']} !important;
            }}
            .quote-box {{
                background: {palette['quote_bg']} !important;
                border-color: {palette['quote_border']} !important;
                color: {palette['text_primary']} !important;
            }}
            .callout {{
                background: {palette['callout_bg']} !important;
                border-color: {palette['callout_border']} !important;
                color: {palette['text_primary']} !important;
            }}
            .nav-icon {{
                background: {palette['icon_bg']} !important;
                color: {palette['icon_text']} !important;
            }}
            .vif-main-header {{
                background: {palette['section_bg']} !important;
                border-color: {palette['section_border']} !important;
                color: {palette['text_primary']} !important;
            }}
            .main-title {{
                color: {palette['metric_value']} !important;
                -webkit-text-fill-color: {palette['metric_value']} !important;
                background: none !important;
            }}
            .metric-label, .section h3, .insight-title, .stat-label,
            .nav-title, .main-subtitle, .feature-title {{
                color: {palette['accent']} !important;
            }}
            .main-description, .insight-text, .section p,
            .quote-box, .nav-text, .nav-description {{
                color: {palette['text_muted']} !important;
            }}
            .stat-value, .metric-value {{
                color: {palette['metric_value']} !important;
                -webkit-text-fill-color: {palette['metric_value']} !important;
                background: none !important;
            }}
            .predicted-price {{
                color: {palette['metric_value']} !important;
                -webkit-text-fill-color: {palette['metric_value']} !important;
                background: none !important;
            }}
            .budget-pill, .pill {{
                color: {palette['pill_text']} !important;
                border-color: {palette['pill_border']} !important;
            }}
            .stToggle label p {{
                color: {palette['text_primary']} !important;
            }}
        </style>
        """
    )
    st.markdown(css, unsafe_allow_html=True)
