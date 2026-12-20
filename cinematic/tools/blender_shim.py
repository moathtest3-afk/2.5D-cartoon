"""Stands in for the `blender` program: runs `blender [file.blend] -b --python script.py -- args` on the pip package bpy,
so the cinematic project builds and renders on a machine with no Blender installed (cloud workspace, no GPU)."""
import os, runpy, sys, traceback
a = sys.argv[1:]
import bpy
pre = a[:a.index('--')] if '--' in a else a; script = None
for i, x in enumerate(pre):
    if x.endswith('.blend'): bpy.ops.wm.open_mainfile(filepath=os.path.abspath(x))
    if x == '--python': script = pre[i+1]
sys.argv = ['blender'] + a
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
code = 0
try: runpy.run_path(script, run_name='__main__')
except SystemExit as e: code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1); e.code and print(e.code)
except BaseException: traceback.print_exc(); code = 4
sys.stdout.flush(); sys.stderr.flush(); os._exit(code)
