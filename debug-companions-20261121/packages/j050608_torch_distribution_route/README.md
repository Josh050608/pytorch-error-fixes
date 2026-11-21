# You tried to install "pytorch"：pip 的包名是 torch

问题背景：https://stackoverflow.com/questions/64679865/error-while-installing-pytorch-using-pip-cannot-build-wheel

模块 `j050608_torch_distribution_route`，分发包 `j050608-torch-distribution-route`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_torch_distribution_route`：安装正确包后从实际解释器检查版本、来源和小型CPU运算。

区分pip与历史Conda包命名，安装目标和应用入口一致，不因改包名而忽略硬件构建需求。

安装：下载 [wheel](../../wheels/j050608_torch_distribution_route-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_torch_distribution_route-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
