# unsupported format string passed to torch.FloatTensor.__format__：整张量设打印精度，单值用 item

问题背景：https://stackoverflow.com/questions/47483733/print-exact-value-of-pytorch-tensor-floating-point-precision

模块 `j050608_tensor_format_route`，分发包 `j050608-tensor-format-route`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_tensor_format_route`：对已初始化矩阵逐行格式化，并比较float32提升与直接float64构造的数值。

保留原值含义，单元素才使用item，调试结束恢复项目打印设置。

安装：下载 [wheel](../../wheels/j050608_tensor_format_route-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_tensor_format_route-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
