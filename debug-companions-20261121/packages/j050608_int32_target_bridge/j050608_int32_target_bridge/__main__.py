import numpy as np
import torch
from torch import nn
features = torch.from_numpy(np.arange(24, dtype=np.float32).reshape(4, 6) / 24)
raw_labels = np.array([0, 1, 2, 1], dtype=np.int32)
labels = torch.from_numpy(raw_labels.astype(np.int64))
model = nn.Sequential(nn.Linear(6, 47), nn.ReLU(), nn.Linear(47, 3))
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
optimizer.zero_grad()
outputs = model(features)
assert labels.dtype == torch.long and labels.shape == (4,)
assert labels.min() >= 0 and labels.max() < outputs.shape[1]
loss = nn.CrossEntropyLoss()(outputs, labels)
loss.backward()
assert model[0].weight.grad is not None
optimizer.step()
print("labels/output/loss:", labels.dtype, outputs.shape, loss.item())
