import torch
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
scores = torch.tensor([[0.1, 0.8, 0.2, -0.1],
                       [0.7, 0.2, 0.4, 0.9]], device=device)
indices = scores.argmax(dim=1)
assert indices.shape == (2,)
assert indices.device == scores.device
assert indices.cpu().tolist() == [1, 3]
print("batch indices:", indices)
single_index = scores[:1].argmax(dim=1).item()
assert single_index == 1
print("one image:", single_index)
