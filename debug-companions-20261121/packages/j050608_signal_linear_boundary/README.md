# CUBLAS_STATUS_EXECUTION_FAILED when calling cublasSgemm：在首个 Linear 前检查真实特征

问题背景：https://stackoverflow.com/questions/66600362/runtimeerror-cuda-error-cublas-status-execution-failed-when-calling-cublassge

模块 `j050608_signal_linear_boundary`，分发包 `j050608-signal-linear-boundary`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_signal_linear_boundary`：演示NLC到NCL转换、卷积池化、保留batch的展平和匹配分类头。

用实际失败批次核对shape、dtype、device和首错；合成CPU例子不证明GPU故障已修复。

安装：下载 [wheel](../../wheels/j050608_signal_linear_boundary-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_signal_linear_boundary-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
