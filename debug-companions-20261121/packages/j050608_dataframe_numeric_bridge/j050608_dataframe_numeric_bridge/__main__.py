import numpy as np
import pandas as pd
import torch
frame = pd.DataFrame({"id": [101, 102], "width": [2., 3.],
                      "height": [5., 7.], "label": [0, 1]})
feature_columns = ["height", "width"]
array = frame[feature_columns].to_numpy(dtype=np.float32)
if not np.isfinite(array).all():
    raise ValueError("特征含缺失或非有限值，应按数据规则处理")
features = torch.from_numpy(np.ascontiguousarray(array))
labels = torch.tensor(frame["label"].to_numpy(), dtype=torch.long)
assert features.shape == (2, 2)
assert features[0].tolist() == [5.0, 2.0]
assert labels.tolist() == [0, 1]
print("column order/tensor:", feature_columns, features)
