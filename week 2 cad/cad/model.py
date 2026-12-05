"""Parametric CAD model: Smart wearable multi-parameter monitor (ECG + PPG). Units: mm."""
import os, cadquery as cq
HERE=os.path.dirname(os.path.abspath(__file__))
L,W,H,WALL,FLOOR,SPLIT=50,40,18,2.0,1.5,10.0
LID_T=1.5
BOSS=[(x,y) for x in(-20,20) for y in(-15,15)]

def box(x0,x1,y0,y1,z0,z1):
    return cq.Workplane("XY").box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def rbox(l,w,z0,z1,r):
    return box(-l/2,l/2,-w/2,w/2,z0,z1).edges("|Z").fillet(r)
def cyl(x,y,z0,z1,d):
    return cq.Workplane("XY").center(x,y).circle(d/2).extrude(z1-z0).translate((0,0,z0))

def base_shell():
    s=rbox(L,W,0,SPLIT,5).cut(rbox(L-2*WALL,W-2*WALL,FLOOR,SPLIT+1,3))
    for x,y in BOSS: s=s.union(cyl(x,y,FLOOR,8.8,4.4))
    for x,y in BOSS: s=s.cut(cyl(x,y,-1,9,2.3)).cut(cyl(x,y,-1,1.6,4.0))
    s=s.cut(box(-4.5,1.5,-2,2,-1,FLOOR+.1))      # optical window
    for x in(-11,9): s=s.cut(cyl(x,0,-1,FLOOR+.1,7.2))   # back ECG electrodes
    for sy in(-1,1):                             # strap lugs, 22 mm strap
        for x in(-13,13):
            lug=box(x-2,x+2,*sorted((sy*19.5,sy*25)),1.0,5.5)
            lug=lug.cut(cq.Workplane("YZ").center(sy*22.5,3.25).circle(.9).extrude(6,both=True).translate((x,0,0)))
            s=s.union(lug)
    s=s.cut(box(-26,-22,-2.1,2.1,8.6,SPLIT+1))   # side button slot
    return s

def lid(t=LID_T, ribs=False):
    top=SPLIT+8.0; inner=top-t
    s=rbox(L,W,SPLIT,top,5).cut(rbox(L-2*WALL,W-2*WALL,SPLIT-1,inner,3))
    for x,y in BOSS:
        s=s.union(cyl(x,y,SPLIT,inner+.01,4.4)).cut(cyl(x,y,SPLIT-1,15.5,1.7))
    s=s.cut(box(-12,12,-7,7,inner-1,top+1))      # display window
    s=s.cut(box(22,26,-4.7,4.7,SPLIT-1,13.45))   # USB-C opening
    s=s.cut(box(-26,-22,-2.1,2.1,SPLIT-1,12.4))  # side button slot
    for x in(-12,-9,-6): s=s.cut(cyl(x,13,inner-1,top+1,1.4))  # sound holes
    s=s.cut(cyl(7,-15.2,inner-1,top+1,6.2))      # front (finger) ECG electrode
    s=s.cut(cyl(-6,-15,inner-1,top+1,2.7))       # status LED light pipe
    return s

def components():
    pcb=rbox(45.6,35.6,8.8,10.0,2.8)
    for x,y in BOSS: pcb=pcb.cut(cyl(x,y,8,11,2.3))
    c={"Main_PCB":pcb,
    "ESP32_WROOM_32E":box(-19,6.5,-9,9,10,13.1),
    "OLED_PCB":box(-13.5,13.5,-13.5,13.5,13.8,14.8),
    "OLED_Glass":box(-13.35,13.35,-9.6,9.6,14.8,16.2),
    "OLED_Header":box(-10,10,-12.5,-10.5,10,13.8),
    "USB_C":box(15.5,23.4,-4.5,4.5,10,13.2),
    "Charger_IC":box(14,18.5,-10,-6,10,11.5),
    "Buzzer":cyl(-9,13.7,10,13.5,7.0).cut(box(-14,-4,9,12.6,13.75,15)),
    "Button":box(-22.8,-19.2,-2,2,10,12.2),
    "Button_Cap":box(-25.6,-22.8,-1.9,1.9,10.1,12.2),
    "LiPo_503035":box(-17.5,17.5,-15,15,3.1,8.4),
    "Sensor_PCB":box(-15,13,-7,7,1.7,2.7),
    "MAX30102":box(-4.3,1.3,-1.65,1.65,0.15,1.7),
    "ECG_Electrode_Back_1":cyl(-11,0,-0.5,1.7,7.0),
    "ECG_Electrode_Back_2":cyl(9,0,-0.5,1.7,7.0),
    "ECG_Electrode_Front":cyl(7,-15.2,16.5,18.2,6.0),
    "AD8232_ECG_AFE":box(9,13,10,14,10,10.8),
    "Status_LED_Pipe":cyl(-6,-15,10,18.1,2.5)}
    return c

COL={"Base_Shell":(.25,.45,.65),"Lid":(.75,.8,.85),"Main_PCB":(.05,.45,.2),"ESP32_WROOM_32E":(.6,.6,.62),
"OLED_PCB":(.1,.2,.6),"OLED_Glass":(.05,.05,.08),"OLED_Header":(.15,.15,.15),"USB_C":(.8,.8,.75),"Charger_IC":(.2,.2,.2),
"Buzzer":(.1,.1,.1),"Button":(.5,.5,.5),"Button_Cap":(.9,.4,.1),"LiPo_503035":(.85,.7,.2),"Sensor_PCB":(.45,.15,.5),
"MAX30102":(.8,.15,.15),"ECG_Electrode_Back_1":(.85,.65,.25),"ECG_Electrode_Back_2":(.85,.65,.25),"ECG_Electrode_Front":(.85,.65,.25),
"AD8232_ECG_AFE":(.3,.3,.35),"Status_LED_Pipe":(.1,.8,.3)}

def parts():
    return {"Base_Shell":base_shell(),"Lid":lid(),**components()}

if __name__=="__main__":
    p=parts(); a=cq.Assembly(name="VitalMonitor")
    for n,s in p.items():
        a.add(s,name=n,color=cq.Color(*COL[n]))
        cq.exporters.export(s,f"{HERE}/{n}.stl",tolerance=.02)
    a.export(f"{HERE}/VitalMonitor_Assembly.step")
    for n in("Base_Shell","Lid"): cq.exporters.export(p[n],f"{HERE}/{n}.step")
    for n,s in p.items():
        v=s.val(); print(n,len(s.solids().vals()),v.isValid(),round(v.Volume(),1))
    names=list(p); bad=0; pairs=0
    for i,m in enumerate(names):
        for n in names[i+1:]:
            pairs+=1; i_=p[m].intersect(p[n]); vol=sum(x.Volume() for x in i_.solids().vals())
            if vol>.01: bad+=1; print("CLASH",m,n,round(vol,2))
    print("pairs",pairs,"clashes",bad)
    bb=a.toCompound().BoundingBox(); print("bbox",bb.xlen,bb.ylen,bb.zlen)
