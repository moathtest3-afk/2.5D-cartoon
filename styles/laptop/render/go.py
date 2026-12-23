"""runs one script of code/ inside Blender on the graphics card"""
import sys,os,runpy
R=os.path.dirname(os.path.abspath(__file__)); a=sys.argv[sys.argv.index('--')+1:]
for p in(R+'/site',R+'/shim',R+'/code'): sys.path.insert(0,p)
os.environ['GPU']='1'; os.chdir(R+'/code'); sys.argv=a; runpy.run_path(R+'/code/'+a[0],run_name='__main__')
