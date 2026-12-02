import numpy as np

arr1 = np.array([1,2,3,4,5,6,7,8,9,10])
new_arry = np.insert(arr1,3,33)
print(arr1)
print(new_arry)

arr2 = np.array([[1,2],[3,4]])
new_arr2 = np.insert(arr2,2,[5,6],axis=0)
print(new_arr2)
new_arr2 = np.insert(arr2,2,[5,6],axis=1)
print(new_arr2)
new_arr2 = np.insert(arr2,2,[5,6],axis=None)
print(new_arr2)