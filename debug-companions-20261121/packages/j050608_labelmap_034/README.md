# can't convert a given np.ndarray to a tensor：字符串类别先建立稳定编码

问题背景：https://stackoverflow.com/questions/44617871/how-to-convert-a-list-of-strings-into-a-tensor-in-pytorch

模块 `j050608_labelmap_034`，分发包 `j050608-labelmap-034`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

用 `j050608_labelmap_034.FrozenLabelEncoder(classes)` 根据固定类别顺序创建编码器，然后对字符串标签调用 encode，得到 long 类型类别索引。

使用 `j050608_labelmap_034.FrozenLabelEncoder` 后检查 encode/decode 往返保持标签，输出类别数匹配模型，并确认未知值不会被悄悄映射到错误类别。

安装：下载 [wheel](../../wheels/j050608_labelmap_034-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_labelmap_034-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
