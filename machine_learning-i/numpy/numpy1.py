



"""
import numpy as np
arr = np.arange(1,21)
print(arr)

reshape = arr.reshape(4,5)
print(reshape)



import numpy as np
arr = np.array([1,2,3,4,5],dtype=float)
print(arr.dtype)
print(arr.ndim)
print(arr.shape)
print(arr.size)



import numpy as np

arr = np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])
print(arr[:,1])
print(arr[2,::-1])




import numpy as np

arr = np.array([5,10,15,20,25,30])
print(arr[-3:])
print(arr[arr % 2 == 0])



import numpy as np

arr = np.arange(1,10).reshape(3,3)
print(np.ravel(arr))   # copy of array
print(arr.flatten())     # original modify




import numpy as np
a  = np.array([2,4,6])
b  = np.array([1,3,5])

print(a*b)  # element wise multiply 
print(np.dot(a,b))   # all element multiply and sum 





import numpy as np

arr = np.array([[10,20,30],
       [40,50,60]])
print(arr.sum(axis=1))
print(arr.mean(axis=0))
print(arr.max())



import numpy as np
np.random.seed(42)
a  = np.arange(1,7).reshape(2,3)
b = np.arange(1,4)
print(a)
print(b)
print(np.subtract(a,b))




import numpy as np
np.random.seed(20)
a = np.random.randint(1,9,size=(2,2))
det = np.linalg.det(a)
print(det)

if det != 0:
    print(np.linalg.inv(a))
else:
    print("Det is not possible")






import numpy as np

np.random.seed(12)
a = np.random.randint(1,50,size=(3,3))

print(a) # when seed was change output was changed







import numpy as np

a = np.arange(6)
b = a[2:5]

b[:] = 100
print(a)



import numpy as np

a = np.array([10, 20, 30, 40, 50])
b = a[a > 25]

b[:] = 0
print(a)



import numpy as np

a = np.ones((3, 2))
b = np.array([1, 2, 3])

print(a + b)



import numpy as np

a = np.array([5, 15, 25, 35])

f = np.where(a > 20, a, 0)

print(f)










import numpy as np
a = np.array([5,10,15,20,25,30])
a[a > 15] *= 3
print(a)



import numpy as np
a = np.array([10,20,30,40,50])
idx = [[0,2,4]]
a[idx]= 0
print(a)





import numpy as np
a = np.array([[10,5,30],
              [2,40,6]])

a[a>10] = 100
print(a)





import numpy as np

a = np.random.randint(1,100,size=(1000000))
print(a ** 2)

squ = np.vectorize(lambda x: x ** 2)
print(squ)




import numpy as np
def is_even(x):
    return x % 2 == 0
a = np.arange(10)
vec = np.vectorize(is_even)
res = vec(a)
print(res)



import numpy as np
a = np.arange(16).reshape(4,4,order="c")
print(a)




import numpy as np
a = np.array([10,-99,20,-99,30]) 
mask = np.ma.masked_equal(a,-99)
print(mask.mean())





import numpy as np
a = np.array([1,2,3,4,5])
mask = np.ma.masked_where(a%2 != 0,a)
print(mask.sum())




import  numpy as np
dtype = [("Name","U10"),("Age","i8"),("Marks","f8")]
emp = np.array([("Ram",23,78.9),
       ("Sita",43,34.8),
       ("Ankita",23,67.5)],dtype=dtype)

print(emp)

sort = np.sort(emp,order="Marks")[::-1]
print(sort)




"""




"""

import numpy as np
a = np.arange(1,101)
even = a[a % 2 == 0]
print(even)




import numpy as np
a  = np.array([1,2.5,3,"4"])
print(a.dtype)


import numpy as np
a = np.arange(1,26).reshape(5,5)
print(a)
print(a[2])
print(a[:,4])
print(a[[0,0,4,4],[0,4,0,4]])




import numpy as np
arr = np.arange(1,21)
print(arr[::-2])




import numpy as np

arr = np.arange(24).reshape(2,3,4)
print(arr.flatten())  # copy
print(arr.ravel())   # view




import numpy as np
a= np.array([10,20,30])
b= np.array([1,2,3])

print(np.divide(a,b))
print(np.dot(a,b))




import numpy as np

a = np.arange(1,7).reshape(2,3)
b = np.array([10,20,30])

print(a*b)  # broadcasting final output 2D array 





import numpy as np

a = np.arange(5,14).reshape(3,3)
print(a)

det = np.linalg.det(a)
print(det)

if np.abs(det) > 1e-10:
    print(np.linalg.inv(a))
else:
    print("Not Possible")





import numpy as np
np.random.seed(23)
a = np.random.randint(1,100,size=(2,5))
print(a)





import numpy as np
a = np.array([5,10,15,20,25,30])
mask = np.ma.masked_where(a > 15, a).filled(0)
print(mask)

a[a>15] = 0
print(a)

# mask create new array , boradcastng inplace 



import numpy as np

a = np.array([2,3,4])
for i in range(len(a)):
    a[i] = a[i] * 2
print(a)

a= np.array([2,3,4])
print(a*2)




import numpy as np

a = np.array([1, 2, 3, 4.5, True])
print(a.dtype)



a = np.arange(10)
b = a[2:8]
b[:] = 100
print(a)



import numpy as np

a = np.arange(9).reshape(3,3)
b = a.ravel()
b[0] = 999
print(a)

a = np.ones((3,2))
b = np.array([10,20,30])
print(a + b)



import numpy as np
a = np.array([40, 10, 30, 20])
idx = np.argsort(a)
print(a[idx])



a = np.array([10, 20, 30, 40])
print(np.searchsorted(a, 25))
print(np.searchsorted(a, 30))




import numpy as np
a = np.array([1,2.5,3])
print(a.dtype)
# dtype is float , numpy humasha safest type chunta ha taki data loss na ho


import numpy as np
a = np.arange(12).reshape(3,4,order="F")
print(a[:,0])  

# order f is column major 
# column slicing is fast


import numpy as np
a = np.array([10,-5,3,-2,8])
a = np.maximum(a,0)
print(a)


a = np.arange(5)
# np.vectorize(lambda x: x*x)(a) ture vectorize func nhi ha
#  ye sirf python loop ko wrape kerta ha 

b = a*a
print(b)

print(np.square(a))



a = np.arange(6).reshape(2,3)
b = np.array([10,20])
c = b.reshape([2,1])
print(a + c)



a = np.ones((3,1))
b = np.arange(4)

print(a  + b)
# shape (3,4)


a = np.array([40,10,20,10,30])

value , count = np.unique(a,return_counts=True)
r = {int(k):int(v) for k,v in zip(value,count)}

print(r)



a = np.array([10,20,30,40])
idx = np.searchsorted(a,25)
print(idx)
# index = 2 , jab hume kissi array me koi element dalna ho bina order ko khrab kia





a = np.array([1,2,3,4,5])
b = np.array([4,5,6,7])

print(np.union1d(a,b))
print(np.setdiff1d(a,b))
print(np.setdiff1d(b,a))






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






import numpy as np

a = np.array([1,2,3],dtype=np.int8)
tem = a.astype(np.int16) * 200
b = tem.astype(np.int8)

print(b)
# b datatype int 8 , overflow hoga ,





a = np.arange(20).reshape(4,5)
b = a[1:3,1:4]
b[:] = -1
print(a)
print(b)
print(np.shares_memory(a,b))
# basic indexing view dataha copy nhi ,
#  jab hum b ko change krengae ko original bhe change hoga



a = np.random.rand(1000000)
print(np.square(a))
# pythob loops slow ha kuki ye step by step run kerta ha , numpy catche frendly ha ,
# data continus memory me store hota ha 


np.random.seed(42)
a = np.random.rand(3,3)
det = np.linalg.det(a)
print(det)
cond = np.linalg.cond(a)
print(cond.round(4))


a = np.array([
    [10,25,30],
    [5,40,15],
    [60,10,5]
])

row = np.arange(a.shape[0])
col = a.argmax(axis=1)
a[row,col]=0
print(a)




a = np.arange(1000000).reshape(1000,1000)
a[0,:]
print(a)




a = np.array([10,-99,30,-99,50,60])
mask = np.ma.masked_equal(a,-99).mean()
print(mask)
print(a)


dtype = [("Name","U10"),
        ("age","i4"),
        ("Salary","f8")
]

emp = np.array([
    ("Ram", 12,3000),
    ("Sumit", 10,9000),
    ("Karan", 19,4000),
    ("Sita", 14,2000)
],dtype=dtype)

print(np.sort(emp,order="Salary")[::-1])

"""



"""
import numpy as np
a = np.arange(1,13).reshape(4,3)
b = np.arange(10,22).reshape(3,4)
print("ij,jk->ik",a,b)





import numpy as np
from numpy.lib.stride_tricks import as_strided

a = np.arange(1,10)
window_size = 3
shape = (a.size - window_size + 1,window_size)
stride = (a.strides[0], a.strides[0])
window = as_strided(a,shape=shape , strides= stride)
print(window)






import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(1,3,300)
clean_signal = np.sin(2 * np.pi * 5 * t)
noise = 0.5 * np.sin(2 * np.pi * 50 * t)
signal = clean_signal + noise


fft_signal = np.fft.fft(signal)
freq = np.fft.fftfreq(len(fft_signal), d = t[1]-t[0])

cutt = 10
filter_fft = fft_signal.copy()
filter_fft[np.abs(freq) > cutt] = 0

recon_signal = np.fft.ifft(filter_fft)
recon_signal = recon_signal.real

plt.figure(figsize=(10,6))

plt.plot(t, signal, label="Noisy Signal", alpha=0.5)
plt.plot(t, recon_signal, label="Filtered Signal", linewidth=2)
plt.plot(t, clean_signal, label="Original Clean Signal", linestyle="dashed")

plt.legend()
plt.show()





import numpy as np
a = np.array([[1,1],[1,1.00001]])
condA = np.linalg.cond(a)
print(condA)

inv_a = np.linalg.inv(a)
print(inv_a)

pinv_a = np.linalg.pinv(a)
print(pinv_a)





import pandas as pd
import numpy as np

data = {
    'Age': [25, 30, 22, 40],
    'Salary': [50000, 60000, 45000, 80000],
    'Department': ['HR', 'IT', 'IT', 'HR']
}
df = pd.DataFrame(data)

feature = df[["Age","Salary"]]
x = feature.values
x_mean = x.mean(axis=0)
x_std = x.std(axis=0)
x_standarized = (x - x_mean) / x_std
print(x_standarized.shape)



import numpy as np

# Example dataset
data = np.array([2, 4, 6, 8])

normalization = (data - np.min(data)) / (np.max(data) - np.min(data))
print(normalization)
print(np.mean(normalization))
print(np.std(normalization))

standardization = (data - np.mean(data)) / np.std(data)
print(standardization)
print(np.mean(standardization))
print(np.std(standardization))




import numpy as np
image = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("Original Image:\n", image)
rotate = np.rot90(image)
print(rotate)

flip_var = np.flipud(image)
print(flip_var)

flip_hor = np.fliplr(image)
print(flip_hor)

img_normalize = image / 255.0
print(img_normalize)





import numpy as np

# Original 3x3 grayscale image
image = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
# 1️⃣ Rotate 90° counter-clockwise
aug1 = np.rot90(image)

# 2️⃣ Rotate 180° (rotate twice 90°)
aug2 = np.rot90(image, k=2)

# 3️⃣ Flip horizontally
aug3 = np.fliplr(image)

# 4️⃣ Flip vertically
aug4 = np.flipud(image)

# 5️⃣ Add small random noise
noise = np.random.randint(-5, 6, size=image.shape)  # random integers -5 to 5
aug5 = image + noise
aug_images = [aug1, aug2, aug3, aug4, aug5]

for i, img in enumerate(aug_images, 1):
    print(f"Augmented Image {i}:\n{img}\n")



import numpy as np
import time

a = list(range(1000000))
start = time.time()
square = []
for i in a:
    square.append(i ** 2)

end = time.time()
print(f'{end-start:.4f}')


a1 = np.arange(1000000)
s = time.time()
a1 ** 2 
e = time.time()
print(f'{e-s:.4f}')



a = np.arange(12).reshape(3,4)
print(a)
b = a[:,1:3]
b[:] = -5
print(a)
print(np.shares_memory(a,b))





X = np.array([[1,2,3],
              [4,5,6]])
w = np.array([1, 0, -1])

print(np.sum(np.multiply(X,w),axis=1))




import numpy as np
a = np.array([1,2,3,4,5,6])
window_size = 3
window = np.lib.stride_tricks.sliding_window_view(a,window_shape=window_size)
print(window)
print(window.shape)




"""


"""

import numpy as np

a = np.zeros((5,5),dtype=int)
a[0,:] = 1
a[-1,:] = 1
a[:,0] = 1
a[:,-1] = 1

print(a)




import numpy as np
a = np.arange(0,12).reshape(3,4)
res = a.reshape(4,3)
print(np.shares_memory(a,res))





import numpy as np
a = np.arange(10)
b = a[::2]
print(b)
# kuki abhi bhe b , a ke hi numbers ko use ker reha ha , dono ka memory location shared ha 




import numpy as np
a = np.arange(24).reshape(2,3,4)
swap = np.transpose(a,(2,0,1))
print(swap)




import numpy as np

a = np.random.rand(5,3)
b = np.random.rand(3,)

print(np.dot(a,b))
print(np.einsum("ij,j->i",a,b))




import numpy as np
x = np.array([1000, 1001, 1002])
x_max = np.max(x)
ex = np.exp(x-x_max)
soft_max = ex / ex.sum()
print(soft_max)





import numpy as np
A = np.random.rand(3,3)
det_A = np.linalg.det(A)
cond_A = np.linalg.cond(A)
print("Determinant:", det_A)
print("Condition number:", cond_A)
if cond_A < 1e10:  # threshold for numerical stability
    print("Matrix is numerically stable for inversion.")
else:
    print("Matrix is NOT numerically stable for inversion.")
A_inv = np.linalg.inv(A)
print("Inverse of A:\n", A_inv)




import numpy as np
a = np.array([[1,2,3,4],
              [5,6,7,8]])
print(np.sum(a,axis=0))


arr = np.arange(10).reshape(2,5)
print(arr)


a = np.array([1,2,3,4,5])
print(a[::-1])
print(a)









import numpy as np
a = np.ones((1000,1000),dtype=np.float64)
print(a.nbytes / (1024 * 1024))

arr = a.astype(np.float32)
print(arr.nbytes / (1024*1024))

print(np.shares_memory(a,arr))




import numpy as np
arr = np.ones((1000,100000),dtype=np.float64)
print(arr.nbytes / (1024 * 1024))

a = np.min_scalar_type(arr.max())
ar = arr.astype(a)
print(ar.nbytes / (1014 * 1024))


import numpy as np
a = np.arange(9).reshape(3,3)
#print(a)

slice = a[:2,2:]
slice[:] = 0
#print(a)

row_mean = a.mean(axis=1,keepdims=True)
print(row_mean)


submean = a - row_mean
print(submean)



import numpy as np

a = np.array([13,np.nan, 23,45,np.nan, 67,99])
sqrt = np.sqrt(a,where = (a>= 0))
print(sqrt)


safe = np.full_like(a,np.nan)
sqrt = np.sqrt(a,where=(a>= 0),out=safe)
print(sqrt.round(2))





import numpy as np
np.random.seed(23)
a = np.random.randint(1,200,size=20)
print(a)

top3 = np.partition(a,-3)[-3:]
print(top3)

ind = np.argsort(a)
top3i = ind[-3:]
print(top3i)


sort = np.sort(a)
print(sort)

pos = np.searchsorted(sort,60)
print(pos)

new = np.insert(sort,pos,60)
print(new)





import numpy as np


a = np.arange(1,50)
even = a[a%2==0]
print(even.mean())


a = np.random.randint(1,21,size=(3,3))
trans = a.T
det = np.linalg.det(a)
print(det)

if det >=0:
    print(np.linalg.inv(a))
else:
    print("Not possible")


a = np.array([10,20,30])
b = np.array([[1],[2],[3]])
print(a+b)
# because numpy diff size ke array ko broadcast ker sekta ha, yeha a=1D , b = 2D , bordcasting 
# 1D to 2D array 


import numpy as np

a = np.random.randint(1,100,size=100)
print(a)
gratter50 = a[a>50]
top5 = np.sort(a)
print(top5[-5:])
print(np.std(gratter50))





import numpy as np
arr = np.array([10,20,30,40,50])
sort = np.sort(arr)
print(sort[-1] - sort[0])



arr = np.array([5,8,12,3,15,7],dtype=float)
l_ind = np.argmax(arr)
copy = arr.copy()
copy[l_ind] = -np.inf
sec_lar = np.argmax(copy)
print(sec_lar)



arr = np.array([1,2,3,4,5,6,7,8,9])
new_arr = np.where(arr % 2 == 0, arr* 2, arr*-1)
print(new_arr)


arr = np.random.randint(1,20,size=(4,4),dtype=int)
np.fill_diagonal(arr,0)
print(arr)




arr = np.array([1,2,3,4])
result = arr[np.newaxis,:] + np.zeros((3,1),dtype=int)
print(result)


import numpy as np
arr = np.array([10,20,30,40,50])
arr_min =  arr.min()
arr_max =  arr.max()
result = (arr - arr_min) / (arr_max - arr_min)
print(result)


import numpy as np
a = np.array([1,2,3,4,5])
b = np.array([4,5,6,7,8])

common = np.intersect1d(a,b)
diff = np.setdiff1d(a,b)
print(common)
print(diff)




arr = np.array([3,7,2,9,1,5])
k=3
ind = np.argpartition(arr,-k)[-k:]
top3 = arr[ind]
print(top3)




"""



"""

import numpy as  np

arr = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])

row_min = arr.min(axis=1, keepdims=True)
row_max = arr.max(axis=1, keepdims=True)
normalize = (arr - row_min) / (row_max - row_min)
print(normalize)




import numpy as np
a = np.array([
    [1, -2, 3],
    [-4, 5, -6],
    [7, 8, -9]
])
r_mean = a.mean(axis=1,keepdims=True)
replace = np.where(a<0,r_mean,a) 
print(replace)





import numpy as  np

arr = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
a_mean = arr.mean(axis=0,keepdims=True)
a_std = arr.std(axis=0,keepdims=True)
standardize = (arr - a_mean) / a_std
print(standardize)






import numpy as np
points = np.array([
    [1,2],
    [3,4],
    [5,6]
])


sq_norm = np.sum(points ** 2,axis=1,keepdims=True)
dot_product = np.dot(points,points.T)
dist_matrix = np.sqrt(sq_norm - 2*dot_product + sq_norm.T)
print(dist_matrix)





import numpy as np
np.random.seed(24)
a = np.random.randint(1,50,size=(5,5))
print(a)
row_sum = np.sum(a,axis=0)
hig_total = np.argmax(row_sum)
print(hig_total)


import numpy as np
arr = np.array([0,2,1,3])
one_hot = np.zeros((arr.size,arr.max() + 1),dtype=int)
one_hot[np.arange(arr.size),arr] = 1
print(one_hot)




import numpy as np
arr = np.array([
    [1,2],
    [3,4],
    [1,2],
    [5,6]
])
print(np.unique(arr,axis=0))




import numpy as np
arr = np.random.rand(1000,1000)
mean_val = np.mean(arr, where=(arr>0.5))
print(mean_val)





import numpy as np
a = np.eye(5)
print(a)

arr = np.arange(1,50,5)
print(arr)


arr = np.array([1,2,3,4,5])
print(arr[::-1])

arr = np.array([10, 30, 20, 40, 15])
mask = np.where(arr>20,99,arr) 
print(mask)



#Reshape array 0–11 into shape (3,4)

a = np.arange(0,12)
reshape = a.reshape(3,4)
print(reshape)





a = np.array([1,2,3])
b = np.array([4,5,6])
print(np.dot(a,b))



arr = np.random.rand(3,3)
print(arr)


arr = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])

mean = np.mean(arr,axis=1)
print(mean)


"""
#  19-feb-2026

"""

import numpy as np
a = np.zeros((4,4))
for i in range(4):
    a[i][i] = 1
print(a)




import numpy as np
arr = np.array([1,2.5,3])
print(arr.dtype)
# kuki numpy highest precision type chuse kerta ha taki data losse na ho




import numpy as np
a = np.random.randint(5,15,(3,3))
print(a)




import numpy as np
a = np.zeros((3,3))
b = np.zeros([3,3])
print(a)
print(b)

# output same
# best standerd ((3,3)) tuple 




import numpy as np
arr = np.array([[1,2,3]])
print(arr.shape)
res = arr.T
print(res.shape)





import numpy as np
arr = np.arange(24).reshape(2,3,4)
print(arr)
print(arr.ndim)  # 3D array 
print(arr.shape) # 2 block , 3 row, 4 columsn
print(arr.size)    # total elements 24

import numpy as np
arr = np.arange(12).reshape(5,3)
print(arr)
# Error , Kuki total element match nhi kerte 





import numpy as np
arr = np.array([1,2,3])
print(arr.shape)
arr.reshape(3,1)
print(arr.shape)

# reshape does not change original array
# output is (3,) 3 elements in array






import numpy as np
arr = np.array([10,20,30,40,50])
print(arr[-3:])



import numpy as np
arr = np.array([10,20,30,40,50])
print(arr[-2])





import numpy as np
arr = np.arange(1,10).reshape(3,3)
print(arr)
print(arr[:2,1:])




import numpy as np

arr = np.array([1,2,3,4])
b = arr[1:3]  # slicing array  , slicing view deta ha 
b[0] = 99      # b ke index 2 ko replace 99
print(arr)   # original array change kuki slicing view data ha copy nhi 





arr = np.array([1,2,3,4])
b = arr[1:3].copy()  # slice array and force copy
b[0] = 99           # replace index 0 = 99
print(arr)          # original array not change







import  numpy as np

a = np.array([1,2,3])
b = np.array([4,5,6])
print(np.stack((a,b)))  # vartical stack




import numpy as np
arr = np.arange(9)
print(np.split(arr,3))



a = np.array([1,2,3])
b = np.array([4,5,6])
print(np.multiply(a,b))


arr = np.array([[1,2,3],[4,5,6]])
print(arr.sum())  # sum or all array
print(arr.sum(axis=0))   # column sum
print(arr.sum(axis=1))   # row sum




a = np.array([[1],[2],[3]])
b = np.array([10,20,30])
print(a + b)



"""

"""


import numpy as np
np.random.seed(23)
arr = np.random.randint(1,10,(3,3))
det = np.linalg.det(arr)
print(det)
if det == 0 :
    print("Singular Matrix")
else:
    print("Not Singular")


A = np.array([[2,3],[1,4]])
inv = np.linalg.inv(A)
identity = np.dot(A,inv)
print(identity)
print(np.allclose(identity, np.eye(2)))


import numpy as np
a = np.random.rand(4,4)
left = np.linalg.inv(a.T)
right = np.linalg.inv(a).T
print(np.allclose(left,right))


import numpy as np
a = np.random.rand(4,4)
sym = (a + a.T)/2
print(sym.round(2))
det = np.linalg.det(sym)
print(det)
try:
    inv = np.linalg.inv(sym)
    print("inverse Exist")
except:
    print("Inverse Not Exist")


import numpy as np
import time
a = np.random.rand(1000,1000)
b = np.random.rand(1000,1000)
s = time.time()
dot = np.dot(a,b)
e =  time.time()
print(e-s)
st = time.time()
d = a @ b
en = time.time()
print(en-st)


import numpy as np
a = np.random.normal(loc=5 , scale=2,size=10000)
emp_mean = np.mean(a)
emp_std = np.std(a)
print(emp_mean.round(3))
print(emp_std.round(3))


import numpy as np
a = np.random.randint(1,100,(5,5))
max_in_row = np.max(a, axis=1)
idx_max_col = np.argmax(a,axis=0)
print(max_in_row)
print(idx_max_col)


import numpy as np
a = np.random.randint(0,100,(3,3,3))
print(a)
max = np.max(a)
indices = np.unravel_index(np.argmax(a),a.shape)
print(max)
print(indices)


import numpy as np
a = np.arange(20)
even = a[a % 2 == 0]
mask = a[(a % 3== 0) & (a%2!=0)]
print(even)
print(mask)


import numpy as np
a = np.random.randint(1,50,(5,5))
row_mean = np.mean(a,axis=1,keepdims=True)
g_row_mean = a > row_mean
print(g_row_mean)
a[g_row_mean] = -1
print(a)



import numpy as np
A = np.arange(16).reshape(4,4)
print(A)
row = np.array([0,1,2])
col = np.array([1,2,3])
fancy = A[row,col]
print(fancy)




import numpy as np
arr = np.array([5,6,70,10,34])
a = arr[arr>5]
b = arr[np.where(arr > 5)]
print(a)
print(b)


import numpy as np
import time 
a = np.random.rand(100000000)
s = time.time()
for i in a:
    i ** 2
e = time.time()
print(e-s)

st = time.time()
sq = a ** 2
en = time.time()
print(en-st)

import numpy as np
A = np.ones((3,3), order='C')
B = np.ones((3,3), order='F')
print(A.flags)
print(B.flags)



"""
import numpy as np
a = np.arange(10)
sq = []
for i in a:
    sq.append(i**2)
print(sq)





