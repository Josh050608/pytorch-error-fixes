# NameError: name '_C' is not defined：Notebook 与 IDE 先对齐 torch 安装环境

问题背景：https://stackoverflow.com/questions/54408973/name-c-is-not-defined-pytorchjupyter-notebook

模块 `j050608_kernel_extension_origin`，分发包 `j050608-kernel-extension-origin`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_kernel_extension_origin`：不导入失败包，记录kernel的executable和torch模块解析位置。

新kernel中的独立导入、小运算和原业务导入均通过，不注释包初始化代码绕过错误。

安装：下载 [wheel](../../wheels/j050608_kernel_extension_origin-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_kernel_extension_origin-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
