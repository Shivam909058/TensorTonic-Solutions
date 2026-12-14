from collections import Counter
import numpy as np
import statistics

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    ans1 = float(statistics.mean(x))
    ans2 = float(statistics.median(x))
    ans3 = statistics.mode(x)
    
    return {"mean": ans1, "median": ans2, "mode": ans3}
