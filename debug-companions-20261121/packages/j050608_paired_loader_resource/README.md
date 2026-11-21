# OSError: [Errno 24] Too many open files：两个 DataLoader 可以 zip，先查文件描述符

问题背景：https://stackoverflow.com/questions/51444059/how-to-iterate-over-two-dataloaders-simultaneously-using-pytorch

模块 `j050608_paired_loader_resource`，分发包 `j050608-paired-loader-resource`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_paired_loader_resource`：用单个成对Dataset展示两路样本与标签共同采样，核对配对和覆盖数量。

真实读取使用明确关闭策略并观察fd随批次变化；若保留双loader需处理短侧终止及采样配对。

安装：下载 [wheel](../../wheels/j050608_paired_loader_resource-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_paired_loader_resource-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
