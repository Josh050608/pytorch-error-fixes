# module must have parameters on cuda:0 but found cuda:2：DataParallel 主卡与模型位置要一致

问题背景：https://stackoverflow.com/questions/59249563/runtimeerror-module-must-have-its-parameters-and-buffers-on-device-cuda1-devi

模块 `j050608_dataparallel_primary`，分发包 `j050608-dataparallel-primary`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_dataparallel_primary`：用纯Python核对主卡与参数、buffer设备集合，区分合法和错误配置。

从未包装模型迁移后再包装并送入同主卡输入，验证占卡范围、前向和反向。

安装：下载 [wheel](../../wheels/j050608_dataparallel_primary-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_dataparallel_primary-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
