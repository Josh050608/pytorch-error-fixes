import os
from pathlib import Path
paths = os.environ.get("LD_LIBRARY_PATH", "").split(os.pathsep)
for item in paths:
    if item:
        print("library path:", item, "exists:", Path(item).is_dir(),
              "compat candidate:", "compat" in item.lower())
