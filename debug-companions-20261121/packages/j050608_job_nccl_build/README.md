# Distributed package doesn't have NCCL built in：SLURM 作业先确认没有装成 CPU 版

问题背景：https://discuss.pytorch.org/t/runtimeerror-distributed-package-doesnt-have-nccl-built-in/176744

模块 `j050608_job_nccl_build`，分发包 `j050608-job-nccl-build`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_job_nccl_build`：记录作业信息、torch构建、NCCL支持及设备可见性，并仅在可用时做小分配。

构建通过后再运行两进程collective和小训练，登录节点的检查不能代替作业环境。

安装：下载 [wheel](../../wheels/j050608_job_nccl_build-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_job_nccl_build-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
