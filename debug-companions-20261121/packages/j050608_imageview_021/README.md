# TypeError: Invalid dimensions for image data：把 PyTorch 的 CHW 图像转成 HWC 再显示

问题背景：https://stackoverflow.com/questions/53623472/how-do-i-display-a-single-image-in-pytorch

模块 `j050608_imageview_021`，分发包 `j050608-imageview-021`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

选定一张图后调用 `j050608_imageview_021.chw_to_display(image)`，再把返回数组传给 imshow。单通道变为 HW，三或四通道通过换轴变为 HWC。

验证 `j050608_imageview_021.chw_to_display` 时用已知颜色的图检查通道位置，再检查实际图像范围。布局正确不等于归一化处理也正确。

安装：下载 [wheel](../../wheels/j050608_imageview_021-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_imageview_021-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
