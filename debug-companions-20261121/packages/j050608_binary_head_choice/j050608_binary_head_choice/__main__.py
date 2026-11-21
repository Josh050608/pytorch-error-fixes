import torch
from torch import nn
x = torch.randn(4, 3)
labels = torch.tensor([0, 1, 1, 0], dtype=torch.long)
one = nn.Linear(3, 1)
two = nn.Linear(3, 2)
logit = one(x)
binary_target = labels.to(logit).unsqueeze(1)
loss_one = nn.BCEWithLogitsLoss()(logit, binary_target)
logits = two(x)
loss_two = nn.CrossEntropyLoss()(logits, labels)
loss_one.backward()
loss_two.backward()
assert one.weight.grad is not None and two.weight.grad is not None
prediction_one = (logit.squeeze(1) >= 0).long()
prediction_two = logits.argmax(dim=1)
assert prediction_one.shape == prediction_two.shape == labels.shape
print("losses:", loss_one.item(), loss_two.item())
