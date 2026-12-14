from collections import Counter
import numpy as np
import statistics

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    ans1 = float(np.mean(x))
    ans2 = float(np.median(x))
    ans3 = statistics.mode(x)
    
    return {"mean": ans1, "median": ans2, "mode": ans3}
