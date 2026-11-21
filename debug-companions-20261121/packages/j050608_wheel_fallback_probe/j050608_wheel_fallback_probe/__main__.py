import sys
import platform
import struct
print("python:", sys.executable, sys.version)
print("platform:", platform.machine(), struct.calcsize("P") * 8)
