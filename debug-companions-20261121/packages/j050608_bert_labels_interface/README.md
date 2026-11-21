# forward() got an unexpected keyword argument 'labels'：先查实际 BERT 类与接口

问题背景：https://stackoverflow.com/questions/58454157/pytorch-bert-typeerror-forward-got-an-unexpected-keyword-argument-labels

模块 `j050608_bert_labels_interface`，分发包 `j050608-bert-labels-interface`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_bert_labels_interface`：用编码器加分类头展示显式labels参数、logits与可求导标量loss。

根据实际版本处理tuple或ModelOutput，确认分类头梯度和目标范围。

安装：下载 [wheel](../../wheels/j050608_bert_labels_interface-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_bert_labels_interface-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
