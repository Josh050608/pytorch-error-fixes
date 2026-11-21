# Can't pickle local object ...<lambda>：Windows worker 的变换函数放到模块顶层

问题背景：https://discuss.pytorch.org/t/cant-pickle-local-object-dataloader-init-locals-lambda/31857

模块 `j050608_spawnrgb_088`，分发包 `j050608-spawnrgb-088`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

把变换列表中复制灰度通道的局部 lambda 替换为 `j050608_spawnrgb_088.RepeatGrayRGB()`，放在 ToTensor 后面。这个模块顶层类接收 [1,H,W]，返回 [3,H,W]，让 worker 能导入同一个变换定义。

先检查 `j050608_spawnrgb_088.RepeatGrayRGB()` 的输出内容，再用独立脚本、num_workers=1 和显式 spawn 跑一个真实 batch；成功后恢复并行数。num_workers=0 只是跳过多进程，不代表序列化问题已修复。

安装：下载 [wheel](../../wheels/j050608_spawnrgb_088-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_spawnrgb_088-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
