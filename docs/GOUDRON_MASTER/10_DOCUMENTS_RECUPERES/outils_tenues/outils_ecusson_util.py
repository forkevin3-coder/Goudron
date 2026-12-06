from PIL import Image
def recoller(im,fond,ref,x0=576,y0=214,x1=688,y1=326):
    im.paste(fond+(255,),(x0,y0,x1+1,y1+1))
    cr=Image.open(ref).convert('RGBA'); cr=cr.crop(cr.getbbox()); s=100/max(cr.size)
    cr=cr.resize((round(cr.width*s),round(cr.height*s)),Image.LANCZOS)
    im.alpha_composite(cr,(582+(100-cr.width)//2,220+(100-cr.height)//2)); return im