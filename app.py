import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Fitness Mountain — Conquer the Peak",
    page_icon="⛰️",
    layout="wide",
)

# ==========================================
# CUSTOM STYLING
# ==========================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;800&family=Inter:wght@400;500;600&display=swap');

    .stApp {
        background-color: #070c17;
        background-image:
            linear-gradient(rgba(56, 189, 248, 0.04) 1px, transparent 1px),
            linear-gradient(90deg, rgba(56, 189, 248, 0.04) 1px, transparent 1px),
            radial-gradient(circle at 50% 0%, rgba(14, 165, 233, 0.14), transparent 60%);
        background-size: 36px 36px, 36px 36px, 100% 100%;
        color: #e2e8f0;
        font-family: 'Inter', sans-serif;
    }

    .header-box {
        text-align: center;
        padding: 8px 0 14px 0;
    }
    .header-kicker {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.72rem;
        letter-spacing: 3.5px;
        color: #64748b;
        text-transform: uppercase;
    }
    .header-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 2.15rem;
        font-weight: 800;
        letter-spacing: 2px;
        color: #f8fafc;
        margin: 4px 0;
    }
    .header-sub {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.75rem;
        letter-spacing: 2.5px;
        color: #94a3b8;
        text-transform: uppercase;
    }

    .cta-banner {
        text-align: center;
        margin: 10px 0 18px 0;
    }
    .cta-heading {
        font-family: 'Orbitron', sans-serif;
        font-size: 1.45rem;
        font-weight: 800;
        letter-spacing: 1.2px;
        color: #fbbf24;
    }
    .cta-meta {
        color: #94a3b8;
        font-size: 0.92rem;
        margin-top: 4px;
    }

    .step-card {
        background: rgba(13, 22, 38, 0.88);
        border: 1px solid rgba(56, 189, 248, 0.22);
        border-radius: 12px;
        padding: 16px 14px;
        text-align: center;
        min-height: 132px;
    }
    .step-icon {
        font-size: 1.5rem;
        margin-bottom: 6px;
    }
    .step-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.78rem;
        letter-spacing: 1.2px;
        color: #f8fafc;
        margin-bottom: 6px;
    }
    .step-desc {
        color: #94a3b8;
        font-size: 0.84rem;
        line-height: 1.4;
    }

    .mode-card {
        background: rgba(13, 22, 38, 0.9);
        border: 1px solid rgba(56, 189, 248, 0.26);
        border-radius: 12px;
        padding: 18px 16px;
        text-align: center;
        margin-bottom: 10px;
    }
    .mode-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.95rem;
        font-weight: 700;
        color: #f8fafc;
        margin-bottom: 6px;
    }
    .mode-sub {
        color: #94a3b8;
        font-size: 0.86rem;
        line-height: 1.45;
    }

    .sec-label {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.72rem;
        letter-spacing: 1.5px;
        color: #38bdf8;
        text-transform: uppercase;
        margin: 14px 0 8px 0;
    }

    .info-card {
        background: rgba(13, 22, 38, 0.85);
        border: 1px solid rgba(56, 189, 248, 0.22);
        border-radius: 10px;
        padding: 12px 14px;
        margin-bottom: 12px;
    }
    .info-card-title {
        font-weight: 600;
        color: #38bdf8;
        font-size: 0.9rem;
        margin-bottom: 4px;
    }
    .info-card-body {
        color: #94a3b8;
        font-size: 0.82rem;
        line-height: 1.45;
    }

    .kpi-card {
        background: rgba(13, 22, 38, 0.88);
        border: 1px solid rgba(56, 189, 248, 0.24);
        border-radius: 10px;
        padding: 14px 18px;
        margin-bottom: 12px;
    }
    .kpi-label {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.68rem;
        letter-spacing: 1.4px;
        color: #94a3b8;
        text-transform: uppercase;
    }
    .kpi-val {
        font-family: 'Orbitron', sans-serif;
        font-size: 1.5rem;
        font-weight: 700;
        margin-top: 4px;
    }

    .trap-popup {
        background: linear-gradient(135deg, rgba(127, 29, 29, 0.55), rgba(30, 15, 35, 0.92));
        border: 1.5px solid #f87171;
        box-shadow: 0 0 24px rgba(248, 113, 113, 0.25);
        border-radius: 12px;
        padding: 16px 20px;
        margin-bottom: 14px;
    }
    .trap-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.95rem;
        font-weight: 800;
        color: #fca5a5;
        letter-spacing: 1px;
        margin-bottom: 6px;
    }
    .trap-body {
        color: #f1f5f9;
        font-size: 0.9rem;
        line-height: 1.45;
    }

    .feedback-box {
        background: rgba(15, 23, 42, 0.9);
        border: 1px solid rgba(250, 204, 21, 0.35);
        border-left: 3px solid #facc15;
        border-radius: 10px;
        padding: 12px 16px;
        margin-top: 10px;
        margin-bottom: 14px;
    }
    .feedback-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 0.7rem;
        letter-spacing: 1.3px;
        color: #facc15;
        text-transform: uppercase;
        margin-bottom: 4px;
    }
    .feedback-text {
        color: #e2e8f0;
        font-size: 0.9rem;
    }

    section[data-testid="stSidebar"] {
        background: rgba(9, 15, 28, 0.96);
        border-right: 1px solid rgba(56, 189, 248, 0.16);
    }

    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #0891b2, #0284c7);
        border: 1px solid rgba(56, 189, 248, 0.45);
        color: #ffffff;
        font-weight: 600;
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# CONSTANTS & LANDSCAPE FUNCTION
# ==========================================
MAX_MOVES = 30
TARGET_X = 79.0
DANGER_START_X = 88.0
TRAP_VALLEY_RANGE = (44.0, 54.0)  # Steep valley trap between peaks
NUM_CLIMBERS = 5
START_LIVES = 3

STRATEGY_DESCRIPTIONS = {
    "Deterministic": (
        "Deterministic Control",
        "Step size changes according to a predefined generation schedule.",
    ),
    "Adaptive": (
        "Adaptive Control",
        "Step size adapts using feedback from search progress (such as the 1/5 success rule).",
    ),
    "Self-Adaptive": (
        "Self-Adaptive Control",
        "Each candidate encodes its own step size (σ) and evolves it alongside position x.",
    ),
}


def fitness_fn(x):
    x = np.asarray(x, dtype=float)
    peak_local = 62.0 * np.exp(-((x - 27.0) ** 2) / (2.0 * 9.5**2))
    peak_global = 98.0 * np.exp(-((x - TARGET_X) ** 2) / (2.0 * 10.5**2))
    base_slope = 0.06 * x + 12.0
    return base_slope + peak_local + peak_global


def hit_trap(x_val):
    in_danger = x_val > DANGER_START_X
    in_valley_trap = TRAP_VALLEY_RANGE[0] <= x_val <= TRAP_VALLEY_RANGE[1]
    if in_danger:
        return True, f"Overshot into the Danger Zone (x = {x_val:.1f} > {DANGER_START_X:.0f})!"
    if in_valley_trap:
        return True, f"Slipped into the Steep Valley Trap (x = {x_val:.1f} inside {TRAP_VALLEY_RANGE[0]:.0f}–{TRAP_VALLEY_RANGE[1]:.0f})!"
    return False, ""


def build_landscape_fig(pop_x, best_x, show_traps=True):
    x_grid = np.linspace(0, 100, 320)
    y_grid = fitness_fn(x_grid)
    pop_y = fitness_fn(pop_x)
    best_y = float(fitness_fn(best_x))
    target_y = float(fitness_fn(TARGET_X))

    fig = go.Figure()

    if show_traps:
        fig.add_vrect(
            x0=TRAP_VALLEY_RANGE[0],
            x1=TRAP_VALLEY_RANGE[1],
            fillcolor="rgba(245, 158, 11, 0.12)",
            line_width=0,
        )
        fig.add_annotation(
            x=49,
            y=46,
            text="VALLEY TRAP",
            showarrow=False,
            font=dict(size=9, color="#fbbf24", family="Orbitron"),
        )
        fig.add_vrect(
            x0=DANGER_START_X,
            x1=100,
            fillcolor="rgba(239, 68, 68, 0.15)",
            line_width=0,
        )
        fig.add_annotation(
            x=94,
            y=114,
            text="DANGER ZONE",
            showarrow=False,
            font=dict(size=9.5, color="#f87171", family="Orbitron"),
        )

    fig.add_trace(
        go.Scatter(
            x=x_grid,
            y=y_grid,
            mode="lines",
            name="Fitness Curve",
            line=dict(color="#22d3ee", width=3),
            hoverinfo="skip",
            showlegend=False,
        )
    )
    fig.add_trace(
        go.Scatter(
            x=pop_x,
            y=pop_y,
            mode="markers",
            name="Climbers / Population",
            marker=dict(size=8, color="#38bdf8", opacity=0.8),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[best_x],
            y=[best_y],
            mode="markers",
            name="Best individual",
            marker=dict(size=13, color="#0f172a", line=dict(color="#38bdf8", width=3)),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[TARGET_X],
            y=[target_y],
            mode="markers",
            name="Global optimum (79)",
            marker=dict(symbol="star", size=15, color="#facc15"),
        )
    )

    fig.add_annotation(
        x=27,
        y=float(fitness_fn(27)),
        text="SMALL PEAK<br>Local Optimum ~27",
        showarrow=True,
        arrowhead=2,
        arrowsize=1,
        arrowwidth=1.2,
        arrowcolor="#94a3b8",
        ax=0,
        ay=-32,
        font=dict(size=9.5, color="#cbd5e1", family="Orbitron"),
    )
    fig.add_annotation(
        x=TARGET_X,
        y=target_y,
        text="HIGHEST PEAK<br>Global Optimum 79",
        showarrow=False,
        yshift=22,
        font=dict(size=9.5, color="#facc15", family="Orbitron"),
    )

    fig.update_layout(
        paper_bgcolor="rgba(10, 18, 32, 0.88)",
        plot_bgcolor="rgba(7, 13, 24, 0.95)",
        xaxis=dict(
            title="Mountain Position — Candidate Solution (x)",
            range=[0, 100],
            gridcolor="rgba(148, 163, 184, 0.12)",
            color="#94a3b8",
        ),
        yaxis=dict(
            title="Fitness",
            range=[0, 128],
            gridcolor="rgba(148, 163, 184, 0.12)",
            color="#94a3b8",
        ),
        font=dict(color="#cbd5e1"),
        margin=dict(l=20, r=20, t=16, b=62),
        height=330,
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.22,
            xanchor="center",
            x=0.5,
            font=dict(size=11),
        ),
    )
    return fig


def compute_next_sigma(strategy, move_num, init_sigma, current_sigma, success_rate, rng):
    if move_num >= MAX_MOVES:
        return float(current_sigma)
    if strategy == "Deterministic":
        progress = move_num / MAX_MOVES
        return float(max(0.5, init_sigma * (1.0 - 0.92 * progress)))
    if strategy == "Adaptive":
        if success_rate > 0.20:
            return float(np.clip(current_sigma * 1.20, 0.5, 35.0))
        if success_rate < 0.20:
            return float(np.clip(current_sigma * 0.80, 0.5, 35.0))
        return float(np.clip(current_sigma, 0.5, 35.0))
    return float(np.clip(current_sigma * np.exp(0.15 * rng.normal()), 0.5, 35.0))


def init_game_state(game_mode, strategy, init_sigma):
    count = NUM_CLIMBERS if game_mode == "Challenge" else 10
    pop_x = np.linspace(4.0, 16.0, count)
    pop_sigma = np.full(count, float(init_sigma), dtype=float)
    fit_vals = fitness_fn(pop_x)
    best_idx = int(np.argmax(fit_vals))

    st.session_state.game = {
        "mode": game_mode,
        "move": 0,
        "lives": START_LIVES,
        "strategy": strategy,
        "init_sigma": float(init_sigma),
        "pop_x": pop_x,
        "pop_sigma": pop_sigma,
        "next_sigma": float(init_sigma),
        "best_x": float(pop_x[best_idx]),
        "best_fit": float(fit_vals[best_idx]),
        "trap_popup": None,  # Holds dict when a trap is triggered in Challenge mode
        "feedback": "Ready to begin. Press Next Generation to start evolving your population.",
        "history": [
            {
                "Move": 0,
                "Best Fitness": round(float(fit_vals[best_idx]), 2),
                "Best Position (x)": round(float(pop_x[best_idx]), 2),
                "Step Size (σ)": round(float(init_sigma), 2),
                "Lives": START_LIVES,
            }
        ],
    }


def step_game(strategy, init_sigma):
    g = st.session_state.game
    if g["trap_popup"] is not None:
        return
    if g["move"] >= MAX_MOVES:
        g["feedback"] = "Reached 30/30 moves! Press Reset to start another run."
        return
    if g["mode"] == "Challenge" and g["lives"] <= 0:
        g["trap_popup"] = {
            "reason": "No lives remaining!",
            "game_over": True,
        }
        return

    rng = np.random.default_rng(100 + g["move"] + int(init_sigma * 10))
    pop_x = g["pop_x"]
    pop_sigma = g["pop_sigma"]
    parent_fit = fitness_fn(pop_x)

    new_move = g["move"] + 1
    if strategy == "Deterministic":
        progress = new_move / MAX_MOVES
        step_vec = np.full_like(pop_x, max(0.5, init_sigma * (1.0 - 0.92 * progress)))
        child_sigma = step_vec.copy()
    elif strategy == "Adaptive":
        step_vec = np.full_like(pop_x, g["next_sigma"])
        child_sigma = step_vec.copy()
    else:
        child_sigma = np.clip(pop_sigma * np.exp(0.22 * rng.normal(0, 1, size=len(pop_x))), 0.5, 35.0)
        step_vec = child_sigma

    cand_x = np.clip(pop_x + rng.normal(0.0, step_vec), 0.0, 100.0)
    cand_fit = fitness_fn(cand_x)
    success_rate = float(np.mean(cand_fit > parent_fit))

    all_x = np.concatenate([pop_x, cand_x])
    all_s = np.concatenate([pop_sigma, child_sigma])
    all_f = np.concatenate([parent_fit, cand_fit])
    top_idx = np.argsort(all_f)[::-1][: len(pop_x)]

    next_pop_x = all_x[top_idx]
    next_pop_s = all_s[top_idx]
    best_x = float(next_pop_x[0])
    best_fit = float(all_f[top_idx[0]])

    if strategy == "Self-Adaptive":
        next_sig = float(np.mean(next_pop_s))
    else:
        next_sig = compute_next_sigma(strategy, new_move, init_sigma, g["next_sigma"], success_rate, rng)

    lives = g["lives"]
    trap_triggered = None
    if g["mode"] == "Challenge":
        triggered, reason = hit_trap(best_x)
        if triggered:
            lives = max(0, lives - 1)
            # Pull climber back safely toward peak/start when continuing
            next_pop_x[0] = min(best_x, TARGET_X - 4.0) if best_x > DANGER_START_X else 18.0
            best_x = float(next_pop_x[0])
            best_fit = float(fitness_fn(best_x))
            trap_triggered = {
                "reason": reason,
                "lives_left": lives,
                "game_over": lives <= 0,
            }

    g["move"] = new_move
    g["lives"] = lives
    g["pop_x"] = next_pop_x
    g["pop_sigma"] = next_pop_s
    g["next_sigma"] = next_sig
    g["best_x"] = best_x
    g["best_fit"] = best_fit
    g["trap_popup"] = trap_triggered
    g["feedback"] = (
        f"Move {new_move}/{MAX_MOVES} ({strategy}): Best x = {best_x:.2f}, Fitness = {best_fit:.2f}, "
        f"Next σ = {next_sig:.2f}."
    )
    g["history"].append(
        {
            "Move": new_move,
            "Best Fitness": round(best_fit, 2),
            "Best Position (x)": round(best_x, 2),
            "Step Size (σ)": round(next_sig, 2),
            "Lives": lives,
        }
    )


if "screen" not in st.session_state:
    st.session_state.screen = "start"
if "completed_powers" not in st.session_state:
    st.session_state.completed_powers = set()

# ==========================================
# SCREEN 1: PRE-GAME START SCREEN
# ==========================================
if st.session_state.screen == "start":
    st.markdown(
        """
        <div class="header-box">
            <div class="header-kicker">E V O L U T I O N A R Y &nbsp; C O M P U T A T I O N</div>
            <div class="header-title">FITNESS MOUNTAIN</div>
            <div class="header-sub">C O N Q U E R &nbsp; T H E &nbsp; P E A K</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.plotly_chart(
        build_landscape_fig(np.array([10.0]), best_x=10.0, show_traps=True),
        use_container_width=True,
    )

    st.markdown(
        """
        <div class="cta-banner">
            <div class="cta-heading">REACH THE GOLDEN FLAG!</div>
            <div class="cta-meta">5 climbers · 3 lives · 30 moves</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    s1, s2, s3 = st.columns(3, gap="medium")
    with s1:
        st.markdown(
            """
            <div class="step-card">
                <div class="step-icon">⚡</div>
                <div class="step-title">01 · CHOOSE POWER</div>
                <div class="step-desc">Choose how your team's jump power changes.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with s2:
        st.markdown(
            """
            <div class="step-card">
                <div class="step-icon">🧗</div>
                <div class="step-title">02 · JUMP</div>
                <div class="step-desc">Set your starting power and lead five climbers.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with s3:
        st.markdown(
            """
            <div class="step-card">
                <div class="step-icon">🚩</div>
                <div class="step-title">03 · HIT THE FLAG</div>
                <div class="step-desc">Target peak at 79. Traps &amp; overshoot cost a life in Challenge Mode.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")
    m_left, m_right = st.columns(2, gap="large")
    with m_left:
        st.markdown(
            """
            <div class="mode-card">
                <div class="mode-title">🎮 PRACTICE MODE</div>
                <div class="mode-sub">No trap penalties—explore freely and reset manually anytime.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("START PRACTICE", type="primary", use_container_width=True):
            init_game_state("Practice", "Deterministic", 22)
            st.session_state.screen = "arena"
            st.rerun()

    with m_right:
        done_count = len(st.session_state.completed_powers)
        st.markdown(
            f"""
            <div class="mode-card">
                <div class="mode-title">🏆 CHALLENGE MODE</div>
                <div class="mode-sub">3 lives, trap alerts &amp; continue/restart choices.<br>Completed: {done_count}/3</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("START CHALLENGE", type="primary", use_container_width=True):
            init_game_state("Challenge", "Deterministic", 22)
            st.session_state.screen = "arena"
            st.rerun()

# ==========================================
# SCREEN 2: LIVE FITNESS MOUNTAIN ARENA
# ==========================================
else:
    st.markdown(
        """
        <div class="header-box">
            <div class="header-kicker">E V O L U T I O N A R Y &nbsp; C O M P U T A T I O N</div>
            <div class="header-title">FITNESS MOUNTAIN</div>
            <div class="header-sub">T H E &nbsp; P A R A M E T E R &nbsp; C O N T R O L &nbsp; C H A L L E N G E</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if "game" not in st.session_state:
        init_game_state("Challenge", "Deterministic", 22)

    g = st.session_state.game
    is_locked_by_trap = (g["mode"] == "Challenge") and (g["trap_popup"] is not None)

    with st.sidebar:
        if st.button("← Back to Start Screen", use_container_width=True):
            st.session_state.screen = "start"
            st.rerun()

        st.markdown('<div class="sec-label">01 / CONTROL PANEL</div>', unsafe_allow_html=True)
        strategy = st.radio(
            "Parameter Control Strategy",
            ["Deterministic", "Adaptive", "Self-Adaptive"],
            index=["Deterministic", "Adaptive", "Self-Adaptive"].index(g["strategy"]),
            disabled=is_locked_by_trap,
        )
        if strategy != g["strategy"]:
            init_game_state(g["mode"], strategy, g["init_sigma"])
            g = st.session_state.game

        desc_title, desc_body = STRATEGY_DESCRIPTIONS[strategy]
        st.markdown(
            f'<div class="info-card"><div class="info-card-title">{desc_title}</div>'
            f'<div class="info-card-body">{desc_body}</div></div>',
            unsafe_allow_html=True,
        )

        init_sigma = st.slider(
            "Initial Mutation Step Size (σ)",
            min_value=1,
            max_value=30,
            value=int(g["init_sigma"]),
            step=1,
            disabled=is_locked_by_trap,
        )
        st.caption("Large σ: exploration  |  Small σ: refinement")

        st.markdown('<div class="sec-label">02 / GAME CONTROLS</div>', unsafe_allow_html=True)
        if st.button(
            "▶ Next Generation",
            type="primary",
            use_container_width=True,
            disabled=is_locked_by_trap,
        ):
            step_game(strategy, init_sigma)
            if abs(st.session_state.game["best_x"] - TARGET_X) <= 4.0:
                st.session_state.completed_powers.add(strategy)
            st.rerun()

        b1, b2 = st.columns(2)
        with b1:
            if st.button("⏭ Run All", use_container_width=True, disabled=is_locked_by_trap):
                while (
                    st.session_state.game["move"] < MAX_MOVES
                    and st.session_state.game["lives"] > 0
                    and st.session_state.game["trap_popup"] is None
                ):
                    step_game(strategy, init_sigma)
                if abs(st.session_state.game["best_x"] - TARGET_X) <= 4.0:
                    st.session_state.completed_powers.add(strategy)
                st.rerun()
        with b2:
            if st.button("↺ Reset", use_container_width=True):
                init_game_state(g["mode"], strategy, init_sigma)
                st.rerun()

        st.markdown('<div class="sec-label">03 / YOUR MISSION</div>', unsafe_allow_html=True)
        mission_txt = (
            "Challenge Mode: Hit peak 79 within 30 moves. Traps cost 1 of your 3 lives and trigger a choice prompt."
            if g["mode"] == "Challenge"
            else "Practice Mode: Test strategies freely with no trap penalties; use Reset whenever you want a clean slate."
        )
        st.markdown(
            f'<div class="info-card"><div class="info-card-body">{mission_txt}</div></div>',
            unsafe_allow_html=True,
        )

    g = st.session_state.game

    # Trap Pop-Up Banner (Challenge Mode only)
    if g["mode"] == "Challenge" and g["trap_popup"] is not None:
        popup = g["trap_popup"]
        heading = "💀 OUT OF LIVES — RUN ENDED" if popup["game_over"] else "🪤 TRAP TRIGGERED — −1 LIFE"
        sub_msg = (
            f"{popup['reason']} Choose <b>Restart Run</b> to try again with 3 lives."
            if popup["game_over"]
            else f"{popup['reason']} Lives remaining: <b>{popup['lives_left']}/3</b>. What would you like to do?"
        )
        st.markdown(
            f'<div class="trap-popup"><div class="trap-title">{heading}</div>'
            f'<div class="trap-body">{sub_msg}</div></div>',
            unsafe_allow_html=True,
        )
        c_act1, c_act2, _ = st.columns([1, 1, 2])
        if not popup["game_over"]:
            with c_act1:
                if st.button("▶ Continue Level", type="primary", use_container_width=True):
                    g["trap_popup"] = None
                    g["feedback"] = f"Continuing level with {g['lives']} life/lives left."
                    st.rerun()
        with c_act2:
            if st.button("↺ Restart Run", use_container_width=True):
                init_game_state("Challenge", strategy, init_sigma)
                st.rerun()

    left_col, right_col = st.columns([1.05, 2.25], gap="medium")

    with left_col:
        st.markdown(
            f'<div class="kpi-card"><div class="kpi-label">GENERATION / MOVES</div>'
            f'<div class="kpi-val" style="color:#38bdf8;">{g["move"]}/{MAX_MOVES}</div></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="kpi-card"><div class="kpi-label">NEXT STEP SIZE (σ)</div>'
            f'<div class="kpi-val" style="color:#c084fc;">{g["next_sigma"]:.2f}</div></div>',
            unsafe_allow_html=True,
        )
        if g["mode"] == "Challenge":
            hearts = "❤️" * g["lives"] + "🖤" * (START_LIVES - g["lives"])
            st.markdown(
                f'<div class="kpi-card"><div class="kpi-label">LIVES REMAINING</div>'
                f'<div class="kpi-val" style="color:#f87171;">{hearts}</div></div>',
                unsafe_allow_html=True,
            )

    with right_col:
        st.markdown(
            f'<div class="kpi-card"><div class="kpi-label">BEST FITNESS</div>'
            f'<div class="kpi-val" style="color:#f59e0b;">{g["best_fit"]:.2f}</div></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="kpi-card"><div class="kpi-label">BEST POSITION</div>'
            f'<div class="kpi-val" style="color:#22d3ee;">{g["best_x"]:.2f}</div></div>',
            unsafe_allow_html=True,
        )

        st.markdown('<div class="sec-label">04 / FITNESS LANDSCAPE</div>', unsafe_allow_html=True)
        st.plotly_chart(
            build_landscape_fig(g["pop_x"], g["best_x"], show_traps=(g["mode"] == "Challenge")),
            use_container_width=True,
        )

        st.markdown(
            f'<div class="feedback-box"><div class="feedback-title">LIVE EVOLUTION FEEDBACK</div>'
            f'<div class="feedback-text">{g["feedback"]}</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("---")
    p1, p2, p3 = st.columns(3)
    hist_df = pd.DataFrame(g["history"])

    with p1:
        with st.expander("📊 Performance Analysis", expanded=False):
            st.line_chart(hist_df.set_index("Move")[["Best Fitness", "Step Size (σ)"]])

    with p2:
        with st.expander("🧬 Population Details", expanded=False):
            pop_df = pd.DataFrame({
                "Climber": [f"Climber #{i + 1}" for i in range(len(g["pop_x"]))],
                "Position (x)": np.round(g["pop_x"], 2),
                "Step Size (σ)": np.round(g["pop_sigma"], 2),
                "Fitness": np.round(fitness_fn(g["pop_x"]), 2),
            })
            st.dataframe(pop_df, use_container_width=True, hide_index=True)

    with p3:
        with st.expander("📘 Learning Guide", expanded=False):
            st.markdown(
                "- **Deterministic:** Follows a fixed schedule over generations without feedback.\n"
                "- **Adaptive:** Adjusts `σ` using feedback from search progress.\n"
                "- **Self-Adaptive:** Evolves `σ` directly inside each individual's representation."
            )
