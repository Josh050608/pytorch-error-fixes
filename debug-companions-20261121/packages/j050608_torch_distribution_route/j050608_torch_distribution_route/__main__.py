import sys
import torch
print("python:", sys.executable)
print("torch:", torch.__version__, torch.__file__)
x = torch.tensor([1., 2., 3.])
assert torch.equal(x.square(), torch.tensor([1., 4., 9.]))
print("CPU computation:", x.square())
