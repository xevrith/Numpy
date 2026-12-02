import numpy as np

arr1 = np.arange(20,1000,100)
print(arr1[arr1 > 500])


arr2 = np.random.randint(100,1000,size=(10))
print(arr2[arr2 < 500])