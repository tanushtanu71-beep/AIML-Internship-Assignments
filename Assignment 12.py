import pandas as pd
from sklearn.linear_model import LinearRegression
data = pd.DataFrame({
    "Size": [500, 700, 900, 1200, 1500],
    "Bedrooms": [1, 2, 2, 3, 3],
    "Price": [150, 200, 250, 300, 350]
})

print("Dataset:")
print(data)


X = data[["Size", "Bedrooms"]]
y = data["Price"]


model = LinearRegression()
model.fit(X, y)


predicted_prices = model.predict(X)
print("\nPredicted Prices for existing data:")
print(predicted_prices)


new_house = [[1000, 2]]
predicted_price = model.predict(new_house)
print("\nPredicted Price for new house (1000 sq ft, 2 bedrooms):")
print(predicted_price[0])