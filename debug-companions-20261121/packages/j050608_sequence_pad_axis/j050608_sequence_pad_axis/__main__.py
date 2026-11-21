import torch
def pad_first_axis(x, target_length):
    missing = target_length - x.shape[0]
    if missing < 0:
        raise ValueError("原长度超过目标，需要显式定义截断规则")
    padding = x.new_zeros((missing, *x.shape[1:]))
    return torch.cat([x, padding], dim=0)
x = torch.ones(71, 32, 1, requires_grad=True)
y = pad_first_axis(x, 100)
assert y.shape == (100, 32, 1)
assert torch.equal(y[:71], x)
assert torch.count_nonzero(y[71:]) == 0
y.sum().backward()
assert torch.equal(x.grad, torch.ones_like(x))
valid = torch.arange(100) < x.shape[0]
assert valid.sum().item() == 71
print("padded shape/valid length:", y.shape, valid.sum().item())
