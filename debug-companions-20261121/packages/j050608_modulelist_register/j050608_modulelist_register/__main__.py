import torch
from torch import nn

class PlainListActor(nn.Module):
    def __init__(self):
        super().__init__()
        self.layers = [nn.Linear(4, 8), nn.Linear(8, 2)]

    def forward(self, x):
        x = torch.relu(self.layers[0](x))
        return self.layers[1](x).softmax(dim=-1)

bad_model = PlainListActor()
print("registered parameters:", [name for name, _ in bad_model.named_parameters()])
print("inner Linear parameters:", [name for name, _ in bad_model.layers[0].named_parameters()])
print("forward shape:", bad_model(torch.ones(3, 4)).shape)
try:
    torch.optim.Adam(bad_model.parameters(), lr=0.001)
except ValueError as exc:
    print("optimizer error:", exc)

class NetActor(nn.Module):
    def __init__(self, state_size, action_size, hidden_sizes):
        super().__init__()
        sizes = [state_size, *list(hidden_sizes), action_size]
        self.nn_layers = nn.ModuleList([
            nn.Linear(source, target)
            for source, target in zip(sizes[:-1], sizes[1:])
        ])

    def forward(self, x):
        for layer in self.nn_layers[:-1]:
            x = torch.relu(layer(x))
        return self.nn_layers[-1](x).softmax(dim=-1)

model = NetActor(4, 2, [128])
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
print("registered shapes:", [(n, tuple(p.shape)) for n, p in model.named_parameters()])
print("parameter elements:", sum(p.numel() for p in model.parameters()))

inputs = torch.ones(3, 4)
before = model.nn_layers[0].weight.detach().clone()
optimizer.zero_grad()
probabilities = model(inputs)
assert probabilities.shape == (3, 2)
assert torch.allclose(probabilities.sum(dim=1), torch.ones(3))
loss = -probabilities[:, 0].log().mean()
loss.backward()
for name, parameter in model.named_parameters():
    assert parameter.grad is not None, name
    assert torch.isfinite(parameter.grad).all(), name
optimizer.step()
assert not torch.equal(before, model.nn_layers[0].weight)
assert "nn_layers.0.weight" in model.state_dict()
print("registered parameters:", len(list(model.parameters())))
print("first weight updated:", not torch.equal(before, model.nn_layers[0].weight))
