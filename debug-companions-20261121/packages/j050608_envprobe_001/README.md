# No module named "torch"：Notebook 能导入，终端脚本却失败时先对齐解释器

问题背景：https://stackoverflow.com/questions/54843067/no-module-named-torch

模块 `j050608_envprobe_001`，分发包 `j050608-envprobe-001`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

分别在能运行的 Notebook 和失败脚本入口调用 `j050608_envprobe_001.inspect_python_env()`，比较报告里的 executable、torch_origin 和安装元数据。先根据差异选择正确解释器，再处理确实缺包的环境。

比较 `j050608_envprobe_001.inspect_python_env` 的两份报告后，在原失败入口重新执行 import torch 和小张量计算。真正的修复是统一入口或在正确环境安装 torch，诊断报告本身不替代修复。

安装：下载 [wheel](../../wheels/j050608_envprobe_001-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_envprobe_001-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
