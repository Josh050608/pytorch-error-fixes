# 'collections.OrderedDict' object has no attribute 'eval'：先实例化网络再加载 state_dict

问题背景：https://stackoverflow.com/questions/49941426/attributeerror-collections-ordereddict-object-has-no-attribute-eval

模块 `j050608_state_model_rebuild`，分发包 `j050608-state-model-rebuild`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_state_model_rebuild`：用合成SmallNet演示保存权重、同结构实例化、严格加载和推理结果对照。

必须有对应模型定义与预处理；字典尺寸不足以可靠推断完整网络。

安装：下载 [wheel](../../wheels/j050608_state_model_rebuild-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_state_model_rebuild-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
