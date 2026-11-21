import torch
from torch.utils.data import Dataset, DataLoader
class PairDataset(Dataset):
    def __len__(self):
        return 5
    def __getitem__(self, index):
        left = torch.full((1, 4, 4), float(index))
        right = torch.full((1, 4, 4), float(index + 10))
        return left, right, index % 2
loader = DataLoader(PairDataset(), batch_size=2, shuffle=True, num_workers=0)
count = 0
for left, right, labels in loader:
    assert left.shape == right.shape
    assert torch.equal(right-left, torch.full_like(left, 10))
    assert len(labels) == len(left)
    count += len(left)
assert count == 5
print("paired samples:", count)
