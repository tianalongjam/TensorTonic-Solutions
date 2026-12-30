import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    output = {}

    pmf = []

    for xi in x:
        if xi == 0:
            pmf.append(1-p)
        else:
            pmf.append(p)

    output["pmf"] = pmf

    output["mean"] = p
    output["variance"] = p*(1-p)

    return output