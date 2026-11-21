# file not found: archive/data.pkl：先确认 cacheddata.pth 的真实文件格式

问题背景：https://stackoverflow.com/questions/64206070/pytorch-runtimeerror-enforce-fail-at-inline-container-cc209-file-not-fou

模块 `j050608_archive_payload_probe`，分发包 `j050608-archive-payload-probe`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_archive_payload_probe`：在内存torch.save存档中检查data.pkl记录，不写死根目录名称且不加载未知pickle。

核对源文件校验和与生成API，再选择正确加载器，结构通过后才处理键名或设备。

安装：下载 [wheel](../../wheels/j050608_archive_payload_probe-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_archive_payload_probe-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
