# ValueError: optimizer got an empty parameter list：Linear 放在普通 list 里为什么找不到参数

问题背景：https://stackoverflow.com/questions/54678896/pytorch-valueerror-optimizer-got-an-empty-parameter-list

模块 `j050608_modulelist_register`，分发包 `j050608-modulelist-register`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_modulelist_register`：对照注册列表并检查优化器对象、state_dict、梯度和一次权重变化。

修复针对原题已有正确父类初始化的列表场景，不把所有空参数错误都归为构造函数拼写。

安装：下载 [wheel](../../wheels/j050608_modulelist_register-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_modulelist_register-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
