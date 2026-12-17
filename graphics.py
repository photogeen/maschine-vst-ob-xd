"""OB-Xd front panel in Maschine+ coordinates. Render at 3x for dial ticks and legends."""
from params import *
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from math import sin,cos,radians
import random,subprocess
from functools import lru_cache
S=3
D=Path('panel/OBXd');D.mkdir(exist_ok=True,parents=True)
screens=Path('screens');screens.mkdir(exist_ok=True)
ink='#19191c'
silver='#c5c6c8'
def xy(*v):return tuple(round(i*S) for i in v)
def rect(d,x,y,w,h,c,r=0):d.rounded_rectangle(xy(x,y,x+w,y+h),round(S*r),fill=c)
def line(d,x,y,u,v,c,w=1):d.line(xy(x,y,u,v),fill=c,width=round(S*w))
def disk(d,x,y,r,c):d.ellipse(xy(x-r,y-r,x+r,y+r),fill=c)
def grey(n):return (n,n,n+2)
@lru_cache(None)
def font(n):return ImageFont.truetype('artwork/Jost-600-Semi.ttf',int(n*S))
def text(d,x,y,t,n=15,c=ink,w=110,anchor='mm'):
 while font(n).getlength(t)>w*S:n-=.25
 d.text(xy(x,y),t,font=font(n),anchor=anchor,fill=c)
def led(d,x,y,on):
 disk(d,x,y,6,'#717171');disk(d,x,y-.5,5.5,'#161417')
 disk(d,x,y,4.6,'#ac1000' if on else '#421a19')
 disk(d,x,y,3.8,'#ff330e' if on else '#65191a')
 disk(d,x,y,2.4,'#ffad79' if on else '#551718')
 disk(d,x-1,y-1,1.3,'#fff6df' if on else '#ac6254')
def screw(d,x,y):
 disk(d,x,y,5,'#57565a');disk(d,x,y-.5,4,'#202124')
 line(d,x-2,y+2,x+2,y-2,'#848284',1.2)
def paint(im):
 d=ImageDraw.Draw(im);rng=random.Random(72)
 for y in range(im.height):
  g=int(176+12*cos(y/123)+rng.uniform(-2.2,2.2))
  d.line((0,y,im.width,y),fill=(g,g+1,g+4))
def position(a,r):
 a=radians(a);return (55+r*sin(a),61-r*cos(a))
def drawframe(kind,k):
 im=Image.new('RGBA',xy(110,124));d=ImageDraw.Draw(im)
 if kind=='switch':
  rect(d,31,20,48,88,'#e1e2e4',4);rect(d,31,19,48,88,'#575556',4)
  rect(d,32,20,46,86,'#101012',3)
  for n in range(38):rect(d,36,23+n,38,1,grey(59-n),1)
  on=k>=32
  rect(d,36,50,38,52,'#080809',2)
  for n in range(42):rect(d,37,(56 if on else 51)+n,36,1,grey(int(26+n*.36 if on else 61-n*.77)))
  line(d,38,56 if on else 51,72,56 if on else 51,'#828184')
  led(d,55,36,on)
 elif kind in ('bank','patch'):
  rect(d,8,21,94,83,'#dcdde0',4);rect(d,8,20,94,83,'#414143',4)
  rect(d,10,22,90,79,'#151415',3);rect(d,14,26,82,46,'#370e0b',2)
  n=str(k+1).zfill(2) if kind=='patch' else ('B' if k>=32 else 'A')
  text(d,55,47,n,35,'#ff5738')
  for x in [16,57]:
   rect(d,x,77,37,19,'#958b78',2);rect(d,x,76,37,17,'#f1e4c9',2)
   sign=-1 if x==16 else 1
   d.polygon([xy(x+18+4*sign,84),xy(x+18-3*sign,80),xy(x+18-3*sign,88)],fill=ink)
 else:
  for a in range(-150,151,15):
   major=a%30==0
   line(d,*position(a,39),*position(a,51 if major else 45),ink,2.2 if major else 1.2)
  shadow=Image.new('RGBA',im.size);disk(ImageDraw.Draw(shadow),57,68,35,(0,0,0,157))
  im.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(3*S)))
  disk(d,55,62,36,'#111113')
  for a in range(0,360,6):
   line(d,*position(a,30),*position(a,35.6),grey(int(52+22*cos(radians(a+45)))),1.5)
  disk(d,55,61,32,'#0b0a0b');disk(d,55,60,31,'#646365');disk(d,55,61,30.5,'#161517')
  for r in range(89,0,-1):
   disk(d,55-(1-r/90)*6,61-(1-r/90)*9,r/3,grey(35+int((90-r)*.4)))
  a=-150+k*300/63
  line(d,*position(a,9),*position(a,33),'#f8f6ea',3.3)
  text(d,55,112,'•',12)
 return im.resize((110,124),Image.Resampling.LANCZOS)
def key(i):
 if i==66:return 'bank'
 if i==67:return 'patch'
 return 'switch' if len(params[i].get('options',[]))==2 else 'dial'
strips={}
for kind in ['bank','patch','dial','switch']:
 strip=Image.new('RGBA',(110,124*64))
 for k in range(64):strip.paste(drawframe(kind,k),(0,k*124))
 strip.save(D/(kind+'.png'));strips[kind]=strip
heads=[('PROGRAMMER','VOICE ASSIGN'),('KEYBOARD','PERFORMANCE'),('OSCILLATOR 1','OSCILLATOR 2'),('OSCILLATOR 2','PULSE WIDTH'),('FILTER','FILTER MODE'),('LOUDNESS ENVELOPE','FILTER ENVELOPE'),('LOW FREQUENCY OSCILLATOR','MODULATION'),('MODULATION BUS','PULSE & PITCH'),('MIX & VELOCITY','VOICE VARIATION'),('VOICE PAN   1 — 4','VOICE PAN   5 — 8')]
for pg,(title,row) in enumerate(pages):
 preview=Image.new('RGB',(960,237))
 for side in range(2):
  im=Image.new('RGB',xy(480,237));paint(im);d=ImageDraw.Draw(im)
  rect(d,0,0,480,33,'#202124');line(d,0,33,480,33,'#efeff0')
  if side==0:
   text(d,20,15,'OB-Xd',25,'#f4f3ec',108,'lm')
   text(d,461,16,title,16,silver,280,'rm')
  else:
   text(d,18,16,heads[pg][1],16,'#f6f5eb',329,'lm')
   for j in range(10):rect(d,312+15*j,13,10,6,'#ff4829' if j==pg else '#57585a',1)
  for x in [9,471]:screw(d,x,42)
  for i in range(4):
   x=60+i*120;pid=row[i+4*side]
   text(d,x,55,params[pid]['name'],15,ink,102)
   if i in (0,2):line(d,x+60,69,x+60,181,'#66676a',.6)
  line(d,240,41,240,189,'#252629',1.5)
  rect(d,0,196,480,41,'#242528')
  for i in range(4):
   rect(d,5+i*120,201,110,32,'#555052',3);rect(d,6+i*120,202,108,30,'#200c0c',3)
  img=im.resize((480,237),Image.Resampling.LANCZOS)
  img.save(D/f'obxdp{pg+1}-{"right" if side else "left"}.png')
  for i in range(4):
   j=i+4*side;pid=row[j];v=presets[0][pg*8+j];k=round(v*63)
   frame=strips[key(pid)].crop((0,124*k,110,124*(k+1)))
   img.paste(frame,(5+120*i,66),frame)
   o=params[pid].get('options',[]);val=o[round(v*(len(o)-1))] if o else str(round(v*100))
   if pid==67:val=labels[0]
   txt=Image.new('RGBA',xy(108,30));text(ImageDraw.Draw(txt),54,15,val,15,'#ff704c',102)
   txt=txt.resize((108,30),Image.Resampling.LANCZOS)
   img.paste(txt,(6+i*120,202),txt)
  preview.paste(img,(480*side,0))
 preview.save(screens/f'preview-{pg+1}.png')
im=Image.new('RGB',xy(480,237));paint(im);d=ImageDraw.Draw(im)
rect(d,0,0,480,37,'#1c1c1f');text(d,12,17,'OB-Xd',23,silver,100,'lm')
rect(d,10,40,460,191,'#1b1111',5);rect(d,14,122,452,27,'#932413',2)
im=im.resize((480,237));im.save(D/'picker.png')
def mag(*args):subprocess.run(['magick',*args],check=True)
wide=D/'MST_wide_v3.png'
mag('artwork/OB-Xd.png','-trim','+repage','-resize','364x122','-gravity','center','-background','#282828','-extent','480x172+0-8','-alpha','remove','-alpha','off','-strip','PNG24:'+str(wide))
mag(wide,'-resize','240x','-background','#282828','-gravity','center','-extent','240x196','-strip',D/'MST_logo.png')
for keyname,dims in [('plugin','127x70'),('artwork','134x66')]:
 mag(screens/'preview-1.png','-crop','480x237+0+0','+repage','-resize',dims,'-gravity','center','-background','#202124','-extent',dims,'-strip',D/('MST_'+keyname+'_v2.png'))
mag(D/'MST_plugin_v2.png','-gravity','center','-background','#161719','-extent','151x172',wide,'+append',screens/'overview.png')
