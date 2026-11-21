import torch
x = torch.tensor([[4., 5., 6.], [1., 2., 3.]])
block_repeat = x.repeat(2, 1)
row_repeat = x.repeat_interleave(2, dim=0)
expanded = x.unsqueeze(0).expand(2, -1, -1)
merged = expanded.reshape(4, 3)
assert block_repeat[:, 0].tolist() == [4., 1., 4., 1.]
assert row_repeat[:, 0].tolist() == [4., 4., 1., 1.]
assert torch.equal(merged, block_repeat)
assert expanded.stride()[0] == 0
independent = expanded.clone()
independent[0, 0, 0] = 99
assert x[0, 0].item() == 4
print("expanded/merged strides:", expanded.stride(), merged.stride())
