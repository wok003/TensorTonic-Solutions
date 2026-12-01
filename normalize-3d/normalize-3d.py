import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as v.
    """

    v = np.asarray(v)

    if v.ndim == 1:
        return v / np.linalg.norm(v) 

    else: 
        norm_vec = np.array(list(map(np.linalg.norm, v)))
        norm_vec = np.where(norm_vec==0, 1e-9, norm_vec)
        norm_reshaped = norm_vec.reshape(-1, 1) 
        return v / norm_reshaped