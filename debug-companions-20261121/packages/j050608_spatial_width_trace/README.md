# Kernel size can't greater than actual input size (1017 x 1)：逐层追踪被池化压扁的宽度

问题背景：https://discuss.pytorch.org/t/kernel-size-cant-greater-than-actual-input-size/21579

模块 `j050608_spatial_width_trace`，分发包 `j050608-spatial-width-trace`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_spatial_width_trace`：复现宽度15→13→9→7→3→1的计算，再演示有意采用3×1卷积的方案。

改变感受野需符合任务，编码器、解码器与重建目标一起验证，不能靠reshape掩盖空间差异。

安装：下载 [wheel](../../wheels/j050608_spatial_width_trace-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_spatial_width_trace-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
