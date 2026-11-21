import sys
import importlib.util
spec = importlib.util.find_spec("torch")
print("kernel executable:", sys.executable)
print("origin:", None if spec is None else spec.origin)
print("package locations:", None if spec is None else spec.submodule_search_locations)
