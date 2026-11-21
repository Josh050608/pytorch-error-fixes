# could not determine the shape of object type 'DataFrame'：Dask 先物化数值列再转 Tensor

问题背景：https://stackoverflow.com/questions/51858067/parsing-csv-into-pytorch-tensors

模块 `j050608_dataframe_numeric_bridge`，分发包 `j050608-dataframe-numeric-bridge`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_dataframe_numeric_bridge`：选择命名数值列转float32连续数组，保留标签顺序并拒绝非有限特征。

训练验证复用列清单，Dask按内存预算分区物化，首行数值与标签配对可核对。

安装：下载 [wheel](../../wheels/j050608_dataframe_numeric_bridge-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_dataframe_numeric_bridge-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
