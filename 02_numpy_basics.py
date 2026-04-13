# ============================================================
# 02 – NumPy Basics for Data Science
# ============================================================
# Topics covered:
#   1. Creating arrays
#   2. Array attributes
#   3. Array operations (element-wise)
#   4. Indexing and slicing
#   5. Reshaping
#   6. Statistical functions
#   7. Random number generation
#   8. Linear algebra basics

import numpy as np

print("NumPy version:", np.__version__)

# ────────────────────────────────────────────────────────────
# 1. Creating Arrays
# ────────────────────────────────────────────────────────────
print("\n=== Creating Arrays ===")
a1 = np.array([1, 2, 3, 4, 5])
a2 = np.array([[1, 2, 3], [4, 5, 6]])   # 2-D

print(f"1-D array : {a1}")
print(f"2-D array :\n{a2}")
print(f"zeros(3)  : {np.zeros(3)}")
print(f"ones(3)   : {np.ones(3)}")
print(f"full(3,7) : {np.full(3, 7)}")
print(f"arange(0,10,2) : {np.arange(0, 10, 2)}")
print(f"linspace(0,1,5): {np.linspace(0, 1, 5)}")

# ────────────────────────────────────────────────────────────
# 2. Array Attributes
# ────────────────────────────────────────────────────────────
print("\n=== Array Attributes ===")
print(f"a2.shape  : {a2.shape}")
print(f"a2.ndim   : {a2.ndim}")
print(f"a2.size   : {a2.size}")
print(f"a2.dtype  : {a2.dtype}")

# ────────────────────────────────────────────────────────────
# 3. Element-wise Operations
# ────────────────────────────────────────────────────────────
print("\n=== Element-wise Operations ===")
x = np.array([1, 2, 3, 4, 5])
print(f"x          : {x}")
print(f"x + 10     : {x + 10}")
print(f"x * 2      : {x * 2}")
print(f"x ** 2     : {x ** 2}")
print(f"sqrt(x)    : {np.sqrt(x)}")
print(f"x + x      : {x + x}")
print(f"x * x      : {x * x}")

# ────────────────────────────────────────────────────────────
# 4. Indexing and Slicing
# ────────────────────────────────────────────────────────────
print("\n=== Indexing and Slicing ===")
arr = np.array([10, 20, 30, 40, 50, 60, 70])
print(f"arr        : {arr}")
print(f"arr[0]     : {arr[0]}")
print(f"arr[-1]    : {arr[-1]}")
print(f"arr[2:5]   : {arr[2:5]}")
print(f"arr[::2]   : {arr[::2]}")

# 2-D indexing
mat = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"\nMatrix:\n{mat}")
print(f"mat[1, 2]  : {mat[1, 2]}")   # row 1, col 2
print(f"mat[0, :]  : {mat[0, :]}")   # first row
print(f"mat[:, 1]  : {mat[:, 1]}")   # second column
print(f"mat[0:2, 0:2]:\n{mat[0:2, 0:2]}")

# Boolean indexing
print(f"\narr > 30   : {arr[arr > 30]}")

# ────────────────────────────────────────────────────────────
# 5. Reshaping
# ────────────────────────────────────────────────────────────
print("\n=== Reshaping ===")
flat = np.arange(1, 13)
print(f"flat       : {flat}")
reshaped = flat.reshape(3, 4)
print(f"reshape(3,4):\n{reshaped}")
print(f"flatten    : {reshaped.flatten()}")
print(f"T (transp):\n{reshaped.T}")

# ────────────────────────────────────────────────────────────
# 6. Statistical Functions
# ────────────────────────────────────────────────────────────
print("\n=== Statistical Functions ===")
data = np.array([4, 7, 13, 2, 1, 9, 10, 15, 3, 8])
print(f"data       : {data}")
print(f"mean       : {np.mean(data):.2f}")
print(f"median     : {np.median(data):.2f}")
print(f"std        : {np.std(data):.2f}")
print(f"var        : {np.var(data):.2f}")
print(f"min / max  : {np.min(data)} / {np.max(data)}")
print(f"sum        : {np.sum(data)}")
print(f"percentile(25, 75): {np.percentile(data, 25):.2f}, {np.percentile(data, 75):.2f}")

# ────────────────────────────────────────────────────────────
# 7. Random Number Generation
# ────────────────────────────────────────────────────────────
print("\n=== Random Numbers ===")
rng = np.random.default_rng(seed=42)
print(f"uniform [0,1) x5  : {rng.random(5).round(4)}")
print(f"normal  μ=0,σ=1 x5: {rng.standard_normal(5).round(4)}")
print(f"integers 1-10  x5 : {rng.integers(1, 11, size=5)}")

# ────────────────────────────────────────────────────────────
# 8. Linear Algebra Basics
# ────────────────────────────────────────────────────────────
print("\n=== Linear Algebra ===")
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print(f"A:\n{A}")
print(f"B:\n{B}")
print(f"A @ B (matrix mul):\n{A @ B}")
print(f"det(A)   : {np.linalg.det(A):.2f}")
print(f"inv(A)   :\n{np.linalg.inv(A).round(2)}")
eigenvalues, eigenvectors = np.linalg.eig(A)
print(f"eig values : {eigenvalues.round(4)}")

print("\n✅ NumPy Basics complete!")
