# cannot import name 'Batch' from 'torchtext.data'：Lightning 的间接依赖也要成套匹配

问题背景：https://stackoverflow.com/questions/66538407/unable-to-import-pytorch-lightning-on-google-colab

模块 `j050608_lightning_text_pair`，分发包 `j050608-lightning-text-pair`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_lightning_text_pair`：读取torch、torchtext与Lightning的版本、位置和依赖声明，形成同一环境证据。

按版本配套重建后验证导入、训练batch和checkpoint，不随意注释site-packages。

安装：下载 [wheel](../../wheels/j050608_lightning_text_pair-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_lightning_text_pair-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
