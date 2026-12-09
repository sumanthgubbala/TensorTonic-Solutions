import numpy as np
import math
def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    # pass

    # n = np.dot(a,b)

    # ad = np.linalg.norm(a)
    # bd = np.linalg.norm(b)

    dot_product = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x ** 2 for x in a))
    norm_b = math.sqrt(sum(x ** 2 for x in b))

    if norm_a ==0 or norm_b == 0:
        return 0

    # d = ad * bd

    return dot_product / (norm_a * norm_b)  #np.linalg.norm(a) * np.linalg.norm(b)