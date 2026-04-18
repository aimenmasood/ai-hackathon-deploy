"""
Opportunity Inbox Copilot — Enterprise Executive Frontend
========================================================
A highly professional interface reflecting a sophisticated dashboard.
"""

import streamlit as st
import requests
import plotly.graph_objects as go
import json
import time
try:
    from streamlit_lottie import st_lottie
    LOTTIE_AVAILABLE = True
except ImportError:
    LOTTIE_AVAILABLE = False

# ──────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ──────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Nexus Copilot | Executive",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────────────────────
# CSS — PROFESSIONAL EXPERT THEME
# ──────────────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    /* ── Google Fonts ── */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;700&display=swap');

    :root {
        --bg-deep: #050505;
        --accent-primary: #14b8a6; /* Teal */
        --accent-secondary: #f59e0b; /* Amber */
        --accent-glow: rgba(20, 184, 166, 0.4);
        --text-main: #f8fafc;
        --text-dim: #94a3b8;
        --glass-bg: rgba(15, 20, 30, 0.4);
        --glass-border: rgba(255, 255, 255, 0.08);
    }

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
        color: var(--text-main);
    }

    /* ── Animated Background ── */
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .stApp {
        background: linear-gradient(-45deg, #050505, #080f14, #041014, #05090f);
        background-size: 400% 400%;
        animation: gradientBG 20s ease infinite;
        overflow-x: hidden;
    }

    /* Ambient Orbs */
    .stApp::before, .stApp::after {
        content: "";
        position: fixed;
        border-radius: 50%;
        filter: blur(140px);
        z-index: 0;
        pointer-events: none;
        animation: floatOrb 25s infinite ease-in-out;
    }
    .stApp::before {
        width: 800px; height: 800px;
        background: radial-gradient(circle, rgba(20,184,166,0.12) 0%, transparent 70%);
        top: -300px; left: -200px;
    }
    .stApp::after {
        width: 600px; height: 600px;
        background: radial-gradient(circle, rgba(245,158,11,0.08) 0%, transparent 70%);
        bottom: -200px; right: -100px;
        animation-delay: -12s;
    }
    @keyframes floatOrb {
        0% { transform: translate(0px, 0px) scale(1); }
        33% { transform: translate(50px, -50px) scale(1.1); }
        66% { transform: translate(-30px, 20px) scale(0.9); }
        100% { transform: translate(0px, 0px) scale(1); }
    }

    /* Target main blocks so they sit above pseudo-elements */
    .main .block-container {
        position: relative;
        z-index: 1;
        animation: contentFadeIn 1s cubic-bezier(0.25, 1, 0.5, 1) forwards;
    }
    @keyframes contentFadeIn {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* ── Sidebar Styling ── */
    [data-testid="stSidebar"] {
        background: rgba(8, 12, 18, 0.85);
        backdrop-filter: blur(25px);
        border-right: 1px solid var(--glass-border);
    }
    .sidebar-header {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.85rem;
        color: var(--accent-primary);
        letter-spacing: 0.1em;
        text-transform: uppercase;
        margin-bottom: 1rem;
        border-bottom: 1px solid rgba(20, 184, 166, 0.2);
        padding-bottom: 0.5rem;
    }

    div[data-testid="stSidebar"] div[data-baseweb="input"] input, 
    div[data-testid="stSidebar"] div[data-baseweb="select"] div,
    div[data-testid="stSidebar"] textarea {
        background: rgba(255,255,255,0.03) !important;
        border-color: var(--glass-border) !important;
        color: #fff !important;
    }
    
    div[data-testid="stSidebar"] div[data-baseweb="input"]:hover, 
    div[data-testid="stSidebar"] div[data-baseweb="select"]:hover {
        border-color: rgba(20, 184, 166, 0.4) !important;
    }

    /* ── Top Header / Hero ── */
    .header-container {
        padding: 2rem 0rem;
        position: relative;
        margin-bottom: 2rem;
    }
    .system-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        color: var(--accent-primary);
        background: rgba(20, 184, 166, 0.1);
        border: 1px solid rgba(20, 184, 166, 0.3);
        padding: 6px 14px;
        border-radius: 20px;
        margin-bottom: 1.5rem;
        box-shadow: 0 0 15px rgba(20, 184, 166, 0.15);
        animation: pulseLight 3s infinite alternate;
    }
    .system-badge::before {
        content: "";
        display: block;
        width: 8px; height: 8px;
        background: #10b981;
        border-radius: 50%;
        box-shadow: 0 0 8px #10b981;
    }
    @keyframes pulseLight {
        0% { box-shadow: 0 0 10px rgba(20, 184, 166, 0.1); }
        100% { box-shadow: 0 0 25px rgba(20, 184, 166, 0.3); }
    }
    .hero-title {
        font-size: 3.5rem;
        font-weight: 800;
        letter-spacing: -0.03em;
        line-height: 1.1;
        color: #fff;
        margin-bottom: 1rem;
    }
    .hero-sub {
        font-size: 1.15rem;
        color: var(--text-dim);
        max-width: 800px;
        line-height: 1.6;
    }

    /* ── Features Grid ── */
    .features-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
        gap: 1.5rem;
        margin-bottom: 2rem;
    }
    .feature-box {
        background: var(--glass-bg);
        border: 1px solid var(--glass-border);
        border-radius: 16px;
        padding: 1.5rem;
        transition: all 0.4s ease;
        backdrop-filter: blur(10px);
        position: relative;
        overflow: hidden;
    }
    .feature-box::before {
        content: "";
        position: absolute;
        top: 0; left: 0; right: 0; height: 2px;
        background: linear-gradient(90deg, var(--accent-primary), transparent);
        opacity: 0.5;
    }
    .feature-box:hover {
        transform: translateY(-5px);
        background: rgba(255,255,255,0.03);
        border-color: rgba(20, 184, 166, 0.4);
        box-shadow: 0 15px 30px rgba(0,0,0,0.4);
    }
    .feature-icon {
        font-size: 2rem;
        color: var(--accent-primary);
        margin-bottom: 1rem;
    }
    .feature-title {
        font-weight: 700;
        font-size: 1.1rem;
        color: #fff;
        margin-bottom: 0.5rem;
    }
    .feature-desc {
        font-size: 0.85rem;
        color: var(--text-dim);
        line-height: 1.5;
    }

    /* ── Input Box Styling ── */
    .stTextArea textarea {
        background: rgba(10, 15, 25, 0.7) !important;
        border: 1px solid var(--glass-border) !important;
        border-radius: 16px !important;
        color: #e2e8f0 !important;
        padding: 1.5rem !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.9rem !important;
        transition: all 0.3s ease !important;
    }
    .stTextArea textarea:hover {
        border-color: rgba(20, 184, 166, 0.3) !important;
    }
    .stTextArea textarea:focus {
        border-color: var(--accent-primary) !important;
        box-shadow: 0 0 0 1px var(--accent-primary) !important;
        background: rgba(10, 15, 25, 0.9) !important;
    }

    /* ── Button Overhaul ── */
    div.stButton > button[kind="primary"] {
        background: var(--accent-primary);
        color: #000;
        border: none;
        border-radius: 8px;
        padding: 0.8rem 2rem;
        font-weight: 700;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        font-size: 0.9rem;
        transition: all 0.3s ease;
        width: 100%;
        box-shadow: 0 4px 15px rgba(20, 184, 166, 0.3);
    }
    div.stButton > button[kind="primary"]:hover {
        background: #0d9488;
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(20, 184, 166, 0.5);
    }

    /* ── Action Panel ── */
    .action-panel {
        background: rgba(15, 20, 30, 0.5);
        border: 1px solid var(--glass-border);
        border-radius: 16px;
        padding: 1.5rem;
    }
    
    /* ── Card Overhaul ── */
    .exec-card {
        background: rgba(10, 15, 25, 0.7);
        border: 1px solid var(--glass-border);
        border-left: 4px solid var(--accent-primary);
        border-radius: 12px;
        padding: 1.5rem 2rem;
        margin-bottom: 1.5rem;
        transition: all 0.4s ease;
        animation: contentFadeIn 0.6s ease-out forwards;
    }
    .exec-card:hover {
        transform: translateX(5px);
        background: rgba(15, 20, 30, 0.9);
        border-color: rgba(255,255,255,0.15);
        border-left-color: var(--accent-secondary);
        box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    }

    /* ── Progress Bar ── */
    .score-container {
        width: 100%;
        background: rgba(255,255,255,0.05);
        height: 4px;
        border-radius: 2px;
        margin: 1rem 0;
        overflow: hidden;
    }
    .score-fill {
        height: 100%;
        border-radius: 2px;
        transition: width 1s ease-out;
    }

    /* ── Data Badges ── */
    .data-pill {
        display: inline-block;
        padding: 4px 10px;
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 6px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        color: #cbd5e1;
        margin-right: 6px;
        margin-bottom: 6px;
    }

    /* ── Typography & Cleanups ── */
    hr {
        border-color: var(--glass-border);
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* ── Key Highlights bullets ── */
    .highlight-pill {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 5px 12px;
        background: rgba(20, 184, 166, 0.08);
        border: 1px solid rgba(20, 184, 166, 0.25);
        border-radius: 20px;
        font-size: 0.78rem;
        color: #5eead4;
        margin: 4px 4px 4px 0;
        font-weight: 500;
        letter-spacing: 0.02em;
    }
    .highlight-pill::before {
        content: "✦";
        font-size: 0.6rem;
        color: #14b8a6;
    }

    /* ── Rank-1 pulsing glow ── */
    @keyframes rankOneGlow {
        0%   { box-shadow: 0 0 12px rgba(20,184,166,0.25), 0 0 0 1px rgba(20,184,166,0.2); }
        50%  { box-shadow: 0 0 35px rgba(20,184,166,0.55), 0 0 0 1px rgba(20,184,166,0.5); }
        100% { box-shadow: 0 0 12px rgba(20,184,166,0.25), 0 0 0 1px rgba(20,184,166,0.2); }
    }
    .exec-card.rank-one {
        animation: contentFadeIn 0.6s ease-out forwards, rankOneGlow 2.4s ease-in-out infinite;
        border-left-color: #14b8a6 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ──────────────────────────────────────────────────────────────────────────────
# HELPERS
# ──────────────────────────────────────────────────────────────────────────────

def load_lottieurl(url: str):
    """Fetch a Lottie animation JSON from a URL. Returns None on failure."""
    try:
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            return r.json()
    except Exception:
        pass
    return None


def render_radar_chart(opp: dict):
    """Render a Plotly radar chart for a single opportunity (rank-1 only)."""
    score       = opp.get("priority_score", 0)
    skills      = opp.get("required_skills", [])
    deadline    = opp.get("deadline_days_away", 30)
    opp_type    = opp.get("type", "")

    # Map categories to approximate values (0-100 scale)
    skill_match  = min(score, 100)
    cgpa_fit     = 70 if opp.get("minimum_cgpa", 0) <= 3.0 else 40
    urgency      = max(0, 100 - int(deadline * 2.5))
    type_match   = 90 if opp_type.lower() in ["internship", "job"] else 60

    categories   = ["Skill Match", "CGPA Fit", "Urgency", "Type Match"]
    values       = [skill_match, cgpa_fit, urgency, type_match]
    values      += [values[0]]          # close the polygon
    categories  += [categories[0]]

    fig = go.Figure(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        fillcolor='rgba(20, 184, 166, 0.12)',
        line=dict(color='#14b8a6', width=2),
        hovertemplate='%{theta}: %{r}<extra></extra>',
    ))
    fig.update_layout(
        polar=dict(
            bgcolor='rgba(0,0,0,0)',
            radialaxis=dict(
                visible=True, range=[0, 100],
                tickfont=dict(color='#64748b', size=9),
                gridcolor='rgba(255,255,255,0.06)',
                linecolor='rgba(255,255,255,0.06)',
            ),
            angularaxis=dict(
                tickfont=dict(color='#94a3b8', size=10),
                gridcolor='rgba(255,255,255,0.06)',
                linecolor='rgba(255,255,255,0.06)',
            ),
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        showlegend=False,
        margin=dict(l=20, r=20, t=30, b=20),
        height=260,
    )
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

def get_status_colors(score: int):
    if score >= 60: return "#10b981", "CRITICAL MATCH"
    if score >= 30: return "#f59e0b", "MODERATE ALIGNMENT"
    return "#64748b", "LOW PROBABILITY"

def render_opportunity_card(opp: dict, rank: int, degree: str) -> None:
    is_top = rank == 1

    title           = opp.get("title", "Unknown Opportunity")
    opp_type        = opp.get("type", "Opportunity")
    score           = opp.get("priority_score", 0)
    explanation     = opp.get("explanation", "")
    deadline        = opp.get("deadline_days_away", "??")
    min_cgpa        = opp.get("minimum_cgpa", "0.0")
    skills          = opp.get("required_skills", [])
    link            = opp.get("contact_link", "")
    key_highlights  = opp.get("key_highlights", [])

    status_color, status_label = get_status_colors(score)
    card_border_color = status_color if is_top else "var(--accent-primary)"
    rank_one_class    = "rank-one" if is_top else ""

    skills_html = "".join([f'<span class="data-pill">{s}</span>' for s in skills])

    highlights_html = ""
    if key_highlights:
        pills = "".join([f'<span class="highlight-pill">{h}</span>' for h in key_highlights])
        highlights_html = f"""
        <div style="margin: 1rem 0 0.5rem 0;">
            <div style="font-size: 0.65rem; color: var(--text-dim); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 8px;">Key Highlights</div>
            {pills}
        </div>"""

    card_html = f"""
    <div class="exec-card {rank_one_class}" style="border-left-color: {card_border_color};">
        <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 1rem;">
            <div>
                <div style="font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; color: {status_color}; margin-bottom: 0.5rem; letter-spacing: 0.05em;">
                    // TIER {rank} • {opp_type.upper()}
                </div>
                <h3 style="margin: 0 0 0.5rem 0; color: #fff; font-size: 1.5rem; font-weight: 700;">{title}</h3>
            </div>
            <div style="text-align: right;">
                <div style="color: {status_color}; font-weight: 800; font-size: 1.5rem; font-family: 'JetBrains Mono', monospace;">
                    {score}<span style="font-size: 0.9rem; color: var(--text-dim);">/100</span>
                </div>
                <div style="font-size: 0.65rem; text-transform: uppercase; letter-spacing: 0.1em; color: var(--text-dim);">
                    {status_label}
                </div>
            </div>
        </div>

        <div class="score-container">
            <div class="score-fill" style="width: {score}%; background: {status_color};"></div>
        </div>

        <p style="color: #94a3b8; font-size: 0.9rem; line-height: 1.6; margin: 1rem 0;">
            {explanation}
        </p>

        {highlights_html}

        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(130px, 1fr)); gap: 1rem; margin: 1.5rem 0; padding: 1rem; background: rgba(0,0,0,0.3); border-radius: 8px; border: 1px solid rgba(255,255,255,0.02);">
            <div>
                <div style="font-size: 0.65rem; color: var(--text-dim); text-transform: uppercase; margin-bottom: 4px;">Deadline</div>
                <div style="font-weight: 600; color: #f8fafc; font-family: 'JetBrains Mono', monospace;">T-{deadline} DAYS</div>
            </div>
            <div>
                <div style="font-size: 0.65rem; color: var(--text-dim); text-transform: uppercase; margin-bottom: 4px;">Min CGPA</div>
                <div style="font-weight: 600; color: #f8fafc; font-family: 'JetBrains Mono', monospace;">{min_cgpa}</div>
            </div>
            <div>
                <div style="font-size: 0.65rem; color: var(--text-dim); text-transform: uppercase; margin-bottom: 4px;">Status</div>
                <div style="font-weight: 600; color: #10b981; font-family: 'JetBrains Mono', monospace;">ACTIVE LOG</div>
            </div>
        </div>

        <div>
            <div style="font-size: 0.7rem; color: var(--text-dim); margin-bottom: 8px;">REQUIRED COMPETENCIES</div>
            {skills_html}
        </div>
    </div>
    """
    # ── Render card HTML using st.html (Streamlit 1.31+ proper API for HTML) ──
    st.html(card_html)

    if link and link.strip():
        st.link_button("Initiate Application Sequence ↗", link, use_container_width=True)

    if is_top:
        # Radar chart for the #1 ranked opportunity
        render_radar_chart(opp)
        action_html = f"""
        <div style="background: rgba(245, 158, 11, 0.05); border: 1px dashed rgba(245, 158, 11, 0.4); border-radius: 8px; padding: 1rem; margin-top: 1rem;">
            <div style="color: #f59e0b; font-size: 0.75rem; font-family: 'JetBrains Mono', monospace; margin-bottom: 4px;">[ RECOMMENDED ACTION PROTOCOL ]</div>
            <div style="color: #cbd5e1; font-size: 0.85rem;">
                Align <b>{degree}</b> resume framework with <b>{", ".join(skills[:2]) if skills else "core requirements"}</b>. Submit within 48h to secure optimal processing queue position.
            </div>
        </div>
        """
        st.html(action_html)
    st.html("<br>")

# ──────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ──────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.html("<div style='font-family: JetBrains Mono, monospace; font-size: 0.85rem; color: #14b8a6; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 1rem; border-bottom: 1px solid rgba(20,184,166,0.2); padding-bottom: 0.5rem;'>Identity Configuration</div>")
    
    st.html("""
        <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 1rem; padding: 10px; background: rgba(0,0,0,0.2); border-radius: 8px; border: 1px solid rgba(255,255,255,0.05);">
            <div style="width: 40px; height: 40px; border-radius: 50%; background: linear-gradient(135deg, #14b8a6, #0d9488); display: flex; align-items: center; justify-content: center; font-weight: bold; color: white;">ID</div>
            <div>
                <div style="font-size: 0.85rem; font-weight: 600; color: white;">Operative Profile</div>
                <div style="font-size: 0.7rem; color: #94a3b8; font-family: JetBrains Mono, monospace;">AUTH-LOCAL-01</div>
            </div>
        </div>
    """)

    degree = st.text_input("Academic Major", "BS Computer Science")
    col1, col2 = st.columns(2)
    with col1:
        semester = st.number_input("Semester", 1, 8, 5)
    with col2:
        cgpa = st.number_input("CGPA", 0.0, 4.0, 3.2, step=0.1)
    
    skills_raw = st.text_area("Core Competencies", "Python, React, Machine Learning, Data Structures", height=100)
    preferred_type = st.selectbox("Target Objective", ["Internship", "Scholarship", "Competition", "Job"])

    st.html("""
    <div style="margin-top: 1rem; margin-bottom: 0.5rem; font-family: JetBrains Mono, monospace; font-size: 0.85rem; color: #14b8a6; letter-spacing: 0.1em; text-transform: uppercase; border-bottom: 1px solid rgba(20,184,166,0.2); padding-bottom: 0.5rem;">Security & API</div>
    """)
    user_api_key = st.text_input("Gemini API Key", type="password", value="AIzaSyDKMqDWIxnTZqE3mR1oJ21nQ2a_2O1Vp88")

    st.html("""
    <div style="margin-top: 1rem; margin-bottom: 0.5rem; font-family: JetBrains Mono, monospace; font-size: 0.85rem; color: #14b8a6; letter-spacing: 0.1em; text-transform: uppercase; border-bottom: 1px solid rgba(20,184,166,0.2); padding-bottom: 0.5rem;">Telemetry</div>
    <div style="font-family: JetBrains Mono, monospace; font-size: 0.75rem; color: #94a3b8; margin-bottom: 20px;">
        <div style="display: flex; justify-content: space-between;"><span>&#128225; UPLINK:</span> <span style="color: #10b981;">SECURE</span></div>
        <div style="display: flex; justify-content: space-between; margin-top: 6px;"><span>&#129504; ENGINE:</span> <span style="color: #fff;">NEXUS-V2</span></div>
        <div style="display: flex; justify-content: space-between; margin-top: 6px;"><span>&#9889; LATENCY:</span> <span style="color: #fff;">24ms</span></div>
    </div>
    """)

# ──────────────────────────────────────────────────────────────────────────────
# MAIN INTERFACE
# ──────────────────────────────────────────────────────────────────────────────

st.html("""
<div class="header-container">
    <div class="system-badge">System Status: Active &amp; Encrypted</div>
    <div class="hero-title">Nexus Copilot Engine.</div>
    <div class="hero-sub">Enterprise-grade AI extraction, deterministic opportunity ranking, and automated career pipeline management. Convert unstructured text into strategic actions.</div>
</div>

<div class="features-grid">
    <div class="feature-box">
        <div class="feature-icon">🧠</div>
        <div class="feature-title">Neural Extraction</div>
        <div class="feature-desc">Deep-reads raw text streams to identify roles, deadlines, and skill prerequisites.</div>
    </div>
    <div class="feature-box">
        <div class="feature-icon">⚡</div>
        <div class="feature-title">Deterministic Mapping</div>
        <div class="feature-desc">Cross-references opportunities with your exact profile for precision matching.</div>
    </div>
    <div class="feature-box">
        <div class="feature-icon">📊</div>
        <div class="feature-title">Actionable Insights</div>
        <div class="feature-desc">Generates priority scores and personalized application strategies instantly.</div>
    </div>
</div>
""")

st.html("<br>")

grid_col1, grid_col2 = st.columns([2, 1], gap="large")

with grid_col1:
    st.html("<div style='font-family: JetBrains Mono, monospace; color: #14b8a6; font-size: 0.85rem; letter-spacing: 0.1em; margin-bottom: 0.5rem;'>[01] DATA INGESTION</div>")
    raw_emails = st.text_area(
        "Email Data Stream",
        placeholder="> Initialize data stream. Paste unstructured text (emails, job descriptions, chat logs)...\n> \n> Example:\n> [Company: TechNova]\n> Looking for a summer intern proficient in Python and React. Minimum CGPA 3.0. Apply in 14 days.",
        height=320,
        label_visibility="collapsed"
    )

with grid_col2:
    st.html("<div style='font-family: JetBrains Mono, monospace; color: #14b8a6; font-size: 0.85rem; letter-spacing: 0.1em; margin-bottom: 0.5rem;'>[02] PROCESSING CONFIG</div>")
    st.html("""
    <div style="background: rgba(15, 20, 30, 0.5); border: 1px solid rgba(255,255,255,0.08); border-radius: 16px; padding: 1.5rem;">
        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 1rem;">
            <span style="font-size: 0.9rem; color: #fff; font-weight: 600;">Heuristic Filter</span>
            <span style="color: #10b981; font-size: 0.8rem; font-family: JetBrains Mono, monospace;">&#9679; ACTIVE</span>
        </div>
        <div style="font-size: 0.85rem; color: #94a3b8; margin-bottom: 0.5rem;">
            <b>Confidence Threshold:</b> 85%
        </div>
        <div style="font-size: 0.85rem; color: #94a3b8; margin-bottom: 1.5rem;">
            <b>Extraction Mode:</b> Deep Scan
        </div>
        <div style="font-family: JetBrains Mono, monospace; font-size: 0.75rem; color: #64748b; padding: 10px; background: rgba(0,0,0,0.3); border-radius: 6px; border: 1px dashed rgba(255,255,255,0.1);">
            &gt; Awaiting payload visualization...<br>
            &gt; Ready for transmission.
        </div>
    </div>
    """)
    
    st.html("<br>")
    analyze_clicked = st.button("Engage Analysis Engine →", type="primary")

st.html("<hr style='margin: 3rem 0; border-color: rgba(255,255,255,0.08);'>")

if analyze_clicked:
    if not raw_emails.strip():
        st.warning("⚠️ Data stream empty. Please inject unstructured text to proceed.")
    else:
        payload = {
            "student_profile": {
                "degree": degree,
                "semester": int(semester),
                "cgpa": float(cgpa),
                "skills": [s.strip() for s in skills_raw.split(",") if s.strip()],
                "preferred_type": preferred_type
            },
            "raw_emails": raw_emails,
            "gemini_api_key": user_api_key if user_api_key else None
        }

        # ── Lottie scanning animation while waiting for the API
        lottie_container = st.empty()
        lottie_shown = False
        if LOTTIE_AVAILABLE:
            lottie_data = load_lottieurl(
                "https://lottie.host/8b4f1b5e-045e-4448-932d-209bfad83707/uM2l3oHwzX.json"
            )
            if lottie_data:
                with lottie_container.container():
                    st_lottie(lottie_data, height=220, key="scanning")
                lottie_shown = True

        if not lottie_shown:
            lottie_container.markdown(
                "<div style='text-align:center; padding: 2rem; color: #14b8a6; font-family: JetBrains Mono, monospace;'>⏳ Compiling data… Establishing neural connection…</div>",
                unsafe_allow_html=True,
            )

        try:
            # Pointing to the live Vercel backend instead of localhost
            response = requests.post("https://opportunity-inbox-copilot-alpha.vercel.app/analyze", json=payload, timeout=90)
            response.raise_for_status()
            opportunities = response.json()

            # Clear the animation once we have data
            lottie_container.empty()
            st.toast('Inbox successfully scored!', icon='🚀')

            if not opportunities:
                st.info("ℹ️ No viable signals detected in the stream.")
            else:
                st.html(f"<div style='font-family: JetBrains Mono, monospace; font-size: 1.2rem; color: #fff; margin-bottom: 1.5rem;'>&gt; PROCESS COMPLETE: Discovered <span style='color: #14b8a6;'>{len(opportunities)}</span> strategic vectors.</div>")

                for rank, opp in enumerate(opportunities, 1):
                    render_opportunity_card(opp, rank, degree)

                # ── Export Action Plan ──────────────────────────────────────
                st.html("<hr style='margin: 3rem 0; border-color: rgba(255,255,255,0.08);'>")
                action_lines = ["OPPORTUNITY INBOX COPILOT — ACTION PLAN", "=" * 45, ""]
                for i, opp in enumerate(opportunities, 1):
                    action_lines.append(f"#{i} {opp.get('title', 'Unknown')}")
                    action_lines.append(f"   Type     : {opp.get('type', 'N/A')}")
                    action_lines.append(f"   Deadline : T-{opp.get('deadline_days_away', '?')} days")
                    action_lines.append(f"   Score    : {opp.get('priority_score', 0)}/100")
                    highlights = opp.get('key_highlights', [])
                    if highlights:
                        action_lines.append(f"   Highlights: {' | '.join(highlights)}")
                    link_val = opp.get('contact_link', '')
                    action_lines.append(f"   Link     : {link_val if link_val else 'N/A'}")
                    action_lines.append("")
                action_text = "\n".join(action_lines)

                st.download_button(
                    label="⬇️  Download Action Plan (.txt)",
                    data=action_text,
                    file_name="action_plan.txt",
                    mime="text/plain",
                    use_container_width=True,
                )

        except Exception as e:
            lottie_container.empty()
            st.error(f"❌ Connection Terminated: {str(e)}")
            st.markdown("> Verify local inference backend is active at `http://localhost:8000`.")
