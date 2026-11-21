import torch
from torch import nn
class SequenceNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.rnn = nn.LSTM(3, 5, num_layers=2, batch_first=True)
        self.fc = nn.Linear(5, 1)
    def forward(self, x):
        h0 = x.new_zeros(2, x.shape[0], 5)
        c0 = x.new_zeros(2, x.shape[0], 5)
        out, _ = self.rnn(x, (h0, c0))
        return self.fc(out[:, -1, :])
model = SequenceNet()
x = torch.randn(2, 4, 3)
model.train()
loss = model(x).square().mean()
loss.backward()
assert model.rnn.weight_ih_l0.grad is not None
model.eval()
with torch.no_grad():
    prediction = model(x)
assert prediction.shape == (2, 1)
print("train/eval:", loss.item(), prediction.shape)
