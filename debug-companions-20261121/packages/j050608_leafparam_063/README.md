# ValueError: can’t optimize a non-leaf Tensor：直接在目标设备创建待优化张量

问题背景：https://discuss.pytorch.org/t/valueerror-cant-optimize-a-non-leaf-tensor/21751

模块 `j050608_leafparam_063`，分发包 `j050608-leafparam-063`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

在创建优化器前调用 `j050608_leafparam_063.make_leaf_variable(value, device=target_device, dtype=target_dtype)`，把返回变量交给优化器，并在后续前向中实际使用它。

检查 `j050608_leafparam_063.make_leaf_variable` 返回值 is_leaf 和 requires_grad 均为 True，优化一步后该变量变化，原输入数据和上游梯度不被误认为仍相连。

安装：下载 [wheel](../../wheels/j050608_leafparam_063-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_leafparam_063-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
