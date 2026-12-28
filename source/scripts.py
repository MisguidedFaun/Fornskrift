# The scripts: id, group, names, letters -> signs, signs -> letters, notes and stories.
import unicodedata as U
from fonts import PUA
# Rune rows: letters to runes, runes to letters, variant shapes (elder, long-branch, short-twig, medieval, Anglo-Saxon).
ROWS=[
('a=ᚨ b=ᛒ c=ᚲ d=ᛞ e=ᛖ f=ᚠ g=ᚷ h=ᚺ i=ᛁ j=ᛃ k=ᚲ l=ᛚ m=ᛗ n=ᚾ o=ᛟ p=ᛈ q=ᚲ r=ᚱ s=ᛊ t=ᛏ u=ᚢ v=ᚹ w=ᚹ x=ᚲᛊ y=ᚢ z=ᛉ å=ᛟ ä=ᛖ ö=ᛟ þ=ᚦ ŋ=ᛜ',
 'ᚠ=f ᚢ=u ᚦ=th ᚨ=a ᚱ=r ᚲ=k ᚷ=g ᚹ=w ᚺ=h ᚾ=n ᛁ=i ᛃ=j ᛇ=i ᛈ=p ᛉ=z ᛊ=s ᛏ=t ᛒ=b ᛖ=e ᛗ=m ᛚ=l ᛜ=ng ᛞ=d ᛟ=o',
 'ᛋ=ᛊ ᚻ=ᚺ ᛝ=ᛜ'),
('a=ᛅ b=ᛒ c=ᚴ d=ᛏ e=ᛁ f=ᚠ g=ᚴ h=ᚼ i=ᛁ j=ᛁ k=ᚴ l=ᛚ m=ᛘ n=ᚾ o=ᚢ p=ᛒ q=ᚴ r=ᚱ s=ᛋ t=ᛏ u=ᚢ v=ᚢ w=ᚢ x=ᚴᛋ y=ᚢ z=ᛋ å=ᚬ ä=ᛅ ö=ᚢ þ=ᚦ ŋ=ᚾᚴ',
 'ᚠ=f ᚢ=u ᚦ=th ᚬ=å ᚱ=r ᚴ=k ᚼ=h ᚾ=n ᛁ=i ᛅ=a ᛋ=s ᛏ=t ᛒ=b ᛘ=m ᛚ=l ᛦ=r',
 'ᚭ=ᚬ ᚮ=ᚬ ᚯ=ᚬ ᚽ=ᚼ ᚿ=ᚾ ᛆ=ᛅ ᛌ=ᛋ ᛐ=ᛏ ᛓ=ᛒ ᛙ=ᛘ ᛧ=ᛦ ᛂ=ᛁ ᚵ=ᚴ ᛑ=ᛏ ᛔ=ᛒ'),
('a=ᛆ b=ᛓ c=ᚴ d=ᛐ e=ᛁ f=ᚠ g=ᚴ h=ᚽ i=ᛁ j=ᛁ k=ᚴ l=ᛚ m=ᛙ n=ᚿ o=ᚢ p=ᛓ q=ᚴ r=ᚱ s=ᛌ t=ᛐ u=ᚢ v=ᚢ w=ᚢ x=ᚴᛌ y=ᚢ z=ᛌ å=ᚭ ä=ᛆ ö=ᚢ þ=ᚦ ŋ=ᚿᚴ',
 'ᚠ=f ᚢ=u ᚦ=th ᚭ=å ᚱ=r ᚴ=k ᚽ=h ᚿ=n ᛁ=i ᛆ=a ᛌ=s ᛐ=t ᛓ=b ᛙ=m ᛚ=l ᛧ=r',
 'ᚬ=ᚭ ᚼ=ᚽ ᚾ=ᚿ ᛅ=ᛆ ᛋ=ᛌ ᛏ=ᛐ ᛒ=ᛓ ᛘ=ᛙ ᛦ=ᛧ'),
('a=ᛆ b=ᛒ c=ᛍ d=ᛑ e=ᛂ f=ᚠ g=ᚵ h=ᚼ i=ᛁ j=ᛁ k=ᚴ l=ᛚ m=ᛘ n=ᚿ o=ᚮ p=ᛔ q=ᛩ r=ᚱ s=ᛋ t=ᛏ u=ᚢ v=ᚡ w=ᚥ x=ᛪ y=ᛦ z=ᛎ å=ᚭ ä=ᛅ ö=ᚯ þ=ᚦ ŋ=ᚿᚵ',
 'ᛆ=a ᛒ=b ᛍ=c ᛑ=d ᛂ=e ᚠ=f ᚵ=g ᚼ=h ᛁ=i ᚴ=k ᛚ=l ᛘ=m ᚿ=n ᚮ=o ᛔ=p ᛩ=q ᚱ=r ᛋ=s ᛏ=t ᚦ=th ᚢ=u ᚡ=v ᚥ=w ᛪ=x ᛦ=y ᛎ=z ᚭ=å ᛅ=ä ᚯ=ö',
 'ᚾ=ᚿ ᛐ=ᛏ ᛌ=ᛋ ᛨ=ᛦ ᚬ=ᚭ'),
('a=ᚪ b=ᛒ c=ᚳ d=ᛞ e=ᛖ f=ᚠ g=ᚷ h=ᚻ i=ᛁ j=ᛄ k=ᛣ l=ᛚ m=ᛗ n=ᚾ o=ᚩ p=ᛈ q=ᛢ r=ᚱ s=ᛋ t=ᛏ u=ᚢ v=ᚠ w=ᚹ x=ᛉ y=ᚣ z=ᛋ å=ᚩ ä=ᚫ ö=ᛟ þ=ᚦ ŋ=ᛝ ea=ᛠ',
 'ᚠ=f ᚢ=u ᚦ=th ᚩ=o ᚱ=r ᚳ=c ᚷ=g ᚹ=w ᚻ=h ᚾ=n ᛁ=i ᛄ=j ᛇ=i ᛈ=p ᛉ=x ᛋ=s ᛏ=t ᛒ=b ᛖ=e ᛗ=m ᛚ=l ᛝ=ng ᛟ=ö ᛞ=d ᚪ=a ᚫ=ä ᚣ=y ᛠ=ea ᛢ=q ᛣ=k',
 'ᚺ=ᚻ ᛊ=ᛋ ᛜ=ᛝ ᚸ=ᚷ ᛡ=ᛄ ᛃ=ᛄ'),
]
sp=lambda x:dict(p.split('=',1) for p in x.split())
u=lambda pre:lambda s:{a:''.join(U.lookup(pre+x) for x in b.split('+')) for a,b in sp(s).items()}
S=[]
def add(id,group,sv,en,to,back,notesv,noteen,svt,ent,wiki,**k):
    S.append(dict(id=id,group=group,name=dict(sv=sv,en=en),to=to,back=back,vars=k.pop('vars',{}),note=dict(sv=notesv,en=noteen),info=dict(sv=svt,en=ent),wiki=wiki,**k))
def rune(i): return sp(ROWS[i][0]),sp(ROWS[i][1])

t,b=rune(0)
add('elder','runes','Äldre futhark (urnordiska runor)','Elder Futhark',t,b,
'24 runor. c, k och q delar runa, liksom v och w. å och ö skrivs som o, ä som e.','24 runes. c, k and q share a rune, as do v and w. å and ö are written as o, ä as e.',
dict(when='ca 150–800',where='Norden och germanska Europa',history='Det äldsta runalfabetet har 24 runor och användes av germansktalande folk över stora delar av Europa. Formerna är troligen inspirerade av alfabeten runt Medelhavet. Runorna är kantiga eftersom de ristades: raka streck är lättare att skära i trä än böjda.',facts=['Namnet futhark kommer från de sex första runorna: f, u, th, a, r, k.','Kylverstenen från Gotland, ca 400 e.Kr., bär en av de äldsta kända fullständiga runraderna.','Varje runa hade troligen ett namn som började på dess ljud, till exempel fehu, ”boskap, egendom”.']),
dict(when='c. 150–800',where='Scandinavia and Germanic Europe',history='The oldest runic alphabet has 24 runes and was used by Germanic-speaking peoples across much of Europe. The shapes were probably inspired by the alphabets around the Mediterranean. Runes are angular because they were carved: straight strokes are easier to cut into wood than curves.',facts=['The name futhark comes from the first six runes: f, u, th, a, r, k.','The Kylver Stone from Gotland, c. 400 AD, carries one of the oldest known complete rune rows.','Each rune probably had a name that began with its sound, such as fehu, “cattle, wealth”.']),
dict(sv='Äldre_futhark',en='Elder_Futhark'),vars=sp(ROWS[0][2]),ysplit=1)

t,b=rune(1)
add('long','runes','Yngre futhark, långkvist (vikingatid)','Younger Futhark, long-branch',t,b,
'Bara 16 runor, så många bokstäver delar tecken: b/p, t/d, k/g, i/e/j och u/o/v/w/y/ö.','Only 16 runes, so many letters share one: b/p, t/d, k/g, i/e/j and u/o/v/w/y/ö.',
dict(when='ca 800–1100',where='Danmark, Sverige och Norge',history='Under vikingatiden krympte runraden från 24 till 16 tecken, trots att språket hade fått fler ljud. Samma runa fick därför stå för flera ljud, och läsaren fick förstå resten av sammanhanget. Det här är runorna på de flesta svenska runstenar.',facts=['Sverige har flest runstenar i världen, och tätast står de i Uppland.','De flesta runstenar är minnesmärken, ofta i stil med ”X lät resa stenen efter Y, sin far”.','Många runstenar var målade i starka färger när de var nya.']),
dict(when='c. 800–1100',where='Denmark, Sweden and Norway',history='During the Viking Age the rune row shrank from 24 signs to 16, even though the language had gained sounds. One rune therefore stood for several sounds, and readers worked out the rest from context. These are the runes on most Swedish runestones.',facts=['Sweden has more runestones than any other country, most densely in Uppland.','Most runestones are memorials, often along the lines of “X had the stone raised after Y, his father”.','Many runestones were painted in bright colours when they were new.']),
dict(sv='Yngre_futhark',en='Younger_Futhark'),vars=sp(ROWS[1][2]))

t,b=rune(2)
add('short','runes','Yngre futhark, kortkvist (vikingatid)','Younger Futhark, short-twig',t,b,
'Samma 16 runor som långkvist, men med enklare och snabbare former.','The same 16 runes as long-branch, in simpler and quicker shapes.',
dict(when='ca 800–1000',where='Främst Sverige och Norge',history='Kortkvistrunorna är en förenklad form av vikingatidens runrad, där kvistarna har kortats eller tagits bort på ena sidan av staven. Forskarna är inte eniga om varför båda varianterna fanns: en teori är att kortkvist var för vardagsbruk och långkvist för monument.',facts=['Rökstenen i Östergötland, från 800-talet, är till största delen ristad med kortkvistrunor.','Rökstenen har ungefär 760 runor och brukar kallas världens längsta runinskrift i sten.','Delar av Rökstenen är skrivna i chiffer, och tolkningen diskuteras fortfarande.']),
dict(when='c. 800–1000',where='Mainly Sweden and Norway',history='Short-twig runes are a simplified form of the Viking Age rune row, with the branches shortened or dropped on one side of the stave. Scholars disagree about why both variants existed: one theory is that short-twig was for everyday use and long-branch for monuments.',facts=['The Rök runestone in Östergötland, from the 9th century, is mostly carved in short-twig runes.','It has about 760 runes and is often called the longest runic inscription in stone.','Parts of the Rök stone are in cipher, and its meaning is still debated.']),
dict(sv='Yngre_futhark#Kortkvist',en='Younger_Futhark'),vars=sp(ROWS[2][2]))

P=PUA
add('staveless','runes','Stavlösa runor (hälsingerunor)','Staveless runes',
{**{k:P[k] for k in 'futkhniasbmlr' if k in P},'þ':P['th'],'å':P['a'],'ä':P['a'],'o':P['u'],'ö':P['u'],'v':P['u'],'w':P['u'],'y':P['u'],'d':P['t'],'p':P['b'],'c':P['k'],'g':P['k'],'q':P['k'],'x':P['k']+P['s'],'z':P['s'],'e':P['i'],'j':P['i'],'ŋ':P['n']+P['k']},
{P[k]:('r' if k=='R' else k) for k in P},
'Tecknen finns inte i datorernas teckenuppsättning. De visas här med ett eget typsnitt; använd Spara som bild för att dela dem.','Computers have no standard characters for these. They are shown here with a built-in font; use Save as image to share them.',
dict(when='ca 1000-talet',where='Hälsingland, Medelpad, Södermanland och Bergen',history='Runornas mest förenklade form: huvudstaven har tagits bort och bara kvistarna är kvar. Vilket ljud ett streck står för beror på var mellan två linjer det sitter och hur det lutar. Skriften var länge en gåta. År 1624 utlystes en kunglig belöning till den som kunde tyda den.',facts=['Matematikern Magnus Celsius löste gåtan på 1670-talet genom att rita dit de saknade stavarna.','Hans sonson var Anders Celsius, som gav namn åt temperaturskalan.','Den lärde Athanasius Kircher hade innan dess avfärdat runorna som meningslöst klotter, uppsatt som skydd mot ormar.']),
dict(when='c. 11th century',where='Hälsingland, Medelpad, Södermanland and Bergen',history='The most simplified form of runes: the main stave is gone and only the branches remain. The sound of a stroke depends on where it sits between two lines and how it slants. The script was long a mystery. In 1624 a royal reward was offered to anyone who could read it.',facts=['The mathematician Magnus Celsius solved it in the 1670s by drawing the missing staves back in.','His grandson was Anders Celsius, who gave his name to the temperature scale.','Before that, the scholar Athanasius Kircher had dismissed the runes as meaningless scribbles put up to ward off snakes.']),
dict(sv='Yngre_futhark#Stavlösa',en='Staveless_runes'),lines=1)

t,b=rune(3)
add('medieval','runes','Medeltida runor','Medieval runes',t,b,
'Ett tecken för nästan varje bokstav, även ä och ö. Bara i och j delar runa. Bäst för svenska.','A sign for almost every letter, including ä and ö. Only i and j share a rune. Best for Swedish.',
dict(when='ca 1100–1500',where='Norden',history='När latinska bokstäver kom med kyrkan försvann inte runorna. I stället byggdes runraden ut, bland annat med prickar, tills den hade en motsvarighet till varje latinsk bokstav. Runor och latinska bokstäver användes sida vid sida i flera hundra år.',facts=['I Bergen hittades hundratals runristade träbitar efter en brand 1955: varumärken, affärsbrev, böner och kärlekshälsningar.','Codex Runicus, från omkring 1300, är en hel lagbok för Skåne skriven med runor.','Runor användes också i kyrkor, på dopfuntar, klockor och gravhällar.']),
dict(when='c. 1100–1500',where='Scandinavia',history='When Latin letters arrived with the church, runes did not disappear. Instead the rune row was extended, partly by adding dots, until it had a match for every Latin letter. Runes and Latin letters were used side by side for centuries.',facts=['In Bergen, hundreds of pieces of wood with runes were found after a fire in 1955: owner’s tags, business letters, prayers and love notes.','Codex Runicus, from about 1300, is an entire law book for Scania written in runes.','Runes were also used in churches, on fonts, bells and grave slabs.']),
dict(sv='Runor',en='Medieval_runes'),vars=sp(ROWS[3][2]))

dal=sp('a=ᚷ b=ᛒ c=ᚲ d=ᚦ e=ᛆ f=ᚠ g=ᚵ h=ᚼ i=ᛁ j=ᛁ k=ᚴ l=ᛚ m=ᛘ n=ᚿ o=ᛰ p=ᚹ q=ᚴ r=ᚱ s=ᛋ t=ᛐ u=ᚢ v=ᚢ w=ᚢ x=ᚴᛋ y=ᛠ z=ᛋ å=ᛡ ä=ᚯ ö=ᛦ')
add('dal','runes','Dalrunor','Dalecarlian runes',dal,{v:k for k,v in dal.items() if k not in 'jqvwxz'},
'Dalrunorna saknar egna datortecken, så här används de runor som liknar mest. Formerna varierade mellan byar och århundraden.','Dalecarlian runes have no characters of their own, so the closest runes are used. Shapes varied between villages and centuries.',
dict(when='1500-talet till 1900-talet',where='Älvdalen med omnejd, Dalarna',history='I Älvdalen levde runorna kvar längre än någon annanstans. De utvecklades ur de medeltida runorna och blandades med tiden upp med latinska bokstäver. De ristades mest i trä: på möbler, skålar, måttstickor och fäbodväggar.',facts=['En skål från byn Åsen är daterad 1596 och är den äldsta daterade inskriften.','Carl von Linné noterade 1734 att bönderna i Älvdalen fortfarande skrev sina namn med runor.','Den sista kända användaren dog så sent som 1980. Forskarna diskuterar om traditionen var obruten eller om folk lärt sig ur böcker.']),
dict(when='16th to 20th century',where='Älvdalen and nearby, Dalarna',history='In Älvdalen runes lived on longer than anywhere else. They grew out of the medieval runes and were gradually mixed with Latin letters. They were mostly carved in wood: on furniture, bowls, measuring sticks and the walls of summer farms.',facts=['A bowl from the village of Åsen is dated 1596, the oldest dated inscription.','Carl Linnaeus noted in 1734 that farmers in Älvdalen still wrote their names in runes.','The last known user died as late as 1980. Scholars debate whether the tradition was unbroken or relearned from books.']),
dict(sv='Dalrunor',en='Dalecarlian_runes'))

t,b=rune(4)
add('futhorc','runes','Anglosaxisk futhorc','Anglo-Saxon Futhorc',t,b,
'Egna tecken för th, ng och ea. å skrivs som o, v som f och z som s. Bra för engelska.','Signs of their own for th, ng and ea. å is written as o, v as f, z as s. Good for English.',
dict(when='ca 400–1100',where='England och Frisland',history='När angler och saxare flyttade till Britannien tog de med sig runorna. Fornengelskan hade fler vokaler än runorna räckte till, så runraden växte i stället för att krympa som i Norden.',facts=['Franks skrin, ett 700-talsskrin av valben, blandar kristna, romerska och germanska berättelser med runor runt kanterna.','Runan þ (thorn) lånades in bland de latinska bokstäverna i England. ”Ye” i ”Ye Olde Shoppe” är egentligen ”þe”, alltså ”the”.','Ett kortsvärd som hittats i Themsen bär en hel futhorc-rad.']),
dict(when='c. 400–1100',where='England and Frisia',history='When Angles and Saxons moved to Britain they brought runes with them. Old English had more vowels than the runes could cover, so the row grew instead of shrinking as it did in Scandinavia.',facts=['The Franks Casket, an 8th-century whalebone box, mixes Christian, Roman and Germanic stories with runes around the edges.','The rune þ (thorn) was borrowed into the Latin alphabet in England. “Ye” in “Ye Olde Shoppe” is really “þe”, that is, “the”.','A short sword found in the Thames carries a complete futhorc row.']),
dict(sv='Futhark',en='Anglo-Saxon_runes'),vars=sp(ROWS[4][2]))

hob=sp('a=ᚫ b=ᛒ c=ᚳ d=ᛞ e=ᛖ f=ᚠ g=ᚷ h=ᚻ i=ᛁ j=ᛁ k=ᛱ l=ᛚ m=ᛗ n=ᚾ o=ᚩ p=ᛈ q=ᚳ r=ᚱ s=ᛋ t=ᛏ u=ᚢ v=ᚢ w=ᚹ x=ᛉ y=ᚣ z=ᛣ å=ᚩ ä=ᚫ ö=ᚩ þ=ᚦ ŋ=ᛝ ea=ᛠ ee=ᛟ oo=ᛳ st=ᛥ')
hb={v:k for k,v in hob.items() if k not in('j','q','v','å','ä','ö')};hb['ᚦ']='th';hb['ᛝ']='ng';hb['ᛲ']='sh'
add('hobbit','runes','Tolkiens runor (Hobbiten)','Tolkien’s runes (The Hobbit)',hob,hb,
'Tolkiens sätt att stava engelska med anglosaxiska runor. Egna tecken för th, sh, ee, oo, ea, st och ng.','Tolkien’s way of spelling English in Anglo-Saxon runes. Signs of their own for th, sh, ee, oo, ea, st and ng.',
dict(when='1937',where='Hobbiten',history='J.R.R. Tolkien var professor i fornengelska. Till Hobbiten använde han riktiga anglosaxiska runor, lätt anpassade för modern engelska, som dvärgarnas skrift. De finns på kartan och runt bokens omslag.',facts=['Runorna på det engelska originalomslaget går att läsa: de återger bokens titel och berättar att den bygger på Bilbos egna anteckningar.','Tre av Tolkiens tecken, för k, sh och oo, fick 2014 egna platser i datorernas teckenstandard Unicode.','De ska inte förväxlas med cirth, det runliknande alfabet som Tolkien hittade på själv till Sagan om ringen.']),
dict(when='1937',where='The Hobbit',history='J.R.R. Tolkien was a professor of Old English. For The Hobbit he used real Anglo-Saxon runes, lightly adapted to modern English, as the writing of the dwarves. They appear on the map and around the book’s cover.',facts=['The runes on the original English cover can be read: they give the book’s title and say that it is based on Bilbo’s own memoirs.','Three of Tolkien’s signs, for k, sh and oo, were given their own places in the Unicode character standard in 2014.','They are not the same as cirth, the rune-like alphabet that Tolkien invented himself for The Lord of the Rings.']),
dict(sv='Hobbiten',en='Modern_runic_writing'),vars={'ᚪ':'ᚫ'},langto=dict(en={'sh':'ᛲ'}))

add('ogham','other','Ogham (Irland)','Ogham (Ireland)',
u('OGHAM LETTER ')('b=BEITH l=LUIS f=FEARN v=FEARN w=FEARN s=SAIL n=NION h=UATH d=DAIR t=TINNE c=COLL k=COLL q=CEIRT m=MUIN g=GORT ŋ=NGEADAL z=STRAIF r=RUIS a=AILM o=ONN u=UR e=EADHADH i=IODHADH j=IODHADH y=IODHADH x=COLL+SAIL å=ONN ä=EADHADH ö=ONN p=PEITH'),
{U.lookup('OGHAM LETTER '+n):v for n,v in sp('BEITH=b LUIS=l FEARN=f SAIL=s NION=n UATH=h DAIR=d TINNE=t COLL=k CEIRT=q MUIN=m GORT=g NGEADAL=ng STRAIF=z RUIS=r AILM=a ONN=o UR=u EADHADH=e IODHADH=i PEITH=p').items()},
'f, v och w delar tecken, liksom c och k samt i, j och y. Mellanslaget syns som ett tomt streck.','f, v and w share a sign, as do c and k, and i, j and y. The space shows as an empty line.',
dict(when='ca 300–600 på sten, längre i handskrifter',where='Irland och västra Britannien',history='Ogham skrivs med streck och hack längs en linje. På stenarna är linjen själva stenens kant, och texten läses oftast nerifrån och upp. Omkring 400 stenar är kända, och de flesta bär namn på personer.',facts=['Flera bokstäver har trädnamn: beith är björk och dair är ek. Därför kallas ogham ibland för trädalfabetet.','Bokstaven p saknades från början, eftersom den tidiga iriskan inte hade något p-ljud.','Ogham är en av få skrifter där mellanslaget syns: linjen fortsätter genom det.']),
dict(when='c. 300–600 on stone, later in manuscripts',where='Ireland and western Britain',history='Ogham is written as strokes and notches along a line. On stones, the line is the edge of the stone itself, and the text usually runs from the bottom up. About 400 stones are known, and most carry people’s names.',facts=['Several letters have tree names: beith is birch and dair is oak. That is why ogham is sometimes called the tree alphabet.','The letter p was missing at first, because early Irish had no p sound.','Ogham is one of few scripts with a visible space: the line runs on through it.']),
dict(sv='Ogham',en='Ogham'),space='\u1680')

add('gothic','other','Gotiska alfabetet','Gothic alphabet',
u('GOTHIC LETTER ')('a=AHSA b=BAIRKAN g=GIBA d=DAGS e=AIHVUS q=QAIRTHRA z=IUJA h=HAGL þ=THIUTH i=EIS k=KUSMA c=KUSMA l=LAGUS m=MANNA n=NAUTHS j=JER u=URUS p=PAIRTHRA r=RAIDA s=SAUIL t=TEIWS w=WINJA v=WINJA y=EIS f=FAIHU x=KUSMA+SAUIL o=OTHAL å=OTHAL ö=OTHAL ä=AHSA+EIS ŋ=GIBA+GIBA'),
{U.lookup('GOTHIC LETTER '+n):v for n,v in sp('AHSA=a BAIRKAN=b GIBA=g DAGS=d AIHVUS=e QAIRTHRA=q IUJA=z HAGL=h THIUTH=th EIS=i KUSMA=k LAGUS=l MANNA=m NAUTHS=n JER=j URUS=u PAIRTHRA=p RAIDA=r SAUIL=s TEIWS=t WINJA=w FAIHU=f HWAIR=hw OTHAL=o').items()},
'ng skrivs gg och ä skrivs ai, precis som i riktig gotiska. v och w delar tecken.','ng is written gg and ä is written ai, just as in real Gothic. v and w share a sign.',
dict(when='300-talet till ca 600-talet',where='Goternas riken, från Donau till Italien',history='Biskop Wulfila skapade alfabetet på 300-talet för att kunna översätta Bibeln till gotiska. Han utgick främst från grekiska bokstäver. Översättningen är den äldsta längre texten på något germanskt språk.',facts=['Silverbibeln, Codex Argenteus, är skriven med silver- och guldbläck på purpurfärgat pergament och finns på Carolina Rediviva i Uppsala.','Den togs som krigsbyte i Prag 1648, i slutet av trettioåriga kriget.','Enligt en gammal källa hoppade Wulfila över Kungaböckerna: goterna behövde inte uppmuntras att kriga mer.']),
dict(when='4th to c. 7th century',where='The Gothic kingdoms, from the Danube to Italy',history='Bishop Wulfila created the alphabet in the 4th century so that he could translate the Bible into Gothic. He started mainly from Greek letters. The translation is the oldest longer text in any Germanic language.',facts=['The Silver Bible, Codex Argenteus, is written in silver and gold ink on purple parchment and is kept at Carolina Rediviva in Uppsala.','It was taken as war booty in Prague in 1648, at the end of the Thirty Years’ War.','According to an old source, Wulfila left out the Books of Kings: the Goths needed no encouragement to fight.']),
dict(sv='Gotiska_alfabetet',en='Gothic_alphabet'),ysplit=1,langto=dict(en={'wh':U.lookup('GOTHIC LETTER HWAIR')}))

I=u('OLD ITALIC LETTER ')
add('etruscan','other','Etruskiska (fornitaliska)','Etruscan (Old Italic)',
I('a=A b=BE c=KE g=KE d=DE e=E v=VE w=VE z=ZE h=HE þ=THE i=I j=I k=KA l=EL m=EM n=EN o=O p=PE q=KU r=ER s=ES t=TE u=U y=U x=EKS f=EF å=O ä=E ö=O'),
{I('x='+n)['x']:v for n,v in sp('A=a BE=b KE=c DE=d E=e VE=v ZE=z HE=h THE=th I=i KA=k EL=l EM=m EN=n O=o PE=p KU=q ER=r ES=s TE=t U=u EKS=x EF=f').items()},
'c och g delar tecken. b, d och o fanns i mönsteralfabetet men användes knappt i etruskisk text.','c and g share a sign. b, d and o were in the model alphabet but were hardly used in Etruscan texts.',
dict(when='ca 700 f.Kr. till vår tideräknings början',where='Etrurien, dagens Toscana med omnejd',history='Etruskerna lånade alfabetet av grekerna och förde det vidare till romarna. Därför är det här en nära släkting till våra egna bokstäver, och troligen till runorna. Vi kan läsa texterna högt, men språket är inte släkt med latin och förstås bara delvis.',facts=['Etruskiskan skilde inte på k och g. Därför användes C för båda ljuden i Rom, tills romarna hittade på bokstaven G.','Den längsta bevarade texten står på en linneduk som skurits upp till bindlar åt en egyptisk mumie. Den finns i Zagreb.','Etruskerna skrev oftast från höger till vänster. Appen skriver från vänster, som datorstandarden föreslår.']),
dict(when='c. 700 BC to about the start of our era',where='Etruria, today’s Tuscany and nearby',history='The Etruscans borrowed the alphabet from the Greeks and passed it on to the Romans. That makes it a close relative of our own letters, and probably of the runes. We can read the texts aloud, but the language is unrelated to Latin and only partly understood.',facts=['Etruscan did not distinguish k from g. That is why Rome used C for both sounds until the Romans invented the letter G.','The longest surviving text is on a linen cloth that was cut into wrappings for an Egyptian mummy. It is kept in Zagreb.','The Etruscans usually wrote from right to left. The app writes from the left, as the computer standard suggests.']),
dict(sv='Etruskiska',en='Old_Italic_scripts'))

F=u('PHOENICIAN LETTER ')
add('phoenician','other','Feniciska','Phoenician',
F('b=BET g=GAML d=DELT h=HE w=WAU v=WAU z=ZAI j=YOD k=KAF c=KAF l=LAMD m=MEM n=NUN s=SEMK p=PE f=PE q=QOF r=ROSH t=TAU þ=TAU x=KAF+SEMK'),
{F('x='+n)['x']:v for n,v in sp('ALF=a BET=b GAML=g DELT=d HE=h WAU=w ZAI=z HET=h TET=t YOD=j KAF=k LAMD=l MEM=m NUN=n SEMK=s AIN=o PE=p SADE=s QOF=q ROSH=r SHIN=sh TAU=t').items()},
'Skrivs från höger till vänster och utan vokaler, så tillbakaläsningen blir mest gissningar. En vokal först i ordet skrivs med alef.','Written from right to left and without vowels, so reading back is mostly guesswork. A vowel that starts a word is written with alef.',
dict(when='ca 1050 f.Kr. till vår tideräknings början',where='Dagens Libanon och handelsstäder runt Medelhavet',history='Fenicierna var sjöfarare och köpmän som spred ett enkelt alfabet med 22 konsonanter runt Medelhavet. Grekerna tog över det och lade till vokaler. Från dem går en rak linje till våra bokstäver, och via arameiskan även till hebreiska och arabiska.',facts=['Första bokstaven, alef, betyder oxe. Vänd ett A upp och ner så syns fortfarande hornen.','Alef och bet, ”oxe” och ”hus”, blev grekernas alfa och beta. Därav ordet alfabet.','Bokstaven mem föreställde vatten. Vågorna finns kvar i vårt M.']),
dict(when='c. 1050 BC to about the start of our era',where='Today’s Lebanon and trading cities around the Mediterranean',history='The Phoenicians were sailors and merchants who spread a simple alphabet of 22 consonants around the Mediterranean. The Greeks adopted it and added vowels. From them a straight line leads to our letters and, by way of Aramaic, to Hebrew and Arabic.',facts=['The first letter, alef, means ox. Turn an A upside down and you can still see the horns.','Alef and bet, “ox” and “house”, became the Greek alpha and beta. Hence the word alphabet.','The letter mem pictured water. Its waves live on in our M.']),
dict(sv='Feniciska_alfabetet',en='Phoenician_alphabet'),abjad=1,rtl=1,alef=F('a=ALF')['a'],langto=dict(en={'sh':F('x=SHIN')['x'],'y':F('x=YOD')['x']},sv={'sj':F('x=SHIN')['x']}))

G=u('EGYPTIAN HIEROGLYPH ')
hi=G('a=G001 b=D058 c=V031 d=D046 e=D036 f=I009 g=W011 h=O004 i=M017 j=I010 k=V031 l=E023 m=G017 n=N035 o=V004 p=Q003 q=N029 r=D021 s=S029 t=X001 u=G043 v=I009 w=G043 x=V031+S029 y=M017A z=O034 å=V004 ä=D036 ö=V004')
add('hiero','other','Egyptiska hieroglyfer','Egyptian hieroglyphs',hi,
{**{hi[c]:c for c in 'abdefghijklmnopqrstuyz'},G('x=N037')['x']:'sh',G('x=V013')['x']:'ch'},
'Ett tecken per ljud, så som namn brukar skrivas för turister. Riktiga hieroglyfer blandade ljudtecken med ordtecken och skrev normalt inte ut vokaler.','One sign per sound, the way names are written for tourists. Real hieroglyphs mixed sound signs with word signs and normally left out the vowels.',
dict(when='ca 3200 f.Kr. till 394 e.Kr.',where='Egypten',history='Hieroglyferna är en av världens äldsta skrifter och användes i över 3 000 år. Tecknen kunde stå för ett ljud, flera ljud eller ett helt ord. Kunskapen gick förlorad och skriften var oläslig tills Jean-François Champollion löste gåtan 1822 med hjälp av Rosettastenen.',facts=['Djur och människor i texten tittar mot radens början. Så ser man åt vilket håll den ska läsas.','Kungars namn skrevs i en oval ram, en kartusch. Den blev en viktig ledtråd för dem som försökte tyda skriften.','Svensken Johan David Åkerblad tog 1802 ett av de första stegen genom att läsa namn i Rosettastenens demotiska text.']),
dict(when='c. 3200 BC to 394 AD',where='Egypt',history='Hieroglyphs are one of the world’s oldest scripts and were used for more than 3,000 years. A sign could stand for one sound, several sounds or a whole word. The knowledge was lost, and the script was unreadable until Jean-François Champollion solved it in 1822 with the help of the Rosetta Stone.',facts=['Animals and people in the text look towards the start of the line. That shows which way to read it.','The names of kings were written in an oval frame, a cartouche. It became an important clue for those trying to read the script.','The Swede Johan David Åkerblad took one of the first steps in 1802 by reading names in the Rosetta Stone’s demotic text.']),
dict(sv='Hieroglyfer',en='Egyptian_hieroglyphs'),big=1,langto=dict(en={'sh':G('x=N037')['x'],'ch':G('x=V013')['x']},sv={'sj':G('x=N037')['x'],'tj':G('x=V013')['x']}))

O='OLD PERSIAN SIGN '
op={n.lower():U.lookup(O+n) for n in 'A I U KA KU GA GU CA JA JI TA TU DA DI DU THA PA BA FA NA NU MA MI MU YA VA VI RA RU LA SA ZA SHA HA'.split()}
add('persian','other','Kilskrift (fornpersisk)','Cuneiform (Old Persian)',op,{v:k for k,v in op.items()},
'Skrivs i stavelser: tecknet för m är egentligen ma, mi eller mu. Bara tre vokaler finns, så e blir i, och o, å och ö blir u.','Written in syllables: the sign for m is really ma, mi or mu. There are only three vowels, so e becomes i, and o, å and ö become u.',
dict(when='ca 520–330 f.Kr. (kilskrift i stort från ca 3200 f.Kr.)',where='Perserriket, dagens Iran',history='Kilskriften uppfanns i Sumer i dagens Irak och trycktes med ett vasstrå i våt lera. Den användes för många olika språk i omkring 3 000 år. Den fornpersiska varianten togs fram kring 520 f.Kr. under Dareios I. Den är mycket enklare än de äldre, med ett fyrtiotal tecken i stället för hundratals.',facts=['Dareios lät hugga in sina segrar på tre språk i en klippvägg vid Behistun. Texten blev kilskriftens motsvarighet till Rosettastenen.','Den tyske läraren Georg Friedrich Grotefend knäckte de första tecknen 1802, bland annat genom att gissa var kungarnas namn stod.','Den lilla sneda kilen mellan orden är ett eget tecken, en orddelare.']),
dict(when='c. 520–330 BC (cuneiform in general from c. 3200 BC)',where='The Persian Empire, today’s Iran',history='Cuneiform was invented in Sumer, in today’s Iraq, and was pressed into wet clay with a reed. It served many different languages for some 3,000 years. The Old Persian version was created around 520 BC under Darius I. It is far simpler than the older ones, with around forty signs instead of hundreds.',facts=['Darius had his victories carved in three languages on a cliff at Behistun. The text became cuneiform’s answer to the Rosetta Stone.','The German teacher Georg Friedrich Grotefend cracked the first signs in 1802, partly by guessing where the names of kings stood.','The small slanted wedge between words is a sign of its own, a word divider.']),
dict(sv='Kilskrift',en='Old_Persian_cuneiform'),syll=1,space=U.lookup('OLD PERSIAN WORD DIVIDER'))

H=u('OLD HUNGARIAN CAPITAL LETTER ')
hu=H('a=A b=EB c=EK d=ED e=E f=EF g=EG h=EH i=I j=EJ k=EK l=EL m=EM n=EN o=O p=EP q=EK r=ER s=ESZ t=ET u=U v=EV w=EV x=EK+ESZ y=I z=EZ å=O ä=E')
hu['ö']=U.lookup('OLD HUNGARIAN CAPITAL LETTER NIKOLSBURG OE')
UE=U.lookup('OLD HUNGARIAN CAPITAL LETTER NIKOLSBURG UE')
add('hungarian','other','Fornungerska (rovás)','Old Hungarian (rovás)',hu,
{**{hu[c]:c for c in 'abdefghijklmnoprstuvzö'},UE:'y',H('x=ES')['x']:'sh',H('x=ECS')['x']:'ch'},
'Skrivs från höger till vänster. c, k och q delar tecken, liksom v och w. å skrivs som o och ä som e.','Written from right to left. c, k and q share a sign, as do v and w. å is written as o, ä as e.',
dict(when='Från medeltiden, möjligen redan 900-talet',where='Ungern och Transsylvanien',history='Rovás ser ut som runor men är inte släkt med dem. Likheten beror på att båda ristades i trä. Skriften har troligen sitt ursprung i de fornturkiska skrifterna på stäpperna i öster. Längst levde den kvar bland seklerna i Transsylvanien.',facts=['Ordet rovás betyder ungefär ”ristning” eller ”skåra”.','Den skrivs från höger till vänster.','Skriften har fått nytt liv i Ungern, där den bland annat syns på ortsskyltar.']),
dict(when='From the Middle Ages, possibly as early as the 10th century',where='Hungary and Transylvania',history='Rovás looks like runes but is not related to them. They look alike because both were carved in wood. The script probably goes back to the Old Turkic scripts of the eastern steppes. It survived longest among the Székelys of Transylvania.',facts=['The word rovás means roughly “carving” or “notch”.','It is written from right to left.','The script has had a revival in Hungary, where it can be seen on place-name signs.']),
dict(en='Old_Hungarian_script'),rtl=1,langto=dict(en={'sh':H('x=ES')['x'],'ch':H('x=ECS')['x']},sv={'y':UE,'sj':H('x=ES')['x'],'tj':H('x=ECS')['x']}))

L=u('GLAGOLITIC CAPITAL LETTER ')
gl=L('a=AZU b=BUKY v=VEDE w=VEDE g=GLAGOLI d=DOBRO e=YESTU z=ZEMLJA i=I j=DJERVI k=KAKO c=KAKO q=KAKO l=LJUDIJE m=MYSLITE n=NASHI o=ONU p=POKOJI r=RITSI s=SLOVO t=TVRIDO u=UKU f=FRITU h=HERU x=KAKO+SLOVO y=IZHITSA å=ONU ä=YATI ö=ONU')
add('glagolitic','other','Glagolitiska','Glagolitic',gl,
{**{gl[c]:c for c in 'abvgdezijklmnoprstufhyä'},L('x=SHA')['x']:'sh',L('x=CHRIVI')['x']:'ch'},
'c, k och q delar tecken, liksom v och w. å och ö skrivs som o.','c, k and q share a sign, as do v and w. å and ö are written as o.',
dict(when='Från 860-talet',where='Mähren, Bulgarien och Kroatien',history='Det äldsta kända slaviska alfabetet. Munken Konstantin, senare kallad Kyrillos, skapade det på 860-talet för att han och brodern Methodios skulle kunna predika och översätta kyrkans texter till slaviska.',facts=['Alfabetet som bär Kyrillos namn, det kyrilliska, är yngre och skapades troligen av hans efterföljare i Bulgarien.','I delar av Kroatien användes glagolitiska i kyrkan långt in i modern tid.','Bokstävernas namn bildar ord. De första, az buky vede, brukar tolkas som ”jag känner bokstäverna”.']),
dict(when='From the 860s',where='Moravia, Bulgaria and Croatia',history='The oldest known Slavic alphabet. The monk Constantine, later called Cyril, created it in the 860s so that he and his brother Methodius could preach and translate church texts into Slavic.',facts=['The alphabet named after Cyril, Cyrillic, is younger and was probably created by his followers in Bulgaria.','In parts of Croatia, Glagolitic stayed in church use well into modern times.','The names of the letters form words. The first ones, az buky vede, are often read as “I know the letters”.']),
dict(sv='Glagolitiska_alfabetet',en='Glagolitic_script'),langto=dict(en={'sh':L('x=SHA')['x'],'ch':L('x=CHRIVI')['x']},sv={'sj':L('x=SHA')['x'],'tj':L('x=CHRIVI')['x']}))
if __name__=='__main__':
    print(len(S))
    for s in S:
        signs={c for v in list(s['to'].values())+[x for d in s.get('langto',{}).values() for x in d.values()] for c in v}
        print(s['id'],len(s['back']),'missing back:',[hex(ord(c)) for c in signs if c not in s['back'] and c!=s.get('alef')],'missing letters:',[c for c in 'abcdefghijklmnopqrstuvwxyzåäö' if c not in s['to']] if not s.get('syll') and not s.get('abjad') else '')
