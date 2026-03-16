import pandas as pd

# --- Sample Dataset ---
data = pd.DataFrame({
    "Student": ["NavyaAchar", "GilliNata", "Seetha", "Tanush", "Chethan"],
    "Math": [98, 88, 92, 85, 79],
    "Science": [90, 90, 67, 93, 85],
    "English": [78, 84, 61, 89, 82],
    "Age": [16, 15, 16, 15, 16]
})


print("Top 5 rows of the dataset:")
print(data.head())


max_column = data.drop("Student", axis=1).max().idxmax()
print("\nColumn with the highest value:", max_column)


missing_values = data.isnull().sum()
print("\nMissing values in each column:")
print(missing_values)


class_average = data[["Math", "Science", "English"]].mean().mean()


data["Total"] = data[["Math", "Science", "English"]].sum(axis=1)
top_student = data.loc[data["Total"].idxmax(), "Student"]


print("\n5 Simple Insights:")
print(f"1. Dataset has {data.shape[0]} rows and {data.shape[1]} columns (including Total).")
print(f"2. Column '{max_column}' contains the highest number in the dataset.")
print(f"3. Missing values per column:\n{missing_values}")
print(f"4. Class average for Math, Science, English: {class_average:.2f}")
print(f"5. Top student overall: {top_student}")