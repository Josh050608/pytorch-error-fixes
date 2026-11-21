import torch
from torch import nn
conv = nn.Conv2d(3, 8, kernel_size=3, stride=2, padding=1)
x = torch.randn(2, 3, 16, 16)
assert x.shape[1] == conv.in_channels
y = conv(x)
assert y.shape == (2, 8, 8, 8)
y.mean().backward()
assert conv.weight.grad is not None
print("conv config:", conv.kernel_size, conv.stride, conv.padding, conv.groups)
print("input/output:", x.shape, y.shape)
