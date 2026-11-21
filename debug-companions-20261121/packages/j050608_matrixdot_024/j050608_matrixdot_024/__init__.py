import torch

def matrix_product(left, right):
    """Checked 2-D matrix product; does not infer vector or batch semantics."""
    if left.ndim != 2 or right.ndim != 2 or left.shape[1] != right.shape[0]:
        raise ValueError("expected compatible 2-D matrices")
    if left.dtype != right.dtype or left.device != right.device:
        raise ValueError("dtype and device must match")
    return left @ right
