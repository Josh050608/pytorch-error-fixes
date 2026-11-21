import sys
import importlib.util
from importlib import metadata

def inspect_python_env():
    """Collect import resolution without importing torch or installing anything."""
    try:
        spec = importlib.util.find_spec("torch")
        origin = None if spec is None else spec.origin
        import_error = None
    except (ImportError, ValueError, AttributeError) as exc:
        origin = None
        import_error = type(exc).__name__ + ": " + str(exc)
    try:
        version = metadata.version("torch")
    except metadata.PackageNotFoundError:
        version = None
    return {"executable": sys.executable, "torch_origin": origin,
            "installed_distribution_version": version, "resolution_error": import_error,
            "sys_path": list(sys.path)}
