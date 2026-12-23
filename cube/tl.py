# جدول اللقطات بأوقاتها: PART=1 python3 tl.py zujaj
import sys,importlib.util,os
p=sys.argv[1]; sys.path.insert(0,'/root/cube'); sys.argv=['x']; sp=importlib.util.spec_from_file_location('st',f'/root/cube/{p}/story.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); f=m.f
