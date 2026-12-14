# Project 02: Data Visualization with Matplotlib & Seaborn
# Author: Abhijeet Kumar Prajapati

import matplotlib.pyplot as plt
import seaborn as sns

# Set overall visual theme and custom palette
sns.set_theme(style="whitegrid", palette="viridis")

# Load built-in Penguins dataset
df = sns.load_dataset("penguins").dropna()

# Create a 2x2 dashboard figure
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Penguin Morphology & Species Visual Analysis", fontsize=16, fontweight="bold")

# 1. Bar Chart: Average Body Mass by Species & Sex
sns.barplot(
    data=df,
    x="species",
    y="body_mass_g",
    hue="sex",
    palette="Set2",
    ax=axes[0, 0]
)
axes[0, 0].set_title("Average Body Mass by Species & Sex")
axes[0, 0].set_xlabel("Species")
axes[0, 0].set_ylabel("Body Mass (g)")

# 2. Scatter Plot: Flipper Length vs Body Mass
sns.scatterplot(
    data=df,
    x="flipper_length_mm",
    y="body_mass_g",
    hue="species",
    style="species",
    palette="deep",
    s=70,
    ax=axes[0, 1]
)
axes[0, 1].set_title("Flipper Length vs. Body Mass")
axes[0, 1].set_xlabel("Flipper Length (mm)")
axes[0, 1].set_ylabel("Body Mass (g)")

# 3. Box Plot: Bill Length Distribution across Species
sns.boxplot(
    data=df,
    x="species",
    y="bill_length_mm",
    hue="species",
    palette="pastel",
    legend=False,
    ax=axes[1, 0]
)
axes[1, 0].set_title("Bill Length Distribution by Species")
axes[1, 0].set_xlabel("Species")
axes[1, 0].set_ylabel("Bill Length (mm)")

# 4. Correlation Heatmap: Numerical Features
numeric_cols = df.select_dtypes(include="number")
corr_matrix = numeric_cols.corr()
sns.heatmap(
    corr_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    linewidths=0.5,
    ax=axes[1, 1]
)
axes[1, 1].set_title("Feature Correlation Heatmap")

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig("visualization_dashboard.png", dpi=300)
print("Saved high-resolution chart to 'visualization_dashboard.png'.")
plt.show()