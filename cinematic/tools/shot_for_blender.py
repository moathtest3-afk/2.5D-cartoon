"""shot_for_blender.py SHOT.json OUT.json | --frames : our shot.json -> the cinematic project's. The plates are rendered wider than the film camera, so its edges never run out of picture."""
import json, sys
J = json.load(open(sys.argv[1])); N = J['frames']
if sys.argv[2] == '--frames': print(*[1 + round(p*(N-1)) for p in J.get('plates', [0, .5, 1])]); sys.exit()
J['lens'] = J['lens']*J.get('plate_wider', .885); J['solve'] = ''; J['float'] = 0; json.dump(J, open(sys.argv[2], 'w'), indent=1)
