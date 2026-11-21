# WinError 126 加载 fbgemm.dll 失败：文件存在时查它的依赖 DLL

问题背景：https://stackoverflow.com/questions/78114412/import-torch-how-to-fix-oserror-winerror-126-error-loading-fbgemm-dll-or-depen

模块 `j050608_fbgemm_dependency_probe`，分发包 `j050608-fbgemm-dependency-probe`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_fbgemm_dependency_probe`：读取目标解释器位数、torch发行版本和主DLL真实位置，为依赖树检查提供入口。

确认缺失项的官方来源与匹配架构后修复，在全新进程验证CPU运算和原应用。

安装：下载 [wheel](../../wheels/j050608_fbgemm_dependency_probe-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_fbgemm_dependency_probe-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
