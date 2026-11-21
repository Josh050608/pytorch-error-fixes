import torch

class FrozenLabelEncoder:
    """Explicit frozen string class vocabulary shared by train/validation/inference."""
    def __init__(self, classes):
        self.classes = tuple(classes)
        if not self.classes or not all(isinstance(x,str) for x in self.classes) or len(set(self.classes)) != len(self.classes):
            raise ValueError("classes must be distinct strings in a fixed order")
        self.mapping = {name:i for i,name in enumerate(self.classes)}
    def encode(self, labels):
        values = list(labels)
        if any(x not in self.mapping for x in values):
            raise ValueError("unknown class label")
        return torch.tensor([self.mapping[x] for x in values],dtype=torch.long)
    def decode(self, indices):
        values = indices.tolist() if isinstance(indices,torch.Tensor) else list(indices)
        if any(type(i) is not int or i < 0 or i >= len(self.classes) for i in values):
            raise ValueError("invalid class index")
        return [self.classes[i] for i in values]
