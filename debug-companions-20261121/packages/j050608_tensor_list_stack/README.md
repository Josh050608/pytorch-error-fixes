# ValueError: only one element tensors can be converted to Python scalars：张量列表先检查形状，再 stack

问题背景：https://stackoverflow.com/questions/52074153/cannot-convert-list-to-array-valueerror-only-one-element-tensors-can-be-conver

模块 `j050608_tensor_list_stack`，分发包 `j050608-tensor-list-stack`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_tensor_list_stack`：比较stack和cat的维度结果，并检查stack后的数据与原张量完全相同。

每项形状与样本顺序保持不变；尺寸不同的图像先定义预处理规则，不强行reshape。

安装：下载 [wheel](../../wheels/j050608_tensor_list_stack-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_tensor_list_stack-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
