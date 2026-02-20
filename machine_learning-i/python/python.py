


"""

a = 10
b = 20
a , b = 20,10
print(a)
print(b)




a = int(input("Enter a number : "))
if a % 3 == 0 and a % 5 == 0:
    print("FizzBuzz")
elif a % 3 == 0:
    print("Fizz")
elif a % 5 == 0:
    print("Fizz")
else:
    print(a)



a = int(input("Enter a number: "))
if a > 0 and (a & (a-1) == 0):
    print("Power of 2")
else:
    print("Not Power of 2")




a = int(input("Enter a number 1 -> "))
b = int(input("Enter a number 2 -> "))
c = int(input("Enter a number 3 -> "))

if a >= b and a >= c: 
    print(f"{a} <- is largest")
elif b >= a and b >=c :
    print(f"{c} <- is largest")
else:
    print(f"{c} <- is largest")


    
    

a = int(input("Enter a number: "))
sum_dig = 0
while  a> 0:
   digit = a % 10 
   sum_dig += digit
   a = a // 10

print(sum_dig)



a = input("Enter a number: ")
dig_sum = 0
for i in a:
    dig_sum += int(i)
print(dig_sum)




a = int(input("Enter a number: "))

for i in range(1,a+1):
    print(str(i) * i)


for i in range(1,a+1):
    for j in range(i):
        print(i,end=" ")
    print()

i = 1
while i <= a:
    j = 1
    while j <= i:
        print(i, end=" ")
        j += 1
    print()
    i += 1




a = int(input("Enter a number : "))
fec = 1
for i in range(1,a+1):
    fec *= i
print(fec)


fec = 1
i = 1
while i <= a:
    fec *= i
    i += 1
print(fec)



a = int(input("Ente a number : "))
fect = 1
i = 1
while i <= a:
    fect *= i
    i += 1
print(fect)




import pandas as pd
import numpy as np

np.random.seed(42)

rows = 1000
cols = 20

# column names
columns = [f"col_{i+1}" for i in range(cols)]

# random data
data = np.random.randint(1, 100, size=(rows, cols))
df = pd.DataFrame(data, columns=columns)

# introduce missing values
for _ in range(300):
    i = np.random.randint(0, rows)
    j = np.random.randint(0, cols)
    df.iat[i, j] = np.nan

# introduce duplicate rows
duplicates = df.sample(50)
df = pd.concat([df, duplicates], ignore_index=True)

# shuffle data
df = df.sample(frac=1).reset_index(drop=True)

# save csv
df.to_csv("dirty_data.csv", index=False)

print("dirty_data.csv file created successfully ✅")





import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Style (professional)
sns.set(style="whitegrid")

# Sample dataframe (अगर तुम्हारे पास पहले से है तो ये मत लिखना)
df = pd.DataFrame({
    "Sales": [200, 450, 300, 600, 500, 700, 650],
    "Profit": [20, 60, 35, 90, 70, 120, 100],
    "Category": ["A", "B", "A", "C", "B", "C", "A"],
    "Region": ["North", "South", "East", "West", "North", "South", "East"]
})

# ================================
# Create figure with 4 subplots
# ================================
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Advanced Sales vs Profit Analysis Dashboard", fontsize=16)

# --------------------------------
# 1️⃣ Scatter Plot (Sales vs Profit)
# --------------------------------
sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit",
    hue="Category",
    size="Profit",
    ax=axes[0, 0]
)
axes[0, 0].set_title("Sales vs Profit (Category wise)")

# --------------------------------
# 2️⃣ Regression Plot (Trend Analysis)
# --------------------------------
sns.regplot(
    data=df,
    x="Sales",
    y="Profit",
    ax=axes[0, 1]
)
axes[0, 1].set_title("Sales vs Profit Trend (Regression)")

# --------------------------------
# 3️⃣ Box Plot (Profit distribution)
# --------------------------------
sns.boxplot(
    data=df,
    x="Category",
    y="Profit",
    ax=axes[1, 0]
)
axes[1, 0].set_title("Profit Distribution by Category")

# --------------------------------
# 4️⃣ Bar Plot (Average Sales & Profit)
# --------------------------------
avg_data = df.groupby("Region")[["Sales", "Profit"]].mean()

avg_data.plot(
    kind="bar",
    ax=axes[1, 1]
)
axes[1, 1].set_title("Average Sales & Profit by Region")
axes[1, 1].legend()

plt.tight_layout()
plt.show()





import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="white")

# -----------------------------
# Sample Data (real-like)
# -----------------------------
np.random.seed(42)
df = pd.DataFrame({
    "Sales": np.random.randint(100, 1000, 300),
    "Profit": np.random.randint(-50, 300, 300),
    "Category": np.random.choice(["Electronics", "Clothing", "Grocery"], 300),
    "Region": np.random.choice(["North", "South", "East", "West"], 300)
})

# -----------------------------
# Create figure
# -----------------------------
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle("Advanced Sales vs Profit Analysis (Professional Dashboard)", fontsize=18)

# =====================================================
# 1️⃣ HEXBIN → Sales vs Profit Density (Very Advanced)
# =====================================================
hb = axes[0, 0].hexbin(
    df["Sales"],
    df["Profit"],
    gridsize=30,
    mincnt=1
)
axes[0, 0].set_title("Sales vs Profit Density (Hexbin)")
axes[0, 0].set_xlabel("Sales")
axes[0, 0].set_ylabel("Profit")
fig.colorbar(hb, ax=axes[0, 0], label="Transaction Density")

# =====================================================
# 2️⃣ KDE Plot → Profit Distribution by Category
# =====================================================
for cat in df["Category"].unique():
    sns.kdeplot(
        data=df[df["Category"] == cat],
        x="Profit",
        ax=axes[0, 1],
        fill=True,
        alpha=0.4,
        label=cat
    )

axes[0, 1].set_title("Profit Distribution (Category-wise KDE)")
axes[0, 1].legend()

# =====================================================
# 3️⃣ Violin + Swarm → Profit Spread + Actual Points
# =====================================================
sns.violinplot(
    data=df,
    x="Region",
    y="Profit",
    ax=axes[1, 0],
    inner=None
)

sns.swarmplot(
    data=df,
    x="Region",
    y="Profit",
    ax=axes[1, 0],
    size=3,
    color="black"
)

axes[1, 0].set_title("Profit Variability by Region (Violin + Swarm)")

# =====================================================
# 4️⃣ Dual Axis → Avg Sales vs Avg Profit
# =====================================================
summary = df.groupby("Category")[["Sales", "Profit"]].mean()

ax1 = axes[1, 1]
ax2 = ax1.twinx()

ax1.plot(summary.index, summary["Sales"], marker="o", linewidth=2)
ax2.plot(summary.index, summary["Profit"], marker="s", linewidth=2)

ax1.set_ylabel("Average Sales")
ax2.set_ylabel("Average Profit")
ax1.set_title("Category-wise Average Sales vs Profit (Dual Axis)")

plt.tight_layout()
plt.show()

import os

# outputs folder create करो (अगर नहीं है तो)
os.makedirs("outputs", exist_ok=True)

plt.savefig(
    "outputs/sales_profit_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)


"""



"""

a = int(input("Enter a number  a -> "))
b = int(input("Enter a number  b -> "))
a,b = b,a
print(f'a ->{a}, b ->{b}')



a = int(input("Enter a number -> "))
if a == 0:
    print("Number is zero ")
elif a >= 0:
    print("Number is positive")
else :
    print("Number is negative")




a = int(input("Enter a number: "))
if a & 1:
    print("Odd")
else:
    print("Even")




a = int(input("Enter a number 1: "))
b = int(input("Enter a number 2: "))
c = int(input("Enter a number 3: "))
if (a > b and a < c) or (a > c and a < b):
    print(a)
elif (b > a and b < c) or (b > c and b < a):
    print(b)
else:
    print(c)





a = int(input("Enter a year : "))
if (a % 4 == 0 and a % 100 != 0) or (a % 400 == 0 ):
    print("Leep Year")
else:
    print("Not a leep Year")






a = int(input("Enter a number: "))
rev = 0
original = a
while a>0:
    digit = a%10
    rev = rev * 10 + digit
    a = a // 10
print(f'Original Number -> {original} Reverced Number -> {rev}')



a =  int(input("Enter a number: "))
sum = 0
original = a

while a > 0:
    digit = a % 10
    sum  = sum + digit ** 3
    a  = a // 10

if  sum == original:
    print("Number is armstrong ")
else:
    print("Number is not armstrong")





a = input("Enter a number: ")

palindrome = True
length = len(a)

for i in range(length // 2):
    if a[i] != a[length - 1- i]:
        palindrome = False
        break
if palindrome:
    print("String is palindrome")
else:
    print("String is Not a palindrome")






nums = [4, 7, 2, 7, 9, 4, 2, 10]
unique = []
for num in nums:
    if num not in unique:
        unique.append(num)
print(unique)



t = (5, 8, 3, 8, 1, 5)

max_no = t[0]
min_no = t[0]
for num in t:
    if num > max_no:
        max_no = num
    if num < min_no:
        min_no = num
print(max_no)
print(min_no)

        


a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7, 8]

setA = set(a)
setB = set(b)

common = setA.intersection(setB)
print(list(common))

in_A = setA.difference(setB)
print(in_A)

in_B = setA.difference(setB)
print(in_B)



s = "interview"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
for char , count in freq.items():
    print(f'{char} : {count}')



odd_num = [n for n in range(1,21) if n % 2 != 0 ]
print(odd_num)


names = ["ram","shyam","mohan"]
res = {name: len(name) for name in names}
print(res)


s = "python"
vov = [ch for ch in s.lower() if ch in "aeiou"]
print(vov)


nums = [1,2,3,4]
Dic = {num: "even" if num % 2 == 0 else "odd" for num in nums }
print(Dic)








a = int(input("Enter a number a -> "))
b = int(input("Enter a number b -> "))

a,b = b,a
print(f'a -> {a}, b-> {b}')



a = int(input("Entert a number : "))
if (a % 4 == 0) and (a % 6 != 0):
    print("Valid")
else:
    print("Invalid")





a = int(input("Enter a number: "))
if a >= 90:
    print("A")
elif 75 <= a <= 89:
    print("B")
elif 50 <= a <= 74:
    print("C")
else:
    print("Fail")




a = int(input("Enter a number: "))
prod = 1
for i in str(a):
    prod *= int(i)
print(prod)



b = int(input("Enter a number: "))
pr = 1
while b > 0:
    digit = b % 10
    pr *= digit
    b = b // 10
print(prod)




a = int(input("Enter a number: "))
sum_div = 0
for i in range(1,a):
    if a % i == 0:
        sum_div +=i
if sum_div == a:
    print("Perfect Num")
else:
    print("Not Perfect Num")





a = int(input("Enter a number: "))
b = int(input("Enter a number: "))

a = a^b
b = a^b
a = a^b
print(a,b)








a = input("Enter a name : ")
palindrome = True
lenth = len(a)

for i in range(lenth // 2):
    if a[i] != a[lenth - 1-i]:
        palindrome = False
        break
if palindrome:
    print("True")
else:    
    print("False")




a = input("Enter a name: ")
freq = {}
for i in a.lower():
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1
print(freq)





arr = []
for i in range(5):
    row = []
    for j in range(5):
        if i == 0 or i == -1 or j== 0 or j==-1:
            row.append(1)
        else:
            row.append(0)
    arr.append(row)
for r in arr:
    print(r)





sentence = input("Enter a name: ")
    
import string

# string.punctuation में सारे punctuation marks हैं
clean_sentence = sentence.translate(str.maketrans('', '', string.punctuation))
words = clean_sentence.split()  # split automatically removes extra spaces

longest_word = max(words, key=len)
print(longest_word)


"""



"""

a = int(input("Enter a number: "))
if a % 2 == 0:
    print("Even")
else:
    print("Odd")


for i in range(101):
    if i% 3 == 0:
        print(i)



a = [10,20,4,45,99]
a.sort()
sec_lar = a[-2]
print(sec_lar)



a = [10,20,4,45,99]

largest = second = float("-inf")
for i in a:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i

print(largest)
print(second)






def string(a):
   return a[::-1]

a = input("Enter string : ")
print(string(a))



def string(a):
    rev_str = ""
    for ch in a:
        rev_str = ch + rev_str
    return rev_str
input = input("Enter a string: ")
print(string(input))




marks = {"Aman": 85, "Riya": 92, "Sohan": 78}
top_student = "" 
top_marks = -1

for student, marks in marks.items():
    if marks > top_marks:
        top_marks = marks
        top_student = student
print(top_student,top_marks)






def analyze_number(n):
    
    if n <= 1 :
        return "Invalid" 
    if n>1:
        prime = True
        for i in range(2,int(n**0.5) + 1):
            if n% i == 0:
                prime = False
                break
        if prime:
            return "Prime"
    if n%2==0:
        return "Even"
    else:
        return "Odd"
    
a = int(input("Enter a number: "))
print(analyze_number(a))





def analyze_no(n):
    if n <=0:
        return "Invalid"
    if n == 1:
        return "Odd"
    if n == 2:
        return "Prime"
    for i in range(2,int(n**0.5)+ 1):
        if n % i == 0:
            return "Even" if n % 2 ==0 else "Odd"
    return "Prime"
a =  int(input("Enter a number: "))
print(analyze_no(a))



"""


"""
nums = [5, 10, 15, 20]
result = list(map(lambda x: x%5==0,nums))
print(result)



nums = [12, 7, 18, 5, 24, 9]
result = list(filter(lambda x: x % 3 ==0,nums))
print(result)



from functools import reduce
nums = [1, 2, 3, 4]
res = reduce(lambda x,y:x*y ,nums)
print(res)



nums = [1,2,3,4,5,6]
even = list(filter(lambda x: x%2==0,nums))
square = list(map(lambda x: x*x,even))
print(square)


words = ["apple", "bat", "car", "elephant", "dog"]
filt = list(filter(lambda x: len(x) > 3,words))
upper = list(map(str.upper,filt))
print(upper)





from functools import reduce
nums = [1,2,3,4,5,6,7,8,9,10]
result = reduce(lambda x,y:x+y,map(lambda x:x**3,filter (lambda x:x%2==0,nums)))
print(result)

"""



"""

a = int(input("Enter a number: "))

if a==0 :
    print("Zero")
elif a > 0 &  a%2 == 0:
    print("Positive Even")
elif a > 0 & a%2==0:
    print("Positive Odd")
else:
    print("Negative")




a = int(input("Enter a number 1: "))
b = int(input("Enter a number 2: "))
operator = input("Choose operator (+ * - / ) -> ")
if  operator == "+":
   print(a+b)
elif operator == "-":
   print(a-b) 
elif operator == "*":
   print(a*b)
elif operator == "/":
   print(a/b)
else:
   print("Invalid operator")




a = int(input("Enter a number: "))
rev = 0
while a!=0:
    last = a%10
    rev = rev * 10 + last
    a = a // 10
print(rev)




a = int(input("Enter a number: "))
revr = 0
num = len(str(a))
for i in range(num):
    last = a % 10 
    revr = revr * 10 + last
    a = a// 10
print(revr)




a = int(input("Enter a number: "))
count = 0
while a!= 0:
    a = a//10
    count += 1
print(count)




b = int(input("Enter a number"))
count = 0
num = str(b)
for i in num:
    count += 1
print(count)





a = int(input("Enter a number: "))
original_num = a
sum_of_cube = 0
while a!= 0:
    last = a % 10
    sum_of_cube += last **3
    a = a // 10

if sum_of_cube == original_num:
    print("Armstrong Number")
else:
    print("Not Armstrong")


    



b = int(input("Enter a number: "))
original = b
sum_cube = 0
for i in str(b):
    sum_cube += int(i) ** 3
if sum_cube == original:
    print("Armstrong Number")
else:
    print("Not Armstrong")

"""




"""

s = input("Enter a name: ")
count = {}
for ch in s:
    if ch in count:
        count[ch] += 1
    else:
        count[ch] = 1
print(count)




a = input("Enter a name -> ")
original = []
for i in a :
    if i not in original:
        original.append(i)
    
print("".join(original))


a = "mississippi"
count = {}
for i in a:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
friquent = max(count, key=count.get)
print(friquent)


nums = [10,20,4,45,99]
first = second = float("-inf")
for i in nums:
    if i >= first:
        second = first
        first = i
    elif i > second & i != first:
        second = i
print(second)



a = [1,2,2,3,4,4,5]
original = []
for i in a:
    if i not in original:
        original.append(i)
print(original)

print(set(a))



nested_list = [[1, 2], [3, 4], [5, 6]]

flatten = []
for item in nested_list:
    for i in item:
        flatten.append(i)
print(flatten)




def reverse(s):
    rev = ""
    for i in range(len(s) -1,-1,-1):
        rev += s[i]
    return rev
a = input("Enter a string -> ")
print(reverse(a))



def check(num):
    return [x for x in num if x%2==0]
a = [1,2,4,5,7,8,9,0]
print(check(a))




a = [[1,2],[3,4],[5,6]]
flatten = []
for item in a :
    for i in item:
        flatten.append(i)
print(flatten)




data = (("a",1),("b",2),("c",3))
dictionary = {}
for key , val in data:
    dictionary[key] = val
print(dictionary)




a = [1,2,3,4]
b = [3,4,5,6]
common = []
for i in a:
    if i in b:
        common.append(i)
print(common)

print(set(a) & set(b))



 


d = {"a":1, "b":2, "c":3}
change = {}
for k,v in d.items():
    change[v] = k
print(change)



"""

def count(s):
    cnt = {}
    for i in s:
        if i in cnt:
            cnt[i] += 1
        else:
            cnt[i] = 1
    
    for i in s:
        if cnt[i] == 1:
            return i
            break

a = input("Enter a string: ")
print(count(a))


