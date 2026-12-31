import sys, os, glob
from PIL import Image, ImageDraw
def sheet(files, out, cols, w, label=True):
    ims=[Image.open(f).convert("RGB") for f in files]
    hs=[int(im.height*w/im.width) for im in ims]; h=max(hs)+22
    rows=(len(ims)+cols-1)//cols
    S=Image.new("RGB",(cols*(w+8)+8, rows*(h+8)+8),(128,128,128)); d=ImageDraw.Draw(S)
    for k,(im,f) in enumerate(zip(ims,files)):
        x=8+(k%cols)*(w+8); y=8+(k//cols)*(h+8)
        S.paste(im.resize((w,int(im.height*w/im.width))),(x,y+20)); d.rectangle((x,y,x+w,y+19),fill=(0,0,0)); d.text((x+3,y+4),os.path.basename(f)[:60],fill=(255,255,255))
    S.save(out); print(out,S.size)
if __name__=="__main__":
    out=sys.argv[1]; cols=int(sys.argv[2]); w=int(sys.argv[3]); files=[]
    for p in sys.argv[4:]: files+=sorted(glob.glob(p))
    sheet(files,out,cols,w)
