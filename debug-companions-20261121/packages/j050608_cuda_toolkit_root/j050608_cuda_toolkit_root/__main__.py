import os
from pathlib import Path
root_text = os.environ.get("CUDA_HOME")
if root_text:
    root = Path(root_text)
    executable = root / "bin" / ("nvcc.exe" if os.name == "nt" else "nvcc")
    print("root:", root.resolve())
    print("nvcc exists:", executable.is_file())
    print("include exists:", (root / "include").is_dir())
else:
    print("CUDA_HOME is not set in this process")
