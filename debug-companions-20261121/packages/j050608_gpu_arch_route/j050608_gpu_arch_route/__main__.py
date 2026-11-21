import torch
from torch import nn
if not torch.cuda.is_available():
    raise RuntimeError("CUDA 不可用，先检查基础环境")
device = torch.device("cuda:0")
x = torch.ones(2, 3, device=device)
assert torch.equal((x + 1).cpu(), torch.full((2, 3), 2.0))
rnn = nn.LSTM(3, 4, batch_first=True).to(device)
sequence = torch.randn(2, 5, 3, device=device)
output, _ = rnn(sequence)
torch.cuda.synchronize()
assert output.shape == (2, 5, 4)
print("basic op and RNN:", x.device, output.shape)
