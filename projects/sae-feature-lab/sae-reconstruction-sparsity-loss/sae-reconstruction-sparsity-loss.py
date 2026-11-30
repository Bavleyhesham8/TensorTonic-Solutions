import numpy as np

def sae_loss(x: np.ndarray, reconstruction: np.ndarray, features: np.ndarray, l1_coefficient: float) -> dict:
    """
    Returns Python floats under reconstruction, sparsity, and total.
    """
    
    lrecon=np.mean((x-reconstruction)**2)
    lsparse = np.mean(np.sum(np.abs(features), axis=-1))
    l=lrecon+(l1_coefficient*lsparse)
    return {"reconstruction":lrecon,"sparsity":lsparse,"total":l}