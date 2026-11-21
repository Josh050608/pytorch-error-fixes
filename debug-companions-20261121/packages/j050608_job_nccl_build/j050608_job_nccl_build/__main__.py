import os
import sys
import torch
import torch.distributed as dist
print("job/local rank:", os.environ.get("SLURM_JOB_ID"), os.environ.get("LOCAL_RANK"))
print("python/build:", sys.executable, torch.__version__, torch.version.cuda)
print("NCCL built:", dist.is_nccl_available())
print("visible/count:", os.environ.get("CUDA_VISIBLE_DEVICES"), torch.cuda.device_count())
if torch.cuda.is_available():
    test = torch.ones(1, device="cuda:0")
    torch.cuda.synchronize()
    print("allocation:", test.device)
