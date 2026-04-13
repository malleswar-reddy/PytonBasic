# ============================================================
# 05 – Statistics Basics for Data Science
# ============================================================
# Topics covered:
#   1. Measures of central tendency (mean, median, mode)
#   2. Measures of dispersion (range, variance, std dev, IQR)
#   3. Percentiles and quartiles
#   4. Probability distributions
#   5. Correlation and covariance
#   6. Hypothesis testing (t-test, chi-square)
#   7. Normal distribution and Z-scores

import statistics
import math
from collections import Counter

import numpy as np

# ─── helper ──────────────────────────────────────────────────
def section(title):
    print(f"\n{'='*55}")
    print(f"  {title}")
    print(f"{'='*55}")

# ────────────────────────────────────────────────────────────
# 1. Measures of Central Tendency
# ────────────────────────────────────────────────────────────
section("1. Measures of Central Tendency")

data = [23, 45, 67, 23, 89, 45, 12, 67, 45, 34, 56, 78, 45, 90, 23]
print(f"Data   : {data}")
print(f"Mean   : {statistics.mean(data):.2f}")
print(f"Median : {statistics.median(data):.2f}")
print(f"Mode   : {statistics.mode(data)}")

# multimodal
multi = [1, 2, 2, 3, 3, 4]
freq = Counter(multi)
max_count = max(freq.values())
modes = [k for k, v in freq.items() if v == max_count]
print(f"\nMultimodal data: {multi}")
print(f"All modes       : {modes}")

# ────────────────────────────────────────────────────────────
# 2. Measures of Dispersion
# ────────────────────────────────────────────────────────────
section("2. Measures of Dispersion")

arr = np.array(data)
data_range = arr.max() - arr.min()
variance   = statistics.variance(data)     # sample variance (N-1)
std_dev    = statistics.stdev(data)        # sample std dev
iqr        = np.percentile(arr, 75) - np.percentile(arr, 25)
cv         = (std_dev / statistics.mean(data)) * 100   # coefficient of variation

print(f"Range     : {data_range}")
print(f"Variance  : {variance:.2f}")
print(f"Std Dev   : {std_dev:.2f}")
print(f"IQR       : {iqr:.2f}")
print(f"CV        : {cv:.1f}%")

# ────────────────────────────────────────────────────────────
# 3. Percentiles and Quartiles
# ────────────────────────────────────────────────────────────
section("3. Percentiles and Quartiles")

for p in [10, 25, 50, 75, 90]:
    print(f"  {p}th percentile : {np.percentile(arr, p):.2f}")
print(f"\n  Five-number summary:")
print(f"    Min={arr.min()}  Q1={np.percentile(arr,25):.1f}  Median={np.median(arr):.1f}"
      f"  Q3={np.percentile(arr,75):.1f}  Max={arr.max()}")

# ────────────────────────────────────────────────────────────
# 4. Probability Distributions (manual, no scipy)
# ────────────────────────────────────────────────────────────
section("4. Probability Distributions")

# Normal distribution PDF
def normal_pdf(x, mu=0, sigma=1):
    coeff = 1 / (sigma * math.sqrt(2 * math.pi))
    exponent = math.exp(-0.5 * ((x - mu) / sigma) ** 2)
    return coeff * exponent

print("Normal distribution PDF (μ=0, σ=1):")
for x in [-2, -1, 0, 1, 2]:
    print(f"  P(X={x:+d}) = {normal_pdf(x):.4f}")

# Binomial distribution (manual)
def binomial_pmf(n, k, p):
    from math import comb
    return comb(n, k) * (p ** k) * ((1 - p) ** (n - k))

print("\nBinomial PMF  n=10, p=0.5 (fair coin):")
for k in range(11):
    pmf = binomial_pmf(10, k, 0.5)
    bar = "█" * int(pmf * 100)
    print(f"  k={k:2d}  P={pmf:.4f}  {bar}")

# ────────────────────────────────────────────────────────────
# 5. Correlation and Covariance
# ────────────────────────────────────────────────────────────
section("5. Correlation and Covariance")

rng = np.random.default_rng(seed=7)
x = rng.uniform(1, 10, 20)
y = 2 * x + rng.normal(0, 1.5, 20)   # strong positive correlation

cov_matrix = np.cov(x, y)
pearson_r  = np.corrcoef(x, y)[0, 1]

print(f"Covariance matrix:\n{cov_matrix.round(3)}")
print(f"\nPearson r   : {pearson_r:.4f}")
print(f"Interpretation: ", end="")
if abs(pearson_r) >= 0.8:
    print("Strong correlation")
elif abs(pearson_r) >= 0.5:
    print("Moderate correlation")
else:
    print("Weak correlation")

# ────────────────────────────────────────────────────────────
# 6. Hypothesis Testing (manual z-test & t-test concept)
# ────────────────────────────────────────────────────────────
section("6. Hypothesis Testing")

# One-sample z-test (known population σ)
sample = rng.normal(loc=102, scale=15, size=40)
mu_0   = 100          # hypothesised population mean
sigma  = 15           # known population std dev
n      = len(sample)

z_stat = (sample.mean() - mu_0) / (sigma / math.sqrt(n))
print(f"One-sample z-test")
print(f"  H0: μ = {mu_0}")
print(f"  Sample mean : {sample.mean():.2f}")
print(f"  z-statistic : {z_stat:.4f}")
# approximate two-tailed p-value using normal CDF approximation
def normal_cdf_approx(z):
    """Abramowitz & Stegun approximation for Φ(z)."""
    t = 1 / (1 + 0.2316419 * abs(z))
    d = 0.3989423 * math.exp(-0.5 * z * z)
    poly = (((1.330274 * t - 1.821256) * t + 1.781478) * t
            - 0.356564) * t + 0.319382
    p = 1 - d * poly * t
    return p if z >= 0 else 1 - p

p_value = 2 * (1 - normal_cdf_approx(abs(z_stat)))
print(f"  p-value     : {p_value:.4f}")
alpha = 0.05
if p_value < alpha:
    print(f"  → Reject H0 at α={alpha}")
else:
    print(f"  → Fail to reject H0 at α={alpha}")

# ────────────────────────────────────────────────────────────
# 7. Normal Distribution and Z-scores
# ────────────────────────────────────────────────────────────
section("7. Normal Distribution & Z-scores")

heights = np.array([155, 160, 162, 165, 168, 170, 172, 175, 178, 182])
z_scores = (heights - heights.mean()) / heights.std()
print(f"Heights  : {heights}")
print(f"Mean     : {heights.mean():.2f} cm")
print(f"Std Dev  : {heights.std():.2f} cm")
print(f"Z-scores : {z_scores.round(2)}")

# Identify outliers (|z| > 2)
outliers = heights[np.abs(z_scores) > 2]
if len(outliers):
    print(f"Outliers : {outliers}")
else:
    print("No outliers (|z| ≤ 2 for all values)")

print("\n✅ Statistics Basics complete!")
