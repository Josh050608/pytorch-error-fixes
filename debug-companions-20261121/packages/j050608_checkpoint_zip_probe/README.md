# PytorchStreamReader failed finding central directory：AlexNet 预训练权重先查缓存文件

问题背景：https://stackoverflow.com/questions/71617570/pytorchstreamreader-failed-reading-zip-archive-failed-finding-central-directory

模块 `j050608_checkpoint_zip_probe`，分发包 `j050608-checkpoint-zip-probe`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_checkpoint_zip_probe`：在内存中构造完整与截断ZIP，展示中央目录缺失的区别，不读取未知pickle或覆盖真实权重。

保留损坏文件证据，核对重新获取的权重来源与完整性，再验证模型构造和小批次前向。

安装：下载 [wheel](../../wheels/j050608_checkpoint_zip_probe-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_checkpoint_zip_probe-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
