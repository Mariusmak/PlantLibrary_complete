import sys
from pathlib import Path
from PIL import Image
O=Path("G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/screens/desktop")
out,names=sys.argv[1],sys.argv[2:]
ims=[Image.open(O/f"{n}.png").convert("RGB") for n in names]
W,H=1000,625
s=Image.new("RGB",(W*2+10,(H+10)*((len(ims)+1)//2)),"magenta")
for i,im in enumerate(ims):
    k=min(W/im.width,H/im.height,1); im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS)
    s.paste(im,((W+10)*(i%2),(H+10)*(i//2)))
s.save(f"sheets/{out}.png")
