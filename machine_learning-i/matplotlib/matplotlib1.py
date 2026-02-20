
"""

import numpy as np
import matplotlib.pyplot as plt

months = np.arange(1, 13)
product_1_sales = np.random.randint(50, 150, size=12)
product_2_sales = np.random.randint(30, 130, size=12)

x = months
y1 = product_1_sales
y2 = product_2_sales

fig,ax = plt.subplots(figsize=(4,6))

ax.plot(x,y1,color="green",linestyle="--",marker="o",linewidth=1,label="Product_1_sales")
ax.plot(x,y2,color="pink",linestyle="-.",marker="s",linewidth=1,label="Product_2_sales")

ax.set_title("2024 Products Sale Data", fontsize=10)

ax.set_xlabel("Months",fontsize=8)
ax.set_ylabel("Products_sales",fontsize=8)

ax.legend(loc="upper left")

ax.grid(axis="x",linestyle="-.",alpha=0.9,color="pink")

plt.xticks(rotation=35)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.show()







import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Sample data (replace this with your actual data)
data = {
    'Student': ['A', 'B', 'C', 'D', 'E'],
    'Math': [80, 90, 70, 85, 88],
    'Science': [85, 92, 78, 80, 89],
    'Study_Hours': [5, 6, 4, 5, 6]
}

df = pd.DataFrame(data)

fig,ax = plt.subplots(2,2,figsize=(5,8))

ax[0,0].plot(df["Student"],df["Math"],
             label="Math",color="red",linestyle="--",
             linewidth="0.9",marker="o")
ax[0,0].plot(df["Student"],df["Science"],
             label="",color="brown",linestyle="-.",
             linewidth="0.9",marker="s")

ax[0,0].set_title("Student Marks")
ax[0,0].set_xlabel("Student")
ax[0,0].set_ylabel(" Marks")
ax[0,0].grid(True)

width = 0.35
x = np.arange(len(df["Student"]))
ax[0,1].bar(x - width/2,df["Math"],width,label="Math",color="green")
ax[0,1].bar(x + width/2,df["Science"],width,label="Science",color="yellow")
ax[0,1].set_title("Marks comparison")
ax[0,1].set_xlabel("Student")
ax[0,1].set_ylabel("Marks")
ax[0,1].grid(axis="y")

ax[1,0].scatter(df["Study_Hours"],df["Math"],color="blue",label="Math Marks")
ax[1,0].scatter(df["Study_Hours"],df["Science"],color="pink",label="Science Marks")
ax[1,0].set_title("Study Hours vs Marks")
ax[1,0].set_xlabel("Study Hours")
ax[1,0].set_ylabel("Marks")
ax[1,0].grid(True)



ax[1, 1].hist(df['Math'], bins=5, alpha=0.7, label='Math', density=True, color='blue', edgecolor='black')
ax[1, 1].hist(df['Science'], bins=5, alpha=0.7, label='Science', density=True, color='green', edgecolor='black')
ax[1, 1].set_title('Marks Distribution')
ax[1, 1].set_xlabel('Marks')
ax[1, 1].set_ylabel('Density')
ax[1, 1].grid(True) 

ax[0, 0].legend()
ax[0, 1].legend()
ax[1, 0].legend()
ax[1, 1].legend()

# Apply tight_layout to avoid overlap
plt.tight_layout()
plt.show()







import matplotlib.pyplot as plt
import numpy as np

# Sample data: Company department budgets
departments = ['Marketing', 'Sales', 'R&D', 'IT', 'HR']
budget = [50000, 70000, 120000, 80000, 60000]

# Create a 1x2 subplot layout
fig, axs = plt.subplots(1, 2, figsize=(14, 6))

# 1. Horizontal Bar Chart (sorted by budget)
sorted_idx = np.argsort(budget)[::-1]  # Sort in descending order
departments_sorted = np.array(departments)[sorted_idx]
budget_sorted = np.array(budget)[sorted_idx]

# Custom colors for bars
colors = ['#66c2a5', '#fc8d62', '#8da0cb', '#e78ac3', '#a6d854']

axs[0].barh(departments_sorted, budget_sorted, color=colors)
axs[0].set_title('Department Budget Distribution', fontsize=14)
axs[0].set_xlabel('Budget ($)', fontsize=12)
axs[0].set_ylabel('Departments', fontsize=12)

# Add value labels to the bars
for i, v in enumerate(budget_sorted):
    axs[0].text(v + 2000, i, f"${v:,}", va='center', fontsize=10)

# Remove unnecessary spines (top and right)
axs[0].spines['top'].set_visible(False)
axs[0].spines['right'].set_visible(False)

# 2. Pie Chart (Budget distribution)
axs[1].pie(budget, labels=departments, autopct='%1.1f%%', startangle=90, colors=colors, textprops={'fontsize': 12})

# Title for pie chart
axs[1].set_title('Budget Allocation by Department', fontsize=14)

# Add some space between the charts
plt.tight_layout()

# Show the figure
plt.show()


"""

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import pandas as pd

# Sample Data (Replace with actual dataset)
months = np.arange(1, 13)
revenue = np.random.randint(20000, 50000, size=12)
expenses = np.random.randint(15000, 35000, size=12)
categories = ['Electronics', 'Clothing', 'Food', 'Beauty', 'Sports']
category_sales = [12000, 15000, 25000, 18000, 22000]
customer_ages = np.random.randint(18, 60, size=100)

# Create a 2x2 subplot layout (custom size)
fig, axs = plt.subplots(2, 2, figsize=(14, 10), gridspec_kw={'height_ratios': [3, 1]})

# --------------------- Top (Full Width) ---------------------

# Line Plot - Revenue & Expenses
axs[0, 0].plot(months, revenue, color='green', marker='o', label='Revenue', linewidth=2)
axs[0, 0].plot(months, expenses, color='red', marker='s', label='Expenses', linewidth=2)
axs[0, 0].set_title('Monthly Revenue & Expenses', fontsize=16)
axs[0, 0].set_xlabel('Month', fontsize=12)
axs[0, 0].set_ylabel('Amount ($)', fontsize=12)
axs[0, 0].legend(loc='upper left')
axs[0, 0].grid(True)  # Enable grid
axs[0, 0].set_xticks(months)  # Custom ticks for months
axs[0, 0].tick_params(axis='x', rotation=45)  # Rotate x-axis labels for better readability

# -------------------- Bottom Left ----------------------

# Grouped Bar Chart - Category Sales
axs[1, 0].bar(categories, category_sales, color=['#66c2a5', '#fc8d62', '#8da0cb', '#e78ac3', '#a6d854'])
axs[1, 0].set_title('Product Category Sales', fontsize=14)
axs[1, 0].set_xlabel('Category', fontsize=12)
axs[1, 0].set_ylabel('Sales ($)', fontsize=12)
axs[1, 0].grid(axis='y', linestyle='--', alpha=0.7)  # Add grid to y-axis

# -------------------- Bottom Right ----------------------

# Histogram - Customer Age Distribution with KDE (Seaborn)
sns.histplot(customer_ages, kde=True, ax=axs[1, 1], color='blue', bins=15)
axs[1, 1].set_title('Customer Age Distribution', fontsize=14)
axs[1, 1].set_xlabel('Age', fontsize=12)
axs[1, 1].set_ylabel('Frequency', fontsize=12)
axs[1, 1].grid(True)  # Enable grid

# Adjust layout to avoid overlap
plt.tight_layout()

# Show the plot
plt.show()






