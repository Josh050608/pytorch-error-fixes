# module 'torchtext.data' has no attribute 'Field'：0.9 的旧接口迁到 legacy

问题背景：https://stackoverflow.com/questions/66516388/attributeerror-module-torchtext-data-has-no-attribute-field

模块 `j050608_legacy_field_route`，分发包 `j050608-legacy-field-route`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_legacy_field_route`：在限定历史环境中用小TSV检验Field、TabularDataset、eos与batch_first行为。

词表编号、特殊token及真实批次前向一致；迁移到新数据管线时重建相同语义。

安装：下载 [wheel](../../wheels/j050608_legacy_field_route-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_legacy_field_route-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
