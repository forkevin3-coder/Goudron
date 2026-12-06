def lab(c):
    def f(x):
        x/=255; return x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4
    r,g,b=map(f,c)
    X=(0.4124*r+0.3576*g+0.1805*b)/0.95047; Y=0.2126*r+0.7152*g+0.0722*b; Z=(0.0193*r+0.1192*g+0.9505*b)/1.08883
    g_=lambda t: t**(1/3) if t>0.008856 else 7.787*t+16/116
    fx,fy,fz=g_(X),g_(Y),g_(Z); return (116*fy-16,500*(fx-fy),200*(fy-fz))
def dE(a,b):
    A,B=lab(a),lab(b); return sum((x-y)**2 for x,y in zip(A,B))**0.5
def D(sa,sb):
    ab=sum(w*min(dE(c,d) for d,_ in sb) for c,w in sa)/sum(w for _,w in sa)
    ba=sum(w*min(dE(c,d) for c,_ in sa) for d,w in sb)/sum(w for _,w in sb)
    return (ab+ba)/2