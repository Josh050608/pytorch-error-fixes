# multi-target not supported：CrossEntropyLoss 的 one-hot 标签先还原成类别索引

问题背景：https://stackoverflow.com/questions/57325844/pytorch-multi-target-not-supported-error-message

模块 `j050608_classindex_070`，分发包 `j050608-classindex-070`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

在损失计算前执行 `j050608_classindex_070.onehot_to_index(one_hot)`，只有每行恰好一个 1 且其余为 0 时才返回 long 类型的 [N] 索引。

用 `j050608_classindex_070.onehot_to_index` 后检查类别编号、样本数和损失反传；将一个多标签样本作为反例，必须得到明确错误。

安装：下载 [wheel](../../wheels/j050608_classindex_070-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_classindex_070-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
