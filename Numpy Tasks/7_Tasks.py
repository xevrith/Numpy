import numpy as np

def create_offset_diagonal_matrix(rows, cols, k):
    print(np.eye(rows,cols,k))

create_offset_diagonal_matrix(3,4,1)
create_offset_diagonal_matrix(4,3,-1)
create_offset_diagonal_matrix(2,3,0)
create_offset_diagonal_matrix(2,2,3)