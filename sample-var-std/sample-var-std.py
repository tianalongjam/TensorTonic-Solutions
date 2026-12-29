import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here

    output = {}

    n = len(x)
    xbar = sum(x)/n
    no = 0
    for xi in x:
        no += (xi-xbar)**2

    var = 1/(n-1) * no

    output["variance"] = var
    output["standard_deviation"] = var ** 0.5

    return output
        