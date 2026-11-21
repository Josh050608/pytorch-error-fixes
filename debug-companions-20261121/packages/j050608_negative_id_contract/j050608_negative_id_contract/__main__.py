import torch
from torch import nn
class Recommender(nn.Module):
    def __init__(self):
        super().__init__()
        self.users = nn.Embedding(4, 3)
        self.items = nn.Embedding(7, 3)
        self.user_bias = nn.Embedding(4, 1)
        self.item_bias = nn.Embedding(7, 1)
    def forward(self, users, items):
        dot = (self.users(users) * self.items(items)).sum(dim=1, keepdim=True)
        return dot + self.user_bias(users) + self.item_bias(items)
model = Recommender()
users = torch.tensor([0, 1, 2], dtype=torch.long)
items = torch.tensor([1, 3, 5], dtype=torch.long)
negatives = torch.randint(7, users.shape, dtype=torch.long)
positive_scores = model(users, items)
negative_scores = model(users, negatives)
assert positive_scores.shape == negative_scores.shape == (3, 1)
loss = torch.nn.functional.softplus(negative_scores-positive_scores).mean()
loss.backward()
assert model.items.weight.grad is not None
print("positive/negative scores:", positive_scores.shape, negative_scores.shape)
