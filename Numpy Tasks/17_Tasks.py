import numpy as np

def extract_every_kth_element(nums, k):
    print(nums[::k])

extract_every_kth_element(np.array([1,2,3,4,5,6,7,8,9]), 2)
extract_every_kth_element(np.array([1,2,3,4,5,6,]),3)
extract_every_kth_element(np.array([1,2,3,4,5,6,7,8,9]), 4)