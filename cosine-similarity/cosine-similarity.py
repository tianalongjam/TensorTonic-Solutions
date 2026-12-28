import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    npa = np.array(a)
    npb = np.array(b)

    npa_norm = ((npa**2).sum())**0.5
    npb_norm = ((npb**2).sum())**0.5

    if npa_norm == 0 or npb_norm == 0:
        return 0

    dotp = 0
    for i in range(0,len(a)):
        dotp += a[i]*b[i]

    cos = dotp/(npa_norm * npb_norm)

    return cos

    