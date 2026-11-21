# expanded size (4) must match existing size (2)：expand 只能扩展单例维

问题背景：https://discuss.pytorch.org/t/runtimeerror-the-expanded-size-of-the-tensor-must-match-the-existing-size/105523

模块 `j050608_repeat_order_bridge`，分发包 `j050608-repeat-order-bridge`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_repeat_order_bridge`：比较repeat、repeat_interleave和增加单例轴后的expand，显示行顺序及stride区别。

目标标签按同样顺序重复，需要独立修改时复制存储，不只追求目标shape。

安装：下载 [wheel](../../wheels/j050608_repeat_order_bridge-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_repeat_order_bridge-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
