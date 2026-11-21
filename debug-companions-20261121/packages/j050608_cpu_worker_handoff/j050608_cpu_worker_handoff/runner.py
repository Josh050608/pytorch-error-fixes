import multiprocessing as mp
def transform_number(value):
    return value * value

def main():
    context = mp.get_context("spawn")
    with context.Pool(2) as pool:
        result = pool.map(transform_number, [1, 2, 3])
    assert result == [1, 4, 9]
    print("CPU workers:", result)
