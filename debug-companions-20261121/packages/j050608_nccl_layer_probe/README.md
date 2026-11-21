# ncclSystemError: System call failed：A100 环境先区分架构支持和 InfiniBand 资源错误

问题背景：https://stackoverflow.com/questions/66992585/how-does-one-use-pytorch-cuda-with-an-a100-gpu

模块 `j050608_nccl_layer_probe`，分发包 `j050608-nccl-layer-probe`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

在已配置 NCCL 和 CUDA 的环境，用 torchrun --standalone --nproc_per_node=1 -m j050608_nccl_layer_probe 验证最小通信；多卡环境按实际 GPU 数扩展。 提供由torchrun启动的最小all_reduce，检查各rank参与及求和结果并清理进程组。

单卡、单机多卡和多机分别验收，按首条WARN检查IB或共享内存，不由本地脚本推断集群根因。

安装：下载 [wheel](../../wheels/j050608_nccl_layer_probe-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_nccl_layer_probe-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
