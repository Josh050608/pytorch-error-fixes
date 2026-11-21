# Expected more than 1 value per channel when training：先分清单样本推理、尾批和 BatchNorm 统计量

问题背景：https://discuss.pytorch.org/t/error-expected-more-than-1-value-per-channel-when-training/26274

模块 `j050608_batchnorm_mode_boundary`，分发包 `j050608-batchnorm-mode-boundary`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_batchnorm_mode_boundary`：对照单样本训练错误、尾批处理、正常训练梯度和使用运行统计量的单样本推理。

核对失败层输入、track_running_stats及train/eval语义；推理通过不能替代训练设计验证。

安装：下载 [wheel](../../wheels/j050608_batchnorm_mode_boundary-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_batchnorm_mode_boundary-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
