import numpy as np

arr1 = np.array([1,np.inf,2,3,-np.inf,6])
print(arr1)

clean_list = np.nan_to_num(arr1,posinf=1000,neginf=-1000)
print(clean_list)