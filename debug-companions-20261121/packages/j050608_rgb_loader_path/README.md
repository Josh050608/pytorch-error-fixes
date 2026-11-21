# output shape [1,224,224] doesn't match broadcast [3,224,224]：Caltech 读取时统一 RGB

问题背景：https://stackoverflow.com/questions/59218671/runtimeerror-output-with-shape-1-224-224-doesnt-match-the-broadcast-shape

模块 `j050608_rgb_loader_path`，分发包 `j050608-rgb-loader-path`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_rgb_loader_path`：对灰度、RGB、RGBA图片分别转RGB并核对HWC与CHW三通道形状。

实际样本、Normalize参数和模型首层匹配，不对已是RGB图片重复三次通道。

安装：下载 [wheel](../../wheels/j050608_rgb_loader_path-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_rgb_loader_path-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
