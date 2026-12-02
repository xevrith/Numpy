import numpy as np

def replace_array_slice(nums, start, stop, value):
    nums[start:stop] = value
    print(nums)

replace_array_slice(np.arange(0,6),1,2,0)
replace_array_slice(np.array([10,20,30,40,50]),2,4,42)



