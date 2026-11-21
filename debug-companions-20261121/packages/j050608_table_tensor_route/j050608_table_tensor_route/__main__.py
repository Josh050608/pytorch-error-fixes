import numpy as np
import torch
from torch.utils.data import TensorDataset, DataLoader
feature_array = np.arange(12, dtype=np.float32).reshape(4, 3)
label_array = np.array([0, 1, 0, 1], dtype=np.int64)
dataset = TensorDataset(torch.from_numpy(feature_array), torch.from_numpy(label_array))
assert len(dataset) == 4
assert dataset[0][0].shape == (3,)
assert dataset[0][1].ndim == 0
loader = DataLoader(dataset, batch_size=2, shuffle=False)
x, y = next(iter(loader))
assert x.shape == (2, 3) and y.shape == (2,)
assert torch.equal(y, torch.tensor([0, 1]))
print("sample/batch:", dataset[0][0].shape, x.shape, y.shape)
