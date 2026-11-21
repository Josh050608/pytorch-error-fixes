import torch
from torch import nn
torch.manual_seed(12)
head = nn.Conv2d(3, 2, kernel_size=1)
images = torch.randn(2, 3, 8, 8)
mask = torch.randint(0, 2, (2, 8, 8), dtype=torch.long)
logits = head(images)
assert logits.shape == (2, 2, 8, 8)
assert mask.shape == (2, 8, 8)
loss = nn.CrossEntropyLoss()(logits, mask)
assert loss.ndim == 0 and torch.isfinite(loss)
loss.backward()
assert head.weight.grad is not None
prediction = logits.argmax(dim=1)
assert prediction.shape == mask.shape
print("loss/prediction:", float(loss.detach()), prediction.shape)
