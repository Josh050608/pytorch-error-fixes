import torch

def match_input_dtype(features, reference):
    """Convert floating feature tensors to a floating reference's dtype/device."""
    if not isinstance(features, torch.Tensor) or not isinstance(reference, torch.Tensor):
        raise TypeError("expected tensors")
    if not features.is_floating_point() or not reference.is_floating_point():
        raise ValueError("only floating features and a floating reference are supported")
    return features.to(device=reference.device, dtype=reference.dtype)
