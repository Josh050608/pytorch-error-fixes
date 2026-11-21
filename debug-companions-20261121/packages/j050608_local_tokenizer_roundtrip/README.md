# file distilroberta-tokenizer/config.json not found：区分旧 AutoTokenizer 推断与分词文件

问题背景：https://stackoverflow.com/questions/62472238/autotokenizer-from-pretrained-fails-to-load-locally-saved-pretrained-tokenizer

模块 `j050608_local_tokenizer_roundtrip`，分发包 `j050608-local-tokenizer-roundtrip`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行 `python -m j050608_local_tokenizer_roundtrip /你的本地分词器目录`：从已有本地RoBERTa分词目录加载，保存到临时目录后离线重载并比较编码与特殊token。

必须提供原分词文件，local_files_only下结果一致；新增token还需同步模型embedding。

安装：下载 [wheel](../../wheels/j050608_local_tokenizer_roundtrip-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_local_tokenizer_roundtrip-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
