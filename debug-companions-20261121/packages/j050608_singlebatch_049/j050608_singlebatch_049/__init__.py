import torch

def add_single_batch(image, channels=3):
    """Add only the batch axis to one CHW image."""
    if not isinstance(image,torch.Tensor) or image.ndim != 3 or image.shape[0] != channels:
        raise ValueError("expected one CHW image with the configured channels")
    return image.unsqueeze(0)
