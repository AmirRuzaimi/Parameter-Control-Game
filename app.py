import streamlit as st
import numpy as np
import pandas as pd
import time

st.set_page_config(page_title="Parameter Control: Robot Arena", layout="wide")

st.title("🤖 Parameter Control: Live Robot Arena")
st.caption("Watch how Deterministic, Adaptive, and Self-Adaptive control guide robots to the target!")

# --- Arena Setup ---
TARGET = np.array([8.0, 8.0])
START = np.array([1.0, 1.0])
OBSTACLE = np.array([4.5, 4.5])
OBSTACLE_RADIUS = 1.6

def evaluate_robots(positions):
    # Distance to target + heavy penalty if inside the hazard zone
    dist_to_target = np.linalg.norm(positions - TARGET, axis=1)
    dist_to_obs = np.linalg.norm(positions - OBSTACLE, axis=1)
    penalty = np.where(dist_to_obs < OBSTACLE_RADIUS, (OBSTACLE_RADIUS - dist_to_obs) * 25.0, 0.0)
    return dist_to_target + penalty

# --- Sidebar Controls ---
st.sidebar.header("🎮 Control Panel")
strategy = st.sidebar.radio(
    "Choose Parameter Control Mode:",
    [
        "0. Static Tuning (Fixed Step Size)",
        "1. Deterministic Control: σ(t) Timer",
        "2. Adaptive Control: 1/5 Success Rule",
        "3. Self-Adaptive: DNA-Encoded σ",
    ],
)

pop_size = st.sidebar.slider("Number of Robots", 10, 40, 20)
generations = st.sidebar.slider("Generations (Steps)", 15, 60, 35)
init_sigma = st.sidebar.slider("Starting Step Size (σ₀)", 0.1, 2.5, 1.4, 0.1)
animate = st.sidebar.checkbox("🎬 Play Live Animation", value=True)

# --- Arena Drawing Helper ---
def render_arena(positions, gen, current_sigma, best_dist):
    # Build a clean 2D scatter dataframe for Streamlit's native chart
    df_robots = pd.DataFrame({
        "x": positions[:, 0],
        "y": positions[:, 1],
        "Type": ["🤖 Robot"] * len(positions),
        "Size": [90] * len(positions),
    })
    df_landmarks = pd.DataFrame({
        "x": [START[0], OBSTACLE[0], TARGET[0]],
        "y": [START[1], OBSTACLE[1], TARGET[1]],
        "Type": ["🚩 Start", "⛔ Hazard Zone", "🎯 Goal"],
        "Size": [180, 950, 260],
    })
    df_all = pd.concat([df_landmarks, df_robots], ignore_index=True)

    st.scatter_chart(
        df_all,
        x="x",
        y="y",
        color="Type",
        size="Size",
        height=430,
    )
    m1, m2, m3 = st.columns(3)
    m1.metric("Generation", f"{gen} / {generations}")
    m2.metric("Current Step Size (σ)", f"{current_sigma:.3f}")
    m3.metric("Closest Robot to Goal", f"{best_dist:.2f} m")

# --- Run Simulation ---
if st.button("🚀 Launch Robots!", type="primary") or "arena_init" not in st.session_state:
    st.session_state.arena_init = True
    rng = np.random.default_rng(42)

    robots = START + rng.normal(0, 0.25, size=(pop_size, 2))
    sigmas = np.full(pop_size, init_sigma)
    tau = 0.35
    success_window = []

    arena_placeholder = st.empty()

    for t in range(1, generations + 1):
        # Update Parameter (σ)
        if strategy.startswith("0."):
            disp_sigma = np.mean(sigmas)
        elif strategy.startswith("1."):
            # Deterministic schedule: smoothly shrink step size as time passes
            sigmas[:] = max(0.05, init_sigma * (1.0 - 0.95 * (t / generations)))
            disp_sigma = sigmas[0]
        elif strategy.startswith("2."):
            # Adaptive feedback: check every 3 generations
            if t % 3 == 0 and success_window:
                rate = np.mean(success_window)
                if rate > 0.2:
                    sigmas = np.clip(sigmas * 1.25, 0.05, 2.5)
                else:
                    sigmas = np.clip(sigmas * 0.75, 0.05, 2.5)
                success_window.clear()
            disp_sigma = np.mean(sigmas)
        else:
            # Self-Adaptive: each robot mutates its own personal σ gene
            sigmas = np.clip(sigmas * np.exp(tau * rng.normal(0, 1, size=pop_size)), 0.05, 2.5)
            disp_sigma = np.mean(sigmas)

        # Mutate robot positions
        offspring = np.clip(robots + rng.normal(0, sigmas[:, None], size=robots.shape), 0.0, 10.0)

        p_score = evaluate_robots(robots)
        c_score = evaluate_robots(offspring)
        success_window.extend((c_score < p_score).tolist())

        # Keep best half (survival selection)
        all_pos = np.vstack([robots, offspring])
        all_sig = np.concatenate([sigmas, sigmas])
        all_scr = np.concatenate([p_score, c_score])

        best_idx = np.argsort(all_scr)[:pop_size]
        robots, sigmas = all_pos[best_idx], all_sig[best_idx]

        best_dist = np.linalg.norm(robots[0] - TARGET)

        with arena_placeholder.container():
            render_arena(robots, t, disp_sigma, best_dist)

        if animate:
            time.sleep(0.08)

    # --- Post-Run Takeaway ---
    if strategy.startswith("0."):
        st.warning(
            "**Notice what happened with Static Tuning:** If `σ₀` is large (e.g., `1.5`), robots reach the goal fast "
            "but keep jittering around it! If `σ₀` is tiny (e.g., `0.2`), they crawl too slowly and get stuck near the hazard."
        )
    else:
        st.success(
            "**Parameter Control in Action!** Robots started with big exploratory jumps to get around the hazard zone, "
            "then automatically shrank `σ` near the goal to land right on top of 🎯!"
        )
