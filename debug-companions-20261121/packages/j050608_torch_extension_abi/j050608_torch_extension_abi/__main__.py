import sys
import sysconfig
import struct
import importlib.machinery
print("python:", sys.executable, sys.version)
print("bits:", struct.calcsize("P") * 8)
print("SOABI:", sysconfig.get_config_var("SOABI"))
print("accepted extension suffixes:", importlib.machinery.EXTENSION_SUFFIXES)
