import torch

def paired_crop(low, high, top, left, crop_h, crop_w, scale):
    """Slice already loaded aligned CHW tensors using LR coordinates."""
    if not isinstance(low, torch.Tensor) or not isinstance(high, torch.Tensor):
        raise TypeError("expected tensors")
    if not all(type(v) is int for v in (top, left, crop_h, crop_w, scale)):
        raise ValueError("coordinates and scale must be integers")
    if low.ndim != 3 or high.ndim != 3 or scale < 1:
        raise ValueError("expected CHW tensors and positive scale")
    if high.shape != (low.shape[0], low.shape[1]*scale, low.shape[2]*scale):
        raise ValueError("unaligned LR/HR dimensions")
    if min(top,left)<0 or min(crop_h,crop_w)<1 or top+crop_h>low.shape[1] or left+crop_w>low.shape[2]:
        raise ValueError("crop out of bounds")
    return (low[:,top:top+crop_h,left:left+crop_w],
            high[:,top*scale:(top+crop_h)*scale,left*scale:(left+crop_w)*scale])
