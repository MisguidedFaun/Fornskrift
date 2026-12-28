import json,base64,io
from PIL import Image,ImageDraw,ImageFont
from fontTools import subset
from fontTools.ttLib import TTFont
from scripts import S
from fonts import D
NAME='Fornskrift'
b64=lambda b:base64.b64encode(b).decode()
used={c for s in S for v in list(s['to'].values())+list(s['back'])+list(s['vars'])+list(s['vars'].values())+[x for d in s.get('langto',{}).values() for x in d.values()]+[s.get('alef',''),s.get('space','')] for c in v}
used|={chr(c) for c in range(0x16A0,0x16F9)}
css='';left=set(used)
for f in ['staveless.ttf']+[D+n+'-Regular.ttf' for n in 'Runic Ogham Gothic OldItalic Phoenician EgyptianHieroglyphs OldPersian OldHungarian Glagolitic'.split()]:
    cm=TTFont(f).getBestCmap();take=sorted(ord(c) for c in left if ord(c) in cm and ord(c)>0x7f)
    if not take: raise SystemExit('unused '+f)
    left-={chr(c) for c in take}
    o=subset.Options();o.flavor='woff2';o.layout_features=['*'];o.name_IDs=['*']
    font=subset.load_font(f,o);s=subset.Subsetter(o);s.populate(unicodes=take);s.subset(font);buf=io.BytesIO();subset.save_font(font,buf,o)
    css+='@font-face{font-family:"Fornskrift";src:url(data:font/woff2;base64,%s) format("woff2");unicode-range:%s}\n'%(b64(buf.getvalue()),','.join('U+%X'%c for c in take))
assert not left,left
im=Image.new('RGBA',(256,256),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((8,8,248,248),48,fill=(150,40,27,255))
d.text((128,128),"ᚠ",font=ImageFont.truetype(D+'Runic-Regular.ttf',210),fill='white',anchor='mm',stroke_width=5,stroke_fill='white')
im.save('app.ico',sizes=[(16,16),(24,24),(32,32),(48,48),(128,128)],bitmap_format='bmp');p=io.BytesIO();im.resize((128,128)).save(p,'PNG')
js=json.dumps(S,ensure_ascii=False);eng=open('engine.js').read()
open('test-core.js','w').write('const SCRIPTS='+js+';'+eng+'\nmodule.exports={SCRIPTS,words,toSigns,fromSigns,read,detect,spell};')
h=open('page.html').read()
for k,v in dict(NAME=NAME,ICON=b64(p.getvalue()),FONTS=css,SCRIPTS=js,ENGINE=eng,EN=b64(open('en.txt.gz','rb').read()),SV=b64(open('sv.txt.gz','rb').read())).items(): h=h.replace('@'+k+'@',v)
open(NAME+'.html','w').write(h);print(len(h),len(css))
