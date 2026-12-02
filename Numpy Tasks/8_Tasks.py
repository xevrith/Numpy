import numpy as np 

def find_array_dimensions(matrix):
    print(matrix.ndim)


find_array_dimensions(np.array([[1,2,3],[4,5,6]]))
find_array_dimensions(np.array([[8,9,10]]))
find_array_dimensions(np.array([[7],[0],[-2]]))
