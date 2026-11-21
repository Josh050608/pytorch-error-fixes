# CUDA error: an illegal memory access was encountered：LSTM 分配 hidden 的行可能只是后续报错点

问题背景：https://stackoverflow.com/questions/68106457/pytorch-cuda-error-an-illegal-memory-access-was-encountered

模块 `j050608_lstm_state_origin`，分发包 `j050608-lstm-state-origin`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_lstm_state_origin`：让LSTM状态从输入派生设备和dtype，用CPU合成例子验证训练与推理布局。

真实失败批次和目标运行时长需在原GPU复验，短例子通过仅说明状态接口可行。

安装：下载 [wheel](../../wheels/j050608_lstm_state_origin-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_lstm_state_origin-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
