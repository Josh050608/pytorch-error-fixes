# Target size [16] must be the same as input size [16, 1]：BCEWithLogitsLoss 对齐单输出标签

问题背景：https://stackoverflow.com/questions/57798033/valueerror-target-size-torch-size16-must-be-the-same-as-input-size-torch

模块 `j050608_binarytarget_015`，分发包 `j050608-binarytarget-015`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

在损失计算前调用 `j050608_binarytarget_015.align_binary_target(labels, logits)`，把每样本的 0/1 标签变成与 logits 同形状、同精度的浮点目标。

对正常 batch 和尾批分别使用 `j050608_binarytarget_015.align_binary_target`，检查 loss 有限且能够反传，预测条数与原样本数一致。

安装：下载 [wheel](../../wheels/j050608_binarytarget_015-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_binarytarget_015-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
