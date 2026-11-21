import torch
from torch import nn
embedding = nn.Embedding(10, 4)
gru = nn.GRU(input_size=4, hidden_size=6, num_layers=2, batch_first=True)
tokens = torch.tensor([[1, 2, 3]], dtype=torch.long)
embedded = embedding(tokens)
hidden = embedded.new_zeros(2, 1, 6)
output, new_hidden = gru(embedded, hidden)
assert output.shape == (1, 3, 6)
assert new_hidden.shape == (2, 1, 6)
assert output.grad_fn is not None
output.sum().backward()
assert embedding.weight.grad is not None
print("output/state:", output.shape, new_hidden.shape)
