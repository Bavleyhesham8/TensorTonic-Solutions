import numpy as np

def sae_forward(x: np.ndarray, w_enc: np.ndarray, b_enc: np.ndarray, w_dec: np.ndarray, b_dec: np.ndarray) -> dict:
    """
    Returns float64 arrays under features (N, F) and reconstruction (N, D).
    """
    su=x-b_dec
    mu=su@w_enc+b_enc
    h=np.maximum(0,mu)
    xhat=h@w_dec+b_dec
    return {"features":h,"reconstruction":xhat}
    