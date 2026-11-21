# mat1 and mat2 shapes cannot be multiplied (32x119072 and 800x300)：Linear 输入维数来自卷积输出

问题背景：https://stackoverflow.com/questions/69778174/runtime-error-mat1-and-mat2-shapes-cannot-be-multiplied-in-pytorch

模块 `j050608_poolhead_082`，分发包 `j050608-poolhead-082`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

若卷积输出为 32 通道，且设计确定保留 800 维分类头，将 `j050608_poolhead_082.pool_flatten800(features)` 放到卷积与 Linear 之间：先汇聚为 5×5，再保留 batch 维展平。

使用 `j050608_poolhead_082.pool_flatten800` 后分别验证正常 batch 和尾批，入口为 800、样本数不变、loss 与梯度正常。先确定结构，再创建优化器。

安装：下载 [wheel](../../wheels/j050608_poolhead_082-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_poolhead_082-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
