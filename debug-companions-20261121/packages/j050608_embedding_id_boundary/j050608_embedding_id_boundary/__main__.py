import torch
from torch import nn
table = nn.Embedding(5, 3)
good_ids = torch.tensor([[0, 4]], dtype=torch.long)
assert table(good_ids).shape == (1, 2, 3)
bad_ids = torch.tensor([[0, 5]], dtype=torch.long)
print("rows/range:", table.num_embeddings, bad_ids.min().item(), bad_ids.max().item())
try:
    table(bad_ids)
except IndexError as exc:
    print("out of table:", exc)
