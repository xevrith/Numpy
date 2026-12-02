import numpy as np

arr1 = np.array([5,3,2,456,78,96,12])
new_array = np.delete(arr1,2)

print(arr1)
print(new_array)

new_array = np.delete(arr1,6)
print(new_array) 

arr2 = np.array([[1,2],[3,4]])
new_arr2 = np.delete(arr2,0,axis=0)
print(new_arr2)

