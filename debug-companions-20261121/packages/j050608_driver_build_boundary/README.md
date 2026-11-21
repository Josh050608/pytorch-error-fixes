# The NVIDIA driver on your system is too old：分清驱动支持版本、torch 构建和 nvcc

问题背景：https://stackoverflow.com/questions/64089854/pytorch-detection-of-cuda

模块 `j050608_driver_build_boundary`，分发包 `j050608-driver-build-boundary`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_driver_build_boundary`：在驱动与构建兼容性核对后执行小型CUDA矩阵计算和同步。

按目标历史构建的官方要求选择驱动或包组合，容器运行库不能替宿主机升级驱动。

安装：下载 [wheel](../../wheels/j050608_driver_build_boundary-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_driver_build_boundary-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
