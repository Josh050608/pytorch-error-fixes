# dimension out of range [-1, 0], but got 1：UNet 的 CrossEntropyLoss 不要把类别维压平

问题背景：https://stackoverflow.com/questions/48377214/runtimeerror-dimension-out-of-range-expected-to-be-in-range-of-1-0-but-go

模块 `j050608_segmentation_axis_keep`，分发包 `j050608-segmentation-axis-keep`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_segmentation_axis_keep`：用两通道分割头、NCHW输出和NHW整数目标演示交叉熵及反向传播。

预测类别图与掩码空间尺寸相同，目标编码正确；单通道BCE方案需另外配套设计。

安装：下载 [wheel](../../wheels/j050608_segmentation_axis_keep-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_segmentation_axis_keep-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
