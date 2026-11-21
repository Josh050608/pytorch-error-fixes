import torch
from torch import nn
class BinaryNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc = nn.Linear(3, 1)
    def forward(self, x):
        return self.fc(x), x
model = BinaryNet()
criterion = nn.BCEWithLogitsLoss()
for size in (4, 1):
    x = torch.randn(size, 3)
    raw_y = torch.arange(size) % 2
    model.zero_grad()
    model.train()
    logits, _ = model(x)
    target = raw_y.reshape(-1, 1).to(logits)
    assert target.shape == logits.shape == (size, 1)
    loss = criterion(logits, target)
    loss.backward()
    assert model.fc.weight.grad is not None
    model.eval()
    with torch.no_grad():
        eval_logits, _ = model(x)
        eval_loss = criterion(eval_logits, target)
    assert torch.isfinite(eval_loss)
    print("size/train/eval:", size, loss.item(), eval_loss.item())
