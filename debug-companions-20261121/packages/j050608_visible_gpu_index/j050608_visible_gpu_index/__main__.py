def validate_gpu_id(gpu_id, visible_count):
    if not 0 <= gpu_id < visible_count:
        raise ValueError(f"gpu_id={gpu_id}, 可见数量={visible_count}, 合法范围为0到{visible_count-1}")
    return gpu_id
assert validate_gpu_id(0, 1) == 0
for count, index in ((1, 1), (0, 0)):
    try:
        validate_gpu_id(index, count)
    except ValueError as exc:
        print("invalid configuration:", exc)
