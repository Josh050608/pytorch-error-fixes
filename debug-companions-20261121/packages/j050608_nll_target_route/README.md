# RuntimeError: expected scalar type Long but found Float：NLLLoss 要改 labels，不要把 images 转 long

问题背景：https://stackoverflow.com/questions/60440292/runtimeerror-expected-scalar-type-long-but-found-float

模块 `j050608_nll_target_route`，分发包 `j050608-nll-target-route`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_nll_target_route`：将图片与整数标签放在同一TensorDataset中，演示正确配对的分类训练批次。

真实标签确为整数类别，图像dtype与权重一致，正常批次和尾批的样本标签保持对应。

安装：下载 [wheel](../../wheels/j050608_nll_target_route-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_nll_target_route-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
