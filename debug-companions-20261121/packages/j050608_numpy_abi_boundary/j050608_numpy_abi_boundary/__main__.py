import numpy as np
import torch
spect = np.arange(24, dtype=np.float32).reshape(4, 6)
shared = torch.from_numpy(spect)
assert shared.dtype == torch.float32
spect_tensor = shared.double()
assert spect_tensor.dtype == torch.float64
assert spect_tensor.shape == (4, 6)
assert np.allclose(spect_tensor.numpy(), spect)
print("bridge shape/dtypes:", spect_tensor.shape, shared.dtype, spect_tensor.dtype)
