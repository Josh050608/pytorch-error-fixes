import importlib.util
from importlib.metadata import version, PackageNotFoundError
spec = importlib.util.find_spec("tensorboard")
print("resolved origin:", None if spec is None else spec.origin)
print("is package:", spec is not None and spec.submodule_search_locations is not None)
try:
    print("installed distribution:", version("tensorboard"))
except PackageNotFoundError:
    print("TensorBoard distribution is not installed here")
