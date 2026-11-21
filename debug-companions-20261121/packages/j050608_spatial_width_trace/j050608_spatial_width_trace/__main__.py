import torch
from torch import nn
layers = nn.ModuleList([
    nn.Conv2d(1, 12, 3), nn.MaxPool2d((3, 5), stride=1),
    nn.Conv2d(12, 20, 3), nn.MaxPool2d((1, 5), stride=1),
    nn.Conv2d(20, 30, 3),
])
x = torch.randn(1, 1, 1025, 15)
widths = [x.shape[-1]]
for layer in layers:
    x = layer(x)
    widths.append(x.shape[-1])
assert widths == [15, 13, 9, 7, 3, 1]
assert x.shape == (1, 30, 1017, 1)
last = nn.Conv2d(30, 40, kernel_size=(3, 1))
encoded = last(x)
assert encoded.shape == (1, 40, 1015, 1)
encoded.square().mean().backward()
assert last.weight.grad is not None
print("width chain/encoded:", widths, encoded.shape)
