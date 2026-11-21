import numpy as np
import torch
image = torch.arange(3 * 4 * 5, dtype=torch.float32).reshape(3, 4, 5) / 60
saved_array = image.detach().cpu().numpy()
shown_a = saved_array.transpose(1, 2, 0)
saved_tensor = image.detach().cpu()
shown_b = saved_tensor.numpy().transpose(1, 2, 0)
assert isinstance(saved_array, np.ndarray)
assert isinstance(saved_tensor, torch.Tensor)
assert shown_a.shape == (4, 5, 3)
assert np.array_equal(shown_a, shown_b)
print("saved types/display shape:", type(saved_array).__name__,
      type(saved_tensor).__name__, shown_a.shape)
