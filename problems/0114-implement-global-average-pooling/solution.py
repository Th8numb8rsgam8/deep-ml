import numpy as np

def global_avg_pool(x: np.ndarray) -> np.ndarray:
    
    return x.sum(0).sum(0) / (x.shape[0] * x.shape[1])