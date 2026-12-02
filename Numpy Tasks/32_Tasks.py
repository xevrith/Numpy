import numpy as np

arr1 = np.array([1,2,np.nan,np.nan,5,6])
print(np.isnan(arr1))

clean_list = np.nan_to_num(arr1,nan=100)
print(clean_list)