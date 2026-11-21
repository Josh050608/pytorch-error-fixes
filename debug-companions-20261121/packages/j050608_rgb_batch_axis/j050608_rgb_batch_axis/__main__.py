import torch
from torch import nn
image = torch.randn(3, 16, 16)
wrong = image.unsqueeze(1)
correct = image.unsqueeze(0)
conv = nn.Conv2d(3, 4, kernel_size=3, padding=1)
assert wrong.shape == (3, 1, 16, 16)
assert correct.shape == (1, 3, 16, 16)
assert correct.shape[1] == conv.in_channels
output = conv(correct)
assert output.shape == (1, 4, 16, 16)
output.mean().backward()
assert conv.weight.grad is not None
print("wrong/correct/output:", wrong.shape, correct.shape, output.shape)
