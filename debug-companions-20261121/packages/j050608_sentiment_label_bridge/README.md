# ValueError: too many dimensions 'str'：BERT 情感标签先映射为整数类别

问题背景：https://stackoverflow.com/questions/65804689/with-bert-text-classification-valueerror-too-many-dimensions-str-error-occur

模块 `j050608_sentiment_label_bridge`，分发包 `j050608-sentiment-label-bridge`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_sentiment_label_bridge`：建立显式类别表、往返解码检查和三类损失反向，保留原标签顺序。

抽查文本与标签配对，统一训练验证类别表，拒绝未定义字符串或缺失标签。

安装：下载 [wheel](../../wheels/j050608_sentiment_label_bridge-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_sentiment_label_bridge-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
