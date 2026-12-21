import os,json,subprocess
from PIL import Image,ImageOps
from concurrent.futures import ThreadPoolExecutor
from projects import *
Image.MAX_IMAGE_PIXELS=None
SRC="/Volumes/T7 Shield/PORTFOLIO/COLLECT"; OUT="../site/media"; os.makedirs(OUT,exist_ok=True)
items=json.load(open('items.json'))
def run(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
def one(i):
    p=os.path.join(SRC,items[i][0]); ext=p.rsplit('.',1)[-1].lower(); b=f"{OUT}/{i}"
    meta=f"{b}.json"
    if os.path.exists(meta): return
    if ext in ('mp4','mov','gif'):
        vf="scale='if(gt(iw,ih),min(1280,iw),-2)':'if(gt(iw,ih),-2,min(1280,ih))',crop=trunc(iw/2)*2:trunc(ih/2)*2,format=yuv420p"
        run('-i',p,'-vf',vf,'-c:v','libx264','-crf','28','-preset','medium','-movflags','+faststart',
            *(['-an'] if ext=='gif' else ['-c:a','aac','-b:a','96k']),b+'.mp4')
        d=float(subprocess.run(['ffprobe','-v','quiet','-show_entries','format=duration','-of','csv=p=0',b+'.mp4'],capture_output=True,text=True).stdout)
        run('-ss',str(d*0.45),'-i',b+'.mp4','-frames:v','1',b+'.png')
        im=Image.open(b+'.png').convert('RGB'); os.remove(b+'.png')
        im.save(b+'-s.webp',quality=78); m=dict(v=1,w=im.width,h=im.height)
    else:
        im=ImageOps.exif_transpose(Image.open(p))
        if im.mode in ('RGBA','LA','P'):
            im=im.convert('RGBA'); bg=Image.new('RGB',im.size,'white'); bg.paste(im,mask=im.split()[3]); im=bg
        im=im.convert('RGB')
        big=im.copy(); big.thumbnail((2000,2400),Image.LANCZOS); big.save(b+'.webp',quality=82)
        im=big.copy(); im.thumbnail((900,1400),Image.LANCZOS); im.save(b+'-s.webp',quality=78)
        m=dict(v=0,w=im.width,h=im.height)
    json.dump(m,open(meta,'w'))
ids=sorted({i for p in F+O for i in p['items']+[p['cover']] if isinstance(i,int)}|{i for i,_ in REEL})
if os.path.exists('cu.json'):
    ids=sorted(set(ids)|{b[1] for rows in json.load(open('cu.json')).values() for r in rows for c in r['cols'] for b in c[2] if b[0]=='img'})
with ThreadPoolExecutor(4) as ex: list(ex.map(one,ids))
# video giới thiệu đầu trang: ../../Title/1920x1080.mp4
if not os.path.exists(OUT+'/reel.mp4'):
    run('-i','../../Title/1920x1080.mp4','-an','-c:v','libx264','-crf','22','-pix_fmt','yuv420p','-movflags','+faststart',OUT+'/reel.mp4')
    run('-ss','9.5','-i',OUT+'/reel.mp4','-frames:v','1',OUT+'/reel.jpg')
print(len(ids),'file xong')
