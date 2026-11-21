import numpy as np
import torch
from torch.utils.data import TensorDataset, DataLoader
raw = np.array([[1., 2.], [3., 4.]], dtype=object)
numeric = raw.astype(np.float32)
dataset = TensorDataset(torch.from_numpy(numeric), torch.tensor([0, 1]))
x, y = next(iter(DataLoader(dataset, batch_size=2)))
assert x.shape == (2, 2) and x.dtype == torch.float32
assert y.tolist() == [0, 1]
ragged = np.empty(2, dtype=object)
ragged[0], ragged[1] = np.arange(2), np.arange(3)
print("regular batch:", x.shape)
print("ragged lengths:", [len(item) for item in ragged])
assert len({len(item) for item in ragged}) != 1
