# Expected scalar type Long for argument #2 'target'：单输出二分类别只改标签类型

问题背景：https://discuss.pytorch.org/t/runtimeerror-expected-object-of-scalar-type-long-but-got-scalar-type-float-when-using-crossentropyloss/30542

模块 `j050608_binary_head_choice`，分发包 `j050608-binary-head-choice`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_binary_head_choice`：并列展示单logit加BCEWithLogitsLoss、双logits加CrossEntropyLoss，并核对预测shape。

输出、目标、损失和预测阈值使用同一套定义，避免N×1与N目标比较时错误广播。

安装：下载 [wheel](../../wheels/j050608_binary_head_choice-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_binary_head_choice-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
