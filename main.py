import os, re
n, = os.listdir(os.environ.get("MAKEFUN_INPUT_DIR"))
open(os.environ.get("MAKEFUN_OUTPUT_DIR")+'/'+n[:-2]+'out', 'w').write(str(sum(map(int, re.findall(r"took=(\d+)ms", open(os.environ.get("MAKEFUN_INPUT_DIR")+'/'+n).read())))))