# AssertionError: Torch not compiled with CUDA enabled：先确认装入的是 CPU 还是 CUDA 构建

问题背景：https://stackoverflow.com/questions/57814535/assertionerror-torch-not-compiled-with-cuda-enabled-in-spite-upgrading-to-cud

模块 `j050608_cudaprobe_002`，分发包 `j050608-cudaprobe-002`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

从实际失败的 Python 入口运行 `j050608_cudaprobe_002.inspect_cuda_runtime()`，先查看 cuda_build 和 status。若属于 CPU 构建，应选择与系统匹配的 CUDA 版 PyTorch；若构建支持但设备不可用，再检查驱动和设备可见性。

依据 `j050608_cudaprobe_002.inspect_cuda_runtime` 的结果完成环境修复后，从同一入口执行小张量 GPU 运算，再运行项目。不要仅凭系统 nvcc 输出判断当前 Python 包的能力。

安装：下载 [wheel](../../wheels/j050608_cudaprobe_002-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_cudaprobe_002-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
