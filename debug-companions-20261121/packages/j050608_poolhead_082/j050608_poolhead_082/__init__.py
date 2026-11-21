import torch
from torch.nn import functional as F

def pool_flatten800(features):
    """Explicit 32-channel NCHW -> pooled 5x5 -> N x 800 architecture choice."""
    if not isinstance(features,torch.Tensor) or features.ndim!=4 or features.shape[1]!=32:
        raise ValueError("expected NCHW features with exactly 32 channels")
    if min(features.shape[2:])<1:
        raise ValueError("empty spatial dimensions")
    return F.adaptive_avg_pool2d(features,(5,5)).flatten(1)
