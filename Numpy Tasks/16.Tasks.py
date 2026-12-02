import numpy as np

def extract_array_slice(nums, start, stop):
    print(nums[start:stop])

extract_array_slice(np.array([1,2,3,4,5,6,7,8,9]), 2, 6)
extract_array_slice(np.array([1,2,3,4,5,6,7,8,9]), 0, 2)
extract_array_slice(np.array([1,2,3,4,5,6,7,8,9]), 2, 2)
extract_array_slice(np.array([1,2,3,4,5,6,7,8,9]), 0, 3)