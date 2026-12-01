import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # REVIEW
    # Cauchy-Schwarz Inequality 
    # -> |x.y| <= ||x|| * ||y||
    x_np = np.asarray(x, dtype=np.float32)
    y_np = np.asarray(y, dtype=np.float32)
    return np.dot(x, y)