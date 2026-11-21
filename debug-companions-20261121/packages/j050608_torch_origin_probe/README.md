# module 'torch' has no attribute 'Tensor'：先看导入的是哪个 torch

问题背景：https://stackoverflow.com/questions/47317141/pytorch-attributeerror-module-torch-has-no-attribute-tensor

模块 `j050608_torch_origin_probe`，分发包 `j050608-torch-origin-probe`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_torch_origin_probe`：在不导入torch的情况下记录模块spec、来源及包搜索目录。

从原入口与独立目录对照模块位置，处理遮挡或安装异常后再验证基础Tensor操作。

安装：下载 [wheel](../../wheels/j050608_torch_origin_probe-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_torch_origin_probe-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
