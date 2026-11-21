# RuntimeError: 1D tensors expected, but got 2D and 2D tensors：矩阵乘法用 @ 或 matmul

问题背景：https://stackoverflow.com/questions/44524901/how-to-multiply-matrices-in-pytorch

模块 `j050608_matrixdot_024`，分发包 `j050608-matrixdot-024`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

将二维矩阵的 `torch.dot(a,b)` 调用替换为 `j050608_matrixdot_024.matrix_product(a,b)`。该接口检查两个输入的内维、dtype 和 device，再执行矩阵乘法。

用可手算的矩阵比较 `j050608_matrixdot_024.matrix_product` 的 shape 和数值，再确认真实计算图仍能反传。

安装：下载 [wheel](../../wheels/j050608_matrixdot_024-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_matrixdot_024-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
