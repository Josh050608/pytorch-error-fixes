# NCCL 2.7.8 unhandled cuda error：从 DDP 初始化广播前检查每个 rank 的设备

问题背景：https://stackoverflow.com/questions/66807131/how-to-solve-the-famous-unhandled-cuda-error-nccl-version-2-7-8-error

模块 `j050608_ddp_rank_binding`，分发包 `j050608-ddp-rank-binding`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_ddp_rank_binding`：用纯Python约束检查local_rank范围以及模型参数设备，不在本地冒充通信测试。

在目标环境依次通过单卡、collective、DDP初始化和训练一步，所有rank分别记录。

安装：下载 [wheel](../../wheels/j050608_ddp_rank_binding-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_ddp_rank_binding-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
