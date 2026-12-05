import numpy as np
def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    """
    Returns transformed points with shape (3,) or (N, 3).
    """
    # points and their transformations
    points = np.asarray(points, dtype=np.float64)
    T      = np.asarray(T,      dtype=np.float64)

    if points.ndim == 1:
        points = points.reshape(1, points.shape[0])

    points = np.column_stack([points, np.ones(points.shape[0])])      
    transformed_points = T @ points.T 

    # Reducing the dimension
    transformed_points = transformed_points[:-1, :].T

    if transformed_points.shape[0] == 1: 
        transformed_points= np.squeeze(transformed_points, axis=0)

    # transform each of the points 
    return transformed_points