import torch
torch.manual_seed(17)
old_u = torch.randn(2, 3, 4, dtype=torch.float64, requires_grad=True)
updates = torch.randn(2, 3, 4, dtype=torch.float64, requires_grad=True)
mask = torch.tensor([[[1.], [1.], [0.]], [[1.], [0.], [0.]]], dtype=torch.float64)
lam = 0.3
parts = []
for j in range(old_u.shape[1]):
    value = (1-lam) * old_u[:, j, :] + lam * updates[:, j, :]
    parts.append(value * mask[:, j, :])
new_u = torch.stack(parts, dim=1)
reference = ((1-lam) * old_u + lam * updates) * mask
assert torch.allclose(new_u, reference)
new_u.square().sum().backward()
assert old_u.grad is not None and updates.grad is not None
assert torch.isfinite(updates.grad).all()
print("shape/gradient:", new_u.shape, updates.grad.norm().item())
