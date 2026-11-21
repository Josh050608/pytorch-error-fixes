import torch
from torch import nn
class Classifier(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(nn.Conv2d(3, 6, 5), nn.ReLU(), nn.MaxPool2d(2),
                                      nn.Conv2d(6, 16, 5), nn.ReLU(), nn.MaxPool2d(2))
        self.pool = nn.AdaptiveAvgPool2d((5, 5))
        self.head = nn.Linear(400, 3)
    def forward(self, x):
        return self.head(self.pool(self.features(x)).flatten(1))
model = Classifier()
for size, batch_size in ((32, 4), (224, 1)):
    image = torch.randn(batch_size, 3, size, size)
    output = model(image)
    assert output.shape == (batch_size, 3)
    model.zero_grad()
    output.square().mean().backward()
    assert model.head.weight.grad is not None
    print("input/output:", image.shape, output.shape)
