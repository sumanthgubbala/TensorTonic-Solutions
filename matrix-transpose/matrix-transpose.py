import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    # print(A)

    # a = np.array(A)

    t = []
    for row in zip(*A):
        t.append(list(row))
    
    return t
