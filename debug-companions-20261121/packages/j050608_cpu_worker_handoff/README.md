# Cannot re-initialize CUDA in forked subprocess：先把图像预处理留在 CPU worker

问题背景：https://stackoverflow.com/questions/48822463/how-to-use-pytorch-multiprocessing

模块 `j050608_cpu_worker_handoff`，分发包 `j050608-cpu-worker-handoff`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_cpu_worker_handoff`：用模块顶层函数和main保护演示可导入的spawn CPU工作池。

先确认worker正常退出和数据正确，再验证主进程GPU前向；CPU例子不宣称验证CUDA多进程。

安装：下载 [wheel](../../wheels/j050608_cpu_worker_handoff-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_cpu_worker_handoff-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
