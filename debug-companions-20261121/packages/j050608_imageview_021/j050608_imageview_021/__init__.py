import torch

def chw_to_display(image):
    """Export one CHW image without changing its numerical scale."""
    if not isinstance(image, torch.Tensor) or image.ndim != 3:
        raise ValueError("select a single CHW image first")
    if image.shape[0] not in (1,3,4):
        raise ValueError("expected one, three, or four channels")
    host = image.detach().cpu().resolve_conj().resolve_neg()
    arranged = host[0] if image.shape[0] == 1 else host.permute(1,2,0)
    return arranged.numpy().copy()
