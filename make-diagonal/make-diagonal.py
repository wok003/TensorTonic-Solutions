import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """

    k = len(v)
    # Create an empty square matrix
    diag_mat = np.zeros((k,k), dtype=np.float32)
    
    # Run a loop over vector v, and fill the diagonal elements 
    for i, val in enumerate(v):
        diag_mat[i][i] = val 

    return diag_mat