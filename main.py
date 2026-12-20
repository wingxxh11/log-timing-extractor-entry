import os
import re
os.chdir(os.environ.get('MAKEFUN_INPUT_DIR'))
a, = os.listdir()
b = sum(map(int, re.findall(r'took=(\d+)ms', open(a).read())))
os.chdir(os.environ.get('MAKEFUN_OUTPUT_DIR'))
open(a[:-2] + 'out', 'w').write(str(b))