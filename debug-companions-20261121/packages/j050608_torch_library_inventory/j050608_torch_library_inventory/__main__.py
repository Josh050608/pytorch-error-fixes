import importlib.util
from pathlib import Path
spec = importlib.util.find_spec("torch")
print("origin:", None if spec is None else spec.origin)
locations = [] if spec is None else list(spec.submodule_search_locations or [])
for location in locations:
    library = Path(location) / "lib" / "libtorch_python.so"
    print("expected library:", library)
    print("exists:", library.is_file())
