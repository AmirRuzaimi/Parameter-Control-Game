import time
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="CYBER-DISPATCH // Parameter Control Arcade",
    page_icon="⚡",
    layout="wide",
)

# ==========================================
# CUSTOM ARCADE / CYBERPUNK UI STYLING
# ==========================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600;800&family=Inter:wght@400;600&display=swap');

    .stApp {
        background: radial-gradient(circle at 15% 15%, #161b33 0%, #090b16 55%, #05060c 100%);
        color: #e2e8f0;
        font-family: 'Inter', sans-serif;
    }

    /* Neon Title Banner */
    .arcade-banner {
        background: linear-gradient(135deg, rgba(14, 165, 233, 0.16), rgba(168, 85, 247, 0.18));
        border: 1px solid rgba(56, 189, 248, 0.45);
        box-shadow: 0 0 25px rgba(56, 189, 248, 0.18), inset 0 0 18px rgba(168, 85, 247, 0.12);
        border-radius: 16px;
        padding: 18px 24px;
        margin-bottom: 18px;
    }
    .arcade-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 2rem;
        font-weight: 800;
        letter-spacing: 1.5px;
        background: linear-gradient(90deg, #38bdf8, #c084fc, #f472b6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    .arcade-sub {
        color: #94a3b8;
        font-size: 0.95rem;
        margin-top: 4px;
    }

    /* Glowing HUD Stat Cards */
    .hud-card {
        background: rgba(15, 23, 42, 0.78);
        border: 1px solid rgba(56, 189, 248, 0.35);
        border-radius: 14px;
        padding: 14px 16px;
        text-align: center;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
    }
    .hud-label {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.72rem;
        letter-spacing: 1.2px;
        color: #38bdf8;
        text-transform: uppercase;
    }
    .hud-value {
        font-family: 'Orbitron', sans-serif;
        font-size: 1.55rem;
        font-weight: 800;
        color: #f8fafc;
        margin-top: 4px;
    }
    .hud-delta {
        font-size: 0.8rem;
        color: #34d399;
        margin-top: 2px;
    }

    /* Mission Quest Box */
    .quest-box {
        background: linear-gradient(90deg, rgba(245, 158, 11, 0.14), rgba(236, 72, 153, 0.12));
        border-left: 4px solid #f59e0b;
        border-radius: 10px;
        padding: 12px 16px;
        margin-bottom: 14px;
    }

    /* Sidebar Polish */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1224 0%, #080a14 100%);
        border-right: 1px solid rgba(168, 85, 247, 0.3);
    }

    /* Primary Launch Button */
    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #06b6d4, #8b5cf6);
        border: none;
        color: white;
        font-family: 'Orbitron', sans-serif;
        font-weight: 700;
        letter-spacing: 1px;
        padding: 0.65rem 1.2rem;
        border-radius: 12px;
        box-shadow: 0 0 18px rgba(139, 92, 246, 0.5);
        transition: all 0.2s ease;
    }
    div.stButton > button[kind="primary"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 0 26px rgba(6, 182, 212, 0.8);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# HEADER BANNER
# ==========================================
st.markdown(
    """
    <div class="arcade-banner">
        <div class="arcade-title">⚡ CYBER-DISPATCH: PARAMETER CONTROL ARCADE</div>
        <div class="arcade-sub">
            Evolutionary Delivery Routing Simulator • Test Static Tuning vs. Deterministic, Adaptive & Self-Adaptive AI
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# SIDEBAR GAME CONTROLLER
# ==========================================
st.sidebar.markdown("### 🎮 CONTROLLER DECK")

mission = st.sidebar.selectbox(
    "🏆 Select Class Mission",
    [
        "Free Play Sandbox",
        "Mission 1: The Static Trap (Try Fixed Rate = 0.85)",
        "Mission 2: Auto-Pilot Decay (Deterministic)",
        "Mission 3: Smart Radar Feedback (Adaptive)",
        "Mission 4: Self-Evolving Fleet (Self-Adaptive)",
    ],
)

strategy_options = [
    "0. Static Tuning (Fixed Rate)",
    "1. Deterministic: Time-Decay Schedule",
    "2. Adaptive: Stagnation Feedback",
    "3. Self-Adaptive: DNA-Encoded Rate",
]

# Auto-sync defaults when a preset mission is selected
default_idx = 0
default_rate = 0.65
if mission.startswith("Mission 1"):
    default_idx, default_rate = 0, 0.85
elif mission.startswith("Mission 2"):
    default_idx, default_rate = 1, 0.80
elif mission.startswith("Mission 3"):
    default_idx, default_rate = 2, 0.60
elif mission.startswith("Mission 4"):
    default_idx, default_rate = 3, 0.60

strategy = st.sidebar.selectbox("⚙️ AI Control Engine", strategy_options, index=default_idx)
num_stops = st.sidebar.slider("📍 City Drop-Off Nodes", 8, 22, 14)
pop_size = st.sidebar.slider("🚚 Drone Fleet Size (Population)", 12, 48, 24)
generations = st.sidebar.slider("⏱️ Max Generations (T)", 20, 120, 60)
base_rate = st.sidebar.slider("🎛️ Starting Mutation Intensity", 0.05, 0.95, default_rate, 0.05)
seed = st.sidebar.number_input("🎲 City Map Seed", value=42, step=1)
animate = st.sidebar.checkbox("🎬 Live Radar Animation", value=True)

launch = st.sidebar.button("🚀 LAUNCH DISPATCH", type="primary", use_container_width=True)

# ==========================================
# MISSION BRIEFING CALLOUT
# ==========================================
mission_notes = {
    "Free Play Sandbox": "Experiment freely! Compare how static vs. dynamic mutation rates untangle crossed delivery paths.",
    "Mission 1: The Static Trap (Try Fixed Rate = 0.85)": "Notice how a high fixed mutation rate keeps scrambling good routes instead of settling down!",
    "Mission 2: Auto-Pilot Decay (Deterministic)": "Mutation starts high for wide exploration, then shrinks on a strict timer for fine-tuning.",
    "Mission 3: Smart Radar Feedback (Adaptive)": "The AI monitors progress—if the fleet gets stuck, it boosts mutation; if improving, it tightens precision!",
    "Mission 4: Self-Evolving Fleet (Self-Adaptive)": "Every delivery route carries its own mutation gene inside its chromosome and evolves its own strategy!",
}
st.markdown(f'<div class="quest-box">🎯 <b>ACTIVE BRIEFING:</b> {mission_notes[mission]}</div>', unsafe_allow_html=True)

# ==========================================
# CITY MAP & EVOLUTION ENGINE
# ==========================================
rng = np.random.default_rng(int(seed))
depot = np.array([[5.0, 5.0]])
stops = rng.uniform(0.6, 9.4, size=(num_stops, 2))
coords = np.vstack([depot, stops])


def route_distance(perm):
    order = np.concatenate([[0], perm + 1, [0]])
    pts = coords[order]
    return float(np.sum(np.linalg.norm(np.diff(pts, axis=0), axis=1)))


def mutate_route(perm, rate, local_rng):
    new_perm = perm.copy()
    n = len(new_perm)
    num_swaps = 1 if local_rng.random() > rate else max(1, int(np.ceil(rate * (n / 2.2))))
    for _ in range(num_swaps):
        if rate < 0.25 and n > 1:
            i = int(local_rng.integers(0, n - 1))
            j = i + 1
        else:
            i, j = local_rng.choice(n, size=2, replace=False)
        new_perm[i], new_perm[j] = new_perm[j], new_perm[i]
    return new_perm


def build_neon_map(best_perm, gen_num, dist_val):
    order = np.concatenate([[0], best_perm + 1, [0]])
    route_pts = coords[order]

    fig = go.Figure()

    # Outer glowing route aura
    fig.add_trace(
        go.Scatter(
            x=route_pts[:, 0],
            y=route_pts[:, 1],
            mode="lines",
            line=dict(color="rgba(56, 189, 248, 0.25)", width=11),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Crisp neon route path
    fig.add_trace(
        go.Scatter(
            x=route_pts[:, 0],
            y=route_pts[:, 1],
            mode="lines+markers",
            name="Active Route",
            line=dict(color="#38bdf8", width=3),
            marker=dict(size=10, color="#c084fc", line=dict(color="#ffffff", width=1.5)),
            text=[f"Step {idx}" for idx in range(len(order))],
            hovertemplate="%{text}<br>(%{x:.2f}, %{y:.2f})<extra></extra>",
        )
    )

    # HQ Depot Star
    fig.add_trace(
        go.Scatter(
            x=[depot[0, 0]],
            y=[depot[0, 1]],
            mode="markers+text",
            name="HQ Depot",
            text=["HQ"],
            textposition="top center",
            textfont=dict(color="#fbbf24", size=12, family="Orbitron"),
            marker=dict(symbol="star", size=20, color="#fbbf24", line=dict(color="#ffffff", width=1.5)),
        )
    )

    fig.update_layout(
        title=dict(
            text=f"🛰️ LIVE CITY RADAR — GEN {gen_num} | DISTANCE: {dist_val:.2f} km",
            font=dict(family="Orbitron", size=14, color="#38bdf8"),
        ),
        paper_bgcolor="rgba(10, 15, 30, 0.85)",
        plot_bgcolor="rgba(6, 10, 22, 0.95)",
        xaxis=dict(range=[0, 10], showgrid=True, gridcolor="rgba(56, 189, 248, 0.12)", zeroline=False, title="Sector X"),
        yaxis=dict(range=[0, 10], showgrid=True, gridcolor="rgba(56, 189, 248, 0.12)", zeroline=False, title="Sector Y"),
        font=dict(color="#cbd5e1"),
        margin=dict(l=20, r=20, t=45, b=20),
        height=430,
        legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="right", x=1),
    )
    return fig


def build_telemetry_chart(dist_hist, rate_hist):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            y=dist_hist,
            mode="lines",
            name="Route Distance (km)",
            line=dict(color="#34d399", width=3),
            yaxis="y1",
        )
    )
    fig.add_trace(
        go.Scatter(
            y=rate_hist,
            mode="lines",
            name="Mutation Rate (Parameter)",
            line=dict(color="#f472b6", width=2.5, dash="dot"),
            yaxis="y2",
        )
    )
    fig.update_layout(
        title=dict(
            text="📊 TELEMETRY: DISTANCE VS. CONTROLLED PARAMETER",
            font=dict(family="Orbitron", size=13, color="#c084fc"),
        ),
        paper_bgcolor="rgba(10, 15, 30, 0.85)",
        plot_bgcolor="rgba(6, 10, 22, 0.95)",
        xaxis=dict(title="Generation", gridcolor="rgba(148, 163, 184, 0.12)"),
        yaxis=dict(title="Distance (km)", gridcolor="rgba(148, 163, 184, 0.12)", color="#34d399"),
        yaxis2=dict(title="Mutation Rate", overlaying="y", side="right", range=[0, 1.05], color="#f472b6"),
        font=dict(color="#cbd5e1"),
        margin=dict(l=20, r=20, t=45, b=20),
        height=430,
        legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="right", x=1),
    )
    return fig


# ==========================================
# RUN SIMULATION LOOP
# ==========================================
population = [rng.permutation(num_stops) for _ in range(pop_size)]
rates = np.full(pop_size, base_rate, dtype=float)

init_dist = min(route_distance(p) for p in population)
best_dist_history = []
rate_history = []
stagnation = 0
prev_best = float("inf")

hud_spot = st.empty()
col_map, col_chart = st.columns([1.15, 1])
map_spot = col_map.empty()
chart_spot = col_chart.empty()

step_interval = max(1, generations // 20) if animate else generations

for gen in range(1, generations + 1):
    # Update controlled parameter
    if strategy.startswith("0."):
        current_rate = float(np.mean(rates))
    elif strategy.startswith("1."):
        progress = (gen - 1) / max(1, generations - 1)
        scheduled = max(0.05, base_rate * (1.0 - 0.90 * progress))
        rates[:] = scheduled
        current_rate = scheduled
    elif strategy.startswith("2."):
        if stagnation >= 4:
            rates = np.clip(rates * 1.35, 0.05, 0.95)
            stagnation = 0
        else:
            rates = np.clip(rates * 0.92, 0.05, 0.95)
        current_rate = float(np.mean(rates))
    else:
        rates = np.clip(rates * np.exp(0.25 * rng.normal(0, 1, size=pop_size)), 0.05, 0.95)
        current_rate = float(np.mean(rates))

    candidates = list(population)
    cand_rates = list(rates)

    for idx in range(pop_size):
        child_rate = (
            float(np.clip(rates[idx] * (1.0 + 0.15 * rng.normal()), 0.05, 0.95))
            if strategy.startswith("3.")
            else float(rates[idx])
        )
        candidates.append(mutate_route(population[idx], child_rate, rng))
        cand_rates.append(child_rate)

    scored = sorted(zip(candidates, cand_rates), key=lambda item: route_distance(item[0]))
    population = [item[0] for item in scored[:pop_size]]
    rates = np.array([item[1] for item in scored[:pop_size]], dtype=float)

    best_route = population[0]
    best_d = route_distance(best_route)

    if best_d + 1e-6 < prev_best:
        stagnation = 0
        prev_best = best_d
    else:
        stagnation += 1

    best_dist_history.append(best_d)
    rate_history.append(current_rate)

    if gen % step_interval == 0 or gen == generations:
        improvement_pct = max(0.0, (init_dist - best_d) / init_dist * 100)
        if improvement_pct >= 42:
            rank, rank_color = "🏆 S-RANK", "#fbbf24"
        elif improvement_pct >= 30:
            rank, rank_color = "⚡ A-RANK", "#38bdf8"
        else:
            rank, rank_color = "🔧 B-RANK", "#94a3b8"

        with hud_spot.container():
            h1, h2, h3, h4 = st.columns(4)
            h1.markdown(
                f'<div class="hud-card"><div class="hud-label">Initial Distance</div>'
                f'<div class="hud-value">{init_dist:.1f} km</div><div class="hud-delta">Starting Chaos</div></div>',
                unsafe_allow_html=True,
            )
            h2.markdown(
                f'<div class="hud-card"><div class="hud-label">Best Route Distance</div>'
                f'<div class="hud-value">{best_d:.1f} km</div>'
                f'<div class="hud-delta">-{init_dist - best_d:.1f} km saved ({improvement_pct:.0f}%)</div></div>',
                unsafe_allow_html=True,
            )
            h3.markdown(
                f'<div class="hud-card"><div class="hud-label">Live Mutation Rate</div>'
                f'<div class="hud-value">{current_rate:.2f}</div><div class="hud-delta">{strategy.split(":")[0]}</div></div>',
                unsafe_allow_html=True,
            )
            h4.markdown(
                f'<div class="hud-card"><div class="hud-label">Efficiency Rank</div>'
                f'<div class="hud-value" style="color:{rank_color};">{rank}</div>'
                f'<div class="hud-delta">Gen {gen}/{generations}</div></div>',
                unsafe_allow_html=True,
            )

        map_spot.plotly_chart(build_neon_map(best_route, gen, best_d), use_container_width=True)
        chart_spot.plotly_chart(build_telemetry_chart(best_dist_history, rate_history), use_container_width=True)

        if animate and gen < generations:
            time.sleep(0.06)
