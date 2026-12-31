import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    output = {}

    output["pmf"] = math.comb(n,k)*(p**k)*(1-p)**(n-k)

    idx = 0
    cdf = 0

    while idx <= k:
        cdf += math.comb(n,idx)*(p**idx)*(1-p)**(n-idx)
        idx +=1

    output["cdf"] = cdf

    return output
        
        