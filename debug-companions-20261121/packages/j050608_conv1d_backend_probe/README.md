# cuDNN error: CUDNN_STATUS_NOT_INITIALIZED：Docker 中先跑原题的最小 Conv1d

问题背景：https://stackoverflow.com/questions/66588715/runtimeerror-cudnn-error-cudnn-status-not-initialized-using-pytorch

模块 `j050608_conv1d_backend_probe`，分发包 `j050608-conv1d-backend-probe`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_conv1d_backend_probe`：用原题通道关系建立CPU前向反向对照，核对输出长度与梯度。

把同一输入迁至目标GPU核对首错和实际库来源，再恢复真实负载。

安装：下载 [wheel](../../wheels/j050608_conv1d_backend_probe-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_conv1d_backend_probe-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
