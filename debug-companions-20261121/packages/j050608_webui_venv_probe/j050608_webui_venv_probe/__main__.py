import sys
import struct
import platform
print("version tuple:", tuple(sys.version_info[:3]))
print("pointer bits:", struct.calcsize("P") * 8)
print("machine:", platform.machine())
print("prefix/base prefix:", sys.prefix, getattr(sys, "base_prefix", sys.prefix))
