from collections import defaultdict
import re,math,random
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import registerFont,stringWidth
from reportlab.pdfbase.ttfonts import TTFont
import os
win=Path(os.environ.get("WINDIR","C:/Windows"))/"Fonts"
roots=[Path(os.environ.get("ONEPAGE_FONT_DIR",".")),Path("D:/Downloads"),Path.home()/"Downloads",Path.home()/"AppData/Local/Microsoft/Windows/Fonts",win]
def fontfile(name):
 for root in roots:
  if (root/name).is_file():return str(root/name)
 raise FileNotFoundError(f"{name}: set ONEPAGE_FONT_DIR to your font folder")
for k,name in dict(Z="msyh.ttc",B="msyhbd.ttc",E="times.ttf",I="timesi.ttf",T="timesbd.ttf").items():
 registerFont(TTFont(k,fontfile(name)))
def mode(teacher=False):
 global teach,num
 teach=teacher;num=0
 if teacher:registerFont(TTFont("H",fontfile("ELEYANG-Influencer-Medium.ttf")))
teach=False
num=0
course="广州教科版英语   六年级上册"
pen="#215DA3"
W,H=A4
L=36; F=W-L; A=F-L
green='#306559';sage='#EBF5E9';blue='#426285';sky='#EBF2FC';gold='#785931';sand='#FFF4DA';red='#D63A28';ink='#17272B';grey='#506367';lilac='#F3F0F9';purp='#62567F';line='#CAD9D6'
out=Path('.')
def col(x):return HexColor(x)
def wid(s,f='Z',z=11):return stringWidth(s,f,z)
def tx(x,y,s,f='Z',z=11,c=ink,al='left',mx=None):
 if mx and wid(s,f,z)>mx:
  z*=mx/wid(s,f,z)
  if z<8.7:print('tiny',pg,s,round(z,1))
 l=wid(s,f,z)
 if al=='right':x-=l
 elif al=='center':x-=l/2
 if x+l>W-25 or x<25:print('edge',pg,s,x,x+l)
 d.setFont(f,z);d.setFillColor(col(c));d.drawString(x,H-y,s)
 return x+l
def rect(x,y,w,h,c,r=0,stroke=None):
 d.setFillColor(col(c));d.setLineWidth(.75)
 if stroke:d.setStrokeColor(col(stroke))
 d.rect(x,H-y-h,w,h,fill=1,stroke=bool(stroke))
def ln(x,y,X,Y,c=line,a=.7):
 d.setLineWidth(a);d.setStrokeColor(col(c));d.line(x,H-y,X,H-Y)
def ring(x,y,l,z):
 d.saveState();d.translate(x+l/2,H-y+z*.31);d.rotate(-3)
 d.setStrokeColor(col(red));d.setLineWidth(1.04);d.setLineCap(1)
 a=l/2+2.4;b=z*.68
 p=d.beginPath();p.moveTo(a*.7,b*.67);p.curveTo(-.1*a,1.23*b,-1.09*a,.95*b,-a,-b*.10);p.curveTo(-.89*a,-1.27*b,.65*a,-1.32*b,a,-.13*b);p.curveTo(1.1*a,b*.49,.48*a,1.04*b,-.16*a,b*.91);d.drawPath(p);d.restoreState()
def wave(x,y,l):
 d.saveState();d.setStrokeColor(col(red));d.setLineWidth(.92);p=d.beginPath();p.moveTo(x,H-y)
 for i in range(1,int(l)+1):p.lineTo(x+i,H-y+math.sin(i*.88)*.8)
 d.drawPath(p);d.restoreState()
def begin(filename,title):
 global d
 d=Canvas(str(out/filename),pagesize=A4);d.setTitle(title);d.setAuthor('一页学习社');d.setLineCap(0);d.setLineJoin(0)
def header(n,tag,name,sub,trail):
 global pg
 pg=n
 d.bookmarkPage(str(n));d.addOutlineEntry(name,str(n))
 tx(L,31,'一页学习社', 'B',11,green);tx(L+67,31,course,'Z',9.4,grey)
 tx(F,31,tag,'B',10,green,'right')
 rect(L,41,A,48,sage,9)
 tx(L+15,72,name,'B',18.7,green)
 tx(F-15,70,sub,'B',11,green,'right')
 tx(L,111,trail,'Z',10.2,grey,mx=A)
def foot(n,total,cap):
 ln(L,794,F,794)
 tx(L,812,cap,'Z',9,grey)
 tx(F,812,'第 '+str(n)+' 页  /  共 '+str(total)+' 页','B',9,green,'right')
 d.showPage()
def band(y,title,note='',b=False):
 c=blue if b else gold
 rect(L,y,A,29,sky if b else sand,6);rect(L,y,3.5,29,'#91AED3' if b else '#DEBB70',1.6)
 tx(L+12,y+19.5,title,'B',12,c)
 tx(F-11,y+19,note,'Z',9.5,c,'right')
def check(y,text,right=''):
 rect(L,y,A,35,lilac,6)
 tx(L+11,y+22,text,'B',10.1,purp)
 if right:tx(F-11,y+22,right,'Z',9.4,purp,'right')
def cn(s,x,y,m,z=11,lead=19,f='Z',c=ink):
 for par in s.split('\n'):
  row=''
  for ch in re.findall(r"[A-Za-z0-9]+(?:['’][A-Za-z]+)*|.",par):
   if wid(row+ch,f,z)>m and ch not in '，。？！、”’）':
    tx(x,y,row,f,z,c);row='';y+=lead
   row+=ch
  tx(x,y,row,f,z,c);y+=lead
 return y
def parse(s):
 return re.findall(r'\[[A-Za-z]+\]|\*[^*]+\*|\s+|[^\[\s*]+',s)
def width(w,z,show):
 if w.startswith('['):
  a=w[1:-1];return wid(a[0],'E',z)+max(38,len(a[1:])*8.1+10,wid(a[1:],'T',z*1.18)+6)+(15 if show else 0)
 return wid(w.strip('*'),'E',z)
def eng(s,x,y,m,z=14,lead=25,show=False,one=False):
 global num
 if one:
  while sum(width(w,z,show) for w in parse(s))>m and z>11:z-=.1
  if z<12:print('small',s,z)
 for j,par in enumerate(s.split('\n')):
  u=x
  if j:y+=lead+3
  arr=parse(par)
  for i,w in enumerate(arr):
   v=width(w,z,show);after=0
   if w.isspace():
    if u>x:u+=v
    continue
   if i+1<len(arr) and not arr[i+1].isspace():after=width(arr[i+1],z,show)
   if u+v+after>x+m+.05 and u>x:
    if one:print('wrap',s)
    y+=lead;u=x
   if w.startswith('['):
    num+=1;a=w[1:-1];q=u
    if show:
     tx(u+12,y-4,str(num),'B',7.4,blue,'right');q+=15
    t=tx(q,y,a[0],'E',z)
    ln(t,y+2,u+v-1,y+2,'#374749',.68)
    if teach:
     d.saveState();d.translate(t,H-y);d.rotate([1,2,-1,1][num%4]);d.setFillColor(col(red));d.setFont('H',min(z*1.34,(u+v-t-3)/max(.01,wid(a[1:],'H',1))));d.drawString(.2,-1.65,a[1:]);d.restoreState()
   else:
    tx(u,y,w.strip('*'),'E',z)
    if teach and w.startswith('*'):
     if v<47:ring(u,y,v,z)
     else:wave(u,y+3,v)
   u+=v
 return y

def demo(dest):
 global course
 course="小学英语   版式示例"
 begin(str(Path(dest).resolve()),"一页学习社 · 排版试样")
 for i in range(2):
  mode(bool(i))
  header(i+1,'教师精讲版' if teach else '学生版','词汇与语境','复习练习','根据上下文和首字母补全单词，每空一词。')
  band(133,'一、读句子，找线索。','01–02',True)
  for j,(sentence,reason) in enumerate([('Mia [watches] TV *every Friday*.','每周五的习惯，主语是 Mia，watch 加 es。'),('We picked *six* [potatoes] in the garden.','six 提示复数，potato 加 es。')]):
   y=202+68*j
   eng(sentence,L+6,y,A-12,show=True)
   if teach:tx(L+21,y+22,reason,'Z',10.4,pen)
  band(321,'二、读短文，补全故事。','03–04')
  eng('Jo lost her key. She looked *under* the desk and found [nothing]. Then she put her hand in her pocket. The key was [there] all the time!',L+3,389,303 if teach else A-8,14,25,True)
  if teach:
   ln(L+315,372,L+315,492)
   cn('03  钥匙在口袋里，桌下什么也没找到。',L+327,389,177,10.5,17,'Z',pen)
   cn('04  指刚提到的口袋，表示在那里。',L+327,448,177,10.5,17,'Z',pen)
   band(522,'全文翻译','',True)
   cn('乔弄丢了钥匙。她在桌下找了找，什么也没找到。后来她把手伸进口袋，原来钥匙一直在那里！',L+5,580,A-14)
  check(742,'复练    读一遍完整的短文，找出最后一空指的是哪里。')
  foot(i+1,2,'一页学习社    /    小学英语')
 d.save()
if __name__=='__main__':
 import sys
 demo(sys.argv[1])
