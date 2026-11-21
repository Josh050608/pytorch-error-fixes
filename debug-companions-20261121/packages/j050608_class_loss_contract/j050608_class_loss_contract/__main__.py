import torch
from torch import nn
torch.manual_seed(8)
model = nn.Linear(6, 133)
features = torch.randn(10, 6)
labels = torch.arange(10, dtype=torch.long)
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
optimizer.zero_grad()
logits = model(features)
assert logits.shape == (len(labels), 133)
assert 0 <= labels.min() and labels.max() < logits.shape[1]
loss = nn.CrossEntropyLoss()(logits, labels)
assert torch.isfinite(loss)
loss.backward()
assert model.weight.grad is not None
optimizer.step()
print("classification loss:", float(loss.detach()))
