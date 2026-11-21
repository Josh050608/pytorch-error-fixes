import torch
def check_class_indices(logits, target, ignore_index=-100):
    if target.dtype != torch.long:
        raise TypeError(f"类别索引应为 long，实际为 {target.dtype}")
    classes = logits.shape[1]
    selected = target[target != ignore_index]
    bad = selected[(selected < 0) | (selected >= classes)]
    print("logits/target:", logits.shape, target.shape)
    print("classes/bad labels:", classes, bad[:10].tolist())
    if bad.numel():
        raise ValueError("标签超出当前输出类别范围")

logits = torch.randn(3, 2)
check_class_indices(logits, torch.tensor([0, 1, 0]))
try:
    check_class_indices(logits, torch.tensor([0, 1, 2]))
except ValueError as exc:
    print("caught before CUDA loss:", exc)
