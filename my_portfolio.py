import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Ram Maravi | Data Scientist",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── DATA — Sirf yahan edit karo ───────────────────────────────────────────────
NAME        = "Ram Maravi"
TITLE       = "Data Scientist & ML Engineer"
LOCATION    = "Mumbai, India"
EMAIL       = "ramstar841@gmail.com"
GITHUB      = "https://github.com/RPMaravi12"
LINKEDIN    = "https://linkedin.com/in/ram1997"
BIO         = """
Mujhe data mein chupi stories dhundhna pasand hai. 3+ saalon se machine learning,
deep learning aur data visualization ke saath kaam kar raha hoon. Python mera
sabse purana dost hai, aur models deploy karna meri specialty.
"""

SKILLS = [
    {"name": "Python",          "level": 95, "category": "Languages"},
    {"name": "TensorFlow",      "level": 88, "category": "ML/DL"},
    {"name": "PyTorch",         "level": 82, "category": "ML/DL"},
    {"name": "Scikit-learn",    "level": 92, "category": "ML/DL"},
    {"name": "Pandas / NumPy",  "level": 95, "category": "Data"},
    {"name": "SQL",             "level": 85, "category": "Data"},
    {"name": "Plotly / Seaborn","level": 88, "category": "Visualization"},
    {"name": "Power BI",        "level": 75, "category": "Visualization"},
    {"name": "Docker",          "level": 70, "category": "MLOps"},
    {"name": "MLflow",          "level": 72, "category": "MLOps"},
    {"name": "AWS SageMaker",   "level": 65, "category": "MLOps"},
    {"name": "Streamlit",       "level": 90, "category": "MLOps"},
]

PROJECTS = [
    {
        "emoji": "🏥",
        "banner": "linear-gradient(135deg, #0d1117, #1a2744)",
        "name": "Disease Prediction System",
        "desc": "Patient data se disease predict karne wala ML model — 94% accuracy ke saath. XGBoost + SHAP explainability.",
        "tags": [("Python", "#FFD43B", "rgba(255,212,59,0.12)"),
                 ("XGBoost", "#3BCEAC", "rgba(59,206,172,0.12)"),
                 ("SHAP", "#C9A227", "rgba(201,162,39,0.12)")],
        "accuracy": "94%",
        "github": "https://github.com/aryan/disease-pred",
        "demo": "https://disease-pred.streamlit.app",
    },
    {
        "emoji": "📈",
        "banner": "linear-gradient(135deg, #0d1117, #1a3320)",
        "name": "Stock Price Forecasting",
        "desc": "LSTM neural network se stock prices predict karna. Real-time data fetch + interactive Plotly charts.",
        "tags": [("LSTM", "#A78BFA", "rgba(167,139,250,0.12)"),
                 ("Plotly", "#636EFA", "rgba(99,110,250,0.12)"),
                 ("yfinance", "#3BCEAC", "rgba(59,206,172,0.12)")],
        "accuracy": "87%",
        "github": "https://github.com/aryan/stock-lstm",
        "demo": "",
    },
    {
        "emoji": "💬",
        "banner": "linear-gradient(135deg, #0d1117, #2d1a44)",
        "name": "Sentiment Analysis API",
        "desc": "Hindi + English social media text ka sentiment analyze karne wala BERT model. FastAPI se deployed.",
        "tags": [("BERT", "#C9A227", "rgba(201,162,39,0.12)"),
                 ("FastAPI", "#3BCEAC", "rgba(59,206,172,0.12)"),
                 ("HuggingFace", "#FFD43B", "rgba(255,212,59,0.12)")],
        "accuracy": "91%",
        "github": "https://github.com/aryan/sentiment-api",
        "demo": "https://sentiment.aryan.dev",
    },
    {
        "emoji": "🖼️",
        "banner": "linear-gradient(135deg, #0d1117, #2d1010)",
        "name": "Image Classification CNN",
        "desc": "Custom CNN architecture jo 10 categories mein images classify karta hai. 50k+ images pe trained.",
        "tags": [("PyTorch", "#EE4C2C", "rgba(238,76,44,0.12)"),
                 ("CNN", "#A78BFA", "rgba(167,139,250,0.12)"),
                 ("OpenCV", "#3BCEAC", "rgba(59,206,172,0.12)")],
        "accuracy": "96%",
        "github": "https://github.com/aryan/image-cnn",
        "demo": "",
    },
]

EXPERIENCE = [
    {
        "role": "Senior Data Scientist",
        "company": "TechCorp India",
        "period": "2023 – Present",
        "desc": "ML pipelines build kiye, 3 production models deploy kiye jisse 40% cost reduction hua.",
        "color": "#C9A227",
    },
    {
        "role": "Data Analyst",
        "company": "Analytics Hub",
        "period": "2021 – 2023",
        "desc": "Power BI dashboards banaye, SQL queries optimize kiye, A/B testing handle kiya.",
        "color": "#3BCEAC",
    },
    {
        "role": "ML Intern",
        "company": "StartupXYZ",
        "period": "2020 – 2021",
        "desc": "NLP models explore kiye, data cleaning pipelines banaye, research papers implement kiye.",
        "color": "#A78BFA",
    },
]

# ─── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Cormorant+Garamond:wght@600;700&family=DM+Sans:wght@300;400;500;600&display=swap');

:root {
    --bg:      #080B10;
    --surface: #0D1117;
    --surface2:#131920;
    --border:  rgba(201,162,39,0.15);
    --gold:    #C9A227;
    --gold2:   #E8C84A;
    --teal:    #3BCEAC;
    --purple:  #A78BFA;
    --text:    #E8E8F0;
    --muted:   #6B7280;
    --font-display: 'Cormorant Garamond', serif;
    --font-body:    'DM Sans', sans-serif;
    --font-mono:    'DM Mono', monospace;
}

html, body, [class*="css"] {
    font-family: var(--font-body);
    background-color: var(--bg) !important;
    color: var(--text);
}
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0 !important; max-width: 100% !important; }
section[data-testid="stSidebar"] { display: none; }
div[data-testid="stDecoration"] { display: none; }

/* NAV */
.navbar {
    position: sticky; top: 0; z-index: 999;
    background: rgba(8,11,16,0.95);
    backdrop-filter: blur(20px);
    border-bottom: 1px solid var(--border);
    padding: 1.1rem 5rem;
    display: flex; justify-content: space-between; align-items: center;
}
.nav-logo {
    font-family: var(--font-display);
    font-size: 1.6rem; font-weight: 700; color: var(--gold);
    letter-spacing: 0.02em;
}
.nav-links { display: flex; gap: 2.5rem; }
.nav-links a {
    color: var(--muted); text-decoration: none;
    font-size: 0.82rem; font-weight: 500;
    text-transform: uppercase; letter-spacing: 0.1em;
    transition: color 0.2s;
}
.nav-links a:hover { color: var(--gold); }

/* HERO */
.hero {
    min-height: 94vh;
    padding: 7rem 5rem 5rem;
    display: flex; flex-direction: column; justify-content: center;
    background:
        radial-gradient(ellipse at 75% 30%, rgba(201,162,39,0.08) 0%, transparent 55%),
        radial-gradient(ellipse at 15% 70%, rgba(59,206,172,0.06) 0%, transparent 55%),
        var(--bg);
    position: relative; overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute; inset: 0;
    background-image: radial-gradient(rgba(201,162,39,0.06) 1px, transparent 1px);
    background-size: 40px 40px;
    pointer-events: none;
}
.hero-eyebrow {
    font-family: var(--font-mono);
    font-size: 0.78rem; color: var(--teal);
    letter-spacing: 0.15em; text-transform: uppercase;
    margin-bottom: 1.2rem;
}
.hero-eyebrow::before { content: '> '; color: var(--gold); }
.hero-name {
    font-family: var(--font-display);
    font-size: clamp(4rem, 9vw, 7rem);
    font-weight: 700; line-height: 0.95;
    letter-spacing: -0.01em;
    color: var(--text); margin-bottom: 0.4rem;
}
.hero-name .gold { color: var(--gold); }
.hero-role {
    font-family: var(--font-mono);
    font-size: 1rem; color: var(--muted);
    margin: 1.2rem 0 1.8rem;
    border-left: 2px solid var(--gold);
    padding-left: 1rem;
}
.hero-desc {
    font-size: 1.05rem; color: var(--muted);
    max-width: 520px; line-height: 1.9;
    margin-bottom: 3rem;
    font-weight: 300;
}
.hero-btns { display: flex; gap: 1rem; flex-wrap: wrap; }
.btn-gold {
    background: var(--gold); color: #080B10;
    border: none; padding: 13px 30px;
    border-radius: 4px; font-family: var(--font-body);
    font-weight: 600; font-size: 0.9rem; cursor: pointer;
    transition: all 0.2s; text-decoration: none; display: inline-block;
    letter-spacing: 0.05em; text-transform: uppercase;
}
.btn-gold:hover { background: var(--gold2); transform: translateY(-1px); }
.btn-ghost {
    background: transparent; color: var(--gold);
    border: 1px solid rgba(201,162,39,0.4);
    padding: 13px 30px; border-radius: 4px;
    font-family: var(--font-body); font-weight: 500;
    font-size: 0.9rem; cursor: pointer; transition: all 0.2s;
    text-decoration: none; display: inline-block;
    letter-spacing: 0.05em; text-transform: uppercase;
}
.btn-ghost:hover { border-color: var(--gold); background: rgba(201,162,39,0.06); }

/* SECTION */
.section { padding: 5.5rem 5rem; }
.section-alt { background: var(--surface); }
.section-label {
    font-family: var(--font-mono); font-size: 0.72rem;
    color: var(--gold); letter-spacing: 0.18em;
    text-transform: uppercase; margin-bottom: 0.6rem;
    display: flex; align-items: center; gap: 8px;
}
.section-label::after {
    content: ''; flex: 1; max-width: 60px;
    height: 1px; background: var(--gold); opacity: 0.4;
}
.section-title {
    font-family: var(--font-display);
    font-size: clamp(2.2rem, 4vw, 3.2rem);
    font-weight: 700; margin-bottom: 0.8rem;
    letter-spacing: -0.01em; line-height: 1.1;
}
.section-sub {
    color: var(--muted); max-width: 480px;
    margin-bottom: 3rem; font-weight: 300; line-height: 1.8;
}

/* STATS */
.stats-row { display: flex; gap: 1px; margin: 3rem 0; flex-wrap: wrap; }
.stat-item {
    background: var(--surface2); flex: 1; min-width: 130px;
    padding: 1.8rem 1.5rem; text-align: center;
    border: 1px solid var(--border);
}
.stat-item:first-child { border-radius: 8px 0 0 8px; }
.stat-item:last-child  { border-radius: 0 8px 8px 0; }
.stat-num {
    font-family: var(--font-display);
    font-size: 2.8rem; font-weight: 700;
    color: var(--gold); line-height: 1;
}
.stat-lbl { font-size: 0.75rem; color: var(--muted); margin-top: 6px; font-weight: 400; letter-spacing: 0.05em; }

/* SKILL ROW */
.skill-row {
    display: flex; align-items: center; gap: 1rem;
    padding: 0.8rem 0; border-bottom: 1px solid rgba(255,255,255,0.04);
}
.skill-row:last-child { border-bottom: none; }
.skill-row-name { font-size: 0.9rem; font-weight: 500; min-width: 140px; color: var(--text); }
.skill-row-bar { flex: 1; height: 2px; background: rgba(255,255,255,0.06); border-radius: 1px; }
.skill-row-fill { height: 2px; border-radius: 1px; background: linear-gradient(90deg, var(--gold), var(--teal)); }
.skill-row-pct { font-family: var(--font-mono); font-size: 0.78rem; color: var(--muted); min-width: 36px; text-align: right; }
.skill-cat-label {
    font-family: var(--font-mono); font-size: 0.68rem;
    color: var(--teal); text-transform: uppercase;
    letter-spacing: 0.12em; margin: 1.5rem 0 0.5rem;
}

/* PROJECT CARDS */
.proj-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px,1fr)); gap: 1px; }
.proj-card {
    background: var(--surface2); border: 1px solid var(--border);
    transition: border-color 0.25s, transform 0.25s;
    overflow: hidden;
}
.proj-card:hover { border-color: rgba(201,162,39,0.5); transform: translateY(-4px); }
.proj-banner {
    height: 130px; display: flex;
    align-items: center; justify-content: center;
    font-size: 3rem; position: relative;
}
.proj-accuracy {
    position: absolute; top: 12px; right: 12px;
    font-family: var(--font-mono); font-size: 0.72rem;
    background: rgba(201,162,39,0.15); color: var(--gold);
    border: 1px solid rgba(201,162,39,0.3);
    padding: 3px 10px; border-radius: 100px;
}
.proj-body { padding: 1.4rem; }
.proj-tags { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 0.75rem; }
.ptag {
    font-size: 0.67rem; font-weight: 600; padding: 3px 9px;
    border-radius: 3px; text-transform: uppercase; letter-spacing: 0.06em;
}
.proj-name {
    font-family: var(--font-display); font-size: 1.25rem;
    font-weight: 700; margin-bottom: 0.5rem; color: var(--text);
}
.proj-desc { font-size: 0.86rem; color: var(--muted); line-height: 1.7; margin-bottom: 1.2rem; font-weight: 300; }
.proj-links { display: flex; gap: 1.2rem; }
.proj-link {
    font-family: var(--font-mono); font-size: 0.78rem;
    color: var(--teal); text-decoration: none; font-weight: 500;
    transition: color 0.2s;
}
.proj-link:hover { color: var(--gold); }

/* EXPERIENCE */
.exp-item {
    display: grid; grid-template-columns: 180px 1fr;
    gap: 2rem; padding: 2rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.05);
}
.exp-item:last-child { border-bottom: none; }
.exp-period { font-family: var(--font-mono); font-size: 0.78rem; color: var(--muted); padding-top: 4px; }
.exp-role { font-family: var(--font-display); font-size: 1.3rem; font-weight: 700; margin-bottom: 2px; }
.exp-company { font-size: 0.85rem; margin-bottom: 0.6rem; font-weight: 500; }
.exp-desc { font-size: 0.88rem; color: var(--muted); line-height: 1.7; font-weight: 300; }

/* CONTACT */
.contact-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 4rem; align-items: start; }
.contact-info-item {
    display: flex; align-items: center; gap: 1rem;
    padding: 1rem 0; border-bottom: 1px solid rgba(255,255,255,0.05);
    font-size: 0.9rem;
}
.contact-info-icon { color: var(--gold); font-size: 1rem; min-width: 20px; }
.contact-info-val { color: var(--muted); }

/* Streamlit form overrides */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: var(--surface2) !important;
    border: 1px solid rgba(201,162,39,0.2) !important;
    border-radius: 4px !important;
    color: var(--text) !important;
    font-family: var(--font-body) !important;
    font-size: 0.95rem !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: var(--gold) !important;
    box-shadow: 0 0 0 1px rgba(201,162,39,0.3) !important;
}
label[data-testid="stWidgetLabel"] p {
    font-size: 0.78rem !important;
    font-weight: 500 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    color: var(--muted) !important;
}
.stButton > button {
    background: var(--gold) !important;
    color: #080B10 !important; border: none !important;
    padding: 0.7rem 2rem !important; border-radius: 4px !important;
    font-family: var(--font-body) !important;
    font-weight: 600 !important; font-size: 0.88rem !important;
    letter-spacing: 0.08em !important; text-transform: uppercase !important;
    width: 100% !important;
}
.stButton > button:hover { background: var(--gold2) !important; }

/* FOOTER */
.footer {
    text-align: center; padding: 2.5rem 4rem;
    color: var(--muted); font-size: 0.8rem;
    border-top: 1px solid var(--border);
    font-family: var(--font-mono);
    letter-spacing: 0.05em;
}
.footer span { color: var(--gold); }
</style>
""", unsafe_allow_html=True)

# ─── NAV ───────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="navbar">
  <div class="nav-logo">{NAME.split()[0][0]}{NAME.split()[1][0]}.</div>
  <div class="nav-links">
    <a href="#about">About</a>
    <a href="#skills">Skills</a>
    <a href="#projects">Projects</a>
    <a href="#experience">Experience</a>
    <a href="#contact">Contact</a>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── HERO ──────────────────────────────────────────────────────────────────────
first, last = NAME.split()[0], NAME.split()[1]
st.markdown(f"""
<div class="hero" id="hero">
  <div class="hero-eyebrow">Data Scientist · ML Engineer · {LOCATION}</div>
  <h1 class="hero-name">{first}<br><span class="gold">{last}.</span></h1>
  <div class="hero-role">{TITLE}</div>
  <p class="hero-desc">{BIO.strip()}</p>
  <div class="hero-btns">
    <a href="#projects" class="btn-gold">Kaam Dekho</a>
    <a href="#contact" class="btn-ghost">Baat Karte Hain →</a>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── RESUME DOWNLOAD — Portfolio bhi saath mein khulega ────────────────────────
PORTFOLIO_URL = "https://yourportfolio.streamlit.app"  # ← Apna deployed URL yahan daalo

import os
resume_path = "resume.pdf"

if os.path.exists(resume_path):
    with open(resume_path, "rb") as f:
        resume_bytes = f.read()

    col_dl, col_gap = st.columns([1, 3])
    with col_dl:
        clicked = st.download_button(
            label="📄 Resume Download Karo",
            data=resume_bytes,
            file_name=f"{NAME.replace(' ', '_')}_Resume.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
        if clicked:
            st.markdown(f"""
            <div style="background:rgba(201,162,39,0.1);border:1px solid rgba(201,162,39,0.3);
                        border-radius:8px;padding:1rem;margin-top:0.5rem;text-align:center;">
              <p style="color:#C9A227;font-size:0.85rem;margin:0 0 8px;font-weight:500;">
                ✅ Resume download ho gaya!
              </p>
              <a href="{PORTFOLIO_URL}" target="_blank"
                 style="color:#3BCEAC;font-size:0.82rem;font-family:'DM Mono',monospace;">
                🔗 Portfolio bhi dekho →
              </a>
            </div>
            """, unsafe_allow_html=True)
            # Naye tab mein portfolio auto-open
            st.markdown(f"""
            <script>window.open("{PORTFOLIO_URL}", "_blank");</script>
            """, unsafe_allow_html=True)
else:
    # resume.pdf nahi mili — Google Drive fallback
    st.markdown(f"""
    <div style="padding:0 5rem 1rem;">
      <a href="https://drive.google.com/your-resume-link"
         target="_blank"
         onclick="window.open('{PORTFOLIO_URL}', '_blank')"
         style="background:#C9A227;color:#080B10;padding:13px 28px;
                border-radius:4px;font-weight:600;font-size:0.88rem;
                text-decoration:none;letter-spacing:0.06em;text-transform:uppercase;
                display:inline-block;">
        📄 Resume Dekho
      </a>
      <span style="color:#6B7280;font-size:0.78rem;margin-left:1rem;">
        ⚠️ resume.pdf same folder mein rakho for direct download
      </span>
    </div>
    """, unsafe_allow_html=True)

# ─── ABOUT ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="section" id="about">', unsafe_allow_html=True)
col1, col2 = st.columns([1.4, 1], gap="large")

with col1:
    st.markdown("""
    <div class="section-label">About</div>
    <h2 class="section-title">Data se kahaniyan,<br>models se magic.</h2>
    <p style="color:#6B7280;line-height:1.9;font-weight:300;max-width:500px;">
    Main raw data ko actionable insights mein convert karta hoon. Mere paas
    end-to-end ML pipeline ka experience hai — data collection se leke
    production deployment tak. Kaggle competitions, open source contributions,
    aur research papers implement karna meri hobby hai.
    </p>
    <div class="stats-row">
      <div class="stat-item"><div class="stat-num">3+</div><div class="stat-lbl">Years in ML</div></div>
      <div class="stat-item"><div class="stat-num">15+</div><div class="stat-lbl">Models Deployed</div></div>
      <div class="stat-item"><div class="stat-num">8</div><div class="stat-lbl">Kaggle Medals</div></div>
      <div class="stat-item"><div class="stat-num">Top 5%</div><div class="stat-lbl">Kaggle Rank</div></div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    # Live Plotly radar chart — skills overview
    categories = ["Python", "ML/DL", "Data Viz", "MLOps", "Statistics", "NLP"]
    values     = [95, 88, 87, 72, 85, 82]
    fig = go.Figure(go.Scatterpolar(
        r=values + [values[0]],
        theta=categories + [categories[0]],
        fill='toself',
        fillcolor='rgba(201,162,39,0.1)',
        line=dict(color='#C9A227', width=2),
        marker=dict(color='#C9A227', size=6),
    ))
    fig.update_layout(
        polar=dict(
            bgcolor='rgba(0,0,0,0)',
            radialaxis=dict(visible=True, range=[0,100], gridcolor='rgba(255,255,255,0.07)', tickfont=dict(color='#6B7280', size=9)),
            angularaxis=dict(gridcolor='rgba(255,255,255,0.07)', tickfont=dict(color='#E8E8F0', size=11)),
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(t=30, b=30, l=40, r=40),
        height=320,
        showlegend=False,
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

st.markdown('</div>', unsafe_allow_html=True)

# ─── SKILLS ────────────────────────────────────────────────────────────────────
st.markdown('<div class="section section-alt" id="skills">', unsafe_allow_html=True)
st.markdown('<div class="section-label">Skills</div>', unsafe_allow_html=True)
st.markdown('<h2 class="section-title">Tech Arsenal</h2>', unsafe_allow_html=True)

# Group skills by category
from collections import defaultdict
grouped = defaultdict(list)
for s in SKILLS:
    grouped[s["category"]].append(s)

col1, col2 = st.columns(2, gap="large")
cats = list(grouped.keys())
half = len(cats) // 2

for i, cat in enumerate(cats):
    col = col1 if i < half + len(cats) % 2 else col2
    with col:
        st.markdown(f'<div class="skill-cat-label">{cat}</div>', unsafe_allow_html=True)
        for s in grouped[cat]:
            st.markdown(f"""
            <div class="skill-row">
              <div class="skill-row-name">{s['name']}</div>
              <div class="skill-row-bar">
                <div class="skill-row-fill" style="width:{s['level']}%"></div>
              </div>
              <div class="skill-row-pct">{s['level']}%</div>
            </div>""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ─── PROJECTS ──────────────────────────────────────────────────────────────────
st.markdown('<div class="section" id="projects">', unsafe_allow_html=True)
st.markdown('<div class="section-label">Projects</div>', unsafe_allow_html=True)
st.markdown('<h2 class="section-title">Selected Work</h2>', unsafe_allow_html=True)
st.markdown('<p class="section-sub">Kuch projects jo mujhe sabse zyada proud feel karate hain.</p>', unsafe_allow_html=True)

proj_html = '<div class="proj-grid">'
for p in PROJECTS:
    tags_html = ''.join(
        f'<span class="ptag" style="color:{c};background:{bg};">{t}</span>'
        for t, c, bg in p["tags"]
    )
    demo_link = f'<a href="{p["demo"]}" class="proj-link" target="_blank" rel="noopener noreferrer">↗ Live Demo</a>' if p.get("demo") else ""
    git_link  = f'<a href="{p["github"]}" class="proj-link" target="_blank" rel="noopener noreferrer">⟨/⟩ GitHub</a>'  if p.get("github") else ""
    proj_html += f"""
    <div class="proj-card">
      <div class="proj-banner" style="background:{p['banner']};">
        {p['emoji']}
        <div class="proj-accuracy">ACC {p['accuracy']}</div>
      </div>
      <div class="proj-body">
        <div class="proj-tags">{tags_html}</div>
        <div class="proj-name">{p['name']}</div>
        <p class="proj-desc">{p['desc']}</p>
        <div class="proj-links">{demo_link}{git_link}</div>
      </div>
    </div>"""
proj_html += '</div>'
st.markdown(proj_html, unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ─── EXPERIENCE ────────────────────────────────────────────────────────────────
st.markdown('<div class="section section-alt" id="experience">', unsafe_allow_html=True)
st.markdown('<div class="section-label">Experience</div>', unsafe_allow_html=True)
st.markdown('<h2 class="section-title">Career Journey</h2>', unsafe_allow_html=True)

for e in EXPERIENCE:
    st.markdown(f"""
    <div class="exp-item">
      <div class="exp-period">{e['period']}</div>
      <div>
        <div class="exp-role" style="color:{e['color']};">{e['role']}</div>
        <div class="exp-company" style="color:{e['color']};opacity:0.7;">{e['company']}</div>
        <div class="exp-desc">{e['desc']}</div>
      </div>
    </div>""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ─── CONTACT ───────────────────────────────────────────────────────────────────
st.markdown('<div class="section" id="contact">', unsafe_allow_html=True)
st.markdown('<div class="section-label" style="justify-content:center;">Contact</div>', unsafe_allow_html=True)
st.markdown('<h2 class="section-title" style="text-align:center;">Kaam karte hain saath.</h2>', unsafe_allow_html=True)
st.markdown('<p style="color:#6B7280;text-align:center;margin-bottom:3rem;font-weight:300;">Collaboration, freelance, ya sirf ek chai pe baat — sab welcome hai.</p>', unsafe_allow_html=True)

left, right = st.columns(2, gap="large")

with left:
    st.markdown(f"""
    <div class="contact-info-item"><span class="contact-info-icon">✉</span><span class="contact-info-val">{EMAIL}</span></div>
    <div class="contact-info-item"><span class="contact-info-icon">📍</span><span class="contact-info-val">{LOCATION}</span></div>
    <div class="contact-info-item"><span class="contact-info-icon">⟨/⟩</span><a href="{GITHUB}" target="_blank" class="proj-link">GitHub Profile</a></div>
    <div class="contact-info-item"><span class="contact-info-icon">in</span><a href="{LINKEDIN}" target="_blank" class="proj-link">LinkedIn Profile</a></div>
    """, unsafe_allow_html=True)

with right:
    with st.form("contact_form"):
        naam    = st.text_input("Naam")
        email   = st.text_input("Email")
        message = st.text_area("Message", height=120)
        sent    = st.form_submit_button("Message Bhejo")
        if sent:
            if naam and email and message:
                st.success(f"Shukriya {naam}! 🎉 Jald hi reply karunga.")
            else:
                st.error("Saare fields bharo!")

st.markdown('</div>', unsafe_allow_html=True)

# ─── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="footer">
  <span>{NAME}</span> · {LOCATION} · Built with Python & Streamlit 🐍
</div>
""", unsafe_allow_html=True)
