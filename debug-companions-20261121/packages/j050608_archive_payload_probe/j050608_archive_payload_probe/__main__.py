import io
import zipfile
import torch
buffer = io.BytesIO()
torch.save({"features": torch.arange(6).reshape(2, 3)}, buffer)
buffer.seek(0)
with zipfile.ZipFile(buffer) as archive:
    names = archive.namelist()
    payload_names = [name for name in names if name.endswith("/data.pkl") or name == "data.pkl"]
    assert len(payload_names) == 1
    assert archive.testzip() is None
    print("data record:", payload_names)
    print("record count:", len(names))
