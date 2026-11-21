import torch
if not torch.cuda.is_available():
    raise RuntimeError("当前训练进程没有可用 CUDA 设备")
if torch.cuda.device_count() < 1:
    raise RuntimeError("本进程可见设备列表为空")
x = torch.arange(4, dtype=torch.float32, device="cuda:0")
y = x + 1
torch.cuda.synchronize()
assert y.cpu().tolist() == [1., 2., 3., 4.]
print("allocated/computed:", y.device, torch.cuda.get_device_name(0))
