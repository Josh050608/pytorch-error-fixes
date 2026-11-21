# forward() missing 1 required positional argument: 'hidden'：GRU 可视化也要传真实状态

问题背景：https://stackoverflow.com/questions/55341072/typeerror-forward-missing-1-required-positional-argument-hidden

模块 `j050608_gru_call_signature`，分发包 `j050608-gru-call-signature`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_gru_call_signature`：用long token、Embedding和两层GRU构造匹配状态，检查输出图与梯度。

状态层数、方向、batch、设备和dtype依照真实模型，带梯度前向结果再交给可视化工具。

安装：下载 [wheel](../../wheels/j050608_gru_call_signature-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_gru_call_signature-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
