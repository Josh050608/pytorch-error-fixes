import torch
if not torch.cuda.is_available():
    raise RuntimeError("CUDA 仍不可用，先保留驱动与构建信息")
x = torch.tensor([[1., 2.], [3., 4.]], device="cuda")
y = x @ x
torch.cuda.synchronize()
assert torch.allclose(y.cpu(), torch.tensor([[7., 10.], [15., 22.]]))
print("CUDA computation:", y.device, torch.cuda.get_device_name(0))
