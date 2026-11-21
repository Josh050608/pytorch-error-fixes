# TypeError: vars() argument must have dict attribute：Trainer 需要与 forward 对齐的批次字典

问题背景：https://stackoverflow.com/questions/65279115/how-to-use-collate-fn-with-dataloaders

模块 `j050608_tuplefields_031`，分发包 `j050608-tuplefields-031`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

用 `j050608_tuplefields_031.TupleFieldCollator(field_names)` 创建 collator，并通过 Trainer 的 data_collator 参数传入。field_names 按样本 tuple 的真实位置填写，必须与模型 forward 参数一致。

先检查 `j050608_tuplefields_031.TupleFieldCollator` 对单样本和一批样本的输出键与 shape，再执行 model(**batch) 和标量 loss，确认 Trainer 真正使用了这个 collator。

安装：下载 [wheel](../../wheels/j050608_tuplefields_031-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_tuplefields_031-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
