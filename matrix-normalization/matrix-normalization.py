import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    MATRIX = np.asarray(matrix)
    
    if norm_type == "l1":
        norm = np.linalg.norm(MATRIX, axis=axis, ord=1, keepdims=True)
        return MATRIX / np.where(norm ==0, 1, norm)

    elif norm_type == "l2":
        norm = np.linalg.norm(MATRIX, axis=axis, keepdims=True)
        return MATRIX / np.where(norm ==0, 1, norm)

    else:
        norm = np.linalg.norm(MATRIX, axis=axis, ord=np.inf, keepdims=True)
        return MATRIX / np.where(norm ==0, 1, norm)
    