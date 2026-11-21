# PyTorch 排错配套代码

这里是 100 篇排错文章对应的作者配套组件。20 个是可导入的适配或检查函数，80 个是按原问题编写的可执行演示或环境探针。它们不属于 PyTorch 官方依赖，也不声称是报错的唯一解决办法。

源码可直接查看；安装 wheel 时用 `--no-deps`，保留项目原有依赖，按每篇文章配置所需版本。运行样例不会替代在原失败批次上的验证。

| 题目 | 配套实现 |
|---|---|
| No module named "torch"：Notebook 能导入，终端脚本却失败时先对齐解释器 | [j050608_envprobe_001](packages/j050608_envprobe_001/README.md) |
| AssertionError: Torch not compiled with CUDA enabled：先确认装入的是 CPU 还是 CUDA 构建 | [j050608_cudaprobe_002](packages/j050608_cudaprobe_002/README.md) |
| Expected all tensors to be on the same device, cuda:0 and cpu：恢复训练时检查 SGD 动量 | [j050608_momentum_device_relay](packages/j050608_momentum_device_relay/README.md) |
| RuntimeError: CUDA error: device-side assert triggered：Colab 先重启，再找首次断言 | [j050608_assert_first_fault](packages/j050608_assert_first_fault/README.md) |
| Expected object of scalar type Float but got scalar type Double for argument #4 'mat1'：NumPy 输入与 Linear 权重怎样统一类型 | [j050608_inputfloat_005](packages/j050608_inputfloat_005/README.md) |
| can’t convert CUDA tensor to numpy：只取分类索引时直接用 torch.argmax | [j050608_cuda_argmax_export](packages/j050608_cuda_argmax_export/README.md) |
| ValueError: only one element tensors can be converted to Python scalars：张量列表先检查形状，再 stack | [j050608_tensor_list_stack](packages/j050608_tensor_list_stack/README.md) |
| The size of tensor a (133) must match tensor b (10)：分类任务换 MSELoss 后先查标签含义 | [j050608_class_loss_contract](packages/j050608_class_loss_contract/README.md) |
| RuntimeError: expected scalar type Long but found Float：NLLLoss 要改 labels，不要把 images 转 long | [j050608_nll_target_route](packages/j050608_nll_target_route/README.md) |
| Can't call numpy() on Variable that requires grad：检查 detach 返回值是否真的被使用 | [j050608_numpyexport_010](packages/j050608_numpyexport_010/README.md) |
| PytorchStreamReader failed finding central directory：AlexNet 预训练权重先查缓存文件 | [j050608_checkpoint_zip_probe](packages/j050608_checkpoint_zip_probe/README.md) |
| dimension out of range [-1, 0], but got 1：UNet 的 CrossEntropyLoss 不要把类别维压平 | [j050608_segmentation_axis_keep](packages/j050608_segmentation_axis_keep/README.md) |
| element 0 of tensors does not require grad：机器人动作后的观测损失不能自动反传 | [j050608_observation_grad_boundary](packages/j050608_observation_grad_boundary/README.md) |
| DataLoader worker exited unexpectedly：Windows 超分辨率先暴露单进程内存错误 | [j050608_srcrop_014](packages/j050608_srcrop_014/README.md) |
| Target size [16] must be the same as input size [16, 1]：BCEWithLogitsLoss 对齐单输出标签 | [j050608_binarytarget_015](packages/j050608_binarytarget_015/README.md) |
| Trying to backward through the graph a second time：GRU 跨批 hidden 要明确截断边界 | [j050608_hiddenboundary_016](packages/j050608_hiddenboundary_016/README.md) |
| one of the variables needed for gradient computation has been modified：先找循环中的切片回写 | [j050608_slice_update_rebuild](packages/j050608_slice_update_rebuild/README.md) |
| stack expects equal size [3,224,224] and [3,224,336]：Resize(224) 不会固定两条边 | [j050608_resize_pair_contract](packages/j050608_resize_pair_contract/README.md) |
| RuntimeError: operator torchvision::nms does not exist：先核对 torch 与 torchvision 的构建组合 | [j050608_vision_build_pair](packages/j050608_vision_build_pair/README.md) |
| Expected more than 1 value per channel when training：先分清单样本推理、尾批和 BatchNorm 统计量 | [j050608_batchnorm_mode_boundary](packages/j050608_batchnorm_mode_boundary/README.md) |
| TypeError: Invalid dimensions for image data：把 PyTorch 的 CHW 图像转成 HWC 再显示 | [j050608_imageview_021](packages/j050608_imageview_021/README.md) |
| Expected scalar type Long for argument #2 'target'：单输出二分类别只改标签类型 | [j050608_binary_head_choice](packages/j050608_binary_head_choice/README.md) |
| RuntimeError: Couldn't install torch.：Stable Diffusion 先查启动器实际使用的 Python | [j050608_webui_venv_probe](packages/j050608_webui_venv_probe/README.md) |
| RuntimeError: 1D tensors expected, but got 2D and 2D tensors：矩阵乘法用 @ 或 matmul | [j050608_matrixdot_024](packages/j050608_matrixdot_024/README.md) |
| CUBLAS_STATUS_ALLOC_FAILED when calling cublasCreate(handle)：先区分显存不足和已有 CUDA 错误 | [j050608_cublas_clean_probe](packages/j050608_cublas_clean_probe/README.md) |
| unexpected key "module.encoder.embedding.weight" in state_dict：检查 DataParallel 前缀 | [j050608_statekeys_026](packages/j050608_statekeys_026/README.md) |
| RuntimeError: Numpy is not available：树莓派先检查 NumPy 导入与二进制接口 | [j050608_numpy_abi_boundary](packages/j050608_numpy_abi_boundary/README.md) |
| CUDA_HOME environment variable is not set：能运行 CUDA 不代表能编译 CUDA 扩展 | [j050608_cuda_toolkit_root](packages/j050608_cuda_toolkit_root/README.md) |
| CUBLAS_STATUS_EXECUTION_FAILED when calling cublasSgemm：在首个 Linear 前检查真实特征 | [j050608_signal_linear_boundary](packages/j050608_signal_linear_boundary/README.md) |
| version `GLIBC_2.28' not found：ARMv7 非官方 wheel 与系统 ABI 不匹配 | [j050608_arm_glibc_fingerprint](packages/j050608_arm_glibc_fingerprint/README.md) |
| TypeError: vars() argument must have dict attribute：Trainer 需要与 forward 对齐的批次字典 | [j050608_tuplefields_031](packages/j050608_tuplefields_031/README.md) |
| ModuleNotFoundError: No module named 'tools.nnwrap'：先查 pip 为何走到旧版源码构建 | [j050608_wheel_fallback_probe](packages/j050608_wheel_fallback_probe/README.md) |
| The NVIDIA driver on your system is too old：分清驱动支持版本、torch 构建和 nvcc | [j050608_driver_build_boundary](packages/j050608_driver_build_boundary/README.md) |
| can't convert a given np.ndarray to a tensor：字符串类别先建立稳定编码 | [j050608_labelmap_034](packages/j050608_labelmap_034/README.md) |
| 'collections.OrderedDict' object has no attribute 'eval'：先实例化网络再加载 state_dict | [j050608_state_model_rebuild](packages/j050608_state_model_rebuild/README.md) |
| cuDNN error: CUDNN_STATUS_NOT_INITIALIZED：Docker 中先跑原题的最小 Conv1d | [j050608_conv1d_backend_probe](packages/j050608_conv1d_backend_probe/README.md) |
| RuntimeError: CUDA error: invalid device ordinal：单卡机器的 gpu_id 从 0 开始 | [j050608_visible_gpu_index](packages/j050608_visible_gpu_index/README.md) |
| 'Sequential' object has no attribute 'add'：使用构造参数或 add_module | [j050608_sequential_register_bridge](packages/j050608_sequential_register_bridge/README.md) |
| Cannot re-initialize CUDA in forked subprocess：先把图像预处理留在 CPU worker | [j050608_cpu_worker_handoff](packages/j050608_cpu_worker_handoff/README.md) |
| Unable to find a valid cuDNN algorithm to run convolution：GTX 770 先核对架构支持 | [j050608_legacy_conv_probe](packages/j050608_legacy_conv_probe/README.md) |
| module 'torch' has no attribute 'Tensor'：先看导入的是哪个 torch | [j050608_torch_origin_probe](packages/j050608_torch_origin_probe/README.md) |
| pic should be PIL Image or ndarray, Got numpy.ndarray：CSV 表格别走图像 ToTensor | [j050608_table_tensor_route](packages/j050608_table_tensor_route/README.md) |
| CUDA error: an illegal memory access was encountered：LSTM 分配 hidden 的行可能只是后续报错点 | [j050608_lstm_state_origin](packages/j050608_lstm_state_origin/README.md) |
| cudaGetDeviceCount Error 804：检查 forward compatibility 库是否适用于当前 GPU | [j050608_cuda_compat_path](packages/j050608_cuda_compat_path/README.md) |
| nll_loss_forward_reduce_cuda_kernel_2d_index not implemented for Int：类别标签要用 int64 | [j050608_int32_target_bridge](packages/j050608_int32_target_bridge/README.md) |
| IndexError: index out of range in self：BERT 先查 token ID 与 embedding 表大小 | [j050608_embedding_id_boundary](packages/j050608_embedding_id_boundary/README.md) |
| cuDNN error: CUDNN_STATUS_INTERNAL_ERROR：长时间 DQN/LSTM 训练先保留失败前证据 | [j050608_replay_state_boundary](packages/j050608_replay_state_boundary/README.md) |
| ModuleNotFoundError: No module named 'torchvision'：在失败脚本的解释器里安装匹配包 | [j050608_vision_interpreter_anchor](packages/j050608_vision_interpreter_anchor/README.md) |
| Expected 4-dimensional input, got [3,224,224]：单张图片也要保留 batch 维 | [j050608_singlebatch_049](packages/j050608_singlebatch_049/README.md) |
| cannot assign module before Module.__init__() call：先初始化父类再挂载子层 | [j050608_module_init_order](packages/j050608_module_init_order/README.md) |
| Expected indices to have scalar type Long：MovieLens 的负采样 ID 显式设为 long | [j050608_negative_id_contract](packages/j050608_negative_id_contract/README.md) |
| CUDA error: no kernel image is available for execution on the device：核对 GPU 架构与构建 | [j050608_gpu_arch_route](packages/j050608_gpu_arch_route/README.md) |
| ncclSystemError: System call failed：A100 环境先区分架构支持和 InfiniBand 资源错误 | [j050608_nccl_layer_probe](packages/j050608_nccl_layer_probe/README.md) |
| NameError: name '_C' is not defined：Notebook 与 IDE 先对齐 torch 安装环境 | [j050608_kernel_extension_origin](packages/j050608_kernel_extension_origin/README.md) |
| forward() got an unexpected keyword argument 'labels'：先查实际 BERT 类与接口 | [j050608_bert_labels_interface](packages/j050608_bert_labels_interface/README.md) |
| result type Float can't be cast to the desired output type Long：BCE 标签应为浮点 | [j050608_bce_float_target](packages/j050608_bce_float_target/README.md) |
| 'numpy.ndarray' object has no attribute 'numpy'：保存时已经转换，绘图时直接转轴 | [j050608_array_export_once](packages/j050608_array_export_once/README.md) |
| forward() missing 1 required positional argument: 'hidden'：GRU 可视化也要传真实状态 | [j050608_gru_call_signature](packages/j050608_gru_call_signature/README.md) |
| could not determine the shape of object type 'DataFrame'：Dask 先物化数值列再转 Tensor | [j050608_dataframe_numeric_bridge](packages/j050608_dataframe_numeric_bridge/README.md) |
| Kernel size can't greater than actual input size (1017 x 1)：逐层追踪被池化压扁的宽度 | [j050608_spatial_width_trace](packages/j050608_spatial_width_trace/README.md) |
| '_MultiProcessingDataLoaderIter' object has no attribute 'next'：使用 next(iterator) | [j050608_batchnext_061](packages/j050608_batchnext_061/README.md) |
| ImportError: No module named 'torchtext'：按 torch 版本选择兼容 torchtext | [j050608_text_package_anchor](packages/j050608_text_package_anchor/README.md) |
| ValueError: can’t optimize a non-leaf Tensor：直接在目标设备创建待优化张量 | [j050608_leafparam_063](packages/j050608_leafparam_063/README.md) |
| expected input[3,1,224,224] to have 3 channels：原帖把 batch 维加在了错误位置 | [j050608_rgb_batch_axis](packages/j050608_rgb_batch_axis/README.md) |
| shape ‘[-1, 400]’ is invalid for input of size 87616：别照搬 CIFAR10 的展平特征数 | [j050608_flatten_feature_contract](packages/j050608_flatten_feature_contract/README.md) |
| WinError 126 加载 fbgemm.dll 失败：文件存在时查它的依赖 DLL | [j050608_fbgemm_dependency_probe](packages/j050608_fbgemm_dependency_probe/README.md) |
| GET was unable to find an engine to execute this computation：先独立重放 Swin 的首层卷积 | [j050608_patch_projection_probe](packages/j050608_patch_projection_probe/README.md) |
| You tried to install "pytorch"：pip 的包名是 torch | [j050608_torch_distribution_route](packages/j050608_torch_distribution_route/README.md) |
| No module named 'tensorboard.summary'; 'tensorboard' is not a package：先重命名自己的 tensorboard.py | [j050608_tensorboard_shadow_route](packages/j050608_tensorboard_shadow_route/README.md) |
| multi-target not supported：CrossEntropyLoss 的 one-hot 标签先还原成类别索引 | [j050608_classindex_070](packages/j050608_classindex_070/README.md) |
| batch must contain tensors, numbers, dicts or lists; found object：先检查 Dataset 返回值 | [j050608_object_batch_boundary](packages/j050608_object_batch_boundary/README.md) |
| module 'torchtext.data' has no attribute 'Field'：0.9 的旧接口迁到 legacy | [j050608_legacy_field_route](packages/j050608_legacy_field_route/README.md) |
| NCCL 2.7.8 unhandled cuda error：从 DDP 初始化广播前检查每个 rank 的设备 | [j050608_ddp_rank_binding](packages/j050608_ddp_rank_binding/README.md) |
| running_mean should contain 64 elements not 96：改输入卷积时保留后续 BatchNorm 通道 | [j050608_stem_channel_contract](packages/j050608_stem_channel_contract/README.md) |
| Sizes of tensors must match except in dimension 2：把 [71,32,1] 补到 [100,32,1] 应沿 dim=0 | [j050608_sequence_pad_axis](packages/j050608_sequence_pad_axis/README.md) |
| file not found: archive/data.pkl：先确认 cacheddata.pth 的真实文件格式 | [j050608_archive_payload_probe](packages/j050608_archive_payload_probe/README.md) |
| some of the strides of a given numpy array are negative：flip 后先复制再 from_numpy | [j050608_stridebridge_077](packages/j050608_stridebridge_077/README.md) |
| RuntimeError: No CUDA GPUs are available：在训练进程里核对可见性，不要在 Python 中运行 nvcc | [j050608_training_cuda_probe](packages/j050608_training_cuda_probe/README.md) |
| addmm_impl_cpu_ not implemented for Half：CPU 相似度计算先显式转 float32 | [j050608_cpu_half_bridge](packages/j050608_cpu_half_bridge/README.md) |
| file distilroberta-tokenizer/config.json not found：区分旧 AutoTokenizer 推断与分词文件 | [j050608_local_tokenizer_roundtrip](packages/j050608_local_tokenizer_roundtrip/README.md) |
| ValueError: too many dimensions 'str'：BERT 情感标签先映射为整数类别 | [j050608_sentiment_label_bridge](packages/j050608_sentiment_label_bridge/README.md) |
| mat1 and mat2 shapes cannot be multiplied (32x119072 and 800x300)：Linear 输入维数来自卷积输出 | [j050608_poolhead_082](packages/j050608_poolhead_082/README.md) |
| RuntimeError: expected scalar type Float but found Byte：表格读出的图像先转浮点 | [j050608_byte_feature_bridge](packages/j050608_byte_feature_bridge/README.md) |
| cannot import name 'Batch' from 'torchtext.data'：Lightning 的间接依赖也要成套匹配 | [j050608_lightning_text_pair](packages/j050608_lightning_text_pair/README.md) |
| module must have parameters on cuda:0 but found cuda:2：DataParallel 主卡与模型位置要一致 | [j050608_dataparallel_primary](packages/j050608_dataparallel_primary/README.md) |
| expanded size (4) must match existing size (2)：expand 只能扩展单例维 | [j050608_repeat_order_bridge](packages/j050608_repeat_order_bridge/README.md) |
| 'DataLoader' object is not subscriptable：Subset 要包 Dataset，不要包 loader | [j050608_subset_dataset_route](packages/j050608_subset_dataset_route/README.md) |
| Can't pickle local object ...<lambda>：Windows worker 的变换函数放到模块顶层 | [j050608_spawnrgb_088](packages/j050608_spawnrgb_088/README.md) |
| ModuleNotFoundError: No module named 'torch._C'：检查扩展文件与包路径 | [j050608_torch_extension_abi](packages/j050608_torch_extension_abi/README.md) |
| img should be PIL Image. Got torch.Tensor：旧 torchvision 把翻转放在 ToTensor 前 | [j050608_pil_transform_order](packages/j050608_pil_transform_order/README.md) |
| grad can be implicitly created only for scalar outputs：修复 stack 后还要选择求导目标 | [j050608_vector_grad_objective](packages/j050608_vector_grad_objective/README.md) |
| Calculated output size (128x0x0)：UNet 在池化前已只剩 1×1 | [j050608_unet_pool_boundary](packages/j050608_unet_pool_boundary/README.md) |
| output shape [1,224,224] doesn't match broadcast [3,224,224]：Caltech 读取时统一 RGB | [j050608_rgb_loader_path](packages/j050608_rgb_loader_path/README.md) |
| Distributed package doesn't have NCCL built in：SLURM 作业先确认没有装成 CPU 版 | [j050608_job_nccl_build](packages/j050608_job_nccl_build/README.md) |
| unsupported format string passed to torch.FloatTensor.__format__：整张量设打印精度，单值用 item | [j050608_tensor_format_route](packages/j050608_tensor_format_route/README.md) |
| OSError: [Errno 24] Too many open files：两个 DataLoader 可以 zip，先查文件描述符 | [j050608_paired_loader_resource](packages/j050608_paired_loader_resource/README.md) |
| libtorch_python.so: cannot open shared object file：文件缺失时先修复 torch 安装 | [j050608_torch_library_inventory](packages/j050608_torch_library_inventory/README.md) |
| only batches of spatial targets supported：三通道分割 one-hot 转为每像素类别编号 | [j050608_segindex_098](packages/j050608_segindex_098/README.md) |
| ValueError: optimizer got an empty parameter list：Linear 放在普通 list 里为什么找不到参数 | [j050608_modulelist_register](packages/j050608_modulelist_register/README.md) |
| Expected input batch_size (1) to match target batch_size (4)：先找模型里丢失的 batch 维 | [j050608_batch_axis_preserve](packages/j050608_batch_axis_preserve/README.md) |
