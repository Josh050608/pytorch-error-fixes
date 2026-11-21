import numpy as np
import torch

def from_numpy_checked(array):
    """Independent C-order copy preserving array values and dtype, then convert."""
    if not isinstance(array,np.ndarray):
        raise TypeError("expected a NumPy ndarray")
    copied = np.array(array, copy=True, order="C")
    return torch.from_numpy(copied)
