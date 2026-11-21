import torch
from torch import nn
net = nn.Sequential()
net.add_module("hidden", nn.Linear(3, 4))
net.add_module("activation", nn.Sigmoid())
net.add_module("output", nn.Linear(4, 1))
net.add_module("probability", nn.Sigmoid())
x = torch.randn(2, 3)
target = torch.tensor([[0.], [1.]])
optimizer = torch.optim.SGD(net.parameters(), lr=0.01)
optimizer.zero_grad()
y = net(x)
loss = nn.BCELoss()(y, target)
loss.backward()
assert set(dict(net.named_parameters())) == {"hidden.weight", "hidden.bias", "output.weight", "output.bias"}
assert net.hidden.weight.grad is not None
optimizer.step()
print("output/loss:", y.shape, loss.item())
