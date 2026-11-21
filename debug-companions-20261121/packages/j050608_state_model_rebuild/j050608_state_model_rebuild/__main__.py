import io
import torch
from torch import nn
class SmallNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.layers = nn.Sequential(nn.Linear(3, 4), nn.ReLU(), nn.Linear(4, 2))
    def forward(self, x):
        return self.layers(x)

source = SmallNet().eval()
buffer = io.BytesIO()
torch.save(source.state_dict(), buffer)
buffer.seek(0)
state = torch.load(buffer, map_location="cpu", weights_only=True)
assert not isinstance(state, nn.Module)
restored = SmallNet()
restored.load_state_dict(state, strict=True)
restored.eval()
x = torch.randn(2, 3)
with torch.no_grad():
    expected, actual = source(x), restored(x)
assert torch.allclose(expected, actual)
assert actual.shape == (2, 2)
print("loaded type/output:", type(state).__name__, actual.shape)
