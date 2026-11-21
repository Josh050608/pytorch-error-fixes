import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
torch.manual_seed(9)
images_all = torch.randn(8, 1, 28, 28)
labels_all = torch.tensor([0, 1, 2, 3, 4, 5, 6, 7], dtype=torch.long)
loader = DataLoader(TensorDataset(images_all, labels_all), batch_size=4, shuffle=True)
net = nn.Sequential(nn.Flatten(), nn.Linear(784, 28), nn.ReLU(), nn.Linear(28, 10))
opt = torch.optim.SGD(net.parameters(), lr=0.003)
for images, labels in loader:
    opt.zero_grad()
    logits = net(images)
    assert images.dtype == net[1].weight.dtype
    assert labels.dtype == torch.long and labels.shape == (images.shape[0],)
    loss = nn.CrossEntropyLoss()(logits, labels)
    assert torch.isfinite(loss)
    loss.backward()
    opt.step()
    print("batch/loss:", tuple(logits.shape), float(loss.detach()))
