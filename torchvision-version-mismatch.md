---
title: "Fix PyTorch native-library load & version/ABI mismatch errors (undefined symbol, torchvision::nms does not exist, DLL load failed, and more)"
description: "These errors all mean the same thing: PyTorch — or a compiled companion like torchvision, torchaudio, torchtext, or a custom C++/CUDA extension — has a nat"
---

# Fix PyTorch native-library load & version/ABI mismatch errors (undefined symbol, torchvision::nms does not exist, DLL load failed, and more)

These errors all mean the same thing: PyTorch — or a compiled companion like torchvision, torchaudio, torchtext, or a custom C++/CUDA extension — has a native library that fails to load or bind, almost always because of a version, CUDA-build, or ABI mismatch between the pieces. The exact message varies, but the fix is to get a matching, correctly-built set of packages.

Each section below is one sub-cause with a fix, followed by the exact error messages it covers (so you can find your line verbatim).

## torchvision / torch native operators fail to register

torchvision ships prebuilt C++ operators that link against one specific `torch` build. When the installed `torch` and `torchvision` don't match, those operators never register. **Fix:** reinstall a matching `torch`+`torchvision` pair with the same CUDA tag from the official index (https://pytorch.org/get-started/previous-versions/), e.g. `pip install torch==2.3.1 torchvision==0.18.1 --index-url https://download.pytorch.org/whl/cu121`. Install both in one command so the resolver picks a compatible pair; don't mix `pip` and `conda`.

**Error messages this covers:**

- `RuntimeError: operator torchvision::nms does not exist`

## undefined symbol on import (ABI mismatch)

An **ABI mismatch**: a compiled extension (`torchvision`, `torchaudio`, `torchtext`, `detectron2`, a custom `_C` op, or a libtorch build) was compiled against a *different* `torch` than the one imported, so a C++ symbol it needs is missing. **Fix:** rebuild or reinstall the extension against your exact installed `torch` version/CUDA build; never carry a prebuilt extension across a `torch` upgrade.

**Error messages this covers:**

- `ImportError: .../libtorch_cpu.so: undefined symbol: iJIT_NotifyEvent`
- `ImportError: .../libtorch.so.1: undefined symbol: nvrtcGetProgramLogSize`
- `ImportError: .../load_textures.cpython-37m-x86_64-linux-gnu.so: undefined symbol: THPVariableClass`
- `OSError: .../_version_cpu.so: undefined symbol: _ZN5torch3jit17parseSchemaOrNameERKSs`
- `ImportError: .../libtorch_cuda.so: undefined symbol: cudnnSetDropoutDescriptor`
- `ImportError: .../tensor_export.cpython-310-x86_64-linux-gnu.so: undefined symbol: _ZN8pybind116detail11type_casterIN2at6TensorEvE4castERKS3_NS_19return_value_policyENS_6handleE`
- `ImportError: .../libTHD.so.1: undefined symbol: _ZN4thpp8THTensorIcEC1EP13THLongStorageS3_`
- `ImportError: .../_C.cpython-36m-x86_64-linux-gnu.so: undefined symbol: _ZN4thpp10THCSTensorIlEC1EP8THCStateP14THCSLongTensor`
- `ImportError: .../libtorch.so.1: undefined symbol: _ZTIN2at10TensorImplE`
- `ImportError: .../libtorch.so: Undefined symbol "cpuinfo_isa"`
- `ImportError: .../libtorch_cuda.so: undefined symbol: ncclCommRegister`
- `ImportError: .../libcusparse.so.12: undefined symbol: __nvJitLinkComplete_12_4, version libnvJitLink.so.12`
- `ImportError: .../libsycl.so.8: undefined symbol: urBindlessImagesImportExternalMemoryExp, version LIBUR_LOADER_0.10`
- `ImportError: .../_XLAC.cpython-36m-x86_64-linux-gnu.so: undefined symbol: _ZN2at6native6einsumENSt7__cxx1112basic_stringIcSt11char_traitsIcESaIcEEEN3c108ArrayRefINS_6TensorEEE`
- `ImportError: .../fused_layer_norm_cuda.cpython-38-x86_64-linux-gnu.so: undefined symbol: _ZN8pybind116detail11type_casterIN3c108ArrayRefIlEEvE4loadENS_6handleEb`

## DLL load failed / module could not be found (Windows)

On Windows, `torch`'s native DLLs failed to load. **Fix:** install the matching **Visual C++ Redistributable**, install a `torch` wheel whose CUDA tag matches your driver (or the CPU wheel), and make sure no half-installed `torch` / mixed 32-vs-64-bit Python is on the path.

**Error messages this covers:**

- `ImportError: DLL load failed: The specified module could not be found.`
- `OSError: [WinError 126] The specified module could not be found`
- `ImportError: DLL load failed: 找不到指定的模块。`
- `OSError: [WinError 193] %1 is not a valid Win32 application`
- `ImportError: DLL load failed: The operating system cannot run %1.`
- `OSError: [WinError 126] 指定されたモジュールが見つかりません。`
- `OSError: [WinError 126] No se puede encontrar el módulo especificado. Error loading "...\shm.dll" or one of its dependencies.`

## cannot open shared object / relocation error (missing or wrong native lib)

A native library `torch` depends on (a CUDA runtime lib like `libcudart.so.X`, or a `torch` lib) is missing or the wrong version. **Fix:** use a `pip` wheel that bundles its own CUDA (`--index-url .../cuXXX`), or install the matching CUDA toolkit; ensure `LD_LIBRARY_PATH` points at the right runtime and versions line up.

**Error messages this covers:**

- `ImportError: libcudart.so.9.0: cannot open shared object file: No such file or directory`
- `OSError: libcudart.so.12: cannot open shared object file: No such file or directory`
- `ImportError: libcupti.so.11.7: cannot open shared object file: No such file or directory`
- `OSError: Error relocating .../libgomp-a34b3233.so.1: pthread_attr_setaffinity_np: symbol not found`
- `OSError: .../libtorch_global_deps.so: cannot open shared object file: No such file or directory`
- `ImportError: libcudnn-a2b758a6.so.7.0.3: cannot open shared object file: No such file or directory`
- `ImportError: libcurand.so.8.0: cannot open shared object file: No such file or directory`
- `RuntimeError: Error in dlopen or dlsym: libcaffe2_nvrtc.so: cannot open shared object file: No such file or directory`
- `OSError: libmpi_cxx.so.20: cannot open shared object file: No such file or directory````
- `ImportError: libc10_cuda.so: cannot open shared object file: No such file or directory`
- `OSError: libcublas.so.11: cannot open shared object file: No such file or directory`
- `OSError: libtorch_cuda_cpp.so: cannot open shared object file: No such file or directory`
- `ImportError: libiomp5.so: cannot open shared object file: No such file or directory`
- `ImportError: libmklml_intel.so: cannot open shared object file: No such file or directory`
- `ImportError: libtorch_cpu.so: cannot open shared object file: No such file or directory`
- `OSError: libmkl_intel_lp64.so.1: cannot open shared object file: No such file or directory`
- `ImportError: /home/**.../utils.so: cannot open shared object file: No such file or directory`
- `OSError: libtorch_cuda.so: cannot open shared object file: No such file or directory`
- `OSError: libnvJitLink.so.12: cannot open shared object file: No such file or directory`

## version `GLIBCXX_...` / `GLIBC_...` not found

The `torch` binary needs a newer `libstdc++` / `glibc` than the system provides. **Fix:** update `libstdc++6` (or install via a conda env that ships a newer `libstdc++`), or install an older `torch` build compiled against your system's toolchain.

**Error messages this covers:**

- `ImportError: .../libc.so.6: version `GLIBC_2.7' not found (required by .../libTH.so.1)`
- `ImportError: /usr/lib/x86_64-linux-gnu/libstdc++.so.6: version `GLIBCXX_3.4.29' not found (required by .../_ckdtree.cpython-38-x86_64-linux-gnu.so)`
- `ImportError: .../libc.so.6: version `GLIBC_2.14' not found (required by XXX.../_C.cpython-36m-x86_64-linux-gnu.so)`

## Torch not compiled with CUDA enabled

The **CPU-only** build of `torch` is installed but CUDA is being used. **Fix:** reinstall the CUDA build, e.g. `pip install torch --index-url https://download.pytorch.org/whl/cu121`, and verify with `python -c "import torch; print(torch.cuda.is_available())"`.

**Error messages this covers:**

- `AssertionError: Torch not compiled with CUDA enabled`
- `RuntimeError: fft: ATen not compiled with MKL support`

## torch._C / _C not defined / failed to load C extensions

`torch`'s compiled `_C` extension didn't load — usually a broken/partial install or a build/ABI mismatch. **Fix:** fully uninstall and reinstall `torch` from the official index in a clean environment; don't run from inside the `torch` source tree.

**Error messages this covers:**

- `ImportError: dlopen(.../_C.cpython-38-darwin.so, 2): Library not loaded: @rpath/libc++.1.dylib`
- `ModuleNotFoundError: No module named 'torch._C'`
- `ModuleNotFoundError: No module named 'torch._C._distributed_c10d'; 'torch._C' is not a package`
- `AttributeError: 'torch._C._CudaDeviceProperties' object has no attribute 'gcnArchName'`
- `ImportError: dlopen(.../_C.cpython-313-darwin.so, 0x0002): Symbol not found: __ZN4absl12lts_2024072212log_internal10LogMessagelsIiLi0EEERS2_RKT_`
- `ImportError: dlopen(.../_C.cpython-37m-darwin.so, 9): Library not loaded: .../libomp.dylib`
- `ImportError: cannot import name 'Backend' from 'torch._C._distributed_c10d' (unknown location)`
- `ImportError: Failed to load PyTorch C extensions:`

## Other variants of the same root cause

Rarer messages with the same underlying cause; the fixes above apply.

- `NameError: name '_C' is not defined`
- `RuntimeError: Didn't find engine for operation quantized::linear_prepack NoQEngine`
- `RuntimeError: Distributed package doesn't have NCCL built in`
- `OSError: [WinError 1114] A dynamic link library (DLL) initialization routine failed`
- `FileNotFoundError: Could not find module '...\caffe2_detectron_ops.dll' (or one of its dependencies). Try using the full path with constructor syntax.`
- `OSError: [WinError 127] Error loading "...\torch_python.dll" or one of its dependencies.`
- `ImportError: No module named _C`
- `ModuleNotFoundError: No module named 'pycocotools._mask'`
- `AttributeError: module 'torch' has no attribute 'rand'`
- `RuntimeError: cuDNN version mismatch: PyTorch was compiled against 7102 but linked against 7604`
- `RuntimeError: error in LoadLibraryA`
- `AttributeError: 'Conv3d' object has no attribute 'padding_mode'`
- `ImportError: cannot import name 'int_classes' from 'torch._six' (/scratch3/venv/proxy/lib/python3.8/site-packages/torch/_six.py)`
- `RuntimeError: Cuda extensions are being compiled with a version of Cuda that does not match the version used to compile Pytorch binaries. Pytorch binaries were compiled with Cuda 1`
- `AttributeError: module 'torchvision.models' has no attribute 'vit_b_16'`
- `RuntimeError: cuDNN version incompatibility: PyTorch was compiled against (8, 3, 2) but linked against (8, 0, 5)`
- `RuntimeError: CUDA error: the provided PTX was compiled with an unsupported toolchain.`
- `RuntimeError: PyTorch was compiled without NumPy support`
- `ImportError: dynamic module does not define module export function (PyInit__warp_ctc)`
- `RuntimeError: Not compiled with GPU support (nms)`
- `RuntimeError: Calling torch.linalg.cholesky on a CPU tensor requires compiling PyTorch with LAPACK. Please use PyTorch built with LAPACK support.`
- `RuntimeError: Calling torch.geqrf on a CPU tensor requires compiling PyTorch with LAPACK. Please use PyTorch built with LAPACK support.`
- `AssertionError: libcuda.so cannot found!`

## Root cause

PyTorch's compiled operators and its companions link against a *specific* torch version and CUDA/ABI build. Mixed pip/conda installs, an upgraded torch without reinstalling its companions, a CPU/cu118/cu121 mix, a missing CUDA runtime lib, or an out-of-date system libstdc++ all break that link and surface as one of the messages above. Aligning the versions and CUDA build — installed together, from the official index — resolves them.

---

*Knowledge-base reference: `PXKB-VMX7A1`. Compiled from community-confirmed resolutions across StackOverflow, the PyTorch forum, and GitHub issues. Sample discussions: https://discuss.pytorch.org/t/cannot-import-torch-on-jupyter-notebook/79334 , https://discuss.pytorch.org/t/need-torch-compiled-with-cuda-enabled/168524 , https://discuss.pytorch.org/t/urgent-help-required-installed-self-compiled-pytorch-cuda-enabled-pointnet2-extension-module-have-conflicting-cuda-library-so-file-version-requirements-when-imported-in-python-3-6/106247 , https://stackoverflow.com/questions/50368390/dll-files-error-in-using-pytorch , https://stackoverflow.com/questions/61525299/cannot-import-torch-image-not-found , https://stackoverflow.com/questions/77633160/name-c-is-not-defined .*
