# RuntimeError: CUDA error: invalid device ordinal：单卡机器的 gpu_id 从 0 开始

问题背景：https://stackoverflow.com/questions/64334033/how-to-solve-runtimeerror-cuda-error-invalid-device-ordinal

模块 `j050608_visible_gpu_index`，分发包 `j050608-visible-gpu-index`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_visible_gpu_index`：对可见数量与请求下标做边界检查，演示单卡合法与越界情况。

从失败进程确认设备映射后再迁移模型，CPU分支按所用库的真实接口配置。

安装：下载 [wheel](../../wheels/j050608_visible_gpu_index-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_visible_gpu_index-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
