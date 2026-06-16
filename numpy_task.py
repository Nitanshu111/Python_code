# ----1-----
import numpy as np
arr = np.array[10,20,30,40,50]
print(arr)

# ----2------
arr = np.array[10,20,30,40,50]
print(arr[0])
print(arr[4])
print(arr[2])

# ---3----
arr = np.array([1,2,3,4])
arr[3] = arr[100]
print(arr)

# ------4-----
arr = np.array[10,20,30,40,50]
print(arr.length())

# ----5---
arr = np.array[10,20,30,40,50]
print(arr+10)

# -----6----
arr = np.array[10,20,30,40,50]
print(arr*5)

# -----7-----
marks = np.array([1,2,3,4])
print("Total:",np.sum(marks))
print("Average:",np.mean(marks))
print("Maximun:",np.max(marks))
print("Minimum:",np.min(marks))

# ------8----
arr = []
for i in arr:
    arr.append(0)
print(arr)

# ----9----
num = []
for i in range(1,11):
    num.append(i)
print(num)

# ----10-----
arr = np.array([
    [1,2],
    [3,4]
])
print(arr)

# -----11-----
arr = np.array([
    [10,20,30],
    [40,50,60]
])

print(arr[0][1])
print(arr[1][2])
print(arr.shape)

# -----12----
marks = np.array([23,45,67,78,33])
print("Total:",np.sum(marks))
print("Average:",np.mean(marks))
print("Highest:",np.max(marks))
print("Lowest:",np.min(marks))
print(marks+5)

for i in marks:
    print(marks>70)

# -------13-----
arr = np.array([10,20,30,40,50])
print(arr+arr)
