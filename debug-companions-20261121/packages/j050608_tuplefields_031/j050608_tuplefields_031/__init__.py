from torch.utils.data import default_collate

class TupleFieldCollator:
    """Collate fixed-order tuple/list samples into explicit named fields."""
    def __init__(self, fields):
        self.fields = tuple(fields)
        if not self.fields or not all(isinstance(k,str) for k in self.fields) or len(set(self.fields)) != len(self.fields):
            raise ValueError("expected nonempty distinct field names")
    def __call__(self, rows):
        if not rows or any(not isinstance(r,(tuple,list)) or len(r) != len(self.fields) for r in rows):
            raise ValueError("sample structure does not match fields")
        return {key: default_collate([row[i] for row in rows]) for i,key in enumerate(self.fields)}
