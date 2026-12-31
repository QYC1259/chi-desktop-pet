from PIL import Image, ImageFilter, ImageDraw
import numpy as np
SRC='/home/hatch/workspace/desktop-pet-standalone'
idle=Image.open(f'{SRC}/chi_idle.png').convert('RGBA')
walk=Image.open(f'{SRC}/chi_walk1.png').convert('RGBA')
def leg_mask(side):
    if side=='L': pts=[(378,196,230),(398,194,231),(415,192,228),(430,193,226),(450,198,222),(474,204,225)]
    else: pts=[(378,248,282),(398,247,284),(415,249,284),(430,250,282),(450,255,281),(474,251,275)]
    m=Image.new('L',(480,480),0); d=ImageDraw.Draw(m)
    d.polygon([(p[1],p[0]) for p in pts]+[(p[2],p[0]) for p in reversed(pts)],fill=255)
    return m.filter(ImageFilter.GaussianBlur(0.8))
def extract(side):
    m=np.array(leg_mask(side)).astype(float)/255
    arr=np.array(idle).astype(float); arr[:,:,3]=np.minimum(arr[:,:,3],m*255)
    return Image.fromarray(arr.astype('uint8'))
legs={'L':extract('L'),'R':extract('R')}; pivots={'L':(212,406),'R':(266,406)}
def base2():
    arr=np.array(idle).astype(float)
    for side in 'LR':
        m=np.array(leg_mask(side).filter(ImageFilter.MaxFilter(5))).astype(float)/255
        arr[:,:,3]*=(1-m)
    top=np.array(walk).astype(float)
    for y in range(0,412):
        t=1.0 if y<=398 else max(0.0,(412-y)/14)
        a=top[y,:,3]/255*t
        for c in range(3): arr[y,:,c]=top[y,:,c]*a+arr[y,:,c]*(1-a)
        arr[y,:,3]=np.maximum(arr[y,:,3],top[y,:,3]*t)
    return Image.fromarray(arr.astype('uint8'))
BASE=base2()
def transform_leg(side,angle,lift=0,stretch=1.0):
    leg=legs[side]; px,py=pivots[side]
    if stretch!=1.0:
        leg=leg.transform((480,480),Image.AFFINE,(1,0,0,0,1/stretch,py-py/stretch),resample=Image.BICUBIC)
    rot=leg.rotate(angle,center=(px,py),resample=Image.BICUBIC)
    if lift:
        out=Image.new('RGBA',(480,480),(0,0,0,0)); out.alpha_composite(rot,(0,-lift)); return out
    return rot
def make(la,ll,ls,ra,rl,rs):
    img=BASE.copy(); order=[('L',la,ll,ls),('R',ra,rl,rs)]; order.sort(key=lambda t:-t[1])
    for side,a,l,s in order: img.alpha_composite(transform_leg(side,a,l,s))
    arr=np.array(img).astype(float); barr=np.array(BASE).astype(float)
    for y in range(396,418):
        t=1.0 if y<=408 else (418-y)/10
        a=barr[y,:,3]/255*t
        for c in range(3): arr[y,:,c]=barr[y,:,c]*a+arr[y,:,c]*(1-a)
        arr[y,:,3]=np.maximum(arr[y,:,3],barr[y,:,3]*t)
    return Image.fromarray(arr.astype('uint8'))
def bottom(img):
    a=np.array(img)[:,:,3]>10; ys=np.where(a.any(axis=1))[0]; return int(ys.max())
# tune back-leg stretch so bottom == 474 (inclusive)
FRAMES={'walk1':(-26,7,0.98,18,0,None),'walk2':(-6,14,0.92,5,0,1.0),
        'walk3':(18,0,None,-26,7,0.98),'walk4':(5,0,1.0,-6,14,0.92)}
for name,(la,ll,ls,ra,rl,rs) in FRAMES.items():
    if ls is None or rs is None:
        best=None
        for s in np.arange(0.98,1.10,0.005):
            img=make(la,ll,s if ls is None else ls,ra,rl,s if rs is None else rs)
            b=bottom(img)
            if best is None or abs(b-474)<abs(best[1]-474): best=(s,b)
        if ls is None: ls=best[0]
        if rs is None: rs=best[0]
        print(name,'stretch',round(float(best[0]),3),'bottom',best[1])
    img=make(la,ll,ls,ra,rl,rs)
    img.save(f'/tmp/walkgen/out/chi_{name}.png')
    img.transpose(Image.FLIP_LEFT_RIGHT).save(f'/tmp/walkgen/out/chi_{name}_flip.png')
    a=np.array(img)[:,:,3]>10; ys,xs=np.where(a)
    print(name,'bbox x',xs.min(),xs.max(),'cx',(xs.min()+xs.max())/2,'bottom',ys.max())
sheet=Image.new('RGB',(480*4,480+260),(240,244,248))
for i,name in enumerate(FRAMES):
    im=Image.open(f'/tmp/walkgen/out/chi_{name}.png')
    sheet.paste(im,(i*480,0),im)
    crop=im.crop((140,330,340,480)).resize((400,300),Image.NEAREST)
    sheet.paste(crop,(i*480+40,480),crop)
    d=ImageDraw.Draw(sheet); d.line([(i*480,475),(i*480+480,475)],fill=(255,0,0),width=2)
sheet.save('/tmp/walkgen/preview.png'); print('ok')
