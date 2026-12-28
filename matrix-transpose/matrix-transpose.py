import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A_t = []

    for i in range(0,len(A)):
        for j in range(0,len(A[i])):
            cell = A[i][j]

            if i==0:
                A_t.append([A[i][j]])

            else:
                A_t[j].append(A[i][j])

    return A_t