import sys
import struct
from importlib.metadata import distribution
package = distribution("torch")
library = package.locate_file("torch/lib/fbgemm.dll")
print("interpreter:", sys.executable)
print("bits:", struct.calcsize("P") * 8)
print("torch distribution:", package.version)
print("dll exists/path:", library.is_file(), library)
