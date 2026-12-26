import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("dataset/house.csv")
df_sorted=df.sort_values(by="area")

plt.scatter(df["area"],df["price"], color="blue")
plt.plot(df_sorted["area"],df_sorted["price"],color="red")
# plt.plot(df["area"],df["price"],color="red")
plt.title("House Area VS Price")
plt.xlabel("Area (sq ft)")
plt.ylabel("Price (crores)")
plt.grid(True)
plt.show()