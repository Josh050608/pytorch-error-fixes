import sys
from importlib.metadata import distribution, PackageNotFoundError
print("python:", sys.executable)
for name in ("torch", "torchtext"):
    try:
        package = distribution(name)
        print("distribution:", name, package.version, package.locate_file(""))
        print("declared requirements:", package.requires)
    except PackageNotFoundError:
        print(name, "missing")
