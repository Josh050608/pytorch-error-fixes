import torch

def snapshot_numpy(tensor):
    """An independent CPU NumPy snapshot; not a differentiable conversion."""
    if not isinstance(tensor, torch.Tensor):
        raise TypeError("expected a torch.Tensor")
    if tensor.layout != torch.strided:
        raise ValueError("this helper expects a dense strided Tensor")
    return tensor.detach().cpu().resolve_conj().resolve_neg().numpy().copy()
