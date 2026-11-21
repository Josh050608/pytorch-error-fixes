# RuntimeError: Couldn't install torch.：Stable Diffusion 先查启动器实际使用的 Python

问题背景：https://stackoverflow.com/questions/73817772/stable-diffusion-couldnt-install-torch-pip-version

模块 `j050608_webui_venv_probe`，分发包 `j050608-webui-venv-probe`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_webui_venv_probe`：读取指针位数、解释器版本和虚拟环境前缀，确认应用真正使用的安装目标。

按应用提交要求创建兼容环境后，从该venv验证依赖与应用初始化，不随意删除固定版本约束。

安装：下载 [wheel](../../wheels/j050608_webui_venv_probe-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_webui_venv_probe-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
