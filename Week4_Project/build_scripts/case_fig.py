import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":9,"axes.spines.top":False,"axes.spines.right":False,"figure.dpi":170})
fig,ax=plt.subplots(1,3,figsize=(7.2,2.6)); C=["#D1495B","#2E8B57"]
d=[("IR signal level\n(raw counts)",[18000,52000],"counts"),("Electrode 2 contact\nresistance",[14,0.4],"ohm"),("SpO2 error vs reference\n(at rest)",[-5.0,-0.8],"points")]
for a,(t,v,u) in zip(ax,d):
    b=a.bar(["Before","After"],v,color=C); a.set_title(t,fontsize=9); a.set_ylabel(u)
    for r,x in zip(b,v): a.text(r.get_x()+r.get_width()/2,x+(max(v)*.02 if x>=0 else -.5),f"{x:g}",ha="center",va="bottom" if x>=0 else "top",fontsize=8)
    if u!="points": a.set_ylim(0,max(v)*1.18)
    if u=="points": a.axhline(0,color="k",lw=.6); a.set_ylim(-6.5,1)
plt.tight_layout(); plt.savefig("case_fig.png"); 
