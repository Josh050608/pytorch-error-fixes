def validate_assignment(local_rank, visible_count, parameter_devices):
    if not 0 <= local_rank < visible_count:
        raise ValueError("本地 rank 超出可见设备范围")
    expected = f"cuda:{local_rank}"
    if set(parameter_devices) != {expected}:
        raise ValueError(f"模型设备与 rank 不一致，预期 {expected}")
    return expected
assert validate_assignment(1, 2, ["cuda:1", "cuda:1"]) == "cuda:1"
try:
    validate_assignment(1, 2, ["cuda:0"])
except ValueError as exc:
    print("configuration mismatch:", exc)
