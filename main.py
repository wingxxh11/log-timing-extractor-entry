import os, re
e = os.environ
os.chdir(e['MAKEFUN_INPUT_DIR'])
n, = os.listdir()
open(e['MAKEFUN_OUTPUT_DIR'] + '/' + n[:-2] + 'out', 'w').write(str(sum(map(int, re.findall(r'took=(\d+)ms', open(n).read())))))