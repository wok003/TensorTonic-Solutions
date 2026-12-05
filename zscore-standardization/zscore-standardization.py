import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """

    # standardize numeric data to zero mean and unit population variance. 
    # x --> Input Value 
    # mu --> mean of the selected slice 
    # sigma --> population s.d.
    # z --> standardized value 

    X = np.asarray(X, dtype=np.float32)
    MU = np.mean(X, axis=axis, keepdims=True)
    STD = np.std(X, axis=axis, keepdims=True)

    return (X - MU) / np.where(STD <= eps, eps, STD)

 
    