import sys,glob
from PIL import Image
d=sys.argv[1]; fs=sorted(glob.glob(d+'/test/*.png'))
w,h=180,320;cols=8;rows=(len(fs)+cols-1)//cols
o=Image.new('RGB',(w*cols,h*rows))
for i,f in enumerate(fs): o.paste(Image.open(f).resize((w,h)),((i%cols)*w,(i//cols)*h))
o.save(d+'/test/hoja.jpg')
