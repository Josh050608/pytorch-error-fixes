# addmm_impl_cpu_ not implemented for Half：CPU 相似度计算先显式转 float32

问题背景：https://stackoverflow.com/questions/73530569/pytorch-matmul-runtimeerror-addmm-impl-cpu-not-implemented-for-half

模块 `j050608_cpu_half_bridge`，分发包 `j050608-cpu-half-bridge`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_cpu_half_bridge`：对两组编码向量分别核对点积矩阵与余弦相似度，保留所选数学定义。

设备、dtype和特征维一致，再用已知向量对照；结论限于实际算子与版本。

安装：下载 [wheel](../../wheels/j050608_cpu_half_bridge-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_cpu_half_bridge-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
