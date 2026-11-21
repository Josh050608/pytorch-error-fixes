# RuntimeError: CUDA error: device-side assert triggered：Colab 先重启，再找首次断言

问题背景：https://stackoverflow.com/questions/68166721/pytorch-fails-with-cuda-error-device-side-assert-triggered-on-colab

模块 `j050608_assert_first_fault`，分发包 `j050608-assert-first-fault`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_assert_first_fault`：在CPU上检查分类标签dtype、ignore_index和合法类别范围，提前指出不合法样本。

仅在确认分类索引分支后修正映射，再用新进程验证原失败批次；不靠清缓存恢复已断言的上下文。

安装：下载 [wheel](../../wheels/j050608_assert_first_fault-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_assert_first_fault-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
