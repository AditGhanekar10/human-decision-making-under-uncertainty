from pathlib import Path
from data_loader import load_human_bandit
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

# Resolve project root
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "human_bandit" / "human_bandit_real.csv"
FIGURE_PATH = PROJECT_ROOT / "outputs" / "figures" / "explorer_exploiter_clusters.png"

# Load standardized data
df = load_human_bandit(DATA_PATH)

# Sort correctly
df = df.sort_values(["subject_id", "trial"]).reset_index(drop=True)

# ----------------------
# Compute exploration flags
# ----------------------
df["is_exploration"] = False

for subject_id, group in df.groupby("subject_id"):
    seen = set()
    for idx, arm in zip(group.index, group["arm"]):
        df.loc[idx, "is_exploration"] = arm not in seen
        seen.add(arm)

# ----------------------
# Subject-level features
# ----------------------
features = df.groupby("subject_id").agg(
    exploration_rate=("is_exploration", "mean"),
    unique_arms=("arm", "nunique"),
    mean_reward=("reward", "mean"),
    reward_std=("reward", "std"),
)

# ----------------------
# Standardize + Cluster
# ----------------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(features)

kmeans = KMeans(n_clusters=2, random_state=42)
clusters = kmeans.fit_predict(X_scaled)

features["cluster"] = clusters

# ----------------------
# PCA for visualization
# ----------------------
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# ----------------------
# Plot
# ----------------------
plt.figure()
plt.scatter(X_pca[:, 0], X_pca[:, 1], c=clusters)
plt.xlabel("PC 1")
plt.ylabel("PC 2")
plt.title("Explorers vs Exploiters (Human Decision-Making)")
plt.savefig(FIGURE_PATH, dpi=300, bbox_inches="tight")
plt.show()

print(f"Figure saved to: {FIGURE_PATH}")
