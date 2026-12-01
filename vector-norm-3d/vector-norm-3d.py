import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
    v = np.asarray(v)
    
    if v.ndim == 1:
        return np.linalg.norm(v)
    else:
        return np.array(list(map(np.linalg.norm, v)))