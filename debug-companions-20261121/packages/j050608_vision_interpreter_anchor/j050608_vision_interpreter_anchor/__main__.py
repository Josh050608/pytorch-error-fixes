import sys
from importlib.metadata import distribution, PackageNotFoundError
print("python:", sys.executable)
for name in ("torch", "torchvision"):
    try:
        installed = distribution(name)
        print(name, installed.version, installed.locate_file(""))
    except PackageNotFoundError:
        print(name, "not installed here")
