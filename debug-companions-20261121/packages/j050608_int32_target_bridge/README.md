# nll_loss_forward_reduce_cuda_kernel_2d_index not implemented for Int：类别标签要用 int64

问题背景：https://stackoverflow.com/questions/69742930/runtimeerror-nll-loss-forward-reduce-cuda-kernel-2d-index-not-implemented-for

模块 `j050608_int32_target_bridge`，分发包 `j050608-int32-target-bridge`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_int32_target_bridge`：从NumPy int32标签构造long目标，验证三类输出、合法范围和一次训练更新。

检查真实数据数量、标签映射和输出类别数；不能仅凭long转换认为完整训练已正确。

安装：下载 [wheel](../../wheels/j050608_int32_target_bridge-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_int32_target_bridge-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
