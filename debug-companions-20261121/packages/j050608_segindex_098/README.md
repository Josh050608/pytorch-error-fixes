# only batches of spatial targets supported：三通道分割 one-hot 转为每像素类别编号

问题背景：https://discuss.pytorch.org/t/runtimeerror-only-batches-of-spatial-targets-supported-3d-tensors-but-got-targets-of-dimension-4/82098

模块 `j050608_segindex_098`，分发包 `j050608-segindex-098`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

确认每像素至多一个正类后，调用 `j050608_segindex_098.segmentation_index(one_hot, ignore_index=-100)`。每像素一个 1 转为类别索引，全零像素明确保留为忽略值。

使用 `j050608_segindex_098.segmentation_index` 后核对标注像素的类别、未标注掩码和空间布局，再用包含有效像素的批次检查 loss 和反传。

安装：下载 [wheel](../../wheels/j050608_segindex_098-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_segindex_098-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
