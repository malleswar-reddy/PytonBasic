# ============================================================
# 04 – Matplotlib Basics for Data Science
# ============================================================
# Topics covered:
#   1. Line plot
#   2. Bar chart
#   3. Histogram
#   4. Scatter plot
#   5. Pie chart
#   6. Subplots (multiple plots in one figure)
#
# NOTE: This script saves plots as PNG files instead of
#       displaying them interactively so it can run in any
#       environment (servers, notebooks, CI pipelines).

import matplotlib
matplotlib.use("Agg")   # non-interactive backend – no display required

import matplotlib.pyplot as plt
import numpy as np

OUTPUT_DIR = "."   # change to a different path if needed

# ────────────────────────────────────────────────────────────
# 1. Line Plot – monthly sales trend
# ────────────────────────────────────────────────────────────
print("=== 1. Line Plot ===")
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
sales = [1500, 1800, 2200, 1900, 2500, 2800, 3100, 2900, 2600, 3200, 3500, 4000]

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(months, sales, marker="o", linewidth=2, color="steelblue", label="Sales")
ax.fill_between(months, sales, alpha=0.15, color="steelblue")
ax.set_title("Monthly Sales Trend", fontsize=14, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Sales ($)")
ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.7)
plt.tight_layout()
path = f"{OUTPUT_DIR}/plot_01_line.png"
plt.savefig(path, dpi=100)
plt.close()
print(f"  Saved → {path}")

# ────────────────────────────────────────────────────────────
# 2. Bar Chart – average score by subject
# ────────────────────────────────────────────────────────────
print("=== 2. Bar Chart ===")
subjects = ["Math", "Science", "English", "History", "Art"]
avg_scores = [85, 92, 78, 88, 74]
colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B2"]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, avg_scores, color=colors, edgecolor="white", linewidth=1.2)
for bar, score in zip(bars, avg_scores):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
            str(score), ha="center", va="bottom", fontsize=11)
ax.set_title("Average Score by Subject", fontsize=14, fontweight="bold")
ax.set_ylabel("Average Score")
ax.set_ylim(0, 105)
ax.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
path = f"{OUTPUT_DIR}/plot_02_bar.png"
plt.savefig(path, dpi=100)
plt.close()
print(f"  Saved → {path}")

# ────────────────────────────────────────────────────────────
# 3. Histogram – distribution of exam scores
# ────────────────────────────────────────────────────────────
print("=== 3. Histogram ===")
rng = np.random.default_rng(seed=0)
exam_scores = rng.normal(loc=72, scale=12, size=200).clip(0, 100)

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(exam_scores, bins=15, color="teal", edgecolor="white", alpha=0.85)
ax.axvline(exam_scores.mean(), color="red", linestyle="--",
           linewidth=2, label=f"Mean = {exam_scores.mean():.1f}")
ax.set_title("Distribution of Exam Scores", fontsize=14, fontweight="bold")
ax.set_xlabel("Score")
ax.set_ylabel("Frequency")
ax.legend()
plt.tight_layout()
path = f"{OUTPUT_DIR}/plot_03_histogram.png"
plt.savefig(path, dpi=100)
plt.close()
print(f"  Saved → {path}")

# ────────────────────────────────────────────────────────────
# 4. Scatter Plot – study hours vs exam score
# ────────────────────────────────────────────────────────────
print("=== 4. Scatter Plot ===")
study_hours = rng.uniform(1, 10, 80)
scores = 50 + 5 * study_hours + rng.normal(0, 5, 80)
scores = scores.clip(0, 100)

fig, ax = plt.subplots(figsize=(8, 5))
scatter = ax.scatter(study_hours, scores, c=scores, cmap="RdYlGn",
                     s=60, alpha=0.8, edgecolors="white", linewidths=0.5)
plt.colorbar(scatter, ax=ax, label="Score")

# trend line
m, b = np.polyfit(study_hours, scores, 1)
x_line = np.linspace(study_hours.min(), study_hours.max(), 100)
ax.plot(x_line, m * x_line + b, color="navy", linewidth=2, label="Trend line")
ax.set_title("Study Hours vs Exam Score", fontsize=14, fontweight="bold")
ax.set_xlabel("Study Hours")
ax.set_ylabel("Exam Score")
ax.legend()
plt.tight_layout()
path = f"{OUTPUT_DIR}/plot_04_scatter.png"
plt.savefig(path, dpi=100)
plt.close()
print(f"  Saved → {path}")

# ────────────────────────────────────────────────────────────
# 5. Pie Chart – market share
# ────────────────────────────────────────────────────────────
print("=== 5. Pie Chart ===")
categories = ["Python", "R", "SQL", "Java", "Others"]
shares = [45, 25, 15, 8, 7]
explode = (0.05, 0, 0, 0, 0)

fig, ax = plt.subplots(figsize=(7, 7))
wedges, texts, autotexts = ax.pie(shares, explode=explode, labels=categories,
                                   autopct="%1.1f%%", startangle=140,
                                   colors=["#4C72B0", "#DD8452", "#55A868",
                                           "#C44E52", "#8172B2"])
for autotext in autotexts:
    autotext.set_fontsize(10)
ax.set_title("Data Science Language Market Share", fontsize=14, fontweight="bold")
plt.tight_layout()
path = f"{OUTPUT_DIR}/plot_05_pie.png"
plt.savefig(path, dpi=100)
plt.close()
print(f"  Saved → {path}")

# ────────────────────────────────────────────────────────────
# 6. Subplots – 2×2 grid combining all chart types
# ────────────────────────────────────────────────────────────
print("=== 6. Subplots (2×2 grid) ===")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Data Science Dashboard", fontsize=16, fontweight="bold")

# Top-left: Line
axes[0, 0].plot(months, sales, marker="o", color="steelblue")
axes[0, 0].set_title("Monthly Sales")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Sales ($)")
axes[0, 0].tick_params(axis="x", rotation=45)

# Top-right: Bar
axes[0, 1].bar(subjects, avg_scores, color=colors)
axes[0, 1].set_title("Avg Score by Subject")
axes[0, 1].set_ylabel("Score")

# Bottom-left: Histogram
axes[1, 0].hist(exam_scores, bins=12, color="teal", edgecolor="white")
axes[1, 0].axvline(exam_scores.mean(), color="red", linestyle="--",
                   label=f"Mean={exam_scores.mean():.1f}")
axes[1, 0].set_title("Score Distribution")
axes[1, 0].legend(fontsize=9)

# Bottom-right: Scatter
axes[1, 1].scatter(study_hours, scores, c=scores, cmap="RdYlGn", s=40, alpha=0.7)
axes[1, 1].plot(x_line, m * x_line + b, color="navy", linewidth=1.5)
axes[1, 1].set_title("Study Hours vs Score")
axes[1, 1].set_xlabel("Hours")
axes[1, 1].set_ylabel("Score")

plt.tight_layout()
path = f"{OUTPUT_DIR}/plot_06_subplots.png"
plt.savefig(path, dpi=100)
plt.close()
print(f"  Saved → {path}")

print("\n✅ Matplotlib Basics complete! All plots saved as PNG files.")
