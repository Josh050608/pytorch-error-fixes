import io
import torch
from torch import nn
torch.manual_seed(3)
model = nn.Linear(3, 1)
optimizer = torch.optim.SGD(model.parameters(), lr=0.1, momentum=0.9)
x, y = torch.randn(4, 3), torch.randn(4, 1)
optimizer.zero_grad()
nn.functional.mse_loss(model(x), y).backward()
optimizer.step()
buffer = io.BytesIO()
torch.save({"model": model.state_dict(), "optim": optimizer.state_dict()}, buffer)
buffer.seek(0)
checkpoint = torch.load(buffer, map_location="cpu", weights_only=True)
restored = nn.Linear(3, 1).to("cpu")
restored.load_state_dict(checkpoint["model"])
opt = torch.optim.SGD(restored.parameters(), lr=0.1, momentum=0.9)
opt.load_state_dict(checkpoint["optim"])
before = restored.weight.detach().clone()
opt.zero_grad()
loss = nn.functional.mse_loss(restored(x), y)
loss.backward()
opt.step()
assert not torch.equal(before, restored.weight)
for p, state in opt.state.items():
    assert state["momentum_buffer"].device == p.device
print("restored step:", float(loss.detach()))
