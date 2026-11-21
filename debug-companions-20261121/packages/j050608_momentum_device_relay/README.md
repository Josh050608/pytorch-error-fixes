# Expected all tensors to be on the same device, cuda:0 and cpu：恢复训练时检查 SGD 动量

问题背景：https://stackoverflow.com/questions/66091226/runtimeerror-expected-all-tensors-to-be-on-the-same-device-but-found-at-least

模块 `j050608_momentum_device_relay`，分发包 `j050608-momentum-device-relay`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_momentum_device_relay`：通过内存checkpoint演示重建模型与优化器、恢复动量并执行一次更新；CPU例子不冒充GPU冲突复现。

在原设备上确认动量与参数同设备、梯度有限、权重确实更新，保留断点续训的状态语义。

安装：下载 [wheel](../../wheels/j050608_momentum_device_relay-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_momentum_device_relay-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
