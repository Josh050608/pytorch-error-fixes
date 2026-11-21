# img should be PIL Image. Got torch.Tensor：旧 torchvision 把翻转放在 ToTensor 前

问题背景：https://stackoverflow.com/questions/57079219/img-should-be-pil-image-got-class-torch-tensor

模块 `j050608_pil_transform_order`，分发包 `j050608-pil-transform-order`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_pil_transform_order`：逐步打印变换前的对象类型，依次完成几何操作、ToTensor和Normalize。

按实际版本核对支持输入，真实batch形状和数值范围符合模型，不以新版成功反推旧接口。

安装：下载 [wheel](../../wheels/j050608_pil_transform_order-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_pil_transform_order-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
