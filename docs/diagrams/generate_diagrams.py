from pathlib import Path
import html, subprocess, math
ROOT=Path(__file__).parent
for d in ['PNG','SVG']: (ROOT/d).mkdir(exist_ok=True)
W,H=1600,900
BG='#F2F5FA'; NAVY='#13243A'; DARK='#263B53'; MUTED='#53677C'; LINE='#CCD6E3'; WHITE='#FFFFFF'
BLUE='#2166C6'; BLUE_L='#E8F0FC'; GREEN='#16805D'; GREEN_L='#E3F5ED'; AMBER='#A86C11'; AMBER_L='#FFF1D6'; RED='#B33D47'; RED_L='#FBE9EB'; GREY='#838E9A'
def esc(s): return html.escape(str(s))
class Art:
 def __init__(self,num,title,sub):
  self.parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><marker id="arrow" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto" markerUnits="userSpaceOnUse"><path d="M1 1L11 6L1 11Z" fill="#53677C"/></marker><marker id="bluearrow" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto" markerUnits="userSpaceOnUse"><path d="M1 1L11 6L1 11Z" fill="{BLUE}"/></marker><marker id="greenarrow" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto" markerUnits="userSpaceOnUse"><path d="M1 1L11 6L1 11Z" fill="{GREEN}"/></marker></defs>']
  self.rect(0,0,W,H,BG,0)
  self.rect(0,0,W,126,NAVY,0)
  self.text(52,37,'eLab SmartConnect',22,'#A9C9F0',700)
  self.text(52,87,title,40,WHITE,700)
  self.text(1544,37,'ENGINEERING PROJECT  /  '+num,18,'#A9C9F0',700,'end')
  self.text(52,164,sub,21,MUTED)
  self.line([(52,833),(1548,833)],LINE,1,False)
  self.text(52,867,'eLab SmartConnect  •  University of Siegen  •  Collaborative engineering project',17,MUTED)
  self.text(1548,867,'TECHNICAL VISUALS  /  '+num,17,MUTED,700,'end')
 def rect(self,x,y,w,h,fill,rx=14,stroke=None,sw=1):
  self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '')+'/>')
 def text(self,x,y,s,size=21,fill=NAVY,weight=400,anchor='start'):
  self.parts.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{esc(s)}</text>')
 def lines(self,x,y,ss,size=20,fill=MUTED,step=29,anchor='start'):
  for i,s in enumerate(ss): self.text(x,y+i*step,s,size,fill,400,anchor)
 def circle(self,x,y,r,fill,stroke=None):
  self.parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="2"' if stroke else '')+'/>')
 def line(self,pts,col=MUTED,sw=3,arrow=True,dash=False):
  mark='bluearrow' if col==BLUE else 'greenarrow' if col==GREEN else 'arrow'
  self.parts.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'+(f' marker-end="url(#{mark})"' if arrow else '')+(' stroke-dasharray="9 7"' if dash else '')+'/>')
 def chip(self,x,y,w,h,label,sub,accent=BLUE):
  self.rect(x,y,w,h,WHITE,15,LINE)
  self.rect(x,y,7,h,accent,3)
  self.text(x+20,y+35,label,23,NAVY,700)
  self.lines(x+20,y+68,sub,18,MUTED,26)
 def pill(self,x,y,w,label,fill=BLUE_L,col=BLUE):
  self.rect(x,y,w,34,fill,17); self.text(x+w/2,y+23,label,16,col,700,'middle')
 def panel(self,x,y,w,h,col=GREEN,txt='OPEN'):
  self.rect(x,y,w,h,'#101D2B',9,'#35465D',2)
  p=9
  for yy in range(int((h-14)/p)):
   for xx in range(int((w-14)/p)):
    self.circle(x+9+xx*p,y+9+yy*p,1.8,'#2A3A4B')
  self.text(x+w/2,y+h*.63,txt,min(42,h*.46),col,700,'middle')
 def device(self,x,y,w,h,kind):
  self.rect(x,y,w,h,'#E6EDF5',9)
  if kind=='pi':
   self.rect(x+10,y+9,w-20,h-18,'#237758',7)
   self.rect(x+30,y+22,w*.38,h*.46,'#263848',3)
   self.rect(x+w*.66,y+16,w*.22,h*.23,'#B5C4CD',2)
   self.rect(x+w*.66,y+43,w*.22,h*.23,'#B5C4CD',2)
   for i in range(10): self.circle(x+18+i*(w-36)/9,y+h-17,2.1,'#D6BD75')
  else:
   self.rect(x+11,y+8,w-22,h-16,'#263848',5)
   self.rect(x+w*.25,y+15,w*.5,h*.43,'#B9C9D7',3)
   for i in range(6):
    self.circle(x+18,y+16+i*(h-32)/5,2.2,'#DAC17C')
    self.circle(x+w-18,y+16+i*(h-32)/5,2.2,'#DAC17C')
   self.rect(x+w*.4,y+h-25,w*.2,13,'#B9C9D7',2)
 def save(self,name):
  f=ROOT/'SVG'/(name+'.svg'); f.write_text(''.join(self.parts)+'</svg>')
  png=ROOT/'PNG'/(name+'.png')
  subprocess.run(['inkscape',str(f),'--export-type=png','--export-filename='+str(png),'--export-width=2400'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)

# 01 overall system: controls left and integrated display downstream
a=Art('01','System architecture','A distributed status system: physical controls, web synchronization and two wireless display receivers.')
a.rect(52,204,537,580,WHITE,20,LINE); a.rect(626,204,292,580,WHITE,20,LINE); a.rect(955,204,593,580,WHITE,20,LINE)
a.text(77,242,'Lab control system',25,NAVY,700); a.text(651,242,'Wireless transport',24,NAVY,700); a.text(980,242,'Display endpoints',25,NAVY,700)
a.rect(83,270,475,105,BLUE_L,12)
for cx,c,t in [(145,GREEN,'OPEN'),(321,AMBER,'BRB'),(484,RED,'CLOSED')]:
 a.circle(cx,301,13,c); a.text(cx,342,t,18,NAVY,700,'middle')
a.line([(320,375),(320,413)])
a.device(100,428,128,100,'pi'); a.text(248,466,'Raspberry Pi',26,NAVY,700); a.lines(248,494,['Python status control','Active-low GPIO outputs'],17,MUTED,25)
a.line([(320,541),(320,580)])
a.chip(83,582,475,108,'ESP8266 transmitter',['Broadcasts current lab status'],BLUE)
a.rect(83,713,475,48,BG,10); a.text(321,744,'Website status synchronization via HTTP',17,MUTED,700,'middle'); a.line([(558,480),(573,480),(573,737),(558,737)],MUTED,2,True,True)
a.line([(558,634),(655,634),(655,449),(677,449)],BLUE,3)
a.circle(772,379,55,BLUE_L); a.circle(772,398,5,BLUE)
for r in [18,31,44]:
 a.parts.append(f'<path d="M {772-r*.69} {398-r*.72} A {r} {r} 0 0 1 {772+r*.69} {398-r*.72}" stroke="{BLUE}" stroke-width="4" fill="none" stroke-linecap="round"/>')
a.text(772,467,'ESP-NOW',28,NAVY,700,'middle')
a.text(772,507,'2.4 GHz  /  CH 1',19,BLUE,700,'middle')
a.lines(772,545,['Broadcast interval','approximately 10 s'],18,MUTED,26,'middle')
a.line([(870,447),(928,447),(928,359),(980,359)],BLUE,3)
a.line([(928,447),(928,594),(980,594)],BLUE,3)
a.rect(980,273,542,180,BG,14); a.device(1000,301,112,83,'esp'); a.text(1130,318,'ESP8266 receiver',24,NAVY,700); a.lines(1130,347,['Status box outside the lab','Runs independently of the sign'],18,MUTED,25); a.pill(1000,403,203,'OUTSIDE BOX',BLUE_L,BLUE)
a.rect(980,490,542,269,GREEN_L,14); a.device(1000,507,112,81,'esp'); a.text(1130,535,'ESP32-S3 receiver',24,NAVY,700); a.lines(1130,564,['LED sign controller'],17,MUTED); a.line([(1251,598),(1251,620)],GREEN,3)
a.panel(1002,635,498,85,'#44F393','ELAB IS OPEN'); a.text(1251,746,'128 × 32 RGB matrix  •  2 chained panels',19,GREEN,700,'middle')
a.save('01_System_Architecture')

# 02 hardware mapping
a=Art('02','Hardware interface & logical wiring','GPIO mapping taken from the boot log of the original working firmware.')
a.rect(52,204,571,580,WHITE,18,LINE); a.text(78,245,'ESP32-S3 signal assignment',26,NAVY,700)
groups=[('RGB data','R1 39   G1 13   B1 48','R2 47   G2 14   B2 21',BLUE),('Row address','A 40     B 11     C 41     D 12','E = unused',GREEN),('Timing / enable','LAT 20    OE 1    CLK 42','GPIO20 also serves native USB D+',AMBER),('Ground reference','GND — common reference','Verify supplies and ground routing',MUTED)]
for i,(t,l1,l2,c) in enumerate(groups):
 y=266+i*120;a.rect(78,y,519,103,BG,11);a.rect(78,y,6,103,c,3);a.text(96,y+30,t,21,c,700);a.text(96,y+58,l1,20,NAVY,700);a.text(96,y+82,l2,16,MUTED)
a.rect(664,238,371,376,WHITE,18,LINE);a.text(689,279,'Signal adapter',25,NAVY,700)
for x in [706,851]:
 a.rect(x,312,115,126,'#273545',7)
 for i in range(9):
  a.rect(x-8,322+i*12,8,7,'#ACB7C7',1);a.rect(x+115,322+i*12,8,7,'#ACB7C7',1)
 a.text(x+57,368,'ALS241',15,WHITE,700,'middle')
 a.text(x+57,390,'20-pin',13,'#B3C5D8',400,'middle')
a.lines(689,478,['2 × SN74ALS241AN buffers','Signal interface to HUB75 ribbon','Exact IC-pin routing unverified'],19,MUTED,30)
a.line([(623,319),(664,319)],BLUE);a.line([(623,439),(664,439)],GREEN);a.line([(623,559),(664,559)],MUTED)
a.rect(1079,238,469,376,WHITE,18,LINE);a.text(1104,279,'HUB75 panel chain',25,NAVY,700)
a.panel(1112,318,403,101,'#44F393','PANEL 1');a.text(1313,445,'64 × 32  /  DATA IN',18,MUTED,700,'middle')
a.line([(1313,455),(1313,485)],BLUE)
a.panel(1112,490,403,90,'#44F393','PANEL 2')
a.line([(1035,396),(1079,396)],BLUE);a.text(1313,602,'HUB75 OUT → IN  •  128 × 32 total',17,MUTED,700,'middle')
a.rect(664,641,884,143,AMBER_L,15);a.text(687,675,'Power and programming',23,AMBER,700)
a.lines(687,707,['Use a regulated panel supply; verify the panel voltage and current rating.','Common signal ground. Never use laptop USB to power the panels.','Isolate the ESP32-S3 for programming because GPIO20 serves both LAT and native USB.'],17,DARK,27)
a.save('02_HUB75_Hardware_Wiring')

# 03 button wiring
a=Art('03','Button control & active-low signals','Connections derived from the source code; physical wiring not independently traced.')
a.rect(52,205,430,537,WHITE,17,LINE);a.text(78,246,'Physical controls',26,NAVY,700)
a.rect(585,205,460,537,WHITE,17,LINE);a.text(612,246,'Raspberry Pi',26,NAVY,700)
a.rect(1150,205,398,537,WHITE,17,LINE);a.text(1177,246,'ESP8266 sender',26,NAVY,700)
for i,(state,color,bcmin,bcmout,din) in enumerate([('OPEN',GREEN,26,12,'D7'),('CLOSED',RED,13,5,'D6'),('BRB',AMBER,19,6,'D5')]):
 y=278+i*137
 a.rect(80,y,374,109,BG,12);a.circle(126,y+54,22,color);a.text(166,y+48,state,25,NAVY,700);a.text(166,y+76,'Active-low button',18,MUTED)
 a.line([(454,y+55),(585,y+55)],color if color==GREEN else MUTED)
 a.rect(613,y,404,109,BG,12);a.text(636,y+44,'BCM '+str(bcmin)+'  IN',22,NAVY,700);a.text(995,y+44,'OUT  '+str(bcmout),22,NAVY,700,'end');a.text(636,y+76,'Website + indicator logic',16,MUTED)
 a.line([(1017,y+55),(1150,y+55)],color if color==GREEN else MUTED)
 a.rect(1178,y,342,109,BG,12);a.text(1200,y+42,din+'   INPUT_PULLUP',21,NAVY,700);a.text(1200,y+78,'LOW → '+state,19,color,700)
a.rect(52,765,1496,48,BLUE_L,12);a.text(800,796,'Radio packet values: CLOSED = 1   •   OPEN = 2   •   BRB = 3  |  Broadcast every ~10 seconds',20,BLUE,700,'middle')
a.save('03_Button_Interface')

# 04 protocol
a=Art('04','Wireless data protocol','The ESP32-S3 validates only the stable packet prefix, ignoring the nonportable trailing Arduino String object.')
a.rect(52,205,1496,213,WHITE,18,LINE);a.text(78,248,'ESP-NOW payload',25,NAVY,700)
x=78
for off,w,head,body,col,light in [('Bytes 0–31',610,'Marker / char[32]','Starts with THIS IS A CHAR',BLUE,BLUE_L),('Bytes 32–35',379,'Status / int32','Little-endian value',GREEN,GREEN_L),('Bytes 36 onward',453,'Remaining fields','Float / String / bool • ignored',MUTED,BG)]:
 a.rect(x,273,w-12,112,light,10);a.rect(x,273,w-12,32,col,8);a.text(x+16,295,off,16,WHITE,700);a.text(x+16,335,head,22,NAVY,700);a.text(x+16,366,body,18,MUTED);x+=w
for i,(code,state,c,l) in enumerate([('01 00 00 00','CLOSED',RED,RED_L),('02 00 00 00','OPEN',GREEN,GREEN_L),('03 00 00 00','BRB',AMBER,AMBER_L)]):
 x=52+i*510;a.rect(x,448,476,140,l,15);a.text(x+24,489,code,24,c,700);a.text(x+24,549,state,33,NAVY,700)
a.rect(52,620,1496,189,WHITE,17,LINE);a.text(78,657,'Receiver validation',24,NAVY,700)
items=[('1','Length ≥ 36 bytes'),('2','Marker matches'),('3','State is 1, 2 or 3'),('4','Queue latest status')]
for i,(n,t) in enumerate(items):
 x=78+i*365;a.rect(x,680,325,91,BG,11);a.circle(x+29,725,17,BLUE);a.text(x+29,731,n,16,WHITE,700,'middle');a.text(x+57,731,t,18,NAVY,700)
 if i<3:a.line([(x+325,725),(x+359,725)],BLUE,2)
a.save('04_ESP_NOW_Packet_Protocol')

# 05 module architecture
a=Art('05','Modular firmware architecture','Separate radio reception, packet parsing, status tracking and HUB75 rendering for maintainability.')
a.rect(52,206,1496,101,NAVY,15);a.text(78,249,'main.cpp',30,WHITE,700);a.text(78,281,'Startup, initialization and main loop orchestration',20,'#B9CDE5')
a.rect(1185,222,340,65,'#30445F',10);a.text(1355,249,'Config.h',22,WHITE,700,'middle');a.text(1355,272,'GPIOs, timings, dimensions',15,'#C2D3E5',400,'middle')
modules=[('RadioReceiver','Wi-Fi station • CH1',['Receive broadcast','Pass data to protocol','Overwrite latest-status queue'],BLUE),('StatusProtocol','Payload decoding',['Check marker and length','Map 1 / 2 / 3 to state','Provide display text & RGB'],BLUE),('StatusTracker','State and heartbeat',['Accept latest valid state','Refresh timeout','Expire after 35 seconds'],GREEN),('MatrixDisplay','HUB75 rendering',['Initialize DMA driver','Draw 4× text, color','Advance 1 px per 50 ms'],GREEN)]
for i,(name,subtitle,desc,c) in enumerate(modules):
 x=52+i*382;a.rect(x,361,350,236,WHITE,15,LINE);a.rect(x,361,350,7,c,3);a.text(x+18,406,name,25,NAVY,700);a.text(x+18,438,subtitle,18,c,700);a.lines(x+18,482,desc,17,MUTED,31);a.line([(x+175,307),(x+175,361)],MUTED,2)
 if i<3:a.line([(x+350,468),(x+380,468)],BLUE if i<2 else GREEN,2)
a.rect(52,640,728,164,BLUE_L,14);a.text(76,679,'Wi-Fi callback context',23,BLUE,700);a.lines(76,711,['Validate the incoming packet; store latest valid state in a','one-entry FreeRTOS queue. Callback never renders the display.'],18,DARK,29)
a.rect(820,640,728,164,GREEN_L,14);a.text(844,679,'Application loop / DMA',23,GREEN,700);a.lines(844,711,['Consume state, refresh timestamp, update scroll frames.','DMA maintains the panel refresh independently.'],18,DARK,29)
a.save('05_Modular_Firmware_Architecture')

# 06 runtime flow
a=Art('06','Firmware runtime & state handling','Received state changes update the scrolling message; repeated heartbeats do not restart the text.')
a.chip(52,211,394,104,'Initialize system',['20 s startup delay; radio + matrix'],BLUE)
a.line([(446,263),(533,263)],BLUE)
a.chip(533,211,534,104,'Start with NO SIGNAL',['Wait for latest valid ESP-NOW message'],BLUE)
a.line([(1067,263),(1154,263)],BLUE)
a.chip(1154,211,394,104,'Continuous loop',['Poll queue and refresh timer'],GREEN)
a.line([(1351,315),(1351,361)],GREEN)
a.rect(52,370,1496,178,WHITE,15,LINE)
a.text(78,407,'Process packet if available',23,NAVY,700)
for i,(t,msg,c) in enumerate([('Valid packet','Refresh heartbeat',BLUE),('New state','Set text + color',GREEN),('Same state','Keep scroll position',MUTED)]):
 x=78+i*488;a.rect(x,428,456,89,BG,11);a.text(x+20,464,t,22,c,700);a.text(x+20,493,msg,18,MUTED)
a.line([(800,548),(800,565),(416,565),(416,589)],GREEN,2);a.line([(800,565),(1184,565),(1184,589)],MUTED,2)
a.rect(52,589,728,190,GREEN_L,15);a.text(76,630,'Heartbeat available',26,GREEN,700);a.lines(76,670,['1 → CLOSED (red)','2 → OPEN (green)','3 → BRB (yellow)'],21,DARK,32)
a.rect(820,589,728,190,AMBER_L,15);a.text(844,630,'No valid packet for 35 seconds',26,AMBER,700);a.lines(844,670,['Show gray NO SIGNAL.','Continue scrolling; recover on next valid packet.','Normal interval is approximately 10 seconds.'],19,DARK,32)
a.save('06_Runtime_Status_Flow')

# 07 LED message illustration with 4x glyphs
a=Art('07','RGB matrix display behavior','Illustrative scrolling viewport of the 128 × 32 display; full message travels across the panel.')
glyph={
'E':[31,16,16,30,16,16,31],'L':[16,16,16,16,16,16,31],'A':[14,17,17,31,17,17,17],
'B':[30,17,17,30,17,17,30],'I':[14,4,4,4,4,4,14],'S':[15,16,16,14,1,1,30],
'O':[14,17,17,17,17,17,14],'P':[30,17,17,30,16,16,16],'N':[17,25,25,21,19,19,17],
'C':[14,17,16,16,16,17,14],'D':[30,17,17,17,17,17,30],'R':[30,17,17,30,20,18,17],
'G':[14,17,16,23,17,17,15],' ': [0]*7}
for i,(label,message,color,offset,tcol) in enumerate([('OPEN','ELAB IS OPEN  ','#4CED8F',185,GREEN),('CLOSED','ELAB IS CLOSED  ','#FF5B63',191,RED),('BRB','ELAB IS BRB  ','#FFD850',168,AMBER),('NO SIGNAL','NO SIGNAL  ','#B5BAC0',65,MUTED)]):
 x=52+(i%2)*763;y=204+(i//2)*300
 a.rect(x,y,733,272,WHITE,15,LINE);a.text(x+20,y+36,label,24,tcol,700);a.text(x+710,y+35,'128 × 32',17,MUTED,400,'end')
 px0=x+27;py0=y+59;step=5.28;pw=128*step;ph=32*step
 a.rect(px0-5,py0-5,pw+10,ph+10,'#101D2B',8)
 lit=set()
 for j,ch in enumerate(message):
  for row,bits in enumerate(glyph[ch]):
   for col in range(5):
    if bits&(1<<(4-col)):
     for dy in range(4):
      for dx in range(4):
       xx=(j*24+col*4+dx-offset)%(len(message)*24); yy=row*4+dy
       if xx<128:lit.add((xx,yy))
 for row in range(32):
  for col in range(128):
   a.circle(px0+col*step+step/2,py0+row*step+step/2,1.7,color if (col,row) in lit else '#2A3A4B')
 a.text(x+20,y+252,'Message: '+message.strip(),18,NAVY,700)
a.save('07_LED_Display_States')

# 08 portfolio / engineering project overview
a=Art('08','Project overview','IoT-based wireless laboratory status management system  |  Hardware, firmware and integration.')
a.rect(52,204,996,592,NAVY,20);a.text(82,253,'eLab SmartConnect',39,WHITE,700);a.text(82,290,'Collaborative embedded systems project',23,'#B7CCE5')
a.panel(82,345,936,185,'#43F192','ELAB IS OPEN')
a.text(82,573,'Physical controls',22,'#B7CCE5',700);a.text(557,573,'Wireless link',22,'#B7CCE5',700)
for j,(c,t) in enumerate([(GREEN,'OPEN'),(AMBER,'BRB'),(RED,'CLOSED')]):
 x=115+j*133;a.circle(x,620,21,c);a.text(x,664,t,15,WHITE,700,'middle')
a.line([(415,620),(541,620)],BLUE,3,True,True)
a.device(564,597,126,91,'esp');a.line([(690,641),(828,641)],BLUE,3,True,True);a.device(847,597,126,91,'esp')
a.text(629,714,'ESP8266',17,'#B7CCE5',700,'middle');a.text(910,714,'ESP32-S3',17,'#B7CCE5',700,'middle')
a.text(82,770,'Integrated with Raspberry Pi, website and outside status box.',19,'#B7CCE5')
a.rect(1083,204,465,592,WHITE,20,LINE);a.text(1109,248,'Engineering scope',25,NAVY,700)
for j,(headline,desc,c) in enumerate([('Hardware','GPIO mapping & buffer interface',BLUE),('Firmware','C++ modular design & DMA display',GREEN),('Communication','ESP-NOW compatible receiver',BLUE),('Testing','Serial diagnostics & integration',GREEN),('Documentation','Recovery, diagrams, rebuild guide',MUTED)]):
 y=277+j*97;a.rect(1108,y,414,83,BG,10);a.rect(1108,y,5,83,c,2);a.text(1125,y+30,headline,22,NAVY,700);a.text(1125,y+59,desc,16,MUTED)
a.save('08_Project_Overview')

print('Created eight diagrams in PNG and SVG')
