import torch
from torch import nn
pixels = torch.arange(2 * 256).remainder(256).to(torch.uint8).reshape(2, 1, 16, 16)
labels = torch.tensor([2, 7], dtype=torch.long)
model = nn.Sequential(nn.Linear(256, 32), nn.ReLU(), nn.Linear(32, 10), nn.LogSoftmax(dim=1))
weight = model[0].weight
features = pixels.flatten(1).to(dtype=weight.dtype, device=weight.device) / 255.0
assert features.shape == (2, 256)
assert features.dtype == weight.dtype
log_probs = model(features)
loss = nn.NLLLoss()(log_probs, labels)
loss.backward()
assert model[0].weight.grad is not None
assert torch.isfinite(loss)
print("source/converted/loss:", pixels.dtype, features.dtype, loss.item())
