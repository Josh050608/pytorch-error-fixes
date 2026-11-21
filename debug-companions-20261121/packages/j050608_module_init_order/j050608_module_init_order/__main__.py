import torch
from torch import nn
class TextClassifier(nn.Module):
    def __init__(self, vocab_size, embedding_dim, classes):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.output = nn.Linear(embedding_dim, classes)
    def forward(self, token_ids):
        return self.output(self.embedding(token_ids).mean(dim=1))

model = TextClassifier(10, 4, 2)
names = dict(model.named_parameters())
assert "embedding.weight" in names and "output.weight" in names
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
optimizer.zero_grad()
logits = model(torch.tensor([[1, 2], [3, 4]], dtype=torch.long))
loss = nn.CrossEntropyLoss()(logits, torch.tensor([0, 1]))
loss.backward()
assert model.embedding.weight.grad is not None
assert model.output.weight.grad is not None
optimizer.step()
print("registered names:", list(names))
