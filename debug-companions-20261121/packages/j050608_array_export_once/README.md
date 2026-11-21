# 'numpy.ndarray' object has no attribute 'numpy'：保存时已经转换，绘图时直接转轴

问题背景：https://discuss.pytorch.org/t/attributeerror-numpy-ndarray-object-has-no-attribute-numpy/42062

模块 `j050608_array_export_once`，分发包 `j050608-array-export-once`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_array_export_once`：对照保存数组与保存CPU Tensor两条一致的显示路径，核对类型和像素值。

容器中的类型约定统一，转换只发生一次；显示通过不替代其他处理流程的正确性验证。

安装：下载 [wheel](../../wheels/j050608_array_export_once-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_array_export_once-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
