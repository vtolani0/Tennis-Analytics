import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("atp_matches_2025.csv")

# Clean missing values
data = data.dropna(subset=[
    "w_ace", "l_ace",
    "w_svpt", "l_svpt",
    "w_1stWon", "w_2ndWon",
    "l_1stWon", "l_2ndWon"
])

# -------------------------
# METRIC 1: Aces
# -------------------------
winner_aces = data["w_ace"].mean()
loser_aces = data["l_ace"].mean()

# -------------------------
# METRIC 2: Serve Win Rate (%)
# -------------------------
winner_serve_win_rate = (
    (data["w_1stWon"] + data["w_2ndWon"]) / data["w_svpt"]
) * 100

loser_serve_win_rate = (
    (data["l_1stWon"] + data["l_2ndWon"]) / data["l_svpt"]
) * 100

winner_serve_win_rate_mean = winner_serve_win_rate.mean()
loser_serve_win_rate_mean = loser_serve_win_rate.mean()

# -------------------------
# PLOT
# -------------------------
fig, axes = plt.subplots(1, 2, figsize=(11, 4))

# Graph 1: Aces
axes[0].bar(["Winners", "Losers"], [winner_aces, loser_aces])
axes[0].set_title("Average Aces")
axes[0].set_ylabel("Aces per Match")

# Graph 2: Serve Win Rate
axes[1].bar(
    ["Winners", "Losers"],
    [winner_serve_win_rate_mean, loser_serve_win_rate_mean]
)
axes[1].set_title("Serve Win Rate")
axes[1].set_ylabel("Win Rate (%)")
axes[1].set_ylim(0, 100)

# Overall title
fig.suptitle("ATP 2025: Serving Performance (Winners vs Losers)")

plt.tight_layout()
plt.show()