import math,subprocess,base64,unicodedata as U
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
D='/usr/share/fonts/truetype/noto/NotoSans'
W=62
def line(p,x0,y0,x1,y1):
    L=math.hypot(x1-x0,y1-y0);nx,ny=-(y1-y0)/L*W/2,(x1-x0)/L*W/2
    for i,q in enumerate([(x0+nx,y0+ny),(x1+nx,y1+ny),(x1-nx,y1-ny),(x0-nx,y0-ny)]):
        (p.moveTo if i==0 else p.lineTo)((round(q[0]),round(q[1])))
    p.closePath()
def dot(p,x,y,r=58):
    n=8;pts=[(round(x+r/math.cos(math.pi/n)*math.cos(-2*math.pi*(i+.5)/n)),round(y+r/math.cos(math.pi/n)*math.sin(-2*math.pi*(i+.5)/n))) for i in range(n)]
    on=[(round(x+r*math.cos(-2*math.pi*i/n)),round(y+r*math.sin(-2*math.pi*i/n))) for i in range(n)]
    p.moveTo(on[0])
    for i in range(n): p.qCurveTo(pts[i],on[(i+1)%n])
    p.closePath()
def curve(p,a,c,b):
    def off(s):
        d0=(c[0]-a[0],c[1]-a[1]);d1=(b[0]-c[0],b[1]-c[1]);o=[]
        for q,d in((a,d0),(c,(b[0]-a[0],b[1]-a[1])),(b,d1)):
            L=math.hypot(*d);o.append((round(q[0]-d[1]/L*W/2*s),round(q[1]+d[0]/L*W/2*s)))
        return o
    l,r=off(1),off(-1);p.moveTo(l[0]);p.qCurveTo(l[1],l[2]);p.lineTo(r[2]);p.qCurveTo(r[1],r[0]);p.closePath()
# Staveless runes, drawn between base line 0 and top line 700, after the published Haelsinge row.
T=700
S={'f':(300,lambda p:(line(p,150,0,150,600),dot(p,150,620))),
'u':(330,lambda p:curve(p,(100,480),(230,300),(230,0))),
'th':(280,lambda p:line(p,140,230,140,480)),
'r':(330,lambda p:curve(p,(100,480),(100,180),(230,0))),
'k':(300,lambda p:(line(p,150,340,150,T),dot(p,150,335))),
'h':(300,lambda p:(line(p,150,0,150,400),dot(p,150,410))),
'n':(400,lambda p:line(p,100,460,300,260)),
'i':(280,lambda p:line(p,140,0,140,T)),
'a':(400,lambda p:line(p,100,260,300,460)),
's':(280,lambda p:line(p,140,290,140,T)),
't':(400,lambda p:line(p,100,500,300,T)),
'b':(400,lambda p:line(p,100,0,300,200)),
'm':(300,lambda p:(dot(p,150,640),dot(p,150,480))),
'l':(400,lambda p:line(p,100,T,300,500)),
'R':(300,lambda p:(dot(p,150,60),dot(p,150,220)))}
PUA={k:chr(0xE100+i) for i,k in enumerate(S)}
def build():
    g={'.notdef':TTGlyphPen(None).glyph(),'space':TTGlyphPen(None).glyph()};m={'.notdef':(500,0),'space':(350,0)};cm={32:'space'}
    for i,(k,(w,f)) in enumerate(S.items()):
        p=TTGlyphPen(None);f(p);n='sl'+str(i);g[n]=p.glyph();m[n]=(w,0);cm[0xE100+i]=n
    fb=FontBuilder(1000,isTTF=True);fb.setupGlyphOrder(list(g));fb.setupCharacterMap(cm);fb.setupGlyf(g)
    fb.setupHorizontalMetrics({n:(m[n][0],getattr(g[n],'xMin',0) or 0) for n in g});fb.setupHorizontalHeader(ascent=1000,descent=-250)
    fb.setupNameTable({'familyName':'Fornskrift Stavlos','styleName':'Regular'});fb.setupOS2(sTypoAscender=1000,sTypoDescender=-250,usWinAscent=1000,usWinDescent=250);fb.setupPost();fb.save('staveless.ttf')
build()
if __name__=='__main__':
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(1500,900),'white');d=ImageDraw.Draw(im);lab=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
    def sheet(font,cs,y,labels=None,step=46,size=34):
        f=ImageFont.truetype(font,size);x=10
        for i,c in enumerate(cs):
            if x>1450:x=10;y+=62
            d.text((x,y),c,font=f,fill='black');d.text((x,y+44),labels[i] if labels else hex(ord(c))[2:],font=lab,fill='red');x+=step
        return y+68
    y=sheet('staveless.ttf',list(PUA.values()),5,list(PUA))
    y=sheet(D+'Runic-Regular.ttf',[chr(c) for c in range(0x16a0,0x16f9)],y)
    H='G001 D058 V031 D046 I009 W011 O004 M017 M017A I010 E023 G017 N035 V004 Q003 N029 D021 S029 X001 G043 O034 N037 V013 D036'.split()
    hs=[U.lookup('EGYPTIAN HIEROGLYPH '+h) for h in H];y=sheet(D+'EgyptianHieroglyphs-Regular.ttf',hs,y,H,62)
    im.crop((0,0,1500,y)).save('/tmp/sheet.png')
