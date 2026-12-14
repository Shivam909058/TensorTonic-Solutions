import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A=np.asarray(A)
    r,c=A.shape
    res=np.zeros((c,r) , dtype=A.dtype)

    for i in range(r):
        for j in range(c):
            res[j][i]=A[i][j]

    return res


