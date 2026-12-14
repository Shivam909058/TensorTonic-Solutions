import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    a=np.array(x)
    b=np.array(y)
    dot_1=np.dot(a,b)

    return dot_1

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    q=np.linalg.norm(a)
    w= np.linalg.norm(b)
    if q==0 or w==0:
        return float(0)
    else :
        denom=q*w
    cosine=(dot_product(a,b)/denom)
    return cosine
    