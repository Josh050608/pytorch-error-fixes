# Calculated output size (128x0x0)：UNet 在池化前已只剩 1×1

问题背景：https://stackoverflow.com/questions/48402009/given-input-size-128x1x1-calculated-output-size-128x0x0-output-size-is-t

模块 `j050608_unet_pool_boundary`，分发包 `j050608-unet-pool-boundary`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_unet_pool_boundary`：对比池化拒绝1×1与接受2×2并反向的最小边界示例。

缺失完整block定义时不推测精确最小输入；编码器、解码器和掩码尺寸一起验收。

安装：下载 [wheel](../../wheels/j050608_unet_pool_boundary-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_unet_pool_boundary-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
