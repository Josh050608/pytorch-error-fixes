# No module named 'tensorboard.summary'; 'tensorboard' is not a package：先重命名自己的 tensorboard.py

问题背景：https://stackoverflow.com/questions/58686400/can-not-get-pytorch-working-with-tensorboard

模块 `j050608_tensorboard_shadow_route`，分发包 `j050608-tensorboard-shadow-route`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_tensorboard_shadow_route`：记录模块来源、是否为包及发行版本，定位is not a package对应的遮挡。

重启解释器后模块解析到真实包，再验证SummaryWriter所需接口。

安装：下载 [wheel](../../wheels/j050608_tensorboard_shadow_route-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_tensorboard_shadow_route-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
