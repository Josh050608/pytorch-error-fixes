import torch

class RepeatGrayRGB:
    """Module-level, spawn-importable grayscale CHW to RGB CHW transform."""
    def __call__(self, tensor):
        if not isinstance(tensor, torch.Tensor):
            raise TypeError("apply after ToTensor; expected a torch.Tensor")
        if tensor.ndim != 3 or tensor.shape[0] != 1:
            raise ValueError("expected one grayscale CHW image")
        return tensor.repeat(3, 1, 1)
