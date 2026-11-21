# RuntimeError: expected scalar type Float but found Byte：表格读出的图像先转浮点

问题背景：https://stackoverflow.com/questions/64635630/pytorch-runtimeerror-expected-scalar-type-float-but-found-byte

模块 `j050608_byte_feature_bridge`，分发包 `j050608-byte-feature-bridge`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_byte_feature_bridge`：对uint8像素展平、浮点化及按255缩放，再用long标签计算NLLLoss。

核对CSV列、真实特征数和像素范围，不因类型修好而忽略丢列或错误预处理。

安装：下载 [wheel](../../wheels/j050608_byte_feature_bridge-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_byte_feature_bridge-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
