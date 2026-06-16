import numpy as np 
numbers = np.array([1,2,3,4,5])
print(numbers*2)

arr = np.array([
    [1,2,3],
    [4,5,6]
])

print(arr[0][1])
print(arr.shape)

marks = np.array([80, 90, 85, 70, 95])
print("Mean:", np.mean(marks))
print("Total",np.sum(marks))
print("Highest",np.max(marks))
print("Lowest",np.min(marks))

