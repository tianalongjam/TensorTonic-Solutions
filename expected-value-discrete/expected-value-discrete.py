import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here

    ex = 0
    n = len(x)
    
    for i in range(0, n):
        ex+= x[i]*p[i]

    return ex
        