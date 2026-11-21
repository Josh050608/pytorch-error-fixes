# pic should be PIL Image or ndarray, Got numpy.ndarray：CSV 表格别走图像 ToTensor

问题背景：https://stackoverflow.com/questions/56741108/pytorch-getting-the-typeerror-pic-should-be-pil-image-or-ndarray-got-class

模块 `j050608_table_tensor_route`，分发包 `j050608-table-tensor-route`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_table_tensor_route`：从数值矩阵与类别数组创建TensorDataset，检查单样本和两条组批后的结构。

数据集长度等于行数，特征列数、目标含义与样本顺序正确，再连接模型。

安装：下载 [wheel](../../wheels/j050608_table_tensor_route-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_table_tensor_route-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
