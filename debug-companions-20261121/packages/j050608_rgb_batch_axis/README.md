# expected input[3,1,224,224] to have 3 channels：原帖把 batch 维加在了错误位置

问题背景：https://discuss.pytorch.org/t/runtimeerror-given-groups-1-weight-of-size-64-3-7-7-expected-input-3-1-224-224-to-have-3-channels-but-got-1-channels-instead/30153

模块 `j050608_rgb_batch_axis`，分发包 `j050608-rgb-batch-axis`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_rgb_batch_axis`：对比错误与正确加维位置，并验证三通道卷积前向反向。

实际输入为1×3×H×W且颜色未变；真实灰度图需要另行选择预处理方案。

安装：下载 [wheel](../../wheels/j050608_rgb_batch_axis-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_rgb_batch_axis-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
