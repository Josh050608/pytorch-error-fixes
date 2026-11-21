import sys
import os
import importlib.util
spec = importlib.util.find_spec("torch")
print("cwd:", os.getcwd())
print("python:", sys.executable)
print("spec:", spec)
print("origin:", None if spec is None else spec.origin)
print("package paths:", None if spec is None else spec.submodule_search_locations)
