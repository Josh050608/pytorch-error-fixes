# PyTorch Error Fixes · 文章配套代码

这里保存了我为 PyTorch 排错文章编写的诊断脚本、函数与小型演示。可以按报错查源码，也可以先看三个有输入、输出和验证说明的案例。

[按问题查找 100 份源码](https://github.com/Josh050608/pytorch-error-fixes/tree/3ce2eb516b29c1c56b44df2510c2b0aeafbd6e70/debug-companions-20261121) · [三篇排错指南](https://github.com/debug-everything-tools/pytorch-error-fixes) · [引用信息](CITATION.cff)

## 常见问题

| 遇到的现象 | 本仓库的具体实现 | 对照指南 |
|---|---|---|
| Notebook 中 torch 导入异常 | [检查当前解释器及模块路径](https://github.com/Josh050608/pytorch-error-fixes/blob/3ce2eb516b29c1c56b44df2510c2b0aeafbd6e70/debug-companions-20261121/packages/j050608_kernel_extension_origin/j050608_kernel_extension_origin/__main__.py) | [怎样区分路径冲突和扩展加载失败](https://github.com/debug-everything-tools/pytorch-error-fixes/blob/main/docs/cases/torch-origin.md) |
| NumPy 翻转后出现负步长 | [from_numpy_checked](https://github.com/Josh050608/pytorch-error-fixes/blob/3ce2eb516b29c1c56b44df2510c2b0aeafbd6e70/debug-companions-20261121/packages/j050608_stridebridge_077/j050608_stridebridge_077/__init__.py) | [验证像素顺序及内存关系](https://github.com/debug-everything-tools/pytorch-error-fixes/blob/main/docs/cases/negative-strides.md) |
| Linear 输入特征数与权重不匹配 | [pool_flatten800](https://github.com/Josh050608/pytorch-error-fixes/blob/3ce2eb516b29c1c56b44df2510c2b0aeafbd6e70/debug-companions-20261121/packages/j050608_poolhead_082/j050608_poolhead_082/__init__.py) | [何时保留特征、何时考虑池化](https://github.com/debug-everything-tools/pytorch-error-fixes/blob/main/docs/cases/linear-width.md) |

## 怎样使用这些文件

1. 先在[源码目录](https://github.com/Josh050608/pytorch-error-fixes/tree/3ce2eb516b29c1c56b44df2510c2b0aeafbd6e70/debug-companions-20261121)找到与自己报错和上下文相符的条目。不同题目依赖的环境可能不同。
2. 查看说明与源码。可导入的函数需要传入符合要求的数据，独立演示通常使用合成样本。部分检查依赖特定硬件或历史版本。
3. 对照预期输出后，把同一项检查放到自己的失败位置。用小样本通过一次，只能说明这个输入下的行为符合预期。

## 复现与引用

文章配套文件的基准版本为 [`3ce2eb516b29`](https://github.com/Josh050608/pytorch-error-fixes/commit/3ce2eb516b29c1c56b44df2510c2b0aeafbd6e70)。引用其中一段实现时，请附具体文件的版本链接和你实际测试的环境。

由 Josh050608 维护。更多排错案例由 [Debug Everything](https://github.com/debug-everything-tools/pytorch-error-fixes) 整理。两个仓库均与 PyTorch 官方团队无隶属关系。
