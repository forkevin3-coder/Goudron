import sys,glob,os
from PIL import Image
from collections import Counter
R,C,E=sys.argv[1:4]
ids={'10':'d_lag','11':'d_yap','12':'d_sav','13':'d_sma','14':'d_den','15':'d_yav','16':'d_wor'}
x0,y0,x1,y1=576,214,688,326   # ancien carré + 3 px de marge
for f in sorted(glob.glob(R+'/*.png')):
    im=Image.open(f).convert('RGBA'); n=os.path.basename(f)
    ring=[im.getpixel((x,y)) for x in range(x0-6,x1+6) for y in (y0-4,y1+4)]+[im.getpixel((x,y)) for y in range(y0,y1) for x in (x0-4,x1+4)]
    base=Counter(ring).most_common(1)[0][0]
    im.paste(base,(x0,y0,x1+1,y1+1))
    cr=Image.open(f'{E}/{ids[n[:2]]}.png').convert('RGBA'); cr=cr.crop(cr.getbbox()); s=100/max(cr.size)
    cr=cr.resize((round(cr.width*s),round(cr.height*s)),Image.LANCZOS)
    im.alpha_composite(cr,(582+(100-cr.width)//2,220+(100-cr.height)//2))
    im.save(f'{C}/{n}')
print('ok')