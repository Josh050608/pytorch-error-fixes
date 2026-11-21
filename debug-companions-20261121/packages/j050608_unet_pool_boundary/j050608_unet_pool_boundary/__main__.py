import torch
from torch import nn
pool = nn.MaxPool2d(2, stride=2)
too_small = torch.ones(1, 128, 1, 1)
try:
    pool(too_small)
except RuntimeError as exc:
    print("1x1 rejected:", exc)
valid = torch.ones(1, 128, 2, 2, requires_grad=True)
pooled = pool(valid)
assert pooled.shape == (1, 128, 1, 1)
pooled.sum().backward()
assert valid.grad is not None
print("valid input/output:", valid.shape, pooled.shape)
