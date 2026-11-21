import sys
from importlib.metadata import distribution, PackageNotFoundError
print("interpreter:", sys.executable)
for name in ("torch", "torchvision"):
    try:
        package = distribution(name)
        print(name, package.version, package.locate_file(""))
        print("requirements:", package.requires)
    except PackageNotFoundError:
        print(name, "not installed in this interpreter")
