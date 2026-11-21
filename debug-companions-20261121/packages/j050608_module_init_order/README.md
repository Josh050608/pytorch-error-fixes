# cannot assign module before Module.__init__() call：先初始化父类再挂载子层

问题背景：https://stackoverflow.com/questions/43080583/attributeerror-cannot-assign-module-before-module-init-call

模块 `j050608_module_init_order`，分发包 `j050608-module-init-order`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_module_init_order`：构建Embedding加分类头的子类，检查named_parameters、梯度和优化器更新。

所有自定义子层遵循同样初始化顺序，优化器持有当前模型的实际参数。

安装：下载 [wheel](../../wheels/j050608_module_init_order-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_module_init_order-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
