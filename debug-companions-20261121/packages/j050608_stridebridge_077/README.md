# some of the strides of a given numpy array are negative：flip 后先复制再 from_numpy

问题背景：https://discuss.pytorch.org/t/torch-from-numpy-not-support-negative-strides/3663

模块 `j050608_stridebridge_077`，分发包 `j050608-stridebridge-077`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

将该转换位置的 torch.from_numpy 调用替换为 `j050608_stridebridge_077.from_numpy_checked(array)`。它先按当前数值顺序复制成 C 布局，再创建 Tensor。

使用 `j050608_stridebridge_077.from_numpy_checked` 后逐像素比较翻转前后对应关系，检查 dtype，并修改原数组确认 Tensor 不被连带改变。图像与标注仍需同步执行几何变换。

安装：下载 [wheel](../../wheels/j050608_stridebridge_077-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_stridebridge_077-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
