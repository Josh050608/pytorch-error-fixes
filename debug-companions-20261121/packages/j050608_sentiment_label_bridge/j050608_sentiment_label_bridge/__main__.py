import torch
names = ["notr", "negative", "positive", "notr"]
label_to_id = {"negative": 0, "notr": 1, "positive": 2}
id_to_label = {index: name for name, index in label_to_id.items()}
unknown = set(names) - set(label_to_id)
if unknown:
    raise ValueError(f"未映射标签: {unknown}")
target = torch.tensor([label_to_id[name] for name in names], dtype=torch.long)
assert target.shape == (4,)
assert [id_to_label[index] for index in target.tolist()] == names
head = torch.nn.Linear(5, len(label_to_id))
logits = head(torch.randn(len(names), 5))
loss = torch.nn.functional.cross_entropy(logits, target)
loss.backward()
assert head.weight.grad is not None
print("encoded labels/loss:", target.tolist(), loss.item())
