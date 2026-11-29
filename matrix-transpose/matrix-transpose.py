import numpy as np
import copy

def sq_matrix_transpose(A, m):
    """ 
    """
    # Time; 0(n^2  / 2)
    for i_row in range(m):
        for j_col in range(i_row + 1):
            A[j_col][i_row], A[i_row][j_col] = A[i_row][j_col], A[j_col][i_row]
    return A
    
def rectangular_matrix_transpose(A, m, n):
    """ 
    """
    B = np.zeros((n, m), dtype=np.float64)
    for i_row in range(m):
        for j_col in range(n):
            B[j_col][i_row] = A[i_row][j_col]

    return B 

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # New Matrix: Swapped Dimension 
    m, n = np.shape(A)

    if m==n:
        # square matrix
        B = copy.deepcopy(A)
        return sq_matrix_transpose(B, m)
    
    else:
        return rectangular_matrix_transpose(A, m, n) 
        