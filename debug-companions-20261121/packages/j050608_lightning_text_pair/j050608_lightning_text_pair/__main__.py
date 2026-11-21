from importlib.metadata import distribution, PackageNotFoundError
for name in ("torch", "torchtext", "pytorch-lightning"):
    try:
        package = distribution(name)
        print("package:", name, package.version, package.locate_file(""))
        print("requirements:", package.requires)
    except PackageNotFoundError:
        print(name, "not installed")
