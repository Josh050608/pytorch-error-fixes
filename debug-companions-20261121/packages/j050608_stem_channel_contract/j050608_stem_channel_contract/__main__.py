import torch
from torch import nn
stem = nn.Sequential(nn.Conv2d(4, 96, kernel_size=3, stride=2, bias=False),
                     nn.BatchNorm2d(96), nn.ReLU())
images = torch.randn(2, 4, 16, 16)
activation = stem(images)
assert activation.shape == (2, 96, 7, 7)
assert stem[1].running_mean.numel() == activation.shape[1]
activation.square().mean().backward()
assert stem[0].weight.grad is not None
print("stem channels:", images.shape[1], activation.shape[1], stem[1].num_features)
