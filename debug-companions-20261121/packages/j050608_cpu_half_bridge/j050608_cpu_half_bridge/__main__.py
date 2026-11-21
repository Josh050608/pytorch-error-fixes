import torch
import torch.nn.functional as F
encoded_a = torch.tensor([[1., 0., 1.], [0., 1., 0.]], dtype=torch.float16)
encoded_b = torch.tensor([[1., 0., 1.]], dtype=torch.float16)
a = encoded_a.to(device="cpu", dtype=torch.float32)
b = encoded_b.to(device="cpu", dtype=torch.float32)
dot_scores = a @ b.transpose(0, 1)
cosine_scores = F.normalize(a, dim=1) @ F.normalize(b, dim=1).transpose(0, 1)
single_cosine = F.cosine_similarity(a[0], b[0], dim=0)
assert dot_scores.shape == cosine_scores.shape == (2, 1)
assert torch.allclose(single_cosine, torch.tensor(1.0))
assert torch.allclose(cosine_scores[:, 0], torch.tensor([1., 0.]))
print("dot/cosine:", dot_scores, cosine_scores)
