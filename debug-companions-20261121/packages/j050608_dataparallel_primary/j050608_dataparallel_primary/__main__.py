def check_primary(device_ids, parameter_devices, buffer_devices):
    if not device_ids:
        raise ValueError("没有指定多卡设备")
    primary = f"cuda:{device_ids[0]}"
    actual = set(parameter_devices) | set(buffer_devices)
    if actual - {primary}:
        raise ValueError(f"基础模型应先放到 {primary}，实际为 {sorted(actual)}")
    return primary
assert check_primary([2, 0, 1, 3], ["cuda:2"], ["cuda:2"]) == "cuda:2"
try:
    check_primary([0, 1, 2, 3], ["cuda:2"], [])
except ValueError as exc:
    print("primary mismatch:", exc)
