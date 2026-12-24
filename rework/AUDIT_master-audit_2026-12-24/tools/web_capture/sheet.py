import sys,glob,os
from PIL import Image,ImageDraw
D="G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/screens/dashboard/"
out=sys.argv[1];cols=int(sys.argv[2]);w=int(sys.argv[3]);ims=[]
for n in sys.argv[4:]:
    im=Image.open(D+n+".png").convert("RGB");im=im.resize((w,round(im.height*w/im.width)));im=im.crop((0,0,w,min(im.height,int(w*1.6))));ImageDraw.Draw(im).rectangle((0,0,8*len(n)//1,12),fill="yellow");ImageDraw.Draw(im).text((1,0),n,fill="red");ims.append(im)
rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
S=Image.new("RGB",(w*cols+4*cols,sum(max(i.height for i in r)+4 for r in rows)),"magenta");y=0
for r in rows:
    for k,i in enumerate(r): S.paste(i,(k*(w+4),y))
    y+=max(i.height for i in r)+4
S.save(out)
