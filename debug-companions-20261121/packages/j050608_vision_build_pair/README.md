# RuntimeError: operator torchvision::nms does not exist：先核对 torch 与 torchvision 的构建组合

问题背景：https://discuss.pytorch.org/t/runtimeerror-operator-torchvision-nms-does-not-exist/192829

模块 `j050608_vision_build_pair`，分发包 `j050608-vision-build-pair`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_vision_build_pair`：不导入已经失败的torchvision，通过包元数据读取两者版本、安装位置和声明依赖。

选择官方兼容构建后在新进程验证导入和所需设备上的NMS，不修改注册源码跳过错误。

安装：下载 [wheel](../../wheels/j050608_vision_build_pair-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_vision_build_pair-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
