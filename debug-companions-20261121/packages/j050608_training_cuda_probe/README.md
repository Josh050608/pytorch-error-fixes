# RuntimeError: No CUDA GPUs are available：在训练进程里核对可见性，不要在 Python 中运行 nvcc

问题背景：https://stackoverflow.com/questions/67613855/runtimeerror-no-cuda-gpus-are-available

模块 `j050608_training_cuda_probe`，分发包 `j050608-training-cuda-probe`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_training_cuda_probe`：在当前进程核对可用性、设备数量、分配和同步计算，不静默切换执行设备。

基础检查后再恢复极小真实模型批次，nvcc在终端运行且不等同运行库可用性。

安装：下载 [wheel](../../wheels/j050608_training_cuda_probe-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_training_cuda_probe-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
