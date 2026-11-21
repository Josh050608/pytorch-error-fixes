# Expected object of scalar type Float but got scalar type Double for argument #4 'mat1'：NumPy 输入与 Linear 权重怎样统一类型

问题背景：https://stackoverflow.com/questions/56741087/how-to-fix-runtimeerror-expected-object-of-scalar-type-float-but-got-scalar-typ

模块 `j050608_inputfloat_005`，分发包 `j050608-inputfloat-005`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

在输入进入第一层 Linear 前调用 `j050608_inputfloat_005.match_input_dtype(features, layer.weight)`，再用返回值前向。它按照参考权重的 dtype 和 device 转换浮点特征。

调用 `j050608_inputfloat_005.match_input_dtype` 后确认特征与权重精度相同，分类标签仍为正确的整数索引，再检查 loss 和梯度。

安装：下载 [wheel](../../wheels/j050608_inputfloat_005-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_inputfloat_005-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
