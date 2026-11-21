# version `GLIBC_2.28' not found：ARMv7 非官方 wheel 与系统 ABI 不匹配

问题背景：https://stackoverflow.com/questions/62324422/version-glibc-2-28-not-found

模块 `j050608_arm_glibc_fingerprint`，分发包 `j050608-arm-glibc-fingerprint`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_arm_glibc_fingerprint`：收集解释器ABI、架构和平台标签，供选择可核实兼容构建时比对。

保留现有系统，核对候选构建或受支持系统路线，再在隔离环境验证导入；不直接替换系统libc。

安装：下载 [wheel](../../wheels/j050608_arm_glibc_fingerprint-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_arm_glibc_fingerprint-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
