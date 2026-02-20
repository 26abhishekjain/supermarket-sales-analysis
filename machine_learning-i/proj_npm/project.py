
import pandas as pd
import numpy as np

np.random.seed(42)

data = {
    "Order_ID": range(1001, 1051),
    "Category": np.random.choice(["Electronics", "Clothing", "Grocery"], 50),
    "City": np.random.choice(["Delhi", "Mumbai", "Pune", "Bangalore"], 50),
    "Quantity": np.random.randint(1, 6, 50),
    "Price": np.random.randint(100, 2000, 50)
}

df = pd.DataFrame(data)
df["Total_Sales"] = df["Quantity"] * df["Price"]

df.head()

overall_sale = df["Total_Sales"].sum()
print(overall_sale)

cat_total_sale = df.groupby("Category")["Total_Sales"].sum()
print(cat_total_sale)

city_wise_avg_sale = df.groupby("City")["Total_Sales"].mean()
print(city_wise_avg_sale.round(3))



highest_salling_cat = cat_total_sale.idxmax()
print(highest_salling_cat)

top_high_sale_order = df.sort_values(by="Total_Sales",ascending=False)
print(top_high_sale_order.head())


convert = np.array(df["Total_Sales"])
print(convert)

print(convert.mean())
print(np.median(convert))
print(convert.std())

avg = convert.mean()
above = np.sum(convert > avg)
print(above)



import matplotlib.pyplot as plt

fig,ax = plt.subplots(2,2,figsize=(5,8))


categroy_wise_sale = df.groupby("Category")["Total_Sales"].sum()
ax[0,0].bar(cat_total_sale.index, cat_total_sale.values)
ax[0,0].set_title("Category wise Total_sales")
ax[0,0].set_xlabel("Category")
ax[0,0].set_ylabel("Total Sales")
ax[0,0].grid(axis="y")


city_wise = df.groupby("City")["Total_Sales"].sum()
ax[0,1].pie(city_wise,labels = city_wise.index,autopct="%1.1f%%")
ax[0,1].set_title("City Wise Total Sales")


ax[1,0].hist(df["Total_Sales"],bins=10)
ax[1,0].set_title("Total Sales")
ax[1,0].set_xlabel("Total Sales")
ax[1,0].set_ylabel("Frequency")


ax[1,1].scatter(df["Quantity"],df["Total_Sales"])
ax[1,1].set_title("Quantity vs Total Sales")
ax[1,1].set_xlabel("Quantity")
ax[1,1].set_ylabel("Total Sales")
ax[1,1].grid(True)


plt.show()

df["Profit"] = 0.2 * df["Total_Sales"]
df["Profit"].plot(marker="o",color="pink",linewidth = 0.9)
plt.title("Profit Trend")
plt.xlabel("Order Index")
plt.ylabel("Profit")
plt.grid(True)

print(df)
plt.show()



