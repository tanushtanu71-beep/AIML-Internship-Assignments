import pandas as pd
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "Student": ["Divyashree", "Manoj", "Suresh", "Kedar", "Tanush"],
    "Study_Hours": [2, 4, 6, 8, 10],
    "Marks": [50, 60, 70, 85, 95]
})

print("Dataset:")
print(data)

X = data["Study_Hours"]
y = data["Marks"]


plt.scatter(X, y, color='purple')
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()


print("\nObservation:")
print("1. As Study Hours increase, Marks also increase.")
print("2. There is a positive relationship between study time and scores.")
print("3. Students who study more tend to score higher marks.")