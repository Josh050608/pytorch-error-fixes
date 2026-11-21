# CUDA_HOME environment variable is not set：能运行 CUDA 不代表能编译 CUDA 扩展

问题背景：https://stackoverflow.com/questions/52731782/get-cuda-home-environment-path-pytorch

模块 `j050608_cuda_toolkit_root`，分发包 `j050608-cuda-toolkit-root`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_cuda_toolkit_root`：检查当前进程中的根目录、nvcc文件及include目录，不将bin路径或多个路径拼成根目录。

在导入构建模块之前设置环境并重启相关进程，最终验证实际扩展构建和调用。

安装：下载 [wheel](../../wheels/j050608_cuda_toolkit_root-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_cuda_toolkit_root-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
