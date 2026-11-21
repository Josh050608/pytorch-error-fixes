import torch
from torch import nn
class Encoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.embedding = nn.Embedding(8, 4)
    def forward(self, input_ids):
        return self.embedding(input_ids).mean(dim=1)
class Classifier(nn.Module):
    def __init__(self):
        super().__init__()
        self.encoder = Encoder()
        self.head = nn.Linear(4, 2)
    def forward(self, input_ids, labels=None):
        logits = self.head(self.encoder(input_ids))
        loss = None if labels is None else nn.functional.cross_entropy(logits, labels)
        return {"loss": loss, "logits": logits}
model = Classifier()
batch = {"input_ids": torch.tensor([[1, 2], [3, 4]]), "labels": torch.tensor([0, 1])}
result = model(**batch)
assert result["loss"].ndim == 0
result["loss"].backward()
assert model.head.weight.grad is not None
print("logits/loss:", result["logits"].shape, result["loss"].item())
