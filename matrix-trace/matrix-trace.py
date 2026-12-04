import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    A = np.asarray(A)
    dim_mat = A.shape

    trace = 0.0
    for i in range(dim_mat[0]):
        trace += A[i, i]

    return trace 