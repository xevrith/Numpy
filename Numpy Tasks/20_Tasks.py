import numpy as np

def access_matrix_element(matrix, row, col):
    print(matrix[row,col])

access_matrix_element(np.arange(1,22).reshape(3,7),1,3)
access_matrix_element(np.array([[1,2,3],[4,5,6],[7,8,9]]),0,1)
