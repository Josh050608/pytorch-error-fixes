import sys
import sysconfig
import platform
print("implementation:", platform.python_implementation())
print("python ABI:", sysconfig.get_config_var("SOABI"))
print("platform tag base:", sysconfig.get_platform())
print("system:", platform.platform())
print("executable:", sys.executable)
