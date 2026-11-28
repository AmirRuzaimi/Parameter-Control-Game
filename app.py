import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="Parameter Control Simulator", layout="wide")

st.title("🎛️ Parameter Control Live Simulator")
st.caption("Interactive study tool based on Ts. Dr. Fakhitah Ridzuan's slides (Eiben & Smith framework)")

tab1, tab2 = st.tabs([
    "📉 Case Study 1: Mutation Step Size (σ)",
    "⚖️ Case Study 2: Constraint Penalty Weight (W)"
])

# ==========================================
# TAB 1: MUTATION STEP SIZE (σ)
# ==========================================
with tab1:
    st.subheader("Varying Mutation Step Size (σ) on a Multimodal Valley")
    st.markdown(
        "Goal: Minimize $f(x)$ toward **0.0** at coordinates `(0, 0)` using Gaussian mutation "
        "$x'_i = x_i + \\mathcal{N}(0, \\sigma)$."
    )

    col_ctrl, col_viz = st.columns([1, 2.3])

    with col_ctrl:
        sigma_mode = st.selectbox(
            "Select Parameter Control Strategy",
            [
                "0. Static Tuning (Fixed σ)",
                "1. Deterministic: σ(t) Schedule",
                "2. Adaptive: 1/5 Success Rule",
                "3. Self-Adaptive: Chromosome (x, σ)",
            ],
            key="sigma_mode",
        )
        pop_size = st.slider("Population Size", 10, 60, 25, key="pop1")
        generations = st.slider("Max Generations (T)", 20, 150, 60, key="gen1")
        init_sigma = st.slider("Initial Step Size (σ₀)", 0.1, 3.0, 1.5, 0.1, key="sig0")
        seed1 = st.number_input("Random Seed", value=42, step=1, key="seed1")

    def rastrigin(x):
        A = 10
        return A * len(x) + np.sum(x**2 - A * np.cos(2 * np.pi * x))

    rng1 = np.random.default_rng(int(seed1))
    pop = rng1.uniform(-5.12, 5.12, size=(pop_size, 2))
    sigmas = np.full(pop_size, init_sigma)
    tau = 1.0 / np.sqrt(4.0)

    best_fit_hist = []
    avg_sig_hist = []
    success_window = []

    for t in range(1, generations + 1):
        if sigma_mode.startswith("0."):
            current_sig = np.mean(sigmas)
        elif sigma_mode.startswith("1."):
            decayed = init_sigma * (1 - 0.98 * (t / generations))
            sigmas[:] = max(0.02, decayed)
            current_sig = sigmas[0]
        elif sigma_mode.startswith("2."):
            if t % 5 == 0 and len(success_window) > 0:
                rate = np.mean(success_window)
                if rate > 0.2:
                    sigmas *= 1.22
                elif rate < 0.2:
                    sigmas *= 0.82
                sigmas = np.clip(sigmas, 0.01, 3.5)
                success_window.clear()
            current_sig = np.mean(sigmas)
        else:
            sigmas = sigmas * np.exp(tau * rng1.normal(0, 1, size=pop_size))
            sigmas = np.clip(sigmas, 0.01, 3.5)
            current_sig = np.mean(sigmas)

        offspring = np.clip(pop + rng1.normal(0, sigmas[:, None], size=pop.shape), -5.12, 5.12)
        p_fit = np.array([rastrigin(ind) for ind in pop])
        c_fit = np.array([rastrigin(ind) for ind in offspring])

        success_window.extend((c_fit < p_fit).tolist())

        comb_pop = np.vstack([pop, offspring])
        comb_sig = np.concatenate([sigmas, sigmas])
        comb_fit = np.concatenate([p_fit, c_fit])

        idx = np.argsort(comb_fit)[:pop_size]
        pop, sigmas = comb_pop[idx], comb_sig[idx]

        best_fit_hist.append(comb_fit[idx[0]])
        avg_sig_hist.append(current_sig)

    with col_viz:
        m1, m2, m3 = st.columns(3)
        m1.metric("Final Best Error (Target = 0)", f"{best_fit_hist[-1]:.4f}")
        m2.metric("Final Avg Step Size (σ)", f"{avg_sig_hist[-1]:.4f}")
        m3.metric("Best Solution (x₁, x₂)", f"({pop[0,0]:.2f}, {pop[0,1]:.2f})")

        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**📉 Fitness Error Over Generations**")
            st.line_chart(pd.DataFrame({"Best Error": best_fit_hist}))
        with c2:
            st.markdown("**🎚️ Step Size (σ) Trajectory**")
            st.line_chart(pd.DataFrame({"Average σ": avg_sig_hist}))

        st.info(
            "**Observation:** Unlike static tuning, **Deterministic**, **Adaptive (1/5 rule)**, and "
            "**Self-Adaptive** strategies automatically shrink $\\sigma$ as individuals approach `(0, 0)`."
        )

# ==========================================
# TAB 2: CONSTRAINT PENALTY WEIGHT (W)
# ==========================================
with tab2:
    st.subheader("Varying Constraint Penalty Weight (W)")
    st.markdown(
        "Problem: Minimize $f(x) = x^2$ subject to constraint **$x \\ge 3.0$** "
        "(True valid optimum is **$x = 3.0$**, where $f(x) = 9.0$).  \n"
        "Evaluation formula: $\\text{eval}(x) = f(x) + W \\times \\max(0, 3.0 - x)^2$"
    )

    col_w_ctrl, col_w_viz = st.columns([1, 2.3])

    with col_w_ctrl:
        w_mode = st.selectbox(
            "Select Penalty Control Option",
            [
                "Option 1: Deterministic W(t) Schedule (Increases over time)",
                "Option 2: Adaptive W(t) Feedback (Increases if best is infeasible)",
                "Option 3: Self-Adaptive Chromosome (x, W) — Penalty Loophole",
            ],
            key="w_mode",
        )
        pop_w = st.slider("Population Size", 10, 50, 20, key="pop2")
        gen_w = st.slider("Generations (T)", 15, 100, 40, key="gen2")
        seed2 = st.number_input("Random Seed", value=7, step=1, key="seed2")

    rng2 = np.random.default_rng(int(seed2))
    x_pop = rng2.uniform(-2.0, 5.0, size=pop_w)
    w_pop = np.full(pop_w, 1.0)

    best_x_hist = []
    avg_w_hist = []
    violation_hist = []

    for t in range(1, gen_w + 1):
        if w_mode.startswith("Option 1"):
            # Deterministic: penalty weight grows steadily over generations
            w_pop[:] = 0.5 + 15.0 * (t / gen_w)
        elif w_mode.startswith("Option 2"):
            # Adaptive: increase W if current best violates x >= 3.0, else relax slightly
            curr_pen = np.maximum(0.0, 3.0 - x_pop) ** 2
            curr_eval = x_pop**2 + w_pop * curr_pen
            champ_idx = np.argmin(curr_eval)
            if x_pop[champ_idx] < 3.0:
                w_pop *= 1.25  # γ > 1
            else:
                w_pop *= 0.90  # β < 1
            w_pop = np.clip(w_pop, 0.1, 50.0)
        else:
            # Option 3: W is encoded directly inside the chromosome (x, W)
            w_pop = np.clip(w_pop + rng2.normal(0, 0.35, size=pop_w), 0.0, 20.0)

        x_off = np.clip(x_pop + rng2.normal(0, 0.4, size=pop_w), -2.0, 6.0)
        if w_mode.startswith("Option 3"):
            w_off = np.clip(w_pop + rng2.normal(0, 0.35, size=pop_w), 0.0, 20.0)
        else:
            w_off = w_pop.copy()

        p_eval = x_pop**2 + w_pop * (np.maximum(0.0, 3.0 - x_pop) ** 2)
        c_eval = x_off**2 + w_off * (np.maximum(0.0, 3.0 - x_off) ** 2)

        comb_x = np.concatenate([x_pop, x_off])
        comb_w = np.concatenate([w_pop, w_off])
        comb_eval = np.concatenate([p_eval, c_eval])

        keep = np.argsort(comb_eval)[:pop_w]
        x_pop, w_pop = comb_x[keep], comb_w[keep]

        best_x_hist.append(x_pop[0])
        avg_w_hist.append(np.mean(w_pop))
        violation_hist.append(max(0.0, 3.0 - x_pop[0]))

    with col_w_viz:
        wm1, wm2, wm3 = st.columns(3)
        wm1.metric("Best Found x (Valid Target ≥ 3.0)", f"{best_x_hist[-1]:.3f}")
        wm2.metric("Final Avg Penalty Weight (W)", f"{avg_w_hist[-1]:.3f}")
        status = "✅ Valid Solution" if best_x_hist[-1] >= 2.95 else "⚠️ Constraint Violated!"
        wm3.metric("Constraint Status", status)

        wc1, wc2 = st.columns(2)
        with wc1:
            st.markdown("**🎯 Best Solution $x$ (Must Stay ≥ 3.0)**")
            st.line_chart(pd.DataFrame({"Best x": best_x_hist, "Constraint Boundary (3.0)": [3.0]*gen_w}))
        with wc2:
            st.markdown("**⚖️ Penalty Weight ($W$) Over Time**")
            st.line_chart(pd.DataFrame({"Average W": avg_w_hist}))

        if w_mode.startswith("Option 3"):
            st.warning(
                "**Penalty Loophole Explained:** Because $W$ sits inside $\\text{eval}(x, W) = f(x) + W \\times \\text{penalty}(x)$, "
                "evolution discovers that shrinking **$W \\to 0$** artificially lowers the evaluation score even while $x$ slides into the invalid zone ($x < 3.0$)!"
            )
        else:
            st.success(
                "**Why This Works:** Because $W$ is controlled externally (via schedule or feedback) rather than inside the chromosome, "
                "individuals cannot lower $W$ themselves and must satisfy $x \\ge 3.0$."
            )
