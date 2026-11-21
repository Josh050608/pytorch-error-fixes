# DataLoader worker exited unexpectedly：Windows 超分辨率先暴露单进程内存错误

问题背景：https://stackoverflow.com/questions/60101168/pytorch-runtimeerror-dataloader-worker-pids-15332-exited-unexpectedly

模块 `j050608_srcrop_014`，分发包 `j050608-srcrop-014`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

在 Dataset 预处理里调用 `j050608_srcrop_014.paired_crop(low, high, top, left, crop_h, crop_w, scale)`，将成对的小块交给组批和训练。低清图的裁剪坐标按 scale 同步映射到高清图。

使用 `j050608_srcrop_014.paired_crop` 后核对像素对应关系，再用小裁块和 batch=1 跑真实训练 step。不能把坐标测试通过当作原始 OOM 已经解决。

安装：下载 [wheel](../../wheels/j050608_srcrop_014-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_srcrop_014-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
