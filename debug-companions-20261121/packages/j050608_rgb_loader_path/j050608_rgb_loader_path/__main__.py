from PIL import Image
import numpy as np
for mode in ("L", "RGB", "RGBA"):
    source = Image.new(mode, (5, 4))
    converted = source.convert("RGB")
    array = np.asarray(converted)
    assert converted.mode == "RGB"
    assert array.shape == (4, 5, 3)
    chw = array.transpose(2, 0, 1)
    assert chw.shape == (3, 4, 5)
    print("mode/shape:", mode, converted.mode, chw.shape)
