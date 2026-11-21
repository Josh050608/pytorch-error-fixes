import torch
from torch import nn
network = nn.Sequential(nn.Linear(3, 5), nn.ReLU(), nn.Linear(5, 2))
state = torch.randn(4, 3)
with torch.no_grad():
    action = network(state).argmax(dim=1)
replay_state = state.detach().cpu().clone()
replay_action = action.detach().cpu().clone()
assert not replay_state.requires_grad and replay_state.grad_fn is None
assert replay_action.device.type == "cpu"
prediction = network(replay_state)
loss = prediction.square().mean()
loss.backward()
assert network[0].weight.grad is not None
print("replay/gradient:", replay_state.shape, network[0].weight.grad.norm().item())
