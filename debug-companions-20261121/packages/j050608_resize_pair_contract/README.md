# stack expects equal size [3,224,224] and [3,224,336]：Resize(224) 不会固定两条边

问题背景：https://discuss.pytorch.org/t/runtimeerror-stack-expects-each-tensor-to-be-equal-size-but-got-3-224-224-at-entry-0-and-3-224-336-at-entry-3/87211

模块 `j050608_resize_pair_contract`，分发包 `j050608-resize-pair-contract`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_resize_pair_contract`：以两种宽高比的图片对比短边缩放和固定双边缩放，再验证能否组成统一batch。

按任务决定缩放、裁剪或填充，重建实际loader并覆盖横图、竖图及尾批。

安装：下载 [wheel](../../wheels/j050608_resize_pair_contract-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_resize_pair_contract-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
