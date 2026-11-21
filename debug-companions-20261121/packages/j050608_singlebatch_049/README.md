# Expected 4-dimensional input, got [3,224,224]：单张图片也要保留 batch 维

问题背景：https://stackoverflow.com/questions/57237381/runtimeerror-expected-4-dimensional-input-for-4-dimensional-weight-32-3-3-but

模块 `j050608_singlebatch_049`，分发包 `j050608-singlebatch-049`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

在模型调用前使用 `j050608_singlebatch_049.add_single_batch(image, channels=3)`，得到 [1,3,H,W]，然后把返回值交给模型。

调用 `j050608_singlebatch_049.add_single_batch` 后确认样本数为 1，像素和通道不变，再按真实模型核对预处理与输出结构。

安装：下载 [wheel](../../wheels/j050608_singlebatch_049-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_singlebatch_049-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
