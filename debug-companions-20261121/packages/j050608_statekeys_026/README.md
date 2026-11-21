# unexpected key "module.encoder.embedding.weight" in state_dict：检查 DataParallel 前缀

问题背景：https://discuss.pytorch.org/t/solved-keyerror-unexpected-key-module-encoder-embedding-weight-in-state-dict/1686

模块 `j050608_statekeys_026`，分发包 `j050608-statekeys-026`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

在 `model.load_state_dict` 前，用 `j050608_statekeys_026.align_state_keys(state, model)` 取得经过校验的参数字典，再严格加载。它只在所有键统一带一层外部前缀、去掉后与目标模型对应时转换，同时校验键集合、形状和 dtype。

先通过 `j050608_statekeys_026.align_state_keys` 和 strict=True 加载，再用相同输入比较恢复前后输出。对于 Embedding，还要恢复同一词表编号；形状相同并不保证词表语义相同。

安装：下载 [wheel](../../wheels/j050608_statekeys_026-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_statekeys_026-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
