# gỡ hình gần như giống hệt trong cùng một dự án
from PIL import Image,ImageChops,ImageStat
import json
def sig(i):
    m=json.load(open(f'../site/media/{i}.json'))
    return m['v'], m['w']/m['h'], Image.open(f'../site/media/{i}-s.webp').convert('RGB').resize((32,32),Image.LANCZOS)
def dedupe(ids):
    keep=[];out=[]
    for i in ids:
        v,a,im=sig(i)
        if any(v==v2 and abs(a-a2)<.03 and sum(ImageStat.Stat(ImageChops.difference(im,im2)).mean)/3<5 for v2,a2,im2 in keep): continue
        keep.append((v,a,im)); out.append(i)
    return out
