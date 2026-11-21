import os
import torch
import torch.distributed as dist
local_rank = int(os.environ["LOCAL_RANK"])
torch.cuda.set_device(local_rank)
dist.init_process_group("nccl")
try:
    rank = dist.get_rank()
    world_size = dist.get_world_size()
    value = torch.tensor([rank + 1.0], device=f"cuda:{local_rank}")
    dist.all_reduce(value, op=dist.ReduceOp.SUM)
    torch.cuda.synchronize()
    expected = world_size * (world_size + 1) / 2
    assert value.item() == expected
    print("rank/device/sum:", rank, local_rank, value.item())
finally:
    dist.destroy_process_group()
