// Fornskrift: spells Swedish and English in old scripts, and reads them back.
const DIV='᛫᛬᛭\u1680\u{103D0}', SIGNS=new Set();
for(const s of SCRIPTS){Object.keys(s.back).forEach(c=>SIGNS.add(c));Object.keys(s.vars).forEach(c=>SIGNS.add(c));}
for(let i=0x16A0;i<=0x16F8;i++)if(i<0x16EB||i>0x16ED)SIGNS.add(String.fromCodePoint(i));
const isSign=c=>SIGNS.has(c), isDiv=c=>!!c&&DIV.includes(c);
const isVowel=c=>!!c&&'aeiouyåäö'.includes(c), isLetter=c=>/\p{L}/u.test(c||'');
const words={}, idx={};
function normalise(t){let o='';for(const r of t.normalize('NFC')){const c=r.toLowerCase();
  if(c<'\x80'||'åäöþ'.includes(c)||isSign(c))o+=c;else if(c==='æ')o+='ä';else if(c==='ø')o+='ö';else if(c==='ð')o+='þ';else if(c==='ß')o+='ss';
  else if(isLetter(c))o+=c.normalize('NFD').replace(/\p{Mn}/gu,'');else o+=c;}return o;}
// Consonant y ("yes", "beyond") rather than vowel y ("my").
const yIsJ=(s,i)=>(i===0||!isLetter(s[i-1])||isVowel(s[i-1]))&&isVowel(s[i+1]);
function encodeAbjad(s,set,lang){const own=(set.langto||{})[lang]||{};let o='';
  for(let i=0;i<s.length;i++){const c=s[i],two=c+(s[i+1]||'');
    if(own[two]){o+=own[two];i++;continue}
    if(lang==='en'&&two==='th'){o+=set.to['þ'];i++;continue}
    const start=!isLetter(s[i-1])||s[i-1]===undefined;
    if('aeiouåäö'.includes(c)||(c==='y'&&(lang==='sv'||!yIsJ(s,i)))){if(start)o+=set.alef;continue}
    o+=own[c]||set.to[c]||c;}return o;}
function encodeSyllables(s,set,lang){const t=set.to,V={a:'a',ä:'a',e:'i',i:'i',o:'u',u:'u',å:'u',ö:'u',y:lang==='sv'?'u':'i'},C={c:'k',q:'k',w:'v'};let o='';
  const put=(c,v)=>{o+=v==='i'&&t[c+'i']?t[c+'i']+t.i:v==='u'&&t[c+'u']?t[c+'u']+t.u:t[c+'a']+(v&&v!=='a'?t[v]:'');};
  for(let i=0;i<s.length;i++){let c=s[i];const n=s[i+1];
    if(c==='y'&&lang==='en'&&yIsJ(s,i)){put('y',V[n]);i++;continue}
    if(V[c]){o+=t[V[c]];continue}
    let k=C[c]||c;
    if(c==='þ')k='th';else if(lang==='en'&&(c+n==='th'||c+n==='sh')){k=c+n;i++}else if(lang==='en'&&c+n==='ch'){k='c';i++}
    if(c==='x'){o+=t.ka;k='s'}
    if(!t[k+'a']){o+=c;continue}
    const v=V[s[i+1]];if(v&&!(s[i+1]==='y'&&lang==='en'&&yIsJ(s,i+1))){put(k,v);i++}else put(k);}
  return o;}
function toSigns(text,set,lang,space){const src=normalise(text);
  if(set.abjad||set.syll){return src.split(/([^\p{L}]+)/u).map((p,i)=>i%2?p.replaceAll(' ',space):(set.abjad?encodeAbjad:encodeSyllables)(p,set,lang)).join('');}
  const own=(set.langto||{})[lang]||{};let o='';
  for(let i=0;i<src.length;i++){const c=src[i],n=src[i+1],two=c+(n||'');
    if(c===' '){o+=space;continue}
    if(n&&own[two]){o+=own[two];i++;continue}
    if(lang==='en'&&two==='th'&&set.to['þ']){o+=set.to['þ'];i++;continue}
    if(two==='ng'&&set.to['ŋ']){o+=set.to['ŋ'];i++;continue}
    if(n&&set.to[two]){o+=set.to[two];i++;continue}
    if(set.ysplit&&lang==='en'&&c==='y'){o+=yIsJ(src,i)?set.to.j:set.to.i;continue}
    if(c==='þ'&&!set.to['þ']){o+=set.to.t+set.to.h;continue}
    o+=own[c]||set.to[c]||c;}
  return o;}
function index(set,lang){const k=lang+set.id;if(idx[k])return idx[k];const m=new Map();
  words[lang].forEach((w,i)=>{const r=toSigns(w,set,lang,' '),l=m.get(r);l?l.push(i):m.set(r,[i])});return idx[k]=m;}
function spell(r,set,lang){let o='';for(const c of r){let s=set.back[c];if(!s){const x=SCRIPTS.find(q=>q.back[c]);s=x?x.back[c]:c}
    if(set.syll&&o&&(s==='i'||s==='u')&&(o.endsWith(s)||o.endsWith('a')))o=o.endsWith('a')?o.slice(0,-1)+s:o;else o+=lang==='sv'&&s==='w'?'v':s}return o;}
function read(r,set,lang){const d=index(set,lang),w=words[lang],h=d.get(r);if(h)return h.slice(0,set.abjad?24:12).map(i=>w[i]);const out=[];
  if(lang==='sv'&&!set.abjad){const a=[...r];let best=Infinity,f=null;
    for(let i=3;i<=a.length-3;i++){const x=d.get(a.slice(0,i).join('')),y=d.get(a.slice(i).join(''));if(!x||!y)continue;const s=Math.log(x[0]+10)+Math.log(y[0]+10);if(s<best){best=s;f=w[x[0]]+w[y[0]]}}
    if(f)out.push(f)}
  const p=spell(r,set,lang);if(!out.includes(p))out.push(p);return out;}
function fromSigns(text,set,lang,chosen,unsure){const t=[...text],seen=new Set(),ap=c=>c==="'"||c==='\u2019';let o='',cap=true,i=0;
  while(i<t.length){
    if(isSign(t[i])){let r='';while(i<t.length&&(isSign(t[i])||(ap(t[i])&&isSign(t[i+1])))){let c=t[i++];if(ap(c))c="'";r+=!set.back[c]&&set.vars[c]||c}
      const op=read(r,set,lang);let w=chosen.get(r);if(!op.includes(w))w=op[0];
      if(op.length>1&&!seen.has(r)){seen.add(r);unsure.push({r,op,now:w})}
      if(cap||(lang==='en'&&(w==='i'||w.startsWith("i'"))))w=w[0].toUpperCase()+w.slice(1);o+=w;cap=false;continue}
    const c=t[i++];
    if(isDiv(c)||(c===':'&&isSign(t[i-2])&&isSign(t[i]))){if(o&&!/\s$/.test(o)&&i<t.length&&!/\s/.test(t[i]))o+=' ';continue}
    if('.!?\n'.includes(c))cap=true;else if(/[\p{L}\p{N}]/u.test(c))cap=false;o+=c}
  return o;}
function detect(t,cur){const miss=s=>[...t].filter(c=>isSign(c)&&!s.back[c]).length;let b=cur,m=miss(cur);for(const s of SCRIPTS){const x=miss(s);if(x<m){b=s;m=x}}return b;}
