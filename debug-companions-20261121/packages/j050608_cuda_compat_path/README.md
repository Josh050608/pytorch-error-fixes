# cudaGetDeviceCount Error 804：检查 forward compatibility 库是否适用于当前 GPU

问题背景：https://discuss.pytorch.org/t/runtimeerror-unexpected-error-from-cudagetdevicecount/139977

模块 `j050608_cuda_compat_path`，分发包 `j050608-cuda-compat-path`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_cuda_compat_path`：只读列出LD_LIBRARY_PATH中存在的目录及compat候选，不删除或替换动态库。

在独立进程完成路径对照、设备枚举与小分配后，再判定兼容库分支。

安装：下载 [wheel](../../wheels/j050608_cuda_compat_path-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_cuda_compat_path-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
