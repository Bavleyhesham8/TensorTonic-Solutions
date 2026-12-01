import numpy as np

def activation_statistics(features: np.ndarray, threshold: float) -> dict:
    """
    Returns frequency as float64 (F,) and dead_features as a list of Python integers.
    """
    co=np.sum(features>threshold,axis=0)
    freq = co / features.shape[0]
    dead=np.where(co==0)[0]
    return {"frequency":freq,"dead_features":dead}
