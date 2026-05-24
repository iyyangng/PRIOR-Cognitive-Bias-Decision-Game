# app.py — PRIOR  ← RUN THIS FILE
# streamlit run app.py
# Requirements: pip install streamlit plotly rich

import streamlit as st

from scenarios import get_all_scenarios, BIAS_TYPES
from player import Player
from game_engine import GameEngine
from achievements import ACHIEVEMENTS, AchievementTracker
from virtual_players import VIRTUAL_PLAYERS, get_taunts, get_simple_votes, get_expert_votes
from events import check_events
from report import save_report, BIAS_ADVICE, ENDINGS
from toolkit import TOOLKIT_CONTENT, save_toolkit

st.set_page_config(page_title="PRIOR", page_icon="♦", layout="centered")

# ── CSS ────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,600;1,400&family=JetBrains+Mono:wght@400;500&family=Inter:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    color: #f0e6e0;
    background: #080004;
}

.stApp {
    background:
        repeating-linear-gradient(
            45deg,
            transparent,
            transparent 28px,
            rgba(180,10,40,0.025) 28px,
            rgba(180,10,40,0.025) 29px
        ),
        repeating-linear-gradient(
            -45deg,
            transparent,
            transparent 28px,
            rgba(180,10,40,0.025) 28px,
            rgba(180,10,40,0.025) 29px
        ),
        radial-gradient(ellipse 70% 40% at 50% 0%, rgba(180,10,40,0.15) 0%, transparent 70%),
        #080004;
}

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 1rem; padding-bottom: 3rem; max-width: 660px; }

/* ── Typography ── */
h1 {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: 3.6rem !important; font-weight: 600 !important;
    color: #f0e6e0 !important; letter-spacing: 0.25em;
    text-align: center; line-height: 1;
}
h2 {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: 1.6rem !important; font-weight: 600 !important;
    color: #f0e6e0 !important; letter-spacing: 0.05em;
}
h3 {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.65rem !important; font-weight: 400 !important;
    color: rgba(201,162,39,0.7) !important;
    letter-spacing: 0.18em; text-transform: uppercase;
}

/* ── Gold divider line ── */
.gold-line {
    height: 1px;
    background: linear-gradient(90deg, transparent, #c9a227, transparent);
    margin: 1.5rem 0;
    opacity: 0.5;
}
.gold-line-full { opacity: 0.8; }

/* ── Cards / panels ── */
.panel {
    background: rgba(10,2,8,0.8);
    border: 1px solid rgba(201,162,39,0.15);
    border-radius: 2px;
    padding: 1.5rem;
    margin: 0.75rem 0;
    position: relative;
}
.panel::before {
    content: '♦';
    position: absolute; top: -8px; left: 50%; transform: translateX(-50%);
    color: #c9a227; font-size: 0.7rem; background: #080004;
    padding: 0 6px;
}
.panel-plain {
    background: rgba(10,2,8,0.6);
    border: 1px solid rgba(255,255,255,0.05);
    border-radius: 2px;
    padding: 1.25rem 1.5rem;
    margin: 0.6rem 0;
}
.panel-red {
    background: rgba(200,0,40,0.06);
    border: 1px solid rgba(200,0,40,0.25);
    border-radius: 2px;
    padding: 1.25rem 1.5rem;
    margin: 0.6rem 0;
}
.panel-gold {
    background: rgba(201,162,39,0.05);
    border: 1px solid rgba(201,162,39,0.3);
    border-radius: 2px;
    padding: 1.25rem 1.5rem;
    margin: 0.6rem 0;
}
.panel-green {
    background: rgba(60,160,80,0.06);
    border: 1px solid rgba(60,160,80,0.25);
    border-radius: 2px;
    padding: 1.25rem 1.5rem;
    margin: 0.6rem 0;
}

/* ── Labels ── */
.mono-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem; letter-spacing: 0.16em;
    color: rgba(201,162,39,0.6); text-transform: uppercase;
    margin-bottom: 0.5rem;
}
.suit-tag {
    display: inline-block;
    font-size: 0.7rem; letter-spacing: 0.1em;
    color: rgba(201,162,39,0.8);
    border: 1px solid rgba(201,162,39,0.2);
    padding: 2px 10px; border-radius: 1px;
    font-family: 'JetBrains Mono', monospace;
}

/* ── Stat grid ── */
.stat-grid {
    display: grid; grid-template-columns: repeat(3,1fr); gap: 8px; margin: 1rem 0;
}
.stat-cell {
    text-align: center;
    border: 1px solid rgba(201,162,39,0.1);
    padding: 0.8rem 0.5rem;
    background: rgba(201,162,39,0.03);
}
.stat-num {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.8rem; color: #f0e6e0; line-height: 1;
}
.stat-lbl {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.6rem; color: rgba(201,162,39,0.5);
    letter-spacing: 0.12em; text-transform: uppercase;
    margin-top: 4px;
}

/* ── Verdict ── */
.verdict-win {
    text-align: center; padding: 1.5rem;
    background: rgba(60,160,80,0.06);
    border: 1px solid rgba(60,160,80,0.3);
    margin: 0.75rem 0;
}
.verdict-lose {
    text-align: center; padding: 1.5rem;
    background: rgba(200,0,40,0.06);
    border: 1px solid rgba(200,0,40,0.3);
    margin: 0.75rem 0;
}

/* ── Prob bars ── */
.bar-wrap { margin: 1rem 0; }
.bar-row { margin: 7px 0; }
.bar-head { display:flex; justify-content:space-between; font-family:JetBrains Mono,monospace; font-size:0.65rem; color:rgba(255,255,255,0.3); margin-bottom:3px; }
.bar-track { background:rgba(255,255,255,0.04); height:6px; border-radius:0; overflow:hidden; }
.bar-fill { height:100%; }

/* ── Opponent figures ── */
.opponent-row { display:flex; gap:12px; margin:0.75rem 0; }
.opponent-card {
    flex:1; text-align:center;
    border: 1px solid rgba(255,255,255,0.05);
    padding: 0.7rem 0.4rem 0.6rem;
    background: rgba(10,2,8,0.5);
}
.opp-name {
    font-family:JetBrains Mono,monospace;
    font-size:0.58rem; letter-spacing:0.12em;
    margin-top:5px; opacity:0.5;
}
.opp-vote {
    font-family:JetBrains Mono,monospace;
    font-size:0.72rem; letter-spacing:0.08em;
    margin-top:3px;
}

/* ── Achievements ── */
.ach-row { display:flex; flex-wrap:wrap; gap:5px; margin-top:6px; }
.ach { display:inline-flex; align-items:center; gap:5px; font-size:0.7rem; font-family:JetBrains Mono,monospace; color:rgba(201,162,39,0.8); border:1px solid rgba(201,162,39,0.2); padding:3px 10px; }

/* ── Glitch ── */
@keyframes glitch {
    0%  {clip-path:inset(10% 0 70% 0);transform:translate(-3px);}
    33% {clip-path:inset(60% 0 5%  0);transform:translate(3px);}
    66% {clip-path:inset(25% 0 45% 0);transform:translate(-1px);}
    100%{clip-path:inset(45% 0 25% 0);transform:translate(0);}
}
.glitch { position:relative; color:#c80028; }
.glitch::before,.glitch::after { content:attr(data-text); position:absolute; left:0; top:0; width:100%; height:100%; }
.glitch::before { color:#ffaaaa; animation:glitch 0.5s infinite; opacity:0.7; }
.glitch::after  { color:#c9a227; animation:glitch 0.5s 0.15s infinite reverse; opacity:0.4; }

/* ── Streamlit overrides ── */
.stProgress > div > div > div { background: #c80028; height:2px; }
.stProgress > div { height:2px !important; background:rgba(255,255,255,0.06) !important; }

.stButton > button {
    width:100%; font-family:JetBrains Mono,monospace !important;
    font-size:0.78rem !important; letter-spacing:0.1em !important;
    background: transparent !important;
    border: 1px solid rgba(201,162,39,0.3) !important;
    color: rgba(201,162,39,0.85) !important;
    border-radius: 0 !important; padding: 0.65rem 1.5rem !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    background: rgba(201,162,39,0.06) !important;
    border-color: rgba(201,162,39,0.7) !important;
    color: #c9a227 !important;
    box-shadow: 0 0 20px rgba(201,162,39,0.1) !important;
}
div[data-testid="stVerticalBlock"] .stButton > button[kind="primary"] {
    border-color: rgba(200,0,40,0.5) !important;
    color: rgba(240,180,180,0.9) !important;
    background: rgba(200,0,40,0.08) !important;
}
div[data-testid="stVerticalBlock"] .stButton > button[kind="primary"]:hover {
    background: rgba(200,0,40,0.15) !important;
    border-color: #c80028 !important;
    box-shadow: 0 0 24px rgba(200,0,40,0.2) !important;
}

.stTextInput > div > div > input {
    background: #120008 !important;
    border: none !important; border-bottom: 1px solid rgba(201,162,39,0.3) !important;
    border-radius: 0 !important; color: #f0e6e0 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.95rem !important; padding: 0.6rem 0.4rem !important;
    -webkit-text-fill-color: #f0e6e0 !important;
    caret-color: #c9a227 !important;
}
.stTextInput > div > div > input:focus {
    background: #120008 !important;
    border-bottom-color: #c9a227 !important;
    box-shadow: 0 1px 0 0 rgba(201,162,39,0.4) !important;
    -webkit-text-fill-color: #f0e6e0 !important;
}
/* Override browser autofill yellow background */
.stTextInput > div > div > input:-webkit-autofill,
.stTextInput > div > div > input:-webkit-autofill:focus {
    -webkit-box-shadow: 0 0 0 1000px #120008 inset !important;
    -webkit-text-fill-color: #f0e6e0 !important;
}
.stTextInput > div > div > input::placeholder { color: rgba(240,230,224,0.25) !important; }

.stNumberInput, .stNumberInput > div, .stNumberInput > div > div {
    background: #120008 !important;
    border-radius: 0 !important;
}
.stNumberInput > div > div > input {
    background: #120008 !important;
    border: none !important; border-bottom: 1px solid rgba(201,162,39,0.3) !important;
    border-radius: 0 !important; color: #f0e6e0 !important;
    -webkit-text-fill-color: #f0e6e0 !important;
    caret-color: #c9a227 !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 1.1rem !important;
}
/* Stepper +/- buttons */
.stNumberInput button {
    background: #120008 !important;
    border: none !important;
    border-left: 1px solid rgba(201,162,39,0.12) !important;
    color: rgba(201,162,39,0.45) !important;
    border-radius: 0 !important;
}
.stNumberInput button:hover {
    background: rgba(201,162,39,0.05) !important;
    color: rgba(201,162,39,0.8) !important;
}

.stRadio > div { gap: 6px !important; flex-direction: column !important; }
.stRadio > div > label {
    background: rgba(240,230,224,0.02) !important;
    border: 1px solid rgba(255,255,255,0.05) !important;
    border-radius: 0 !important;
    padding: 0.6rem 1rem !important;
    color: rgba(240,230,224,0.7) !important;
    font-family: 'Inter', sans-serif !important; font-size:0.88rem !important;
    cursor: pointer !important; transition: all 0.15s !important;
}
.stRadio > div > label:hover {
    border-color: rgba(201,162,39,0.25) !important;
    color: rgba(240,230,224,0.95) !important;
}

.stExpander, .stExpander details, .stExpander details[open],
.stExpander details > div, .stExpander details[open] > div {
    background: transparent !important;
    border-radius: 0 !important;
}
.stExpander { border: 1px solid rgba(255,255,255,0.05) !important; }
.stExpander summary,
.stExpander details summary,
.stExpander details[open] summary {
    background: transparent !important;
    color: rgba(240,230,224,0.5) !important;
    font-size: 0.82rem !important;
}
.stExpander > div > div { color: rgba(240,230,224,0.65) !important; font-size:0.85rem !important; }

[data-testid="stMetricContainer"], [data-testid="metric-container"] {
    background: rgba(201,162,39,0.03) !important;
    border: 1px solid rgba(201,162,39,0.1) !important;
    border-radius: 0 !important; padding: 0.75rem 1rem !important;
}
[data-testid="stMetricValue"] { color: #f0e6e0 !important; font-family:Cormorant Garamond,serif !important; font-size:1.8rem !important; }
[data-testid="stMetricLabel"] { color:rgba(201,162,39,0.5) !important; font-family:JetBrains Mono,monospace !important; font-size:0.6rem !important; letter-spacing:0.12em !important; }

hr { border-color: rgba(201,162,39,0.12) !important; margin: 1.5rem 0 !important; }
p, li, span { color: rgba(240,230,224,0.75); }
</style>
""", unsafe_allow_html=True)

# ── Bias flavour text (display only — not game logic) ──────────────────────────
BIAS_FLAVOR = {
    "base_rate":       ("♠", "you ignored how rare this actually is."),
    "gamblers":        ("♣", "the universe does not keep score."),
    "conjunction":     ("♦", "more details means lower probability, always."),
    "high_prevalence": ("♥", "context changes everything — this time it helped."),
    "availability":    ("♠", "vivid is not the same as frequent."),
}

# ── Shared UI helpers ──────────────────────────────────────────────────────────

def gold_line():
    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

def mono_label(text):
    st.markdown(f'<div class="mono-label">{text}</div>', unsafe_allow_html=True)

def stat_grid(items):
    cols = "".join(
        f'<div class="stat-cell"><div class="stat-num">{v}</div><div class="stat-lbl">{l}</div></div>'
        for v, l in items
    )
    st.markdown(f'<div class="stat-grid">{cols}</div>', unsafe_allow_html=True)

def prob_bars(rows):
    html = '<div class="bar-wrap">'
    for lbl, val, color in rows:
        pct = min(max(float(val), 0), 100)
        html += (
            f'<div class="bar-row">'
            f'<div class="bar-head"><span>{lbl}</span><span>{pct:.0f}%</span></div>'
            f'<div class="bar-track"><div class="bar-fill" style="width:{pct}%;background:{color};"></div></div>'
            f'</div>'
        )
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

def radar_chart(player):
    """Build a Plotly radar chart of bias accuracy."""
    import plotly.graph_objects as go
    weakest = player.get_weakest_biases()
    if not weakest:
        return None
    labels = [w[1] for w in weakest]
    values = [round(w[2] * 100) for w in weakest]
    labels.append(labels[0])
    values.append(values[0])
    fig = go.Figure(go.Scatterpolar(
        r=values, theta=labels, fill='toself',
        fillcolor='rgba(200,0,40,0.08)',
        line=dict(color='#c80028', width=1),
        marker=dict(color='#c9a227', size=4),
    ))
    fig.update_layout(
        polar=dict(
            bgcolor='rgba(0,0,0,0)',
            angularaxis=dict(color='rgba(201,162,39,0.3)', gridcolor='rgba(201,162,39,0.08)',
                             tickfont=dict(size=10, family='JetBrains Mono', color='rgba(240,230,224,0.4)')),
            radialaxis=dict(color='rgba(201,162,39,0.2)', gridcolor='rgba(201,162,39,0.06)',
                            range=[0, 100], ticksuffix='%',
                            tickfont=dict(size=9, family='JetBrains Mono', color='rgba(201,162,39,0.35)')),
        ),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='rgba(201,162,39,0.4)', family='JetBrains Mono'),
        margin=dict(l=40, r=40, t=20, b=20), showlegend=False, height=260,
    )
    return fig

def show_achievements(keys, new=False):
    """Render achievement badges."""
    if not keys:
        return
    prefix = "Achievement unlocked" if new else "Achievements"
    badges = "".join(
        f'<span class="ach">{ACHIEVEMENTS.get(k, {}).get("icon", "♦")} {ACHIEVEMENTS.get(k, {}).get("name", "")}</span>'
        for k in keys
    )
    st.markdown(
        f'<div class="mono-label" style="margin-top:1rem;">{prefix}</div>'
        f'<div class="ach-row">{badges}</div>',
        unsafe_allow_html=True)

def show_opponents_simple(votes):
    """Render the three virtual player votes for simple mode."""
    cards = ""
    for vp in VIRTUAL_PLAYERS:
        vote = votes[vp.id].upper()
        vote_color = "#4da860" if votes[vp.id] == "yes" else "#c80028"
        cards += (
            f'<div class="opponent-card">'
            f'{vp.figure_svg(40)}'
            f'<div class="opp-name" style="color:{vp.color};">{vp.name}</div>'
            f'<div class="opp-vote" style="color:{vote_color};">{vote}</div>'
            f'</div>'
        )
    st.markdown(
        f'<div class="mono-label" style="margin-top:0.75rem;">Opponents</div>'
        f'<div class="opponent-row">{cards}</div>',
        unsafe_allow_html=True)

def show_opponents_expert(votes):
    """Render the three virtual player expert guesses."""
    cards = ""
    for vp in VIRTUAL_PLAYERS:
        guess = votes[vp.id]
        cards += (
            f'<div class="opponent-card">'
            f'{vp.figure_svg(40)}'
            f'<div class="opp-name" style="color:{vp.color};">{vp.name}</div>'
            f'<div class="opp-vote" style="color:{vp.color};">{guess}%</div>'
            f'</div>'
        )
    st.markdown(
        f'<div class="mono-label" style="margin-top:0.75rem;">Opponent guesses</div>'
        f'<div class="opponent-row">{cards}</div>',
        unsafe_allow_html=True)

# ── Session state initialisation ───────────────────────────────────────────────

def init_state():
    """Set up session_state with defaults. Runs on every page load."""
    if "phase" not in st.session_state:
        st.session_state.phase        = "start"
        st.session_state.player       = None
        st.session_state.engine       = None
        st.session_state.tracker      = None
        st.session_state.scenarios    = []
        st.session_state.round_index  = 0
        st.session_state.last_correct = False
        st.session_state.last_points  = 0
        st.session_state.last_answer  = None
        st.session_state.last_wager   = 10
        st.session_state.new_ach      = []
        st.session_state.game_state   = {}
        st.session_state.fired_events = set()
        st.session_state.pending_events = []   # events waiting to be shown
        st.session_state.cached_taunts  = {}
        st.session_state.cached_simple_votes = {}
        st.session_state.cached_expert_votes = {}
        st.session_state.last_events  = []

# ── SCREEN: START ──────────────────────────────────────────────────────────────

def screen_start():
    st.markdown("""
<div style="display:flex;justify-content:center;margin:1rem 0 0;">
<svg width="320" height="320" viewBox="0 0 320 320" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%"  stop-color="#c80028" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#c80028" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <circle cx="160" cy="160" r="150" fill="url(#glow)"/>
  <polygon points="160,12 268,52 308,160 268,268 160,308 52,268 12,160 52,52"
    fill="none" stroke="#c9a227" stroke-width="0.6" stroke-opacity="0.3"/>
  <polygon points="160,22 260,58 302,160 260,262 160,298 60,262 18,160 60,58"
    fill="none" stroke="#c9a227" stroke-width="0.3" stroke-opacity="0.15"/>
  <text x="28"  y="62"  font-size="28" fill="#c80028" opacity="0.7"  font-family="serif" text-anchor="middle">♥</text>
  <text x="292" y="62"  font-size="28" fill="#1a1a2e" stroke="#c9a227" stroke-width="0.4" opacity="0.6" font-family="serif" text-anchor="middle">♠</text>
  <text x="28"  y="274" font-size="28" fill="#1a1a2e" stroke="#c9a227" stroke-width="0.4" opacity="0.6" font-family="serif" text-anchor="middle">♣</text>
  <text x="292" y="274" font-size="28" fill="#c80028" opacity="0.7"  font-family="serif" text-anchor="middle">♦</text>
  <rect x="90" y="90" width="140" height="140" rx="1"
    fill="rgba(8,0,4,0.8)" stroke="#c9a227" stroke-width="0.8" stroke-opacity="0.4"
    transform="rotate(45 160 160)"/>
  <rect x="95" y="95" width="130" height="130" rx="1"
    fill="none" stroke="#c9a227" stroke-width="0.3" stroke-opacity="0.2"
    transform="rotate(45 160 160)"/>
  <rect x="108" y="108" width="104" height="104" rx="3"
    fill="rgba(240,230,224,0.05)" stroke="rgba(240,230,224,0.12)" stroke-width="0.5"/>
  <ellipse cx="160" cy="160" rx="35" ry="18" fill="none"
    stroke="#c80028" stroke-width="1" stroke-opacity="0.8"/>
  <ellipse cx="160" cy="160" rx="34" ry="17" fill="none"
    stroke="#c9a227" stroke-width="0.4" stroke-opacity="0.3"/>
  <circle cx="160" cy="160" r="11" fill="rgba(200,0,40,0.15)"
    stroke="#c80028" stroke-width="0.8"/>
  <circle cx="160" cy="160" r="6" fill="rgba(8,0,4,0.9)"
    stroke="#c9a227" stroke-width="0.5" stroke-opacity="0.6"/>
  <circle cx="157" cy="157" r="2" fill="rgba(255,255,255,0.5)"/>
  <text x="160" y="74"  font-size="13" fill="#c9a227" opacity="0.5" font-family="serif" text-anchor="middle">♦</text>
  <text x="160" y="256" font-size="13" fill="#c9a227" opacity="0.5" font-family="serif" text-anchor="middle">♦</text>
  <text x="74"  y="165" font-size="13" fill="#c9a227" opacity="0.5" font-family="serif" text-anchor="middle">♦</text>
  <text x="246" y="165" font-size="13" fill="#c9a227" opacity="0.5" font-family="serif" text-anchor="middle">♦</text>
  <g stroke="#c9a227" stroke-width="0.4" opacity="0.25">
    <line x1="160" y1="12" x2="160" y2="22"/>
    <line x1="160" y1="298" x2="160" y2="308"/>
    <line x1="12" y1="160" x2="22" y2="160"/>
    <line x1="298" y1="160" x2="308" y2="160"/>
  </g>
  <text x="160" y="298" font-size="7.5" fill="rgba(201,162,39,0.35)"
    font-family="monospace" text-anchor="middle" letter-spacing="4">COGNITIVE ROULETTE</text>
</svg>
</div>
""", unsafe_allow_html=True)

    st.markdown(
        '<h1 style="margin:0.2rem 0 0.1rem;">PRIOR</h1>'
        '<p style="text-align:center;color:rgba(201,162,39,0.4);font-family:\'JetBrains Mono\',monospace;'
        'font-size:0.68rem;letter-spacing:0.2em;margin-bottom:0;">YOUR JUDGEMENT IS THE BET</p>',
        unsafe_allow_html=True)

    st.markdown('<div class="gold-line gold-line-full" style="margin:1.5rem 0;"></div>', unsafe_allow_html=True)

    mono_label("Player name")
    name = st.text_input("", placeholder="enter your name", label_visibility="collapsed", key="name_input")

    st.markdown("<br>", unsafe_allow_html=True)
    mono_label("Protocol")
    mode = st.radio("", ["simple", "expert"],
        format_func=lambda x: (
            "♡  Intuition  —  yes or no, no mathematics required"
            if x == "simple" else
            "♦  Expert  —  enter the exact probability"
        ), label_visibility="collapsed", key="mode_select")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Begin Session →", type="primary", use_container_width=True):
        if not name.strip():
            st.warning("A name is required to proceed.")
            return
        # Create the shared engine and tracker once — both main.py and this
        # file use the same GameEngine class so rules are always identical.
        engine  = GameEngine()
        tracker = AchievementTracker()
        st.session_state.update(
            player        = Player(name.strip(), mode),
            engine        = engine,
            tracker       = tracker,
            scenarios     = engine.select_scenarios(get_all_scenarios()),
            round_index   = 0,
            phase         = "prep",
            game_state    = {
                "wrong_streak":   0,
                "correct_streak": 0,
                "max_bet_losses": 0,
                "max_wager_count": 0,
                "low_wager_count": 0,
                "mid_wager_used": False,
                "max_wager_used": False,
                "last_wager":     0,
                "round_num":      0,
                "total_rounds":   10,
                "is_final":       False,
                "wager_system":   True,
            },
            fired_events  = set(),
            pending_events = [],
            last_events   = [],
        )
        st.rerun()

    st.markdown(
        '<p style="text-align:center;color:rgba(201,162,39,0.2);font-family:\'JetBrains Mono\',monospace;'
        'font-size:0.62rem;letter-spacing:0.08em;margin-top:2rem;">'
        '10 rounds  ♦  5 bias types  ♦  your intuition will fail</p>',
        unsafe_allow_html=True)

# ── SCREEN: PREP ───────────────────────────────────────────────────────────────

def screen_prep():
    idx      = st.session_state.round_index
    total    = len(st.session_state.scenarios)
    scenario = st.session_state.scenarios[idx]
    player   = st.session_state.player
    tracker  = st.session_state.tracker
    streak   = tracker.streak
    suit, hook = BIAS_FLAVOR.get(scenario["bias_type"], ("♦", ""))

    st.progress(idx / total)
    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        f'<div style="display:flex;align-items:baseline;gap:0.6rem;">'
        f'<span style="font-family:\'Cormorant Garamond\',serif;font-size:4rem;color:#f0e6e0;'
        f'font-weight:600;line-height:1;">{idx+1:02d}</span>'
        f'<span style="font-family:\'JetBrains Mono\',monospace;color:rgba(201,162,39,0.3);font-size:0.8rem;">/ {total}</span>'
        f'</div>',
        unsafe_allow_html=True)

    if streak >= 2:
        st.markdown(
            f'<div style="margin:4px 0 8px;">'
            f'<span style="font-family:\'JetBrains Mono\',monospace;font-size:0.68rem;'
            f'color:rgba(200,0,40,0.8);letter-spacing:0.08em;">'
            f'{"♦ " * min(streak, 5)}  {streak} CONSECUTIVE</span></div>',
            unsafe_allow_html=True)

    gold_line()

    st.markdown(
        f'<div class="panel-plain">'
        f'<div class="mono-label">{BIAS_TYPES[scenario["bias_type"]]}</div>'
        f'<h2 style="margin:0.4rem 0 0.5rem;">{scenario["title"]}</h2>'
        f'<p style="color:rgba(240,230,224,0.35);font-style:italic;font-size:0.82rem;">'
        f'{suit} &nbsp; {hook}</p>'
        f'</div>',
        unsafe_allow_html=True)

    acc_str = f"{player.get_accuracy():.0f}%" if player.total_rounds > 0 else "—"
    stat_grid([
        (str(player.score), "score"),
        (acc_str, "accuracy"),
        (f"{'♦ ' if streak >= 2 else ''}{streak}", "streak"),
    ])

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("I am ready →", type="primary", use_container_width=True):
        # Pre-compute all random values now so they stay stable during rendering.
        # Reyes uses random.random() — calling get_*_votes() during rendering
        # would produce a different result each time the user clicks anything.
        scenario = st.session_state.scenarios[st.session_state.round_index]
        st.session_state.cached_taunts       = get_taunts(scenario)
        st.session_state.cached_simple_votes = get_simple_votes(scenario)
        st.session_state.cached_expert_votes = get_expert_votes(scenario)

        # Check for pre-answer narrative events
        gs = st.session_state.game_state
        gs["round_num"]    = st.session_state.round_index + 1
        gs["total_rounds"] = len(st.session_state.scenarios)
        pre_events = check_events(
            scenario, None, False,
            st.session_state.player, gs,
            st.session_state.fired_events, phase="pre"
        )
        if pre_events:
            st.session_state.pending_events = pre_events
            st.session_state.event_return_phase = "playing"
            st.session_state.phase = "event_screen"
        else:
            st.session_state.phase = "playing"
        st.rerun()
# ── SCREEN: PLAYING ────────────────────────────────────────────────────────────

def screen_playing():
    player   = st.session_state.player
    engine   = st.session_state.engine
    scenarios = st.session_state.scenarios
    idx      = st.session_state.round_index
    scenario = scenarios[idx]
    total    = len(scenarios)

    st.progress(idx / total)

    col_l, col_r = st.columns([3, 1])
    with col_l:
        st.markdown(
            f'<p style="font-family:\'JetBrains Mono\',monospace;font-size:0.65rem;'
            f'color:rgba(201,162,39,0.4);margin:0.5rem 0 0;">'
            f'{idx+1} / {total}  ·  {BIAS_TYPES[scenario["bias_type"]]}</p>',
            unsafe_allow_html=True)
    with col_r:
        st.markdown(
            f'<p style="text-align:right;font-family:\'JetBrains Mono\',monospace;'
            f'font-size:0.75rem;color:rgba(201,162,39,0.7);margin:0.5rem 0 0;">'
            f'♦ {player.score}</p>',
            unsafe_allow_html=True)

    st.markdown(f'<h2 style="margin:0.5rem 0 1rem;">{scenario["title"]}</h2>', unsafe_allow_html=True)

    st.markdown(
        f'<div class="panel-plain"><p style="font-size:0.92rem;line-height:1.85;'
        f'color:rgba(240,230,224,0.85);margin:0;">'
        f'{scenario["story"].replace(chr(10), "<br>")}</p></div>',
        unsafe_allow_html=True)

    gold_line()

    # ── Virtual player cards: show taunts, not votes (votes revealed after commit) ──
    taunts = st.session_state.get("cached_taunts", {})
    if taunts:
        cards_html = '<div class="opponent-row">'
        for vp in VIRTUAL_PLAYERS:
            taunt = taunts.get(vp.id, "...")
            cards_html += (
                f'<div class="opponent-card" style="padding:0.9rem 0.6rem 0.8rem;">'
                f'{vp.figure_svg(44)}'
                f'<div class="opp-name" style="color:{vp.color};margin:5px 0 4px;">{vp.name}</div>'
                '<div style="font-family:JetBrains Mono,monospace;font-size:0.62rem;'
                f'color:rgba(240,230,224,0.35);line-height:1.5;font-style:italic;">'
                f'&ldquo;{taunt}&rdquo;</div>'
                f'</div>'
            )
        cards_html += '</div>'
        st.markdown(
            '<div class="mono-label" style="margin-top:0.25rem;">Opponents</div>'
            + cards_html,
            unsafe_allow_html=True)

    gold_line()

    mono_label("Confidence wager")
    wager_label = st.radio("", list(engine.WAGER_OPTIONS.keys()),
                           label_visibility="collapsed", key=f"wager_{idx}")
    wager = engine.WAGER_OPTIONS[wager_label]

    st.markdown("<br>", unsafe_allow_html=True)

    if player.mode == "simple":
        answer = st.radio(
            f'**{scenario["simple_question"]}**',
            ["yes", "no"], format_func=str.upper,
            horizontal=True, index=None, key=f"ans_{idx}")
        ready = answer is not None
    else:
        mono_label(scenario["expert_question"])
        answer = st.number_input("", min_value=0.0, max_value=100.0,
                                 value=50.0, step=1.0,
                                 label_visibility="collapsed", key=f"expert_{idx}")
        st.markdown(
            '<p style="font-family:\'JetBrains Mono\',monospace;font-size:0.6rem;'
            'color:rgba(201,162,39,0.3);letter-spacing:0.1em;margin:-0.3rem 0 0;">'
            'Enter a whole number  ·  decimals are ignored</p>',
            unsafe_allow_html=True)
        ready = True

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Commit →", type="primary", use_container_width=True, disabled=not ready):
        # Use engine.evaluate() — same logic as main.py, no duplication
        correct, base_pts = engine.evaluate(answer, scenario, player.mode)
        wager_pts = wager if correct else -wager

        # Record only base points (wager affects display only, not bias stats)
        player.record_answer(scenario, answer, correct, max(wager_pts, 0))

        # Update game_state counters used by narrative event triggers
        gs = st.session_state.game_state
        if correct:
            gs["wrong_streak"]   = 0
            gs["correct_streak"] = gs.get("correct_streak", 0) + 1
        else:
            gs["wrong_streak"]   = gs.get("wrong_streak", 0) + 1
            gs["correct_streak"] = 0
        gs["last_wager"] = wager
        if wager == 50:
            gs["max_wager_used"]  = True
            gs["max_wager_count"] = gs.get("max_wager_count", 0) + 1
            if not correct:
                gs["max_bet_losses"] = gs.get("max_bet_losses", 0) + 1
        elif wager == 25:
            gs["mid_wager_used"] = True
        elif wager == 10:
            gs["low_wager_count"] = gs.get("low_wager_count", 0) + 1
        gs["is_final"] = (idx + 1 >= total)

        # Check for narrative easter egg events
        triggered = check_events(
            scenario, answer, correct, player,
            gs, st.session_state.fired_events
        )

        is_final = (idx + 1 >= total)
        round_result = {
            "correct":   correct,
            "points":    wager_pts,
            "bias_type": scenario["bias_type"],
            "wager":     wager,
            "final":     is_final,
        }
        # Use AchievementTracker instance — no more scattered session_state counters
        new_ach = st.session_state.tracker.check(player, round_result)

        # (counters already updated above)

        st.session_state.update(
            last_correct  = correct,
            last_points   = wager_pts,
            last_answer   = answer,
            last_wager    = wager,
            new_ach       = new_ach,
        )

        if triggered:
            # Route to full-screen event display before reveal
            st.session_state.pending_events     = triggered
            st.session_state.event_return_phase = "reveal"
            st.session_state.phase = "event_screen"
        else:
            st.session_state.phase = "reveal"
        st.rerun()


# ── SCREEN: EVENT (full-page narrative interruption) ────────────────────────────

def screen_event():
    """
    Visual-novel dialogue event screen.

    Architecture:
    - HTML component (st.components.v1.html) handles all visual/animation:
      typewriter effect, click-to-advance, dot progress, per-speaker colours.
    - When the last line finishes, the component sets localStorage key
      'prior_event_done' and shows a clear downward arrow prompting the
      player to click the Streamlit button below.
    - A separate small JS probe component reads localStorage every 500ms
      and increments a hidden Streamlit counter to trigger rerun + show button.
    - The Streamlit Continue button is hidden (CSS opacity:0 + pointer-events:none)
      until the probe signals completion, then fades in. This avoids all
      cross-iframe navigation and is sandbox-safe.

    Why this approach: st.components.v1.html iframes run under
    sandbox="allow-scripts allow-same-origin" but NOT allow-top-navigation,
    so window.parent.location.href assignment silently fails. postMessage to
    Streamlit Python is also not natively supported. localStorage shared
    between same-origin iframes is the reliable communication channel.
    """
    import streamlit.components.v1 as components
    import json, time

    events = st.session_state.get("pending_events", [])
    if not events:
        st.session_state.phase = st.session_state.get("event_return_phase", "reveal")
        st.rerun()
        return

    event     = events[0]
    vp_colors = {"HAYASHI": "#c80028", "CHEN": "#c9a227", "REYES": "#4da860"}

    js_lines = []
    for speaker, text in event.get("lines", []):
        if not speaker and not text:
            js_lines.append({"speaker": "", "text": "", "color": ""})
        elif speaker:
            js_lines.append({"speaker": speaker, "text": text,
                             "color": vp_colors.get(speaker, "#f0e6e0")})
        else:
            js_lines.append({"speaker": "", "text": text, "color": ""})
    lines_json = json.dumps(js_lines)

    # ── Main dialogue component ───────────────────────────────────────────────
    dialogue_html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;1,400;1,600&family=JetBrains+Mono:wght@400;500&display=swap');
  *,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
  html,body{{width:100%;height:100%;background:#030007;overflow:hidden;cursor:pointer;user-select:none}}
  body::before{{content:'';position:fixed;inset:0;pointer-events:none;z-index:10;
    background:repeating-linear-gradient(0deg,transparent,transparent 3px,rgba(0,0,0,0.12) 3px,rgba(0,0,0,0.12) 4px)}}
  body::after{{content:'';position:fixed;inset:0;pointer-events:none;z-index:9;
    background:radial-gradient(ellipse at center,transparent 35%,rgba(0,0,0,0.6) 100%)}}
  #stage{{position:fixed;inset:0;display:flex;flex-direction:column}}

  /* Top area: black atmosphere */
  #top{{flex:1;display:flex;align-items:center;justify-content:center}}
  #top-text{{font-family:'JetBrains Mono',monospace;font-size:0.55rem;
    letter-spacing:0.2em;color:rgba(201,162,39,0.15);text-align:center}}

  /* Speaker bar */
  #sbar{{height:2px;background:transparent;transition:background 0.3s;flex-shrink:0}}

  /* Dialogue box: bottom 46% */
  #box{{flex:0 0 46%;background:rgba(2,0,5,0.97);
    border-left:1px solid rgba(201,162,39,0.06);
    border-right:1px solid rgba(201,162,39,0.06);
    padding:20px 38px 16px;display:flex;flex-direction:column;
    justify-content:space-between;position:relative}}
  #corner{{position:absolute;top:6px;left:12px;font-family:'JetBrains Mono',monospace;
    font-size:0.5rem;letter-spacing:0.2em;color:rgba(201,162,39,0.15)}}

  #spk{{font-family:'JetBrains Mono',monospace;font-size:0.65rem;letter-spacing:0.22em;
    text-transform:uppercase;color:rgba(201,162,39,0.4);
    margin-bottom:10px;min-height:1em;transition:color 0.2s}}
  #txt{{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.65rem;
    line-height:1.7;color:rgba(240,230,224,0.88);font-style:italic;flex:1;min-height:3.5rem}}
  #txt.nar{{font-size:1.3rem;color:rgba(240,230,224,0.5)}}

  .cur{{display:inline-block;width:2px;height:1em;background:#c9a227;
    margin-left:3px;vertical-align:text-bottom;
    animation:bl 0.75s step-end infinite}}
  @keyframes bl{{50%{{opacity:0}}}}

  #foot{{display:flex;justify-content:space-between;align-items:center;margin-top:12px}}
  #dots{{display:flex;gap:5px}}
  .dot{{width:5px;height:5px;border-radius:50%;background:rgba(201,162,39,0.15);transition:background 0.25s}}
  .dot.done{{background:rgba(201,162,39,0.6)}}
  #hint{{font-family:'JetBrains Mono',monospace;font-size:0.56rem;letter-spacing:0.13em;
    color:rgba(201,162,39,0.35);animation:pu 1.6s ease-in-out infinite}}
  @keyframes pu{{0%,100%{{opacity:0.25}}50%{{opacity:0.9}}}}

  /* Done arrow — appears after last line, points down to Streamlit button */
  #done-arrow{{display:none;text-align:center;padding:2px 0}}
  #done-arrow span{{font-family:'JetBrains Mono',monospace;font-size:0.65rem;
    letter-spacing:0.14em;color:rgba(201,162,39,0.7);
    animation:pu 1.2s ease-in-out infinite}}

  #box.fl{{animation:fl 0.15s ease}}
  @keyframes fl{{0%{{border-top:1px solid rgba(201,162,39,0.6)}}100%{{border-top:none}}}}
</style></head><body>
<div id="stage">
  <div id="top"><div id="top-text">P &nbsp; R &nbsp; I &nbsp; O &nbsp; R</div></div>
  <div id="sbar"></div>
  <div id="box">
    <div id="corner">&#9670; PRIOR</div>
    <div>
      <div id="spk"></div>
      <div id="txt"></div>
    </div>
    <div id="foot">
      <div id="dots"></div>
      <div id="hint">CLICK TO ADVANCE</div>
    </div>
    <div id="done-arrow"><span>&#8595; &nbsp; CLICK CONTINUE BELOW &nbsp; &#8595;</span></div>
  </div>
</div>
<script>
const LINES={lines_json};
const sbar=document.getElementById('sbar');
const spk=document.getElementById('spk');
const txt=document.getElementById('txt');
const box=document.getElementById('box');
const hint=document.getElementById('hint');
const dotsEl=document.getElementById('dots');
const doneArrow=document.getElementById('done-arrow');

const lines=LINES.filter((l,i)=>
  !(l.text===''&&l.speaker===''&&i>0&&LINES[i-1].text===''&&LINES[i-1].speaker===''));
const content=lines.filter(l=>l.text!==''||l.speaker!=='');

content.forEach((_,i)=>{{
  const d=document.createElement('div');d.className='dot';d.id='d'+i;dotsEl.appendChild(d);
}});

let cur=-1,typing=false,iv=null,finished=false;

function type(text,spd,done){{
  let i=0;txt.innerHTML='';typing=true;
  iv=setInterval(()=>{{
    if(i<text.length){{txt.innerHTML=text.slice(0,++i)+'<span class="cur"></span>';}}
    else{{clearInterval(iv);typing=false;txt.innerHTML=text+'<span class="cur"></span>';if(done)done();}}
  }},spd);
}}

function markDot(line){{
  const ci=content.indexOf(line);
  if(ci>=0){{const d=document.getElementById('d'+ci);if(d)d.classList.add('done');}}
}}

function showLine(i){{
  if(i>=lines.length){{
    finished=true;
    hint.style.display='none';
    doneArrow.style.display='block';
    return;
  }}
  const l=lines[i];
  if(l.text===''&&l.speaker===''){{
    txt.innerHTML='&nbsp;';spk.textContent='';
    sbar.style.background='transparent';
    setTimeout(()=>showLine(i+1),320);return;
  }}
  cur=i;
  spk.textContent=l.speaker||'';
  spk.style.color=l.speaker?(l.color||'rgba(201,162,39,0.4)'):'rgba(201,162,39,0.15)';
  sbar.style.background=l.speaker?(l.color||'transparent'):'transparent';
  if(l.speaker){{txt.className='';txt.style.color=l.color||'rgba(240,230,224,0.88)';}}
  else{{txt.className='nar';txt.style.color='';}}
  type(l.text,l.speaker?30:50,()=>{{
    markDot(l);
    if(i+1>=lines.length){{
      finished=true;hint.style.display='none';doneArrow.style.display='block';
    }}
  }});
}}

function advance(){{
  if(finished)return;
  if(typing){{
    clearInterval(iv);typing=false;
    const l=lines[cur];
    txt.innerHTML=l.text+'<span class="cur"></span>';
    markDot(l);
    if(cur+1>=lines.length){{
      finished=true;hint.style.display='none';doneArrow.style.display='block';
    }}
    return;
  }}
  if(cur+1>=lines.length)return;
  box.classList.remove('fl');void box.offsetWidth;box.classList.add('fl');
  showLine(cur+1);
}}

document.addEventListener('click',advance);
document.addEventListener('keydown',e=>{{
  if(e.key===' '||e.key==='Enter'){{e.preventDefault();advance();}}
}});
setTimeout(()=>showLine(0),200);
</script></body></html>"""

    # Render the dialogue component
    components.html(dialogue_html, height=560, scrolling=False)

    # ── Continue button ───────────────────────────────────────────────────────
    # The dialogue shows "↓ CLICK CONTINUE BELOW ↓" when all lines finish.
    # A plain Streamlit button is more reliable than the localStorage +
    # probe-iframe approach, which is blocked by Streamlit's iframe sandbox.
    st.markdown(
        '<p style="text-align:center;font-family:\'JetBrains Mono\',monospace;'
        'font-size:0.6rem;color:rgba(201,162,39,0.3);letter-spacing:0.1em;'
        'margin:0.5rem 0 0.4rem;">'
        'Click through the dialogue above  \u00b7  then continue when done</p>',
        unsafe_allow_html=True)
    if st.button("Continue \u2192", type="primary", use_container_width=True):
        evts = st.session_state.get("pending_events", [])
        st.session_state.pending_events = evts[1:]
        if not evts[1:]:
            st.session_state.phase = st.session_state.get("event_return_phase", "reveal")
        st.rerun()

# ── SCREEN: REVEAL ─────────────────────────────────────────────────────────────

def screen_reveal():
    player   = st.session_state.player
    scenarios = st.session_state.scenarios
    idx      = st.session_state.round_index
    scenario = scenarios[idx]
    total    = len(scenarios)
    correct  = st.session_state.last_correct
    wager    = st.session_state.last_wager

    st.progress((idx + 1) / total)
    st.markdown("<br>", unsafe_allow_html=True)

    if correct:
        st.markdown(
            f'<div class="verdict-win">'
            f'<div style="font-family:\'Cormorant Garamond\',serif;font-size:2.5rem;'
            f'color:#4da860;margin-bottom:4px;">♥</div>'
            f'<div style="font-family:\'JetBrains Mono\',monospace;font-size:0.7rem;'
            f'letter-spacing:0.15em;color:#4da860;">CORRECT  +{wager}</div>'
            f'</div>', unsafe_allow_html=True)
    else:
        st.markdown(
            f'<div class="verdict-lose">'
            f'<div style="font-family:\'Cormorant Garamond\',serif;font-size:2.5rem;'
            f'color:#c80028;margin-bottom:4px;">'
            f'<span class="glitch" data-text="♠">♠</span></div>'
            f'<div style="font-family:\'JetBrains Mono\',monospace;font-size:0.7rem;'
            f'letter-spacing:0.15em;color:rgba(200,0,40,0.8);">WRONG  −{wager}</div>'
            f'</div>', unsafe_allow_html=True)

    if player.mode == "simple":
        ans_html = f'Correct answer: <b style="color:#f0e6e0;">{scenario["simple_answer"].upper()}</b>'
    else:
        ans_html = (
            f'Correct: <b style="color:#f0e6e0;">{scenario["expert_answer"]}%</b>'
            f' &nbsp;·&nbsp; '
            f'Yours: <b style="color:rgba(240,230,224,0.4);">{st.session_state.last_answer}%</b>'
        )
    st.markdown(
        f'<p style="font-family:\'JetBrains Mono\',monospace;font-size:0.72rem;'
        f'color:rgba(201,162,39,0.4);margin:0.75rem 0 1rem;">{ans_html}</p>',
        unsafe_allow_html=True)

    if player.mode == "expert":
        # typical_guess is now in the scenario dict — no hardcoded lookup table
        prob_bars([
            ("most people guess", scenario["typical_guess"],           "rgba(200,0,40,0.5)"),
            ("correct answer",    scenario["expert_answer"],           "rgba(77,168,96,0.7)"),
            ("your answer",       float(st.session_state.last_answer), "rgba(201,162,39,0.6)"),
        ])

    gold_line()

    st.markdown(
        f'<div class="panel-plain">'
        f'<div class="mono-label">The trap</div>'
        f'<p style="color:rgba(240,230,224,0.8);margin:0.4rem 0 1rem;font-size:0.9rem;">'
        f'{scenario["trap"]}</p>'
        f'<div class="mono-label">Why</div>'
        f'<p style="color:rgba(240,230,224,0.65);margin:0.4rem 0 0;font-size:0.88rem;line-height:1.75;">'
        f'{scenario["explanation"]}</p>'
        f'</div>',
        unsafe_allow_html=True)

    with st.expander("Real-world case"):
        st.write(scenario["real_case"])
        st.caption(f'Common mistake: {scenario["common_mistake"]}')
    with st.expander("Red flags for this bias"):
        for flag in scenario["red_flags"]:
            st.write(f"— {flag}")

    # ── Virtual player votes revealed after commit ───────────────────────────
    gold_line()
    cached_simple = st.session_state.get("cached_simple_votes", {})
    cached_expert = st.session_state.get("cached_expert_votes", {})
    if player.mode == "simple" and cached_simple:
        show_opponents_simple(cached_simple)
    elif player.mode == "expert" and cached_expert:
        show_opponents_expert(cached_expert)

    new_ach = st.session_state.get("new_ach", [])
    if new_ach:
        show_achievements(new_ach, new=True)

    st.markdown("<br>", unsafe_allow_html=True)
    is_last = (idx + 1 >= total)
    if st.button("View Diagnosis →" if is_last else "Next Round →",
                 type="primary", use_container_width=True):
        st.session_state.round_index += 1
        st.session_state.phase = "report" if is_last else "prep"
        st.rerun()

# ── SCREEN: REPORT ─────────────────────────────────────────────────────────────

def screen_report():
    player   = st.session_state.player
    tracker  = st.session_state.tracker
    summary  = player.summary()
    ending   = ENDINGS[summary["ending_tier"]]
    weakest  = summary["weakest_biases"]
    strongest = summary["strongest_biases"]

    st.markdown(
        '<div style="text-align:center;margin:1rem 0 0.5rem;">'
        '<span style="font-family:\'JetBrains Mono\',monospace;font-size:0.6rem;'
        'letter-spacing:0.25em;color:rgba(201,162,39,0.4);">♦ &nbsp; DIAGNOSTIC REPORT &nbsp; ♦</span>'
        '</div>',
        unsafe_allow_html=True)

    st.markdown(
        f'<p style="text-align:center;color:rgba(201,162,39,0.3);'
        f'font-family:\'JetBrains Mono\',monospace;font-size:0.65rem;">'
        f'{summary["name"]}  ·  '
        f'{"Intuition" if summary["mode"]=="simple" else "Expert"}  ·  '
        f'{summary["total_rounds"]} rounds</p>',
        unsafe_allow_html=True)

    gold_line()

    stat_grid([
        (str(summary["score"]),          "score"),
        (f'{summary["accuracy"]:.1f}%',  "accuracy"),
        (ending["title"],                "profile"),
    ])

    gold_line()

    fig = radar_chart(player)
    if fig:
        mono_label("Cognitive Bias Radar")
        import plotly.graph_objects as go
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    mono_label("Bias Breakdown")
    for key, name, accuracy, attempts in weakest:
        correct_n = int(accuracy * attempts)
        pct   = int(accuracy * 100)
        color = "#4da860" if accuracy >= 0.7 else ("#c9a227" if accuracy >= 0.4 else "#c80028")
        st.markdown(
            f'<div style="margin:10px 0;">'
            f'<div style="display:flex;justify-content:space-between;margin-bottom:4px;">'
            f'<span style="font-size:0.82rem;color:rgba(240,230,224,0.75);">{name}</span>'
            f'<span style="font-family:\'JetBrains Mono\',monospace;font-size:0.68rem;color:{color};">'
            f'{correct_n}/{attempts}</span></div>'
            f'<div style="background:rgba(255,255,255,0.04);height:2px;">'
            f'<div style="width:{pct}%;height:100%;background:{color};opacity:0.7;"></div>'
            f'</div></div>',
            unsafe_allow_html=True)

    gold_line()

    if weakest and weakest[0][2] < 1.0:
        worst_key = weakest[0][0]
        mono_label("Blind spot")
        st.markdown(
            f'<div class="panel-red">'
            f'<p style="color:rgba(240,230,224,0.8);margin:0 0 0.75rem;">'
            f'{BIAS_ADVICE[worst_key]["weakness_msg"]}</p>'
            f'<p style="color:rgba(200,0,40,0.6);font-size:0.8rem;margin:0;">'
            f'→ {BIAS_ADVICE[worst_key]["action"]}</p></div>',
            unsafe_allow_html=True)

    if strongest and strongest[0][2] > 0:
        best = strongest[0]
        mono_label("Strength")
        st.markdown(
            f'<div class="panel-green">'
            f'<p style="color:#4da860;margin:0;">Strongest on <b>{best[1]}</b> — {int(best[2]*100)}%</p>'
            f'</div>', unsafe_allow_html=True)

    gold_line()
    mono_label("Verdict")
    st.markdown(
        f'<div class="panel-gold">'
        f'<h2 style="font-size:1.25rem;margin-bottom:0.6rem;">{ending["title"]}</h2>'
        f'<p style="color:rgba(240,230,224,0.65);margin-bottom:0.75rem;">{ending["text"]}</p>'
        f'<p style="font-style:italic;color:rgba(201,162,39,0.4);font-size:0.82rem;margin:0;">'
        f'{ending["closing"]}</p></div>',
        unsafe_allow_html=True)

    earned_keys = [a["key"] for a in tracker.get_earned()]
    if earned_keys:
        show_achievements(earned_keys)

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("Save Results", use_container_width=True):
            st.success(f"Saved: {save_report(player)}")
    with c2:
        if st.button("Toolkit →", type="primary", use_container_width=True):
            st.session_state.phase = "toolkit"
            st.rerun()
    with c3:
        if st.button("Play Again", use_container_width=True):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()

# ── SCREEN: TOOLKIT ────────────────────────────────────────────────────────────

def screen_toolkit():
    player  = st.session_state.player
    weakest = player.get_weakest_biases()

    st.markdown(
        '<div style="text-align:center;margin:1rem 0 0.5rem;">'
        '<span style="font-family:\'JetBrains Mono\',monospace;font-size:0.6rem;'
        'letter-spacing:0.25em;color:rgba(201,162,39,0.4);">♦ &nbsp; DECISION TOOLKIT &nbsp; ♦</span>'
        '</div>', unsafe_allow_html=True)
    st.markdown(
        '<p style="text-align:center;color:rgba(201,162,39,0.25);'
        'font-family:\'JetBrains Mono\',monospace;font-size:0.65rem;margin-bottom:1.5rem;">'
        'Ordered by your weaknesses. Take this with you.</p>',
        unsafe_allow_html=True)

    if weakest:
        worst_key, worst_name, worst_acc, _ = weakest[0]
        bias_data = next((b for b in TOOLKIT_CONTENT["biases"] if b["name"] == worst_name), None)
        if bias_data:
            mono_label("Priority focus area")
            st.markdown(
                f'<div class="panel-red">'
                f'<div style="display:flex;justify-content:space-between;margin-bottom:0.75rem;">'
                f'<span style="font-size:0.9rem;color:#f0e6e0;">{worst_name}</span>'
                f'<span style="font-family:\'JetBrains Mono\',monospace;font-size:0.75rem;'
                f'color:#c80028;">{int(worst_acc*100)}%</span></div>'
                f'<p style="font-style:italic;color:rgba(240,230,224,0.55);margin:0 0 0.75rem;font-size:0.85rem;">'
                f'{bias_data["summary"]}</p>'
                + "".join(f'<p style="color:rgba(200,0,40,0.5);font-size:0.78rem;margin:3px 0;">♦ {f}</p>'
                          for f in bias_data["red_flags"])
                + '</div>', unsafe_allow_html=True)

    gold_line()
    mono_label("3-Step Rational Decision Method")
    for i, step in enumerate(TOOLKIT_CONTENT["three_step_method"], 1):
        st.markdown(
            f'<div class="panel-plain" style="display:flex;gap:1rem;align-items:flex-start;">'
            f'<span style="font-family:\'Cormorant Garamond\',serif;font-size:1.8rem;'
            f'color:rgba(201,162,39,0.4);line-height:1;flex-shrink:0;">{i}</span>'
            f'<p style="margin:0.2rem 0 0;color:rgba(240,230,224,0.65);font-size:0.88rem;line-height:1.6;">'
            f'{step}</p></div>',
            unsafe_allow_html=True)

    gold_line()
    mono_label("All 5 biases — ordered by your weakness")
    ordered_names = [w[1] for w in weakest]
    ordered_data  = sorted(TOOLKIT_CONTENT["biases"],
        key=lambda b: ordered_names.index(b["name"]) if b["name"] in ordered_names else 99)
    for bias in ordered_data:
        acc = next((w[2] for w in weakest if w[1] == bias["name"]), None)
        acc_str = f"  {int(acc*100)}%" if acc is not None else ""
        with st.expander(f"{bias['name']}{acc_str}"):
            st.markdown(f'*{bias["summary"]}*')
            for flag in bias["red_flags"]:
                st.write(f"— {flag}")

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("← Back to Report", use_container_width=True):
            st.session_state.phase = "report"
            st.rerun()
    with c2:
        if st.button("Save Toolkit (.txt)", use_container_width=True):
            st.success(f"Saved: {save_toolkit(player.name)}")
    with c3:
        if st.button("Play Again →", type="primary", use_container_width=True):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()

    if weakest and weakest[0][2] == 0.0:
        st.markdown(
            f'<p style="color:rgba(201,162,39,0.12);font-size:0.68rem;text-align:center;'
            f'font-family:\'JetBrains Mono\',monospace;margin-top:2rem;">'
            f'♦ {weakest[0][1]} at 0% — this bias owns you completely.'
            f' every confident decision you have ever made passed through this exact blind spot. ♦'
            f'</p>', unsafe_allow_html=True)

# ── Router ─────────────────────────────────────────────────────────────────────

def main():
    init_state()
    screens = {
        "start":        screen_start,
        "prep":         screen_prep,
        "playing":      screen_playing,
        "event_screen": screen_event,
        "reveal":       screen_reveal,
        "report":       screen_report,
        "toolkit":      screen_toolkit,
    }
    screens.get(st.session_state.phase, screen_start)()

if __name__ == "__main__":
    main()
