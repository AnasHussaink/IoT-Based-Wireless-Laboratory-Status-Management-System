from pathlib import Path
import uuid, json, csv
P=Path(__file__).parent
def u(): return str(uuid.uuid4())
def q(s): return json.dumps(str(s))
def n(v): return f'{v:.4f}'.rstrip('0').rstrip('.') or '0'
def pos(x,y): return f'{n(x)} {n(y)}'
def fx(size=1.27,justify='',hide=False): return f'(effects (font (size {size} {size}))'+(f' (justify {justify})' if justify else '')+(' (hide yes)' if hide else '')+')'
def prop(k,v,x=0,y=0,hidden=False,sz=1.27): return f'(property {q(k)} {q(v)} (at {pos(x,y)} 0) {fx(sz,hide=hidden)})'
def rectangle(x1,y1,x2,y2,fill='background'): return f'(rectangle (start {pos(x1,y1)}) (end {pos(x2,y2)}) (stroke (width 0.254) (type default)) (fill (type {fill})))'
def poly(points): return '(polyline (pts '+' '.join(f'(xy {pos(*p)})' for p in points)+') (stroke (width 0.254) (type default)) (fill (type none)))'
defs={}; pins={}
def define(name,ref,description,shape,pl,fp=''):
 # pl = (pin number, pin label, type, x,y, angle, length)
 ps=[]
 for pn,label,typ,x,y,ang,ln in pl:
  ps.append(f'(pin {typ} line (at {pos(x,y)} {ang}) (length {ln}) (name {q(label)} {fx(1.05)}) (number {q(pn)} {fx(0.9)}))')
 pins[name]={str(p[0]):p for p in pl}
 defs[name]=f'(symbol {q(name)} (pin_names (offset 0.75)) (in_bom yes) (on_board yes) '+prop('Reference',ref,0,3)+prop('Value',name,0,-3)+prop('Footprint',fp,hidden=True)+prop('Description',description,hidden=True)+f'(symbol {q(name+"_0_1")} {shape}) (symbol {q(name+"_1_1")} {" ".join(ps)}))'
# module: named GPIOs (logical, not physical header-pad identification)
gps=[39,13,48,47,14,21,40,11,41,12,42,20,1]
sig=['R1','G1','B1','R2','G2','B2','A','B','C','D','CLK','LAT','OE']
pg=[(str(g),f'GPIO{g}','output',25.4,17.78-i*2.54,180,5.08) for i,g in enumerate(gps)]
pg += [('5V','5V','power_in',-25.4,15.24,0,5.08),('GND','GND','power_in',-25.4,10.16,0,5.08),('3V3','3V3','power_out',-25.4,5.08,0,5.08)]
define('ESP32_S3_DevBoard_Logical','A','Logical GPIO and power pins only; actual board footprint and header locations not verified.',rectangle(-20.32,20.32,20.32,-17.78),pg)
ain=[2,4,6,8,11,13,15,17]; out=[18,16,14,12,9,7,5,3]
b=[]
for i,(ai,yi) in enumerate(zip(ain,out)):
 y=15.24-i*2.54
 b.append((str(ai),f'{1 if i<4 else 2}A{i%4+1}','input',-15.24,y,0,5.08))
 b.append((str(yi),f'{1 if i<4 else 2}Y{i%4+1}','tri_state',15.24,y,180,5.08))
b += [('1','~{1OE}','input',-15.24,-10.16,0,5.08),('19','2OE','input',-15.24,-12.7,0,5.08),('20','VCC','power_in',0,22.86,270,5.08),('10','GND','power_in',0,-20.32,90,5.08)]
define('SN74ALS241_Reference','U','Noninverting octal buffer with complementary enables. Reference based on TI 241C family. Verify original AN suffix.',rectangle(-10.16,17.78,10.16,-15.24),b,'Package_DIP:DIP-20_W7.62mm')
# HUB75 symbol with odd / even pin labels from actual panel silkscreen for 64x32
names=['R1','G1','B1','GND','R2','G2','B2','GND','A','B','C','D','CLK','LAT','OE','GND']
j=[]
for i,name in enumerate(names):
 left=i%2==0;y=10.16-(i//2)*2.54
 j.append((str(i+1),name,'passive',-15.24 if left else 15.24,y,0 if left else 180,5.08))
define('HUB75_D_2x8','J','HUB75-D 16-pin panel input; pin 8 ground for photographed 64x32 panel, confirm orientation.',rectangle(-10.16,12.7,10.16,-10.16),j,'Connector_PinHeader_2.54mm:PinHeader_2x08_P2.54mm_Vertical')
define('Logic_Power_Input','J','External regulated 5 V logic supply; panel power on separate harness.',rectangle(-5.08,5.08,5.08,-5.08),[('1','+5V','power_out',10.16,2.54,180,5.08),('2','GND','power_out',10.16,-2.54,180,5.08)])
define('Decoupling_C','C','Non-polar capacitor',poly([(-3.81,0.762),(3.81,0.762)])+poly([(-3.81,-0.762),(3.81,-0.762)]),[('1','~','passive',0,5.08,270,4.318),('2','~','passive',0,-5.08,90,4.318)])
define('Bulk_C_Polarized','C','Polarized capacitor; verify polarity and rating',poly([(-3.81,0.762),(3.81,0.762)])+poly([(-3.81,-0.762),(3.81,-0.762)])+poly([(4.3,1.3),(6.3,1.3)])+poly([(5.3,0.3),(5.3,2.3)]),[('1','+','passive',0,5.08,270,4.318),('2','-','passive',0,-5.08,90,4.318)])
define('Resistor','R','Pull-up resistor',rectangle(-1.27,2.54,1.27,-2.54,'none'),[('1','~','passive',0,5.08,270,2.54),('2','~','passive',0,-5.08,90,2.54)])
# save editable custom library
(P/'eLab.kicad_sym').write_text('(kicad_symbol_lib (version 20231120) (generator "kicad_symbol_editor")\n'+'\n'.join(defs.values())+'\n)')
(P/'sym-lib-table').write_text('(sym_lib_table (version 7) (lib (name "eLab") (type "KiCad") (uri "${KIPRJMOD}/eLab.kicad_sym") (options "") (descr "eLab logical circuit symbols")))')
root=u(); parts=[]; conns={}; refs={}
def inst(name,ref,value,x,y,refxy=None,valxy=None,fp=''):
 ident=u(); refs[ref]=(name,x,y)
 refxy=refxy or (x,y-25.4);valxy=valxy or (x,y-22.86)
 properties=prop('Reference',ref,*refxy,sz=1.5)+prop('Value',value,*valxy,sz=1.3)+prop('Footprint',fp,x,y,True)+prop('Datasheet','',x,y,True)
 parts.append(f'(symbol (lib_id "eLab:{name}") (at {pos(x,y)} 0) (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid "{ident}") {properties} '+''.join(f'(pin {q(p)} (uuid "{u()}"))' for p in pins[name])+f' (instances (project "eLab_SmartConnect_Schematic" (path "/{root}" (reference {q(ref)}) (unit 1)))))')
def wire(p1,p2):
 if p1!=p2: parts.append(f'(wire (pts (xy {pos(*p1)}) (xy {pos(*p2)})) (stroke (width 0) (type default)) (uuid "{u()}"))')
def label(s,x,y,ang=0):
 parts.append(f'(label {q(s)} (at {pos(x,y)} {ang}) {fx(1.27,"left bottom")} (uuid "{u()}"))')
def connect(ref,p,net,extent=10.16):
 name,x,y=refs[ref]; _,_,_,px,py,ang,_=pins[name][str(p)]; a=(round(x+px,4),round(y-py,4))
 if ang==0: z=(a[0]-extent,a[1]); lang=0
 elif ang==180: z=(a[0]+extent,a[1]);lang=0
 elif ang==270: z=(a[0],a[1]-extent);lang=0
 else: z=(a[0],a[1]+extent);lang=0
 wire(a,z);label(net,*z,lang); conns.setdefault(net,[]).append((ref,str(p)))
def nc(ref,p):
 name,x,y=refs[ref]; _,_,_,px,py,ang,_=pins[name][str(p)]
 parts.append(f'(no_connect (at {pos(x+px,y-py)}) (uuid "{u()}"))')
def txt(x,y,s,size=1.75): parts.append(f'(text {q(s)} (at {pos(x,y)} 0) {fx(size,"left")} (uuid "{u()}"))')
def title(x,y,s): txt(x,y,s,2.5)
# sheet size A3 landscape, mm; keep logical groups clear
title(20,20,'01   ESP32-S3 CONTROLLER')
title(125,20,'02   HUB75 SIGNAL BUFFERS')
title(265,20,'03   HUB75-D CONNECTOR')
inst('ESP32_S3_DevBoard_Logical','A1','ESP32-S3-WROOM-2 Dev Board',68.58,76.2,(68.58,50.8),(68.58,53.34))
for g,s in zip(gps,sig): connect('A1',g,'ESP_'+s,10.16)
for p,net in [('5V','+5V_LOGIC'),('GND','GND'),('3V3','+3V3_REF')]: connect('A1',p,net,15.24)
inst('SN74ALS241_Reference','U1','SN74ALS241 (verify suffix)',185.42,63.5,(185.42,26.67),(185.42,29.21),'Package_DIP:DIP-20_W7.62mm')
inst('SN74ALS241_Reference','U2','SN74ALS241 (verify suffix)',185.42,144.78,(185.42,106.68),(185.42,109.22),'Package_DIP:DIP-20_W7.62mm')
for idx,(ref,group) in enumerate([('U1',sig[:8]),('U2',sig[8:])]):
 for i,(ai,yi) in enumerate(zip(ain,out)):
  if i<len(group): connect(ref,ai,'ESP_'+group[i],15.24);connect(ref,yi,'PANEL_'+group[i],7.62)
  else: connect(ref,ai,'GND',15.24);nc(ref,yi)
 for p,net in [('1','GND'),('19','+5V_LOGIC'),('20','+5V_LOGIC'),('10','GND')]: connect(ref,p,net,5.08 if p in ['20','10'] else 15.24)
inst('HUB75_D_2x8','J2','HUB75-D 16-pin',320.04,66.04,(320.04,48.26),(320.04,50.8),'Connector_PinHeader_2.54mm:PinHeader_2x08_P2.54mm_Vertical')
for i,name in enumerate(names): connect('J2',i+1,'GND' if name=='GND' else 'PANEL_'+name,15.24 if i%2==0 else 7.62)
txt(267,93,'Pin 8 = GND on photographed 32-row panel.')
txt(267,99,'Check key / pin 1 orientation before connection.')
txt(267,105,'Panel power is a separate harness; common GND.')
txt(20,110,'Logical GPIO numbers, not physical module pad numbers.')
txt(20,116,'GPIO20 (LAT) conflicts with native USB D+.')
txt(20,122,'Isolate controller while programming. Do not combine supplies.')
txt(125,177,'Both buffer groups enabled: pin 1 LOW, pin 19 HIGH.')
txt(125,183,'U2 unused inputs tied LOW; unused outputs left open.')
title(20,198,'04   LOGIC POWER AND DECOUPLING')
inst('Logic_Power_Input','J1','Regulated 5 V logic input',35.56,223.52,(35.56,213.36),(35.56,215.9))
connect('J1',1,'+5V_LOGIC',7.62);connect('J1',2,'GND',7.62)
for ref,name,value,x in [('C1','Bulk_C_Polarized','100 uF / 10 V',88.9),('C2','Decoupling_C','100 nF',137.16),('C3','Decoupling_C','100 nF',185.42)]:
 inst(name,ref,value,x,223.52,(x+14,222.25),(x+14,225.4))
 connect(ref,1,'+5V_LOGIC',7.62);connect(ref,2,'GND',7.62)
txt(20,248,'C2 and C3 close to U1/U2 VCC and GND. C1 near logic power entry.')
txt(20,254,'Use regulated supply sized for panel separately; no panel current through J1.')
title(265,125,'05   STARTUP BLANKING (PROPOSED)')
inst('Resistor','R1','4.7 k',302.26,147.32,(316.23,146.05),(316.23,149.225))
connect('R1',1,'+3V3_REF',7.62);connect('R1',2,'ESP_OE',7.62)
txt(267,169,'Pull OE high while GPIO is high impedance.')
txt(267,175,'Not a guaranteed fail-safe during power sequencing.')
title(265,198,'DESIGN STATUS')
txt(267,205,'PROPOSED REV A - not a traced original schematic.',2)
txt(267,212,'Verify exact IC suffix, logic levels, timing, power and')
txt(267,218,'module header footprint before PCB layout or fabrication.')
txt(267,224,'No PCB layout / Gerbers supplied. Verify with multimeter.')
txt(267,230,'Reference: TI SDAS153E (ALS241C / AS241A family).')
lib='(lib_symbols '+' '.join(d.replace('(symbol '+q(k),'(symbol '+q('eLab:'+k),1) for k,d in defs.items())+')'
sch=f'(kicad_sch (version 20250114) (generator "eeschema") (uuid "{root}") (paper "A3") (title_block (title "eLab SmartConnect - HUB75 Interface (Proposed Rev A)") (date "2026-12-22") (rev "A - REVIEW") (company "University of Siegen | Collaborative project") (comment 1 "Functional reconstruction; verify legacy IC pins and board footprint before layout.")) {lib}\n'+'\n'.join(parts)+f'\n(sheet_instances (path "/" (page "1"))))'
(P/'eLab_SmartConnect_Schematic.kicad_sch').write_text(sch)
# export expected pin-to-net records, later compared with actual KiCad netlist
with (P/'expected_connections.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['net','reference','pin'])
 for net,v in sorted(conns.items()):
  for ref,p in v:w.writerow([net,ref,p])
print('Expected connections',sum(map(len,conns.values())))
