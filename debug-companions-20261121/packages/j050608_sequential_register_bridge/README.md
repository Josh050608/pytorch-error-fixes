# 'Sequential' object has no attribute 'add'：使用构造参数或 add_module

问题背景：https://stackoverflow.com/questions/46141690/how-do-i-write-a-pytorch-sequential-model

模块 `j050608_sequential_register_bridge`，分发包 `j050608-sequential-register-bridge`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_sequential_register_bridge`：构建原题3→4→1顺序网络，检查参数名、损失、梯度和一次更新。

输入输出shape与所有应训练层的参数都可见，复杂分支另写forward。

安装：下载 [wheel](../../wheels/j050608_sequential_register_bridge-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_sequential_register_bridge-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
