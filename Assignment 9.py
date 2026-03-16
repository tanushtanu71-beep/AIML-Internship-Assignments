import matplotlib.pyplot as plt


students = ["Sanjay", "Chaaru", "Tanush", "Sangeetha", "Surya"]
math_scores = [75, 88, 92, 85, 79]

#  Bar Chart
plt.figure(figsize=(6,4))
plt.bar(students, math_scores, color='skyblue')
plt.title("Math Scores of Students")
plt.xlabel("Students")
plt.ylabel("Scores")
plt.show()

#  Pie Chart
plt.figure(figsize=(6,6))
plt.pie(math_scores, labels=students, autopct='%1.1f%%', startangle=140)
plt.title("Math Score Distribution")
plt.show()

# Histogram
plt.figure(figsize=(6,4))
plt.hist(math_scores, bins=5, color='lightgreen', edgecolor='black')
plt.title("Histogram of Math Scores")
plt.xlabel("Scores")
plt.ylabel("Number of Students")
plt.show()

#  Short Data Story
print("Data Story:")
print("1. Tanush has the highest Math score, while Sanjay has the lowest.")
print("2. Most students scored between 75 and 92.")
print("3. The bar chart shows individual scores clearly.")
print("4. The pie chart shows Liam contributes the largest portion of scores.")
print("5. The histogram shows scores are fairly evenly distributed.")