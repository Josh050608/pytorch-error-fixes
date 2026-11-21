import torch
from torch.utils.data import TensorDataset, Subset, DataLoader
dataset = TensorDataset(torch.arange(12), torch.arange(12) % 2)
generator = torch.Generator().manual_seed(87)
indices = torch.randperm(len(dataset), generator=generator).tolist()
train_ids, valid_ids = indices[:9], indices[9:]
assert set(train_ids).isdisjoint(valid_ids)
assert set(train_ids) | set(valid_ids) == set(range(12))
train_subset = Subset(dataset, train_ids)
valid_subset = Subset(dataset, valid_ids)
train_loader = DataLoader(train_subset, batch_size=4, shuffle=True)
valid_loader = DataLoader(valid_subset, batch_size=4, shuffle=False)
assert len(train_subset) == 9 and len(train_loader) == 3
seen = [int(item) for batch, _ in valid_loader for item in batch]
assert seen == valid_ids
print("sample/batch counts:", len(train_subset), len(train_loader))
