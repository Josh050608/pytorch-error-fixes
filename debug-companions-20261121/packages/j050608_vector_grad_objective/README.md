# grad can be implicitly created only for scalar outputs：修复 stack 后还要选择求导目标

问题背景：https://stackoverflow.com/questions/52317407/pytorch-autograd-grad-can-be-implicitly-created-only-for-scalar-outputs

模块 `j050608_vector_grad_objective`，分发包 `j050608-vector-grad-objective`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_vector_grad_objective`：在平方函数上对照三种目标并用解析梯度逐项核验。

保留原计算图，不用重新包装Tensor断图，选择的求导目标与任务数学定义一致。

安装：下载 [wheel](../../wheels/j050608_vector_grad_objective-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_vector_grad_objective-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
