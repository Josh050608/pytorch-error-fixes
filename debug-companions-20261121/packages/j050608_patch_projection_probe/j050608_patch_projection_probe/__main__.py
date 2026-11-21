import torch
from torch import nn
patch_projection = nn.Conv2d(3, 8, kernel_size=4, stride=4)
pixel_values = torch.randn(2, 3, 32, 32)
projected = patch_projection(pixel_values)
tokens = projected.flatten(2).transpose(1, 2)
assert projected.shape == (2, 8, 8, 8)
assert tokens.shape == (2, 64, 8)
tokens.square().mean().backward()
assert patch_projection.weight.grad is not None
print("patches/tokens:", projected.shape, tokens.shape)
