import torch

def make_leaf_variable(value, device=None, dtype=None):
    """Create an independent trainable leaf, intentionally severing upstream gradients."""
    if not isinstance(value,torch.Tensor):
        raise TypeError("expected a tensor")
    target = value.detach().to(device=device, dtype=dtype).clone()
    if not (target.is_floating_point() or target.is_complex()):
        raise ValueError("a trainable variable requires floating or complex dtype")
    return target.requires_grad_(True)
