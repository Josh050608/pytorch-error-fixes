import torch
from torch import nn
features = nn.Sequential(nn.Conv1d(1, 4, 3), nn.ReLU(), nn.AdaptiveAvgPool1d(5))
signals = torch.randn(2, 30, 1)
activation = features(signals.transpose(1, 2))
flat = activation.flatten(1)
head = nn.Linear(4 * 5, 1)
assert flat.shape == (2, head.in_features)
result = head(flat)
result.square().mean().backward()
assert result.shape == (2, 1)
assert head.weight.grad is not None
print("activation/flat/result:", activation.shape, flat.shape, result.shape)
