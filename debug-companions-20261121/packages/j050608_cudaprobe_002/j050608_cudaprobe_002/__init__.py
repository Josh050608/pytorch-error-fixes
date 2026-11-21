import sys
import torch

def inspect_cuda_runtime():
    """Report build/runtime facts. Does not change packages, drivers, or device choice."""
    build = torch.version.cuda
    available = torch.cuda.is_available()
    status = "cpu_build" if build is None else ("cuda_available" if available else "cuda_build_device_unavailable")
    return {"executable": sys.executable, "torch_version": torch.__version__,
            "cuda_build": build, "cuda_available": available, "status": status}
