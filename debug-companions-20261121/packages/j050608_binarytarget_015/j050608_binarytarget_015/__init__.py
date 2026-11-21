import torch

def align_binary_target(labels, logits):
    """Hard binary labels for a single-logit N x 1 BCE task."""
    if logits.ndim != 2 or logits.shape[1] != 1 or not logits.is_floating_point():
        raise ValueError("expected floating N x 1 logits")
    if labels.shape not in (torch.Size([logits.shape[0]]), logits.shape):
        raise ValueError("label batch/shape mismatch")
    if not bool(((labels == 0) | (labels == 1)).all()):
        raise ValueError("this helper requires hard 0/1 binary labels")
    return labels.reshape_as(logits).to(device=logits.device, dtype=logits.dtype)
