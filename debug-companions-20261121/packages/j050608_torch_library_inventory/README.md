# libtorch_python.so: cannot open shared object file：文件缺失时先修复 torch 安装

问题背景：https://stackoverflow.com/questions/55476131/error-libtorch-python-so-cannot-open-shared-object-file-no-such-file-or-direct

模块 `j050608_torch_library_inventory`，分发包 `j050608-torch-library-inventory`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_torch_library_inventory`：只读检查解析到的torch目录及预期动态库是否存在。

保留来源和版本，独立验证torch、CPU运算及上层库导入，不跨版本拼接共享库。

安装：下载 [wheel](../../wheels/j050608_torch_library_inventory-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_torch_library_inventory-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
