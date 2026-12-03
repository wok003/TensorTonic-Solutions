import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    if norm_type == "l1":
        norm = np.linalg.norm(matrix, ord=1, axis=axis, keepdims=True)
        return matrix / np.where(norm == 0, 1, norm)

    elif norm_type == "l2":
        norm = np.linalg.norm(matrix, axis=axis, keepdims=True)
        return matrix / np.where(norm == 0, 1, norm)

    else:
        norm = np.linalg.norm(matrix, ord=np.inf, axis=axis, keepdims=True)
        return matrix / np.where(norm == 0, 1, norm) 