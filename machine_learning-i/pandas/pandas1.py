

"""
import pandas as pd
index = pd.MultiIndex.from_tuples([ 
    (2023,"Q1"),
    (2024,"Q1"),
    (2023,"Q2"),
    (2024,"Q2"),
    (2023,"Q2")
],name=["Year","Quarter"])
df = pd.DataFrame({"Revenue":[200,300,400,500,600]},index=index)

print(df.loc[2024])




import pandas as pd

index = pd.MultiIndex.from_tuples([
    ("IT","Amit"),
    ("HR","Sita"),
    ("HR","Ram"),
    ("HR","Ankit"),
    ("IT","Karan"),
    ("IT","Aman"),
] , name=["Department","Employee"])
df = pd.DataFrame({"Salary":[200,300,400,250,450,350]},index=index)
print(df) 









import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Emp_ID": [101,102,103,104,105,106,107],
    "Name": ["Amit","Riya","Sumit","Neha","Rohan","Pooja","Karan"],
    "Department": ["IT","HR","IT","Finance","HR","IT","Finance"],
    "Age": [23,25,22,28,26,np.nan,30],
    "Salary": [50000,60000,55000,70000,np.nan,65000,72000],
    "Experience": [1,3,1,5,4,np.nan,6],
    "Join_Date": pd.to_datetime([
        "2022-01-10","2021-05-15","2023-03-01",
        "2020-11-20","2021-08-12","2022-07-18","2019-06-30"
    ])
import pandas as pd

# emp DataFrame
emp = pd.DataFrame({
    'EmpID': [1, 2, 3],
    'Name': ['Amit', 'Neha', 'Rahul'],
    'Dept': ['HR', 'IT', 'Finance']
})

# sal DataFrame
sal = pd.DataFrame({
    'EmpID': [1, 2, 4],
    'Salary': [50000, 60000, 70000]
})
        "2022-01-10","2021-11-05","2017-06-30","2023-02-14"
    ])
}

df = pd.DataFrame(data)


it_dep = df[df["Department"] == "IT"]
print(it_dep[["Name","Salary"]])


highest_emp = df.sort_values(by="Salary",ascending=False).head(3)
print(highest_emp)



df["Salary_category"] = df["Salary"].apply(lambda x: "High" if x >= 70000 else "Low")
print(df)




dep_avg_sal = df.groupby("Department")["Salary"].mean()
print(dep_avg_sal.sort_values(ascending=False))




emp_count = df.groupby("Department")["Name"].count()
print(emp_count)




missing = df.groupby("Department")["Salary"].mean()
df = df["Salary"].fillna(df["Department"].map (missing))
print(df)
 



df_fill = df["Salary"].fillna(df.groupby("Department")["Salary"].transform("mean"))
print(df_fill)




df["Experience_Year"] = 2026 - df["Join_Date"].dt.year 

print(df)



import matplotlib.pyplot as plt

df_avg = df.groupby("Department")["Salary"].mean()
plt.figure(figsize=(7,4))
bars = plt.bar(df_avg.index, df_avg.values,alpha=0.8,color="green",edgecolor="black")
plt.title("Department wise Avg Salary")
plt.xlabel("Department")
plt.ylabel("Avg Salary")

for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, yval + 500,round(yval),ha="center",va="bottom",fontsize=10)
plt.show()



import matplotlib.pyplot as plt

plt.figure(figsize=(4,7))
plt.hist(df["Salary"], bins=8,color="skyblue",edgecolor="black",alpha=0.9)
plt.title("Salary Distribution")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()

skewness = df["Salary"].skew()
print("Skewness:", skewness)



import numpy as np
import pandas as pd

data = [
    ("HR",2021),
    ("IT",2024),
    ("HR",2022),
    ("IT",2029),
    ("HR",2027),
    ("IT",2025),
    ("HR",2026)
]

index = pd.MultiIndex.from_tuples(data, names=["Department","Year"])
df = pd.DataFrame({"Salary":[2300,3300,4400,6000,5000,8000,1200]},index=index)
print(df)


print(df.xs(2024,level="Year"))

avg_sal = df.groupby("Department")["Salary"].mean().round(2)
print(avg_sal)

print(df.reset_index())






df_col = pd.DataFrame({
    "Salary":[50000,60000],
    "Age":[25,30]
})

df_col = df_col.reindex(columns=["Age","Salary","Experience"])
print(df_col)








import pandas as pd

df = pd.DataFrame({"Salary":[2000,3000,4000]},index=["A","B","C"])
print(df)

reindex = df.reindex(["B","C","D","E"],fill_value=-1)
print(reindex)


s1 = pd.Series([100,200,300],index=["X","Y","Z"])
s2 = pd.Series([10,20],index=["Y","W"])

print(s1.add(s2,fill_value=0))




import pandas as pd
df = pd.DataFrame({"Name":["A","B","C","D"],"Salary":[200,300,400,500]}
                  ,index=[100,101,102,103])

df_row = df.reindex(index=[103,101,104])
print(df_row)

df_col = df.reindex(columns=["Name","Salary","Age"])
print(df_col)


# row index row order ko change kerta ha , or columns index column order ko



import pandas as pd

# emp DataFrame
emp = pd.DataFrame({
    'EmpID': [1, 2, 3],
    'Name': ['Amit', 'Neha', 'Rahul'],
    'Dept': ['HR', 'IT', 'Finance']
})

# sal DataFrame
sal = pd.DataFrame({
    'EmpID': [1, 2, 3],
    'Salary': [50000, 60000, 70000]
})

import pandas as pd

# emp DataFrame
emp = pd.DataFrame({
    'EmpID': [1, 2, 3],
    'Name': ['Amit', 'Neha', 'Rahul'],
    'Dept': ['HR', 'IT', 'Finance']
})

# sal DataFrame
sal = pd.DataFrame({
    'EmpID': [1, 2, 3],
    'Salary': [50000, 60000, 70000]
})

import pandas as pd

# emp DataFrame
emp = pd.DataFrame({
    'EmpID': [1, 2, 3],
    'Name': ['Amit', 'Neha', 'Rahul'],
    'Dept': ['HR', 'IT', 'Finance']
})

# sal DataFrame
sal = pd.DataFrame({
    'EmpID': [1, 2, 3],
    'Salary': [50000, 60000, 70000]
})





import pandas as pd

# emp DataFrame
emp = pd.DataFrame({
    'EmpID': [1, 2, 3],
    'Name': ['Amit', 'Neha', 'Rahul'],
    'Dept': ['HR', 'IT', 'Finance']
})

# sal DataFrame
sal = pd.DataFrame({
    'EmpID': [1, 2, 4],
    'Salary': [50000, 60000, 70000]
})

merge = pd.merge(emp,sal,on="EmpID",how="inner")
print(merge)


join = emp.set_index("EmpID").join(sal.set_index("EmpID"),how="inner")
print(join)


df_2023 = pd.DataFrame({"Sales":[100,200]})
df_2024 = pd.DataFrame({"Sales":[300,400]})

print(pd.concat([df_2023,df_2024],keys=["2023","2024"]))






import numpy as np
n = np.array([1,2.5,3])
print(n.dtype)
# dtype is float , numpy humasha safest type chunta ha taki data loss na ho


import numpy as np
n = np.arange(12).reshape(3,4,order="F")
print(n[:,0])  

# order f is column major 
# column slicing is fast


import numpy as np
n = np.array([10,-5,3,-2,8])
n = np.maximum(n,0)
print(n)


n = np.arange(5)
# np.vectorize(lambda x: x*x)(n) ture vectorize func nhi ha
#  ye sirf python loop ko wrape kerta ha 

b = n*n
print(b)

print(np.square(n))



n = np.arange(6).reshape(2,3)
b = np.array([10,20])
c = b.reshape([2,1])
print(n + c)



n = np.ones((3,1))
b = np.arange(4)

print(n  + b)
# shape (3,4)


n = np.array([40,10,20,10,30])

value , count = np.unique(n,return_counts=True)
r = {int(k):int(v) for k,v in zip(value,count)}

print(r)



n = np.array([10,20,30,40])
idx = np.searchsorted(n,25)
print(idx)
# index = 2 , jab hume kissi array me koi element dalna ho bina order ko khrab kia





n = np.array([1,2,3,4,5])
b = np.array([4,5,6,7])

print(np.union1d(n,b))
print(np.setdiff1d(n,b))
print(np.setdiff1d(b,n))






from numpy.polynomial import polynomial
p = polynomial.Polynomial([6,-5,1])
print(p)
print(p.roots())
print(p(2))




x = np.linspace(0,5,100)
y = x** 2

print(np.trapz(y,x))
# method use traipzoid rule


from scipy import sparse
dense = np.random.rand(1000,1000)
dense[dense < 0.9] = 0

sparse_mtx = sparse.csr_matrix(dense)

print(dense.nbytes)
print(sparse_mtx.data.nbytes)






import pandas as pd

df = pd.DataFrame({
    'EmployeeID': [1,2,3,4,5,6,7,8],
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'Grace', 'Henry'],
    'Dept': ['HR','IT','IT','HR','IT','HR','IT','HR'],
    'Salary': [48000, 60000, 72000, 55000, 68000, 50000, 75000, 80000],
    'JoiningOrder': [1,2,3,4,5,6,7,8]  # Joining order for cumulative avg
})

print(df)


df["Avg_sal-3Month"] = df.groupby("Dept")["Salary"].rolling(window=3,min_periods=1).mean().reset_index(0,drop=True)
print(df.round(2))



df = df.sort_values("JoiningOrder")
df["Comulative_avg_sal"] = df["Salary"].expanding().mean()
print(df.round(2))


df["Ewm3"] = df["Salary"].ewm(span=3,adjust=False).mean()
print(df.round(2))






bins = [0,50000,70000,float("inf")]
label = ["Low","Medium","High"]
df["Sal_category"] = pd.cut(df["Salary"],bins=bins,labels=label,right=True)


print(df)


df["Sal_cat"] = df["Salary"].map(lambda x: "Low" if x < 50000 else ( "Medium" if x < 70000 else "High"))
print(df)






df["Dep_avg"] = df.groupby("Dept")["Salary"].transform("mean")
df["compare"] = df["Salary"] > df["Dep_avg"]
print(df)




df = df.query("(Salary > 60000) & (Dept == 'IT')")
print(df)

df.eval("Bonus =  Salary * 0.1",inplace=True)
df.eval("Total_Pay = Salary + Bonus",inplace=True)
print(df)








import pandas as pd
import numpy as np

np.random.seed(0)

df = pd.DataFrame({
    "Emp_ID": range(1, 10001),
    "Department": np.random.choice(["IT", "HR", "Finance", "Sales"], 10000),
    "Salary": np.random.randint(30000, 120000, 10000),
    "Experience": np.random.randint(1, 15, 10000)
})



file_path = "Emp_data.parquet"
df.to_parquet(file_path,engine="pyarrow")
df_read = pd.read_parquet(file_path,engine="pyarrow")

rows = df.shape[0] == df_read.shape[0]
cols = list(df.columns) == list(df_read.columns)

print(rows)
print(cols)



file_path = "Emp_data.feather"
df.reset_index(drop=True).to_feather(file_path)
df_read = pd.read_feather(file_path)
print(df.equals(df_read))



import pyarrow as pa
arrow_table = pa.Table.from_pandas(df)
df_arrow = arrow_table.to_pandas()

print(df.equals(df_arrow))


import h5py

n = df.to_hdf("data.h5",complib="blosc")
print(n)

b = df.to_hdf("data.h5")
print(b)






import pandas as pd
data = {"Name":["Aman","Riya","Kunal","Neha"],
        "Age":[23,25,22,24],
        "Marks":[85,90,78,88]}
df = pd.DataFrame(data)



# Question 2
filter = df[df["Marks"] > 85]
print(filter)




# Question 3
df["Status"] = df["Marks"].apply(lambda x : "Pass" if x >= 85 else "Average")
print(df)



#Question 4

df = df.sort_values(by="Marks",ascending=False)
print(df)



df_avg = df["Marks"].mean()
df_max = df["Marks"].max()

student = df[df["Marks"] == df_max]
print(student)


"""


"""
import pandas as pd

# Data dictionary बनाते हैं
data = {
    "Department": ["HR", "IT", "IT", "HR", "IT"],
    "Employee": ["Aman", "Riya", "Kunal", "Neha", "Sara"],
    "Salary": [50000, 60000, 55000, 52000, 70000],
    "Bonus": [5000, 6000, 5500, 5200, 7000]
}

# DataFrame बनाना
df = pd.DataFrame(data)





#  Q 1 
df["Total_Salary"] = df["Salary"] + df["Bonus"]
df_dep_sum = df.groupby("Department")["Total_Salary"].sum()
print(df_dep_sum)
df_avg = df.groupby("Department")["Salary"].mean()
print(df_avg)





# Q2

df_filter = df[(df["Salary"] > 55000) & (df["Bonus"] < 7000)]
print(df_filter)



# Q3

df["NetSalary"] = df["Salary"] + df["Bonus"]
print(df)

df["Status"] = df["NetSalary"].apply(lambda x: "High" if x >= 65000 else ("Medium"  if  55000 <= x <= 64999  else "Low" ))
print(df)




def salary(n):
    if n >= 65000:
       return "High"
    elif 55000 <=  n  <= 64999:
       return "Medium"
    else:
       return "Low"
df["Grade"] = df["Salary"].apply(salary)
print(df)


#Q4
df_sort = df.sort_values(by="NetSalary",ascending=False)
print(df_sort.reset_index(drop=True))

#Q5
df = df.pivot_table(index="Department",values="Salary",aggfunc=["sum","mean"])
print(df.round(2))






import pandas as pd

# Data dictionary बनाते हैं
data = {
    "Year": [2022, 2022, 2022, 2023, 2023, 2023],
    "Department": ["IT", "HR", "IT", "IT", "HR", "IT"],
    "Employee": ["Riya", "Aman", "Kunal", "Riya", "Aman", "Kunal"],
    "Sales": [50000, 40000, 55000, 60000, 45000, 58000]
}

# DataFrame बनाना
df = pd.DataFrame(data)

# Output दिखाना
print(df)

df = df.set_index(["Year","Department"])
df =  df.groupby(["Year","Department"])['Sales'].sum()
print(df)




"""
"""
import pandas as pd

year = [2022,2022,2023,2022,2023]
quarter = ["Q1","Q2","Q1","Q1","Q2"]
ind_tuple = list(zip(year,quarter))

index = pd.MultiIndex.from_tuples(ind_tuple,names=["Year","Quarter"])
df = pd.DataFrame({"Sales":[1000,2000,1400,2000,1300]},index=index)
print(df)


df2023 = df.loc[2023]
print(df2023)



dfQ1 = df.xs("Q1",level="Quarter")
print(dfQ1.reset_index())


import pandas as pd
s1 = pd.Series([10,20,30],index=["A","B","C"])
s2 = pd.Series([20,30,40],index=["B","C","D"])

#print(s1 + s2)

fill = s1.add(s2,fill_value=0)
print(fill)


import pandas as pd

# Employee DataFrame
emp = pd.DataFrame({
    "Emp_ID": [1, 2, 3, 4],
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Dept_ID": [101, 102, 103, 104]
})

# Department DataFrame
dept = pd.DataFrame({
    "Dept_ID": [101, 102, 103],
    "Dept_Name": ["HR", "Finance", "IT"]
})

print("Employee DataFrame:\n", emp)
print("\nDepartment DataFrame:\n", dept)


dfleft = emp.merge(dept,on="Dept_ID",how= "left")
dfinner = emp.merge(dept,on="Dept_ID",how= "inner")
print(dfleft)
print(dfinner)



import pandas as pd

# df1
df1 = pd.DataFrame({"Value1": [10, 20, 30]}, index=[1, 2, 3])

# df2
df2 = pd.DataFrame({"Value2": [40, 50, 60]}, index=[2, 3, 4])

print("df1:\n", df1)
print("\ndf2:\n", df2)

join = df1.join(df2,how="inner")
print(join)

con_R = pd.concat([df1,df2],axis=0)
print(con_R)





import pandas as pd


data = {
    "Date": ["2026-02-10", "2026-02-11", "2026-02-12", "2026-02-13"],
    "Sales": [1000, 1500, 1200, 1800]
}

# DataFrame 
df = pd.DataFrame(data)
df["Date"] = pd.to_datetime(df["Date"])

print(df)

df["rolling_mean"] = df["Sales"].rolling(window=3).mean()
df['rolling_sum'] = df["Sales"].rolling(window=3).sum()

print(df)


df["Ewm"] =  df["Sales"].ewm(span=3, adjust=False).mean()
print(df)


import pandas as pd
import pandas as pd

# Sample data
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "Salary": [50000, 60000, 55000, 70000, 65000],
    "Dept": ["HR", "Finance", "HR", "IT", "Finance"]
}

df = pd.DataFrame(data)
print(df)

print(df["Salary"].map(lambda x :x * 1.1))
df["Sal_cat"] = df["Salary"].apply(lambda x: "High" if x > 65000 else ("Medium" if 55000 <=  x <= 65000 else "Low"))
print(df)

df["Sal_norm"] = df.groupby("Dept")["Salary"].transform(lambda x: (x - x.mean()) / x.std() if len(x) > 1 else 0)
print(df)




import pandas as pd

# Sample data
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "Salary": [50000, 60000, 55000, 70000, 65000],
    "Age": [25, 28, 32, 29, 27],
    "Dept": ["HR", "Finance", "HR", "IT", "Finance"]
}

df = pd.DataFrame(data)
print(df)

filter = df.query("Salary > 50000 and Age < 30")
col = filter.eval("Bonus = Salary * 0.10")
print(filter)
print(col)





import numpy as np
import pandas as pd

np.random.seed(23)
n = 1000000
df = pd.DataFrame({"Category":np.random.choice(["A","B","C","D"],size=n),
                   "Value": np.random.rand(n) * 1000})

print(df.info())
print(df.head())

df["Category"] = df["Category"].astype("category")
print(df.info())


from numba import njit
@njit

def rolling_mean(arr,window):
    n = arr.shape[0]
    result = np.empty(n)
    result[:] = np.nan
    s = 0.0
    for i in range(n):
        s += arr[i]
        if i >= window:
            s -= arr[i-window]
        if  i >= window-1:
            result[i] = s/window
    return result
window_size = 3
df["Rolling_mean"] = rolling_mean(df["Value"].values,window_size)
print(df.head(12).round(2))


"""




"""
import pandas as pd

data = {"Name":["A","B","C","D","E"],
        "Age":[22,25,23,26,24],
        "Salary":[25000,30000,28000,35000,32000]}
df = pd.DataFrame(data)

avg = df["Salary"].mean()
print(f'Average Salary -> {avg}')

high_sal = df.sort_values(by="Salary",ascending=False).head(1)
print(high_sal)

age_filter = df[df["Age"] > 23]
print(age_filter.reset_index(drop=True))






data = {"Name":["A","B","C","D","E"],
        "Age":[22,25,23,26,24],
        "Salary":[25000,30000,28000,35000,32000],
        "Department":["HR","IT","IT","HR","IT"]}
df = pd.DataFrame(data)

df_group =  df.groupby("Department").agg({"Salary":["mean"],"Name":["count"]})
print(df_group)



import pandas as pd

data = {
    "Name": ["Ali", "Ahmed", "Sara", "Zara"],
    "Age": [20, 22, 21, 23],
    "City": ["Lahore", "Karachi", "Islamabad", "Multan"]
}

df = pd.DataFrame(data, index=["a", "b", "c", "d"])
print(df.loc["c"])
print(df.loc["c","Age"])
print(df.iloc[2])
print(df.iloc[1,2])





import pandas as pd

# Data को dictionary के रूप में define करें
data = {
    "Product": ["A", "B", "A", "B", "C"],
    "Region": ["North", "South", "South", "North", "North"],
    "Sales": [1000, 1500, 1200, 1300, 900]
}

# DataFrame बनाएं
df = pd.DataFrame(data)

print(df)

total_sal = df.groupby("Product")["Sales"].sum()
print(f'Total Sales per Product :->  {total_sal}')

hig_sal_reg = df.groupby("Region")["Sales"].max()
print(hig_sal_reg.tail(1))


total_sale = df["Sales"].sum()
print(total_sale)



"""


"""


import pandas as pd
data = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Age": [22, 25, 23, 26, 24],
    "Marks": [80, 75, 90, 85, 70]
}

df = pd.DataFrame(data)
print(df.head(3))
print(df.info())


filterdf = df[(df["Marks"] >= 80) & (df["Age"] <= 25)]
print(filterdf)


df["Grade"] = df["Marks"].apply(lambda x: "A" if x>=85 else ("B" if 75<=x<=84 else "c"))
print(df.sort_values(by="Marks",ascending=False))

dfmax_marks = df.loc[df["Marks"].idxmax()]
print(dfmax_marks)


dfmin_age = df["Age"].min()
print(dfmin_age)



data2 = {
    "Department": ["IT", "HR", "IT", "HR", "Finance"],
    "Salary": [50000, 40000, 60000, 45000, 55000]
}
df = pd.DataFrame(data2)

avg_sal = df.groupby("Department")["Salary"].mean()
total_Sal = df.groupby("Department")["Salary"].sum()
print(f"Dep wise Avg sal -> {avg_sal}")
print(f"Dep wise total sal -> {total_Sal}")


df_group = df.groupby("Department").agg({"Salary":["mean","sum"]})
print(df_group)


df.loc[1,"Salary"] = np.nan
df.loc[3,"Department"] = np.nan
print(df)

count = df.isnull().sum()
print(count)
df["Salary"].fillna(df["Salary"].mean(),inplace=True)
df["Department"].fillna(df["Department"].mode()[0])
print(df)





import pandas as pd

# पहला DataFrame: df1
df1 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Name': ['Amit', 'Neha', 'Raj']
})

# दूसरा DataFrame: df2
df2 = pd.DataFrame({
    'ID': [1, 2, 4],
    'Marks': [85, 90, 78]
})

print("df1:")
print(df1)

print("\ndf2:")
print(df2)


inner_merg = pd.merge(df1,df2,on='ID',how="inner")
left_merg = pd.merge(df1,df2,on="ID",how="left")
print(inner_merg) # common id ko merge kia
print(left_merg)  




import pandas as pd
data = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Karan"],
    "Age": [22, 25, 23, 26, 24],
    "Marks": [80, 75, 90, 85, 70]
}

df = pd.DataFrame(data)

min = df["Marks"].min()
max = df["Marks"].max()

scaling = (df['Marks'] - min) / (max - min)
print(scaling)






import pandas as pd
import numpy as np


data = {
    "CustomerID": [101,102,103,104,105,106,107,108],
    "City": ["Delhi","Mumbai","Delhi","Pune","Mumbai","Pune","Delhi","Mumbai"],
    "Age": [25,32,28,40,35,29,23,38],
    "Salary": [50000,60000,52000,80000,75000,58000,48000,72000],
    "Purchased": ["Yes","No","Yes","No","Yes","No","Yes","No"]
}

df = pd.DataFrame(data)



df["Purchase_rate"] = df["Purchased"].astype("category").cat.codes

City_wise_avg = df.groupby("City")["Salary"].mean()
City_wise_purchaserate = df.groupby("City")["Purchase_rate"].mean() * 100
result = pd.DataFrame({"City_Wise_avg_sal":City_wise_avg,
                       "City_Wise_purchased_rate":City_wise_purchaserate})
print(result)




df["Age_group"] = df["Age"].apply(lambda x: "Young" if 20<x<29 else ("Adult" if 30<x<39 else "Senior"))
df["Salary_per_age_ratio"] = df["Salary"] / df["Age"]
print(df.round(2))

# method 2
bins = [0,29,39,100]
label = ["Young","Adult","Senior"]
df["Age_groups"] = pd.cut(df["Age"],bins=bins,labels=label)
df["Sal_ratio"] = df["Salary"] / df["Age"]
print(df.round(2))



from sklearn.preprocessing import LabelEncoder,OneHotEncoder

df["purchase_rate"] = df["Purchased"].map({"Yes":1,"No":0})

#labelEncoder
le = LabelEncoder()
df["City_label"] = le.fit_transform(df["City"])
print(df)
# OneHotEncoder
df_onehot = pd.get_dummies(df,columns=["City"]).astype(int)
print(df_onehot)







import pandas as pd
import numpy as np


data = {
    "CustomerID": [101,102,103,104,105,106,107,108],
    "City": ["Delhi","Mumbai","Delhi","Pune","Mumbai","Pune","Delhi","Mumbai"],
    "Age": [25,32,28,40,35,29,23,38],
    "Salary": [50000,60000,52000,80000,75000,58000,48000,72000],
    "Purchased": ["Yes","No","Yes","No","Yes","No","Yes","No"]
}

df = pd.DataFrame(data)

Q1 = df["Salary"].quantile(0.25)
Q3 = df["Salary"].quantile(0.75)

IQR = Q3 - Q1
lower = Q1 - 1.5*IQR
upper = Q3 + 1.5*IQR

outliers = df[(df["Salary"]<lower) | (df["Salary"] > upper)]
print(outliers)



df["Purchase_rate"] = df["Purchased"].map({"Yes":1,"No":0})
adv_groupby = df.groupby(["City","Age"]).agg({"Salary":"mean","Purchase_rate":"mean"}).reset_index()
print(adv_groupby)




pivot = pd.pivot_table(df,index="City",
                       columns="Purchased",
                       values="Salary",
                       aggfunc="mean")
print(pivot)




sort = df.sort_values(by="Salary",ascending=False)
print(sort.head(3))





from sklearn.preprocessing import MinMaxScaler
df_encode = pd.get_dummies(df,columns=["City","Purchased"],drop_first=True,dtype=int)
scaler = MinMaxScaler()
df_encode[["Age","Salary"]] = scaler.fit_transform(df_encode[["Age","Salary"]])
print(df_encode)




import pandas as pd
from sklearn.preprocessing import LabelEncoder , OneHotEncoder

data = {
    "CustomerID": [201,202,203,204,205,206,207,208,209,210],
    "Tenure": [1,5,2,8,3,10,4,6,7,9],
    "MonthlyCharges": [300,500,400,800,450,900,420,600,700,850],
    "TotalCharges": [300,2500,800,6400,1350,9000,1680,3600,4900,7650],
    "Contract": ["Month-to-month","Two year","Month-to-month","Two year",
                 "Month-to-month","Two year","Month-to-month","One year",
                 "One year","Two year"],
    "PaymentMethod": ["Credit Card","Bank Transfer","Credit Card","Bank Transfer",
                      "UPI","Credit Card","UPI","Bank Transfer",
                      "Credit Card","UPI"],
    "Churn": ["Yes","No","Yes","No","Yes","No","Yes","No","No","No"]
}


df = pd.DataFrame(data)


churn_rate = df["Churn"].value_counts(normalize=True)["Yes"]*100
print(f'churn Rate % -> {churn_rate}')

avg_tenure = df.groupby("Churn")["Tenure"].mean()
print(f'Avg_Tenure ->\n {avg_tenure}')





df["AvgChargePerMonth"] = df["TotalCharges"] / df["Tenure"]
highSpender = df["MonthlyCharges"].median()
LongTermCustomer = df[df["Tenure"]>6]
print(df)
print(f' HIghSpender -> {highSpender}')
print(f'LongTenrmCustomer -> \n {LongTermCustomer}')




for Col in ['MonthlyCharges',"TotalCharges"]:
   Q1 = df[Col].quantile(0.25)
   Q3 = df[Col].quantile(0.75)

   IQR = Q3 - Q1

   Lower = Q1 - 1.5 *IQR
   Upper = Q3 + 1.5 *IQR

   outlier = df[(df[Col] < Lower) | (df[Col] > Upper)]
   print(f'Outliers -> {len(outlier)}')




from sklearn.preprocessing import OneHotEncoder

df["Churn"] = df["Churn"].map({"Yes":1, "No":0})
df = pd.get_dummies(df,columns=["PaymentMethod","Contract"],drop_first=True, dtype=int)
print(df)

# kuki category me koi order nhi ha 




from sklearn.preprocessing import StandardScaler
df["AvgChargePerMonth"] = df["MonthlyCharges"] / df["TotalCharges"]

columns = ["Tenure","MonthlyCharges","TotalCharges","AvgChargePerMonth"]
scaler = StandardScaler()

df[columns] = scaler.fit_transform(df[columns])
print(df)



corr = df.corr()
corr_churn = corr["Churn"].sort_values(ascending=False)
print(corr_churn)









import pandas as pd
import numpy as np

data = {
    "OrderID": [1,2,3,4,5,6,7,8,9,10],
    "Customer": ["Amit","Neha","Raj","Amit","Neha","Raj","Amit","Neha","Raj","Amit"],
    "City": ["Delhi","Mumbai","Delhi","Pune","Mumbai","Delhi","Pune","Mumbai","Delhi","Pune"],
    "Category": ["Electronics","Clothing","Electronics","Clothing","Electronics",
                 "Clothing","Electronics","Clothing","Electronics","Clothing"],
    "Amount": [5000,3000,7000,2000,8000,2500,6000,3500,9000,4000],
    "Quantity": [1,2,1,3,2,2,1,4,1,3],
    "Discount": [0,5,np.nan,10,0,5,0,np.nan,15,0]
}

df = pd.DataFrame(data)

print(df.shape)   # shape of this DataFrame (row, colum)
print(df.dtypes)  # which type of columns data
print(df.head(5))   # top 5 rows
print(df.tail(3))   # last 3 rows
print(df.sample(3))   # 3 random rows DF


df_loc = df.loc[1:6,["Customer","Amount"]]
df_iloc =  df.iloc[1:7,[1,4]]
print(df_loc)
print(df_iloc)




df_at = df.at[df[df["OrderID"] == 5].index[0],"Amount"]
df_iat = df.iat[3,5]
print(df_at)
print(df_iat)



df["TotalPrice"] = df["Amount"] * df["Quantity"]
print(df)


# missing fill with median
df["Discount"] = df["Discount"].fillna(df["Discount"].median())
print(df)


filter = df[df["Amount"] > 6000]
filter1 = df[(df["City"] == "Delhi") & (df["Discount"] > 0)]
print(filter)
print(filter1)




sort = df.sort_values(by=["Amount","Customer"],ascending=[False,True])
print(sort)

col_dis = df["Discount"]   # save columns 
drop = df.drop(columns= ["Discount"])   # remove col
print(drop)

df["Discount"] = col_dis    # restore
print(df)


amount_mean = df["Amount"].mean()
total_rev = df["Amount"].sum()
Quantity_std = df["Quantity"].std()
print(amount_mean)
print(total_rev)
print(Quantity_std)






Groupby = df.groupby("City").agg(TotalRevenue = ("Amount","sum"),AvgDiscount=("Discount","mean"))
print(Groupby)


advgroupby = df.groupby(["City","Category"]).agg(TotalRevenue = ("Amount","sum"),TotalQuantity=("Quantity","sum"))
print(advgroupby)



pivottable = pd.pivot_table(df,index="City",columns="Category",values="Amount",aggfunc="sum")
print(pivottable)




df["Customer_Length"] = df["Customer"].str.lower()
print(df)


crosstab = pd.crosstab(index=df["Customer"],columns=df["City"])
print(crosstab)



Top_spending_customer = df.groupby("Customer")["Amount"].sum().idxmax()
df["avg_order"] = df["Amount"] / df["Quantity"]
Highest_avg_order = df.groupby("Customer")["avg_order"].sum().idxmax()
Highest_city_revenue = df.groupby("City")["Amount"].sum().idxmax()
print(Top_spending_customer)
print(Highest_avg_order)
print(Highest_city_revenue)


"""
import pandas as pd
import numpy as np

data = {
    "Order_ID": [101,102,103,104,105,106,107,108,109,110],
    "Customer Name": ["Amit","Neha","Raj","Amit",
                      "Neha","Raj","Amit","Neha","Raj","Amit"],
    "City": ["Delhi","Mumbai","Delhi","Pune",
             "Mumbai","Delhi","Pune","Mumbai","Delhi","Pune"],
    "Order Date": ["2023-01-10","2023-02-15",
                   "2023-03-20","2023-01-10",
                   "2023-04-25","2023-05-30",
                   "2023-06-15","2023-07-18",
                   "2023-08-22","2023-09-10"],
    "Amount": [5000,3000,7000,5000,8000,
               2500,6000,3500,9000,4000],
    "Quantity": [1,2,1,1,2,2,1,4,1,3],
    "Discount %": [0,5,np.nan,0,0,
                   5,0,np.nan,15,0]
}

df = pd.DataFrame(data)


check_duplicates = df.duplicated().sum()
print(check_duplicates)

df = df.drop_duplicates()
df = df.reset_index(drop=True)

df.columns = df.columns.str.lower().str.replace(" ","_")

print(df.isnull().sum())
df["discount_%"] = df["discount_%"].astype(float)
df["discount_%"] = df["discount_%"].fillna(df["discount_%"].median())
print(df)

df["final_amount"] = df["amount"] - ((df["discount_%"] / 100) * df["amount"])
print(df)

df["first_name"] = df["customer_name"].str.split().str[0]
print(df)

df["order_info"] = df["city"] + "_" + df["order_id"].astype(str)
print(df)



Q1 = df["amount"].quantile(0.25)
Q3 = df["amount"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5* IQR
upper = Q3 + 1.5* IQR

df = df[(df["amount"] >= lower) & (df["amount"] <= upper)]
print(df)

df["order_date"] = pd.to_datetime(df["order_date"],errors="coerce")
df["year"] = df["order_date"].dt.year
df["month"] = df["order_date"].dt.month
df["day"] = df["order_date"].dt.day
df["month_name"] = df["order_date"].dt.month_name()

print(df)

first_order = df["order_date"].min() 
last_order =  df["order_date"].max()

num_day = ( last_order - first_order).days
print(num_day)


month_revenue = df.groupby("month_name")["final_amount"].sum()
highest_month  = month_revenue.idxmax()
highest_month_val = month_revenue.max()

print(f" Highest Revenue Month is -> {highest_month} revenue -> {highest_month_val} ")


month_rev = df.groupby("month_name")["final_amount"].sum().reset_index()
month_rev["month_name"] = month_rev["month_name"].apply(
    lambda x: pd.to_datetime(str(x), format="%m").strftime("%B") if str(x).strip().isdigit() else str(x)
)
import matplotlib.pyplot as plt
plt.plot(month_rev["final_amount"],month_rev["month_name"],color ="red",marker="o")
plt.title("Total Revenue per month")
plt.xlabel("Total Revenue ")
plt.ylabel("month")
plt.grid(True)
plt.show()









