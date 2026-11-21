from collections import OrderedDict
from copy import deepcopy
from torch.nn.modules.utils import consume_prefix_in_state_dict_if_present

def align_state_keys(state, model):
    """Validate a tensor-only state dict; strip at most one uniform wrapper prefix."""
    target = model.state_dict()
    if not state or not all(isinstance(k, str) for k in state):
        raise ValueError("expected a nonempty parameter mapping")
    adjusted = OrderedDict(state)
    if hasattr(state, "_metadata"):
        adjusted._metadata = deepcopy(state._metadata)
    if set(adjusted) != set(target):
        if not all(k.startswith("module.") for k in adjusted):
            raise ValueError("not a uniform outer module. prefix; inspect the model/checkpoint")
        consume_prefix_in_state_dict_if_present(adjusted, "module.")
    if set(adjusted) != set(target):
        raise ValueError("state keys still differ after a single prefix removal")
    for key, expected in target.items():
        value = adjusted[key]
        if not hasattr(value, "shape") or not hasattr(expected, "shape"):
            raise ValueError("this helper supports tensor-only state dictionaries")
        if value.shape != expected.shape:
            raise ValueError("shape mismatch for " + key)
        if value.dtype != expected.dtype:
            raise ValueError("dtype mismatch for " + key)
    return adjusted
