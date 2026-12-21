import os
import re
os.chdir(os.environ.get('MAKEFUN_INPUT_DIR'))
rows, = os.listdir()
row = sum(map(int, re.findall(r'took=(\d+)ms', open(rows).read())))
os.chdir(os.environ.get('MAKEFUN_OUTPUT_DIR'))
open(rows[:-2]+'out', 'w').write(str(row))