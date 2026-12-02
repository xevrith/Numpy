import numpy as np

def calculate_array_memory_usage(nums):
    print(nums.nbytes)

calculate_array_memory_usage(np.array([1,2,3], dtype=np.int8))
calculate_array_memory_usage(np.array([10,20,30], dtype=np.int32))