# cuDNN error: CUDNN_STATUS_INTERNAL_ERROR：长时间 DQN/LSTM 训练先保留失败前证据

问题背景：https://stackoverflow.com/questions/62067849/pytorch-model-training-runtimeerror-cudnn-error-cudnn-status-internal-error

模块 `j050608_replay_state_boundary`，分发包 `j050608-replay-state-boundary`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_replay_state_boundary`：演示将回放状态和动作保存为独立CPU数据，再从该状态走一条可求导训练路径。

分别验证接口、失败批次回放和目标时长稳定性；短CPU例子不能证明小时级GPU故障消失。

安装：下载 [wheel](../../wheels/j050608_replay_state_boundary-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_replay_state_boundary-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
