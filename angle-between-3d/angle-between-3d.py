import numpy as np

def angle_between_3d(v: list, w: list) -> float:
    """
    Returns the angle as a float.
    """
    c = np.dot(v / np.linalg.norm(v), w / np.linalg.norm(w))
    return np.arccos(c)