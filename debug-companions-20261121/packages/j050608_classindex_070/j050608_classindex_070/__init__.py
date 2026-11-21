import torch

def onehot_to_index(target):
    """Strict hard one-hot N x C to long N. Reject multilabel and soft targets."""
    if not isinstance(target,torch.Tensor) or target.ndim != 2 or target.shape[1] < 1:
        raise ValueError("expected N x C one-hot labels")
    if not bool(((target==0)|(target==1)).all()) or not bool((target.sum(dim=1)==1).all()):
        raise ValueError("each row must contain exactly one positive class")
    return target.to(torch.long).argmax(dim=1)
