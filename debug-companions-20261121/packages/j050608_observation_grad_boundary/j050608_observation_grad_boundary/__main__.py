import torch
from torch import nn
policy = nn.Linear(2, 2).double()
state = torch.tensor([[0.2, 0.8]], dtype=torch.float64)
actions = policy(state)
observed = actions.detach().clone().requires_grad_()
disconnected_loss = observed.square().mean()
disconnected_loss.backward()
assert observed.grad is not None
assert policy.weight.grad is None
print("observation has grad, policy has grad:",
      observed.grad is not None, policy.weight.grad is not None)

# 另一条有监督路线：目标动作来自离线标注，此处仅用合成值演示。
policy.zero_grad()
target_actions = torch.tensor([[0.1, 0.3]], dtype=torch.float64)
loss = nn.functional.mse_loss(policy(state), target_actions)
loss.backward()
assert policy.weight.grad is not None
assert torch.isfinite(policy.weight.grad).all()
print("supervised gradient:", policy.weight.grad)
