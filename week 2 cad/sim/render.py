import sys,os,numpy as np,pyvista as pv
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+"/../cad"); import model
C=H+"/../cad"; I=H+"/../images"
M={n:pv.read(f"{C}/{n}.stl") for n in model.COL}
def new(w=1600,h=1100):
    p=pv.Plotter(off_screen=True,window_size=(w,h)); p.set_background("white"); p.enable_anti_aliasing("ssaa"); return p
def add(p,n,m,o=1.0):
    p.add_mesh(m,color=model.COL[n],opacity=o,smooth_shading=True,split_sharp_edges=True)
    p.add_mesh(m.extract_feature_edges(30),color="black",line_width=1)
def shot(p,f,d,up=(0,0,1),z=1.3):
    p.camera.focal_point=p.center; p.camera.position=np.array(p.center)+np.array(d)*200; p.camera.up=up
    p.enable_parallel_projection(); p.reset_camera(); p.camera.zoom(z); p.screenshot(f"{I}/{f}.png"); p.close()
p=new()
for n,m in M.items(): add(p,n,m)
shot(p,"01_assembly",(1,-1.2,.9))
p=new()
for n,m in M.items(): add(p,n,m)
shot(p,"02_skin_side",(.5,-.6,-1),(0,1,0))
lv={"Base_Shell":0,"ECG_Electrode_Back_1":14,"ECG_Electrode_Back_2":14,"MAX30102":14,"Sensor_PCB":19,"LiPo_503035":27,"Main_PCB":35,"ESP32_WROOM_32E":43,"USB_C":43,"Charger_IC":43,"Buzzer":43,"Button":43,"Button_Cap":43,"AD8232_ECG_AFE":43,"Status_LED_Pipe":49,"OLED_Header":47,"OLED_PCB":55,"OLED_Glass":58,"Lid":72,"ECG_Electrode_Front":86}
nums=list(lv)
p=new(1500,1500); pts=[];lab=[]
for i,n in enumerate(nums):
    m=M[n].translate((0,0,lv[n]),inplace=False); add(p,n,m)
    b=m.bounds; pts.append((b[1],b[2],(b[4]+b[5])/2)); lab.append(str(i+1))
p.add_point_labels(pts,lab,font_size=30,shape_color="white",always_visible=True,show_points=False)
shot(p,"03_exploded",(1,-1.3,.55),z=0.98)
p=new(1600,800)
import cadquery as cq
cutter=model.box(-40,40,-40,0,-5,30)
for n,sh in model.parts().items():
    r=sh.cut(cutter)
    if r.solids().vals():
        cq.exporters.export(r,"/tmp/s.stl",tolerance=.02); m=pv.read("/tmp/s.stl"); add(p,n,m)
shot(p,"04_section",(0,-1,0),z=1.7)
print(nums)
for name,title,d,up in [("lid_t1.5","Lid, 30 N top load",(1,-1,1),(0,0,1)),("lug_50N","Strap lugs, 50 N pull",(.6,1,.8),(0,0,1))]:
    g=pv.read(f"{H}/{name}.vtu")
    for key,suf in [("von Mises (MPa)","stress"),("Displacement (mm)","disp")]:
        p=new(1200,850); s=g.extract_surface(algorithm="dataset_surface")
        cl=[0,np.percentile(s[key],99.5)]
        p.add_mesh(s,scalars=key,cmap="turbo",clim=cl,scalar_bar_args=dict(color="black",title=key,vertical=False,position_x=.2,position_y=.03,width=.6,title_font_size=26,label_font_size=22,fmt="%.2g"))
        p.add_text(title,color="black",font_size=14); shot(p,f"05_{name}_{suf}",d,up,1.15)
