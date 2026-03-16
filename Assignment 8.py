import pandas as pd


data = pd.DataFrame({
    "Name": ["Tanush", "Yash", "tanush", "Vijay", None],
    "Age": [25, 30, 25, None, 22],
    "City": ["Kolar", "Udupi", "Kolar", "Bangalore", None]
})

print("Original Dataset:")
print(data)


data["Age"].fillna(data["Age"].mean(), inplace=True)

data["Name"].fillna("Unknown", inplace=True)
data["City"].fillna("Unknown", inplace=True)


data.drop_duplicates(inplace=True)


data["Name"] = data["Name"].str.lower()
data["City"] = data["City"].str.title()

print("\nCleaned Dataset:")
print(data)


print("\nWhy data cleaning matters:")
print("1. Removes inconsistencies and errors in data.")
print("2. Handles missing values so calculations are accurate.")
print("3. Removes duplicates to avoid counting the same record twice.")
print("4. Standardizes text for uniform analysis.")
print("5. Overall, clean data leads to better insights and decision-making.")