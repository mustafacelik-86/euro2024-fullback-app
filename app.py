import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# -------------------------------------------------------------------
# Load Data (Upload your CSV or reference your dataframe here)
# -------------------------------------------------------------------
st.title("Euro 2024 Full-Back Comparison App")

st.write("""
This mini-app compares Marc Cucurella to other full-backs (180+ min) 
from Euro 2024 using key defensive metrics and Z-Scores.
""")

uploaded = st.file_uploader("Upload fb_summary_with_height.csv", type=["csv"])

if uploaded:
    df = pd.read_csv(uploaded)

    # Player selector -------------------------------------------------
    all_players = df["player"].unique().tolist()
    player_choice = st.selectbox("Select a full-back", all_players, index=all_players.index("Marc Cucurella Saseta") if "Marc Cucurella Saseta" in all_players else 0)

    player_row = df[df["player"] == player_choice].iloc[0]

    st.subheader(f"📊 Player Metrics — {player_choice}")

    col1, col2, col3 = st.columns(3)
    col1.metric("Pressures/90", f"{player_row.pressures_per90:.2f}")
    col2.metric("Recoveries/90", f"{player_row.recoveries_per90:.2f}")
    col3.metric("Interceptions/90", f"{player_row.interceptions_per90:.2f}")

    col4, col5, col6 = st.columns(3)
    col4.metric("Aerial Actions/90", f"{player_row.aerial_actions_per90:.2f}")
    col5.metric("Aerial Success %", f"{player_row.aerial_success_pct*100:.1f}%")
    col6.metric("Ground Duels/90", f"{player_row.ground_duels_per90:.2f}")

    # -------------------------------------------------------------------
    # Radar Chart: Cucurella vs Tall FB Avg vs All FB Avg
    # -------------------------------------------------------------------
    st.subheader("🔍 Radar Chart Comparison")

    metrics = [
        "aerial_actions_per90_z", "aerial_success_pct_z", "ground_duels_per90_z",
        "ground_win_pct_z", "pressures_per90_z", "recoveries_per90_z",
        "interceptions_per90_z", "clearances_per90_z"
    ]

    labels = [
        "Aerial Actions/90", "Aerial Success %", "Ground Duels/90",
        "Ground Win %", "Pressures/90", "Recoveries/90",
        "Interceptions/90", "Clearances/90"
    ]

    # Averages
    all_avg = df[metrics].mean().values.tolist()
    tall_avg = df[df["height_cm"] >= 185][metrics].mean().values.tolist()

    # Selected player
    p_vals = player_row[metrics].values.tolist()

    # Close radar loop
    all_avg.append(all_avg[0])
    tall_avg.append(tall_avg[0])
    p_vals.append(p_vals[0])

    angles = np.linspace(0, 2*np.pi, len(labels), endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))

    ax.plot(angles, all_avg, "--", color="gray", label="All FB Avg (Z=0)")
    ax.fill(angles, all_avg, color="gray", alpha=0.08)

    ax.plot(angles, tall_avg, color="#1f77b4", label="Tall FB Avg (≥185 cm)")
    ax.fill(angles, tall_avg, color="#1f77b4", alpha=0.15)

    ax.plot(angles, p_vals, color="#E74C3C", label=player_choice)
    ax.fill(angles, p_vals, color="#E74C3C", alpha=0.25)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylim(-2.5, 2.5)
    ax.set_title("Defensive Profile (Z-Scores)", pad=20, fontsize=14)
    ax.legend(loc="upper right", bbox_to_anchor=(1.25, 1.15), fontsize=9)

    st.pyplot(fig)

    # -------------------------------------------------------------------
    # Height vs Aerial Success Scatter
    # -------------------------------------------------------------------
    st.subheader("📈 Height vs Aerial Success Rate")

    fig2, ax2 = plt.subplots(figsize=(8, 5))
    ax2.scatter(df["height_cm"], df["aerial_success_pct"]*100,
                color="lightblue", edgecolor="steelblue", s=80)

    # Highlight selected player
    ax2.scatter(player_row.height_cm,
                player_row.aerial_success_pct*100,
                color="red", s=200, label=player_choice)

    ax2.annotate(player_choice,
                 xy=(player_row.height_cm, player_row.aerial_success_pct*100),
                 xytext=(player_row.height_cm + 1, player_row.aerial_success_pct*100 + 5),
                 fontsize=9,
                 bbox=dict(boxstyle="round,pad=0.4", fc="white", ec="red"))

    ax2.set_xlabel("Height (cm)")
    ax2.set_ylabel("Aerial Success Rate (%)")
    ax2.grid(alpha=0.3)
    st.pyplot(fig2)

else:
    st.info("📁 Please upload your `fb_summary_with_height.csv` to begin.")
