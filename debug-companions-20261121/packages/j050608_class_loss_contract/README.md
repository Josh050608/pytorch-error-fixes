# The size of tensor a (133) must match tensor b (10)：分类任务换 MSELoss 后先查标签含义

问题背景：https://stackoverflow.com/questions/56783182/runtimeerror-the-size-of-tensor-a-133-must-match-the-size-of-tensor-b-10-at

模块 `j050608_class_loss_contract`，分发包 `j050608-class-loss-contract`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_class_loss_contract`：用133类输出、整数类别标签和CrossEntropyLoss演示一个完整训练step。

类别范围、样本数量、标量损失和梯度均通过；若采用MSE，必须另行明确目标的数值表示。

安装：下载 [wheel](../../wheels/j050608_class_loss_contract-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_class_loss_contract-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
