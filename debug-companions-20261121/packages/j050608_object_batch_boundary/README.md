# batch must contain tensors, numbers, dicts or lists; found object：先检查 Dataset 返回值

问题背景：https://discuss.pytorch.org/t/typeerror-batch-must-contain-tensors-numbers-dicts-or-lists-found-object/14665

模块 `j050608_object_batch_boundary`，分发包 `j050608-object-batch-boundary`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_object_batch_boundary`：区分可转换的规则数值矩阵与真正变长数组，演示前者的Tensor组批。

变长数据定义padding、lengths或mask，字符串元数据明确保留；不对所有object字段盲目astype。

安装：下载 [wheel](../../wheels/j050608_object_batch_boundary-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_object_batch_boundary-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
