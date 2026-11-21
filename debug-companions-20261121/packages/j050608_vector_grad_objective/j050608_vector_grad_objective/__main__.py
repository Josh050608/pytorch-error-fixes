import torch
values = torch.tensor([1., 2., 3.])
for mode in ("sum", "mean", "weighted"):
    x = values.clone().requires_grad_()
    output = x.square()
    if mode == "sum":
        output.sum().backward()
        expected = 2 * values
    elif mode == "mean":
        output.mean().backward()
        expected = 2 * values / values.numel()
    else:
        weights = torch.tensor([1., 0., 2.])
        output.backward(weights)
        expected = 2 * values * weights
    assert torch.allclose(x.grad, expected)
    print(mode, x.grad.tolist())
