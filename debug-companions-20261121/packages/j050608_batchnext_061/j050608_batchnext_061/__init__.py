def next_batch(iterator):
    """Read one batch with Python's iterator protocol; preserve StopIteration."""
    return next(iterator)
