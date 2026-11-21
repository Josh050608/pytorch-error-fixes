import torch
matrix = torch.tensor([[0.1, 1.0/3], [2.5, -0.25]], dtype=torch.float32)
for row in matrix.detach().cpu().tolist():
    print(" ".join(f"{value:.10f}" for value in row))
stored32 = torch.tensor(0.1, dtype=torch.float32)
promoted = stored32.double()
created64 = torch.tensor(0.1, dtype=torch.float64)
assert promoted.item() == stored32.item()
assert promoted.item() != created64.item()
print("promoted/created64:", f"{promoted.item():.17g}", f"{created64.item():.17g}")
