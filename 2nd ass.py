# ================================================================
# Project Title : Data Insights using Pandas
# Theme         : Exploring Trends in Education and Employment Data
# ================================================================

import pandas as pd
import numpy as np

# ------------------------------------------------
# Step 1: Dataset Creation (Student Performance)
# ------------------------------------------------

data = {
    'Name': ['YourName', 'Aditi', 'Rahul', 'Sneha', 'Karan'],
    'Gender': ['F', 'F', 'M', 'F', 'M'],
    'Department': ['CS', 'IT', 'CS', 'ECE', 'ME'],
    'Math': [88, 75, np.nan, 95, 67],
    'Science': [92, 81, 73, np.nan, 70],
    'English': [85, np.nan, 78, 90, 72]
}

df = pd.DataFrame(data)
print("Original DataFrame:\n", df)

# ------------------------------------------------
# Task 1: Introducing Pandas Objects
# ------------------------------------------------

print("\nDataset Info:")
print(df.info())

print("\nDataset Description:")
print(df.describe())

# Create small examples of Series and DataFrame
s = pd.Series([1, 2, 3, 4, 5])
df2 = pd.DataFrame({'A': [10, 20, 30], 'B': [40, 50, 60]})
print("\nExample Series:\n", s)
print("\nExample DataFrame:\n", df2)

# ------------------------------------------------
# Task 2: Handling Missing Data
# ------------------------------------------------

print("\nMissing Values in Each Column:\n", df.isnull().sum())

# Fill missing values with mean of each column
df['Math'].fillna(df['Math'].mean(), inplace=True)
df['Science'].fillna(df['Science'].mean(), inplace=True)
df['English'].fillna(df['English'].mean(), inplace=True)

print("\nDataFrame after Handling Missing Data:\n", df)

# ------------------------------------------------
# Task 3: Hierarchical Indexing
# ------------------------------------------------

df.set_index(['Department', 'Name'], inplace=True)
print("\nDataFrame with Hierarchical Indexing:\n", df)

# Access data using loc and xs
print("\nAccess data for CS Department:\n", df.loc['CS'])
print("\nAccess data for a specific student (ECE, Sneha):\n", df.xs(('ECE', 'Sneha')))

# ------------------------------------------------
# Task 4: Pivot Tables
# ------------------------------------------------

pivot = pd.pivot_table(df, values=['Math', 'Science', 'English'], index='Department', aggfunc='mean')
print("\nPivot Table - Average Scores by Department:\n", pivot)

# ------------------------------------------------
# Summary
# ------------------------------------------------
print("\n✅ Pandas operations completed successfully.")
print("✅ Missing data handled, hierarchical indexing applied, and pivot table generated.")
print("✅ Data insights derived from Education dataset.")