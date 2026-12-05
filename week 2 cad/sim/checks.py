"""Button travel sweep, key clearances, battery-life and thermal estimates."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../cad")
import model
p=model.parts()
for d in (0,.05,.1,.15,.2,.25,.3):
    c=p["Button_Cap"].translate((d,0,0))
    v={n:sum(s.Volume() for s in c.intersect(p[n]).solids().vals()) for n in ("Base_Shell","Lid","Button")}
    print("travel",d,{k:round(x,3) for k,x in v.items()})
for a,b in [("OLED_Glass","Lid"),("LiPo_503035","Sensor_PCB"),("LiPo_503035","Main_PCB"),("LiPo_503035","Base_Shell"),("ESP32_WROOM_32E","OLED_PCB"),("ESP32_WROOM_32E","Button"),("OLED_Header","Buzzer"),("Button_Cap","Lid"),("ECG_Electrode_Front","OLED_PCB"),("Status_LED_Pipe","OLED_PCB"),("AD8232_ECG_AFE","ESP32_WROOM_32E")]:
    print(a,b,round(p[a].val().distance(p[b].val()),3))
for name,I in [("continuous",{"ESP32":80,"MAX30102":7,"OLED":15,"ECG":.2,"other":3}),("power-saving",{"ESP32":35,"MAX30102":7,"OLED":1.5,"ECG":.2,"other":3})]:
    t=sum(I.values()); P=3.7*t/1000; A=(2*50*40+2*90*18-50*40)*1e-6
    print(name,"mA",t,"hours",round(500*.85/t,1),"W",round(P,3),"dT",round(P/(10*A),1))
