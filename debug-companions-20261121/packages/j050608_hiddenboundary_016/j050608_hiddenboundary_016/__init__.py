import torch

def detach_hidden(hidden):
    """Detach an RNN state tree only at an intentional truncated-BPTT boundary."""
    if hidden is None: return None
    if isinstance(hidden, torch.Tensor): return hidden.detach()
    if isinstance(hidden, tuple): return tuple(detach_hidden(x) for x in hidden)
    if isinstance(hidden, list): return [detach_hidden(x) for x in hidden]
    if isinstance(hidden, dict): return {k: detach_hidden(v) for k,v in hidden.items()}
    raise TypeError("expected tensor state or a nested tuple/list/dict")
