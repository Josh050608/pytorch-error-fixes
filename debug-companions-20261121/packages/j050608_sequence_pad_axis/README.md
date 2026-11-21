# Sizes of tensors must match except in dimension 2：把 [71,32,1] 补到 [100,32,1] 应沿 dim=0

问题背景：https://stackoverflow.com/questions/53512281/concatenate-two-tensors-in-pytorch

模块 `j050608_sequence_pad_axis`，分发包 `j050608-sequence-pad-axis`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_sequence_pad_axis`：封装第0维补齐，拒绝隐式截断，验证原值、补零区、梯度和有效长度。

保留样本顺序并向下游传递lengths或mask；布局不同则调整真正的时间轴。

安装：下载 [wheel](../../wheels/j050608_sequence_pad_axis-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_sequence_pad_axis-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
