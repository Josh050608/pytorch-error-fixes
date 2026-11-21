# element 0 of tensors does not require grad：机器人动作后的观测损失不能自动反传

问题背景：https://stackoverflow.com/questions/61808965/pytorch-runtimeerror-element-0-of-tensors-does-not-require-grad-and-does-not-ha

模块 `j050608_observation_grad_boundary`，分发包 `j050608-observation-grad-boundary`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_observation_grad_boundary`：对照断开的观测损失与合成监督动作损失，检查策略参数是否真正获得梯度。

先选择监督、可微仿真或适当的强化学习目标，在无硬件动作的测试中确认参数更新链路。

安装：下载 [wheel](../../wheels/j050608_observation_grad_boundary-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_observation_grad_boundary-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
