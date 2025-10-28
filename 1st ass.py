# ================================================================
# Project Title : NumPy Structured Arrays and Broadcasting
# Industry      : Education
# Dataset       : Student Performance
# ================================================================

import numpy as np

# ------------------------------------------------
# Step 1: Create a Structured NumPy Array
# ------------------------------------------------

# Define the structure of the array with mixed data types
student_dtype = np.dtype([
    ('name', 'U10'),
    ('age', 'i4'),
    ('marks', 'f4')
])

# Create a structured array
students = np.array([
    ('Maruthi', 21, 78.0),  
    ('Kalyan', 20, 85.5),
    ('Anji', 23, 69.0),
    ('Uday', 22, 92.0),
    ('Adhvika', 19, 75.5)
], dtype=student_dtype)

print("Original Structured Array:")
print(students)

# ------------------------------------------------
# Step 2: Apply Broadcasting Operations
# ------------------------------------------------

# Add a constant bonus of +5 marks to all students (broadcasting)
students['marks'] = students['marks'] + 5
print("\nAfter Adding +5 Bonus Marks:")
print(students)

# Scale marks by multiplying by 1.05 (5% increase)
students['marks'] = students['marks'] * 1.05
print("\nAfter Scaling Marks by 5%:")
print(students)
# ------------------------------------------------
# Step 3: Implement Conditional Broadcasting
# ------------------------------------------------

# Give extra +2 marks for students with age > 21
students['marks'] = np.where(students['age'] > 21, students['marks'] + 2, students['marks'])
print("\nAfter Conditional Bonus (Age > 21 gets +2 Marks):")
print(students)

# ------------------------------------------------
# Step 4: Compute and Display Results
# ------------------------------------------------

# Compute average marks of all students
average_marks = np.mean(students['marks'])
print("\nAverage Marks of Students:", round(average_marks, 2))

# Identify top performers (marks greater than average)
top_students = students[students['marks'] > average_marks]
print("\nTop Performing Students:")
print(top_students)

# ------------------------------------------------
# Step 5: Visual Summary (Optional)
# ------------------------------------------------
try:
    import matplotlib.pyplot as plt
    plt.bar(students['name'], students['marks'], color='skyblue')
    plt.xlabel("Student Name")
    plt.ylabel("Marks")
    plt.title("Student Performance After Broadcasting Operations")
    plt.show()
except ImportError:
    print("\n(Matplotlib not installed — skipping visualization.)")

# ------------------------------------------------
# Summary
# ------------------------------------------------
print("\n✅ Data processed successfully using NumPy structured arrays.")
print("✅ Operations performed: bonus addition, scaling, conditional broadcasting.")
print("✅ Average marks calculated and top performers identified.")