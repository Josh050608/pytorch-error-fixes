# one of the variables needed for gradient computation has been modified：先找循环中的切片回写

问题背景：https://discuss.pytorch.org/t/encounter-the-runtimeerror-one-of-the-variables-needed-for-gradient-computation-has-been-modified-by-an-inplace-operation/836

模块 `j050608_slice_update_rebuild`，分发包 `j050608-slice-update-rebuild`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_slice_update_rebuild`：用各切片的新结果组成列表再stack，比较前向数值和参与更新变量的梯度。

按真实数学依赖选择同时更新或顺序更新，核对数值一致性；不要用data或detach关闭所需梯度。

安装：下载 [wheel](../../wheels/j050608_slice_update_rebuild-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_slice_update_rebuild-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
