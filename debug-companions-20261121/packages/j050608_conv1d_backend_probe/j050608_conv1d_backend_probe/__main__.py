import torch
from torch import nn
conv = nn.Conv1d(16, 33, kernel_size=3, stride=2)
x = torch.randn(20, 16, 50)
y = conv(x)
assert y.shape == (20, 33, 24)
loss = y.square().mean()
loss.backward()
assert conv.weight.grad is not None
assert torch.isfinite(conv.weight.grad).all()
print("CPU reference:", y.shape, loss.item())
