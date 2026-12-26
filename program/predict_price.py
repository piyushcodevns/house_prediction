import pandas as pd  # To read csv
from sklearn.linear_model import (
    LinearRegression,
)  # To basically predict and to learn from model
import matplotlib.pyplot as plt  # Libary to make Graph
import numpy as np

# Reading csv through pandas
file_path = "dataset/house_price_prediction.csv"
df = pd.read_csv(file_path)
print(df)

# Input and Output sepration
X = df[["Area_sqft", "Bedrooms", "Bathrooms", "Age_Years"]]
Y = df["Price_USD"]

# To train model
model = LinearRegression()
model.fit(X, Y)

# Input
area = int(input("Enter the area(sqrt): "))
bedrooms = int(input("Enter no. of bedrooms: "))
bathroom = int(input("Enter no. of bathroom: "))
year = int(input("Enter the age of year: "))

# Add data in userframe
new_data = pd.DataFrame(
    [[area, bedrooms, bathroom, year]],
    columns=["Area_sqft", "Bedrooms", "Bathrooms", "Age_Years"],
)

# Precit price by using libery
predicted_price = int(model.predict(new_data).item())
print(f"Predicted Price: {predicted_price:,}")

# Add new data into csv
new_data["Price_USD"] = predicted_price
new_data.to_csv(file_path, mode="a", header=False, index=False)
print("done")


df = pd.concat([df, new_data], ignore_index=True)

df_sorted = df.sort_values("Area_sqft")

x = df_sorted["Area_sqft"]
y = df_sorted["Price_USD"]

plt.plot(x, y, color="lightblue")
plt.scatter(x, y, color="blue", marker="o")

m, b = np.polyfit(x, y, 1) 
plt.plot(x, m * x + b, color="red", linewidth=2)

plt.scatter(area, predicted_price, color="green")
plt.xlabel("Area (sqft)")
plt.ylabel("Price (Crore)")
plt.title("House Price Prediction Graph")
plt.grid()
plt.show()