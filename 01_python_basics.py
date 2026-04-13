# ============================================================
# 01 – Python Basics for Data Science
# ============================================================
# Topics covered:
#   1. Variables and data types
#   2. Strings
#   3. Lists and tuples
#   4. Dictionaries
#   5. Control flow (if / elif / else)
#   6. Loops (for, while)
#   7. Functions
#   8. List comprehensions

# ────────────────────────────────────────────────────────────
# 1. Variables and Data Types
# ────────────────────────────────────────────────────────────
integer_val = 42
float_val = 3.14
bool_val = True
none_val = None

print("=== Variables and Data Types ===")
print(f"Integer : {integer_val}  type={type(integer_val).__name__}")
print(f"Float   : {float_val}  type={type(float_val).__name__}")
print(f"Boolean : {bool_val}  type={type(bool_val).__name__}")
print(f"None    : {none_val}  type={type(none_val).__name__}")

# ────────────────────────────────────────────────────────────
# 2. Strings
# ────────────────────────────────────────────────────────────
print("\n=== Strings ===")
greeting = "Hello, Data Science!"
print(greeting)
print(f"Length       : {len(greeting)}")
print(f"Uppercase    : {greeting.upper()}")
print(f"Replace      : {greeting.replace('Hello', 'Welcome to')}")
print(f"Slice [0:5]  : {greeting[0:5]}")

# ────────────────────────────────────────────────────────────
# 3. Lists and Tuples
# ────────────────────────────────────────────────────────────
print("\n=== Lists ===")
scores = [85, 92, 78, 95, 88]
print(f"Scores      : {scores}")
print(f"Max score   : {max(scores)}")
print(f"Min score   : {min(scores)}")
print(f"Average     : {sum(scores) / len(scores):.2f}")
scores.append(99)
print(f"After append: {scores}")
scores.sort()
print(f"Sorted      : {scores}")

print("\n=== Tuples (immutable) ===")
coordinates = (10.5, 20.3)
print(f"Coordinates: {coordinates}  x={coordinates[0]}  y={coordinates[1]}")

# ────────────────────────────────────────────────────────────
# 4. Dictionaries
# ────────────────────────────────────────────────────────────
print("\n=== Dictionaries ===")
student = {
    "name": "Alice",
    "age": 22,
    "major": "Computer Science",
    "gpa": 3.8,
}
print(f"Student : {student}")
print(f"Name    : {student['name']}")
print(f"Keys    : {list(student.keys())}")
print(f"Values  : {list(student.values())}")
student["year"] = "Senior"
print(f"Updated : {student}")

# ────────────────────────────────────────────────────────────
# 5. Control Flow
# ────────────────────────────────────────────────────────────
print("\n=== Control Flow ===")
gpa = student["gpa"]
if gpa >= 3.9:
    grade = "A+"
elif gpa >= 3.7:
    grade = "A"
elif gpa >= 3.5:
    grade = "A-"
else:
    grade = "B or below"
print(f"GPA {gpa} → Grade: {grade}")

# ────────────────────────────────────────────────────────────
# 6. Loops
# ────────────────────────────────────────────────────────────
print("\n=== For Loop ===")
fruits = ["apple", "banana", "cherry", "date"]
for i, fruit in enumerate(fruits):
    print(f"  {i + 1}. {fruit}")

print("\n=== While Loop ===")
count = 1
while count <= 5:
    print(f"  count = {count}")
    count += 1

# ────────────────────────────────────────────────────────────
# 7. Functions
# ────────────────────────────────────────────────────────────
print("\n=== Functions ===")


def calculate_mean(values):
    """Return the arithmetic mean of a list of numbers."""
    return sum(values) / len(values)


def calculate_median(values):
    """Return the median of a list of numbers."""
    sorted_vals = sorted(values)
    n = len(sorted_vals)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_vals[mid - 1] + sorted_vals[mid]) / 2
    return sorted_vals[mid]


data = [10, 20, 30, 40, 50, 60, 70]
print(f"Data   : {data}")
print(f"Mean   : {calculate_mean(data):.2f}")
print(f"Median : {calculate_median(data):.2f}")


# ────────────────────────────────────────────────────────────
# 8. List Comprehensions
# ────────────────────────────────────────────────────────────
print("\n=== List Comprehensions ===")
squares = [x ** 2 for x in range(1, 11)]
print(f"Squares 1-10 : {squares}")

even_squares = [x ** 2 for x in range(1, 11) if x % 2 == 0]
print(f"Even squares : {even_squares}")

words = ["data", "science", "python", "learning"]
upper_words = [w.upper() for w in words]
print(f"Upper words  : {upper_words}")

print("\n✅ Python Basics complete!")
