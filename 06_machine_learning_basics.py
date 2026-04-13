# ============================================================
# 06 – Machine Learning Basics with scikit-learn
# ============================================================
# Topics covered:
#   1. Linear Regression
#   2. Logistic Regression (binary classification)
#   3. Decision Tree Classifier
#   4. Train/Test Split and Cross-validation
#   5. Evaluation metrics (regression & classification)
#   6. Feature scaling
#   7. K-Means Clustering (unsupervised)

import numpy as np
from sklearn.datasets import make_regression, make_classification, load_iris
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.cluster import KMeans
from sklearn.metrics import (
    mean_squared_error, mean_absolute_error, r2_score,
    accuracy_score, classification_report, confusion_matrix,
)

def section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")

# ────────────────────────────────────────────────────────────
# 1. Linear Regression
# ────────────────────────────────────────────────────────────
section("1. Linear Regression")

X_reg, y_reg = make_regression(n_samples=200, n_features=1,
                                noise=15, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(
    X_reg, y_reg, test_size=0.2, random_state=42
)
lr = LinearRegression()
lr.fit(X_train, y_train)
y_pred = lr.predict(X_test)

mse  = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
mae  = mean_absolute_error(y_test, y_pred)
r2   = r2_score(y_test, y_pred)

print(f"Coefficient : {lr.coef_[0]:.4f}")
print(f"Intercept   : {lr.intercept_:.4f}")
print(f"MSE         : {mse:.4f}")
print(f"RMSE        : {rmse:.4f}")
print(f"MAE         : {mae:.4f}")
print(f"R² Score    : {r2:.4f}")

# ────────────────────────────────────────────────────────────
# 2. Feature Scaling
# ────────────────────────────────────────────────────────────
section("2. Feature Scaling (StandardScaler)")

X_cls, y_cls = make_classification(n_samples=300, n_features=4,
                                    n_informative=3, n_redundant=1,
                                    random_state=0)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_cls)

print(f"Original mean (col 0): {X_cls[:, 0].mean():.4f}  std: {X_cls[:, 0].std():.4f}")
print(f"Scaled   mean (col 0): {X_scaled[:, 0].mean():.4f}  std: {X_scaled[:, 0].std():.4f}")

# ────────────────────────────────────────────────────────────
# 3. Logistic Regression (binary classification)
# ────────────────────────────────────────────────────────────
section("3. Logistic Regression – Binary Classification")

X_tr, X_te, y_tr, y_te = train_test_split(X_scaled, y_cls,
                                            test_size=0.25, random_state=1)
log_reg = LogisticRegression(max_iter=500, random_state=1)
log_reg.fit(X_tr, y_tr)
y_pred_log = log_reg.predict(X_te)

print(f"Accuracy : {accuracy_score(y_te, y_pred_log):.4f}")
print("\nClassification Report:")
print(classification_report(y_te, y_pred_log))

# ────────────────────────────────────────────────────────────
# 4. Decision Tree Classifier
# ────────────────────────────────────────────────────────────
section("4. Decision Tree Classifier")

iris = load_iris()
X_iris, y_iris = iris.data, iris.target
X_tr_i, X_te_i, y_tr_i, y_te_i = train_test_split(
    X_iris, y_iris, test_size=0.3, random_state=42
)

dt = DecisionTreeClassifier(max_depth=4, random_state=42)
dt.fit(X_tr_i, y_tr_i)
y_pred_dt = dt.predict(X_te_i)

print(f"Dataset     : Iris ({len(iris.target_names)} classes)")
print(f"Accuracy    : {accuracy_score(y_te_i, y_pred_dt):.4f}")
print("\nConfusion Matrix:")
cm = confusion_matrix(y_te_i, y_pred_dt)
print(cm)
print(f"\nFeature importances:")
for fname, imp in zip(iris.feature_names, dt.feature_importances_):
    bar = "█" * int(imp * 40)
    print(f"  {fname:28s} {imp:.4f}  {bar}")

# ────────────────────────────────────────────────────────────
# 5. Cross-Validation
# ────────────────────────────────────────────────────────────
section("5. Cross-Validation (5-fold)")

cv_scores = cross_val_score(DecisionTreeClassifier(max_depth=4, random_state=42),
                             X_iris, y_iris, cv=5, scoring="accuracy")
print(f"CV Scores  : {cv_scores.round(4)}")
print(f"Mean ± Std : {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")

# ────────────────────────────────────────────────────────────
# 6. K-Means Clustering (unsupervised)
# ────────────────────────────────────────────────────────────
section("6. K-Means Clustering (unsupervised)")

rng = np.random.default_rng(seed=42)
# Synthetic dataset: 3 natural clusters
centers = np.array([[2, 2], [8, 3], [5, 8]])
X_km = np.vstack([
    rng.normal(loc=c, scale=0.8, size=(50, 2)) for c in centers
])

kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)
kmeans.fit(X_km)
labels = kmeans.labels_

print(f"Inertia (WCSS)   : {kmeans.inertia_:.4f}")
print(f"Cluster centres  :\n{kmeans.cluster_centers_.round(3)}")
unique, counts = np.unique(labels, return_counts=True)
print(f"Points per cluster: {dict(zip(unique.tolist(), counts.tolist()))}")

# Elbow method – WCSS for k=1..8
print("\nElbow method (WCSS vs k):")
for k in range(1, 9):
    km = KMeans(n_clusters=k, n_init=10, random_state=0)
    km.fit(X_km)
    bar = "█" * int(km.inertia_ / 100)
    print(f"  k={k}  WCSS={km.inertia_:8.1f}  {bar}")

print("\n✅ Machine Learning Basics complete!")
