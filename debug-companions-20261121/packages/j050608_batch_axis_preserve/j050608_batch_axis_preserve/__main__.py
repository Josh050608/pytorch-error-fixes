import torch
from torch import nn
class SignClassifier(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(),
                                      nn.AdaptiveAvgPool2d((4, 4)))
        self.fc1 = nn.Linear(8 * 4 * 4, 32)
        self.fc2 = nn.Linear(32, 29)
    def forward(self, images):
        x = self.features(images)
        x = x.flatten(1)
        assert x.shape[1] == self.fc1.in_features
        return self.fc2(torch.relu(self.fc1(x)))
model = SignClassifier()
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)
for size in (4, 1):
    images = torch.randn(size, 1, 32, 32)
    target = torch.arange(size, dtype=torch.long) % 29
    optimizer.zero_grad()
    logits = model(images)
    assert logits.shape == (size, 29)
    loss = nn.CrossEntropyLoss()(logits, target)
    loss.backward()
    assert model.fc1.weight.grad is not None
    optimizer.step()
    print("batch/logits/loss:", size, logits.shape, loss.item())
