# can’t convert CUDA tensor to numpy：只取分类索引时直接用 torch.argmax

问题背景：https://stackoverflow.com/questions/53900910/typeerror-can-t-convert-cuda-tensor-to-numpy-use-tensor-cpu-to-copy-the-tens

模块 `j050608_cuda_argmax_export`，分发包 `j050608-cuda-argmax-export`。这是作者提供的配套实现，不是 PyTorch 官方依赖，也未注册同名 PyPI 包。

运行配套示例 `python -m j050608_cuda_argmax_export`：对单图和多图分别生成预测索引，最后仅在Python端需要时使用item或cpu().tolist()。

批量返回每图一个索引，与CPU同轴argmax一致；完整分数导出另走detach和CPU转换。

安装：下载 [wheel](../../wheels/j050608_cuda_argmax_export-0.1.0-py3-none-any.whl) 后，在已经配置好文章所需依赖的环境执行 `python -m pip install --no-deps ./j050608_cuda_argmax_export-0.1.0-py3-none-any.whl`。

示例不自动下载安装 PyTorch、修改驱动或修改用户项目。需要旧版本 API 或本地资源的案例，应按文章说明选择环境和输入。CPU 演示不能证明原 GPU、驱动或数据集故障已复现。
