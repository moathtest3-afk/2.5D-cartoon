"""relight.py IN.blend SHOT.json OUT.blend : new camera, sun and sky on a world that is already built, and the "remove" list applied. Seconds instead of a full rebuild.
Run inside the project folder (needs its lib/shot.py and shot.json)."""
import bpy, sys, json, os
src, sj, dst = sys.argv[1:4]; sys.path.insert(0, os.getcwd()); J = json.load(open(sj)); bpy.ops.wm.open_mainfile(filepath=src); rm = tuple(J.get('remove', []))
for o in list(bpy.data.objects):
    if o.type == 'CAMERA' or o.type == 'LIGHT' and o.data.type == 'SUN' or rm and (o.name.startswith(rm) or any(c.name.startswith(rm) for c in o.users_collection)): bpy.data.objects.remove(o)
from lib import shot
shot.setup_camera(); shot.setup_light(); bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(dst))
