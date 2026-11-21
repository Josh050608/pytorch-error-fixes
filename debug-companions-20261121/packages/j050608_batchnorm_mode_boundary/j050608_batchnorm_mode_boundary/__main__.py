import torch
from torch import nn

bn = nn.BatchNorm1d(4)
single = torch.ones(1, 4)
print("input:", single.shape, single.dtype)
print("training/stats:", bn.training, bn.track_running_stats)
print("values per channel:", single.numel() // single.shape[1])
try:
    bn(single)
except ValueError as exc:
    print("BatchNorm error:", exc)

bn.eval()
with torch.no_grad():
    result = bn(single)
assert result.shape == single.shape
print("inference shape:", result.shape)

from torch.utils.data import DataLoader, TensorDataset
samples = TensorDataset(torch.arange(36, dtype=torch.float32).reshape(9, 4))
keep_tail = DataLoader(samples, batch_size=4, drop_last=False)
drop_tail = DataLoader(samples, batch_size=4, drop_last=True)
print("keep tail:", [batch[0].shape[0] for batch in keep_tail])
print("drop tail:", [batch[0].shape[0] for batch in drop_tail])

bn.train()
bn.zero_grad()
train_batch = torch.tensor([[0., 1., 2., 3.], [1., 3., 5., 7.]])
train_output = bn(train_batch)
train_output.square().mean().backward()
assert bn.weight.grad is not None
assert torch.isfinite(bn.weight.grad).all()
bn.eval()
with torch.no_grad():
    prediction = bn(single)
assert prediction.shape == (1, 4)
assert torch.isfinite(prediction).all()
print("training and inference checks passed")
