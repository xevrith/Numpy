import numpy as np

def find_array_element_size(nums):
    print(nums.itemsize)


find_array_element_size(np.array([1,2,3], dtype=np.int8))
find_array_element_size(np.array([1,2,3], dtype=np.float16))