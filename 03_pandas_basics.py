# ============================================================
# 03 – Pandas Basics for Data Science
# ============================================================
# Topics covered:
#   1. Series
#   2. DataFrame creation
#   3. Inspecting data
#   4. Selecting and filtering
#   5. Adding / modifying columns
#   6. Handling missing values
#   7. Groupby and aggregation
#   8. Sorting

import pandas as pd
import numpy as np

print("Pandas version:", pd.__version__)

# ────────────────────────────────────────────────────────────
# 1. Series
# ────────────────────────────────────────────────────────────
print("\n=== Series ===")
temperatures = pd.Series([22.5, 25.0, 19.3, 30.1, 27.8],
                         index=["Mon", "Tue", "Wed", "Thu", "Fri"],
                         name="Temperature (°C)")
print(temperatures)
print(f"\nMean temperature : {temperatures.mean():.2f}°C")
print(f"Max temperature  : {temperatures.max():.2f}°C on {temperatures.idxmax()}")

# ────────────────────────────────────────────────────────────
# 2. DataFrame Creation
# ────────────────────────────────────────────────────────────
print("\n=== DataFrame Creation ===")
data = {
    "Name":    ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"],
    "Age":     [24, 27, 22, 32, 28, 25],
    "City":    ["New York", "Los Angeles", "Chicago", "New York", "Chicago", "Los Angeles"],
    "Score":   [88, 72, 95, 68, 91, 85],
    "Passed":  [True, True, True, False, True, True],
}
df = pd.DataFrame(data)
print(df)

# ────────────────────────────────────────────────────────────
# 3. Inspecting Data
# ────────────────────────────────────────────────────────────
print("\n=== Inspecting Data ===")
print(f"Shape    : {df.shape}")
print(f"Columns  : {list(df.columns)}")
print(f"\ndtypes:\n{df.dtypes}")
print(f"\ndescribe:\n{df.describe()}")
print(f"\nhead(3):\n{df.head(3)}")

# ────────────────────────────────────────────────────────────
# 4. Selecting and Filtering
# ────────────────────────────────────────────────────────────
print("\n=== Selecting and Filtering ===")
print("Select 'Name' column:")
print(df["Name"].values)

print("\nSelect ['Name', 'Score']:")
print(df[["Name", "Score"]])

print("\nFilter: Score > 80:")
print(df[df["Score"] > 80])

print("\nFilter: City == 'New York':")
print(df[df["City"] == "New York"])

print("\nMultiple conditions (Score > 80 AND Passed):")
print(df[(df["Score"] > 80) & (df["Passed"])])

# loc / iloc
print(f"\nloc row 2  : {df.loc[2].to_dict()}")
print(f"iloc row 0 : {df.iloc[0].to_dict()}")

# ────────────────────────────────────────────────────────────
# 5. Adding / Modifying Columns
# ────────────────────────────────────────────────────────────
print("\n=== Adding / Modifying Columns ===")
df["Score_Pct"] = df["Score"].astype(float)
df["Grade"] = pd.cut(df["Score"],
                     bins=[0, 60, 70, 80, 90, 100],
                     labels=["F", "D", "C", "B", "A"])
print(df[["Name", "Score", "Score_Pct", "Grade"]])

# ────────────────────────────────────────────────────────────
# 6. Handling Missing Values
# ────────────────────────────────────────────────────────────
print("\n=== Handling Missing Values ===")
df_missing = df.copy()
df_missing.loc[1, "Score"] = np.nan
df_missing.loc[3, "City"] = np.nan
print(f"Missing values:\n{df_missing.isnull().sum()}")
df_filled = df_missing.fillna({"Score": df_missing["Score"].mean(),
                                "City": "Unknown"})
print(f"\nAfter fillna:\n{df_filled[['Name', 'Score', 'City']]}")

# ────────────────────────────────────────────────────────────
# 7. Groupby and Aggregation
# ────────────────────────────────────────────────────────────
print("\n=== Groupby and Aggregation ===")
city_stats = df.groupby("City")["Score"].agg(["mean", "min", "max", "count"])
city_stats.columns = ["Avg Score", "Min", "Max", "Count"]
print(city_stats)

# ────────────────────────────────────────────────────────────
# 8. Sorting
# ────────────────────────────────────────────────────────────
print("\n=== Sorting ===")
print("Sort by Score descending:")
print(df.sort_values("Score", ascending=False)[["Name", "City", "Score"]].to_string(index=False))

print("\n✅ Pandas Basics complete!")
