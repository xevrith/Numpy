import numpy as np

arr1 = np.arange(1,6)
arr2 = np.arange(7,11)

new_arr = np.concatenate((arr1,arr2),axis=0)
print(new_arr)

