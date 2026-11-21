import torch
if not torch.cuda.is_available():
    raise RuntimeError("当前进程 CUDA 不可用，请先核对驱动和 torch 构建")
device = torch.device("cuda:0")
print("before:", torch.cuda.memory_allocated(device), torch.cuda.memory_reserved(device))
a = torch.ones(2, 2, device=device)
b = a @ a
torch.cuda.synchronize()
assert torch.equal(b.cpu(), torch.full((2, 2), 2.0))
print("after:", torch.cuda.memory_allocated(device), torch.cuda.memory_reserved(device))
