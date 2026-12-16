import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from risk_data import *
from PIL import Image
plt.rcParams.update({"font.size":8})
rgb=lambda h:tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def matrix(si,pi,title,fn):
    fig,ax=plt.subplots(figsize=(7.2,4.3))
    for s in range(1,6):
        for p in range(1,6):
            ax.add_patch(Rectangle((p-1,s-1),1,1,fc=rgb(COL[level(s*p)]),ec="white",lw=2))
            ids=[r[0][1:] for r in R if r[si]==s and r[pi]==p]
            txt="\n".join(" ".join("H"+i for i in ids[k:k+3]) for k in range(0,len(ids),3))
            ax.text(p-.5,s-.5,txt,ha="center",va="center",fontsize=6.6)
            ax.text(p-.95,s-.2,str(s*p),fontsize=6,color="#555")
    ax.set_xlim(0,5); ax.set_ylim(0,5); ax.set_aspect("auto")
    ax.set_xticks([i+.5 for i in range(5)]); ax.set_xticklabels(["1 Improbable","2 Remote","3 Occasional","4 Probable","5 Frequent"])
    ax.set_yticks([i+.5 for i in range(5)]); ax.set_yticklabels(["1 Negligible","2 Minor","3 Serious","4 Critical","5 Catastrophic"])
    ax.set_xlabel("Probability of harm (P)"); ax.set_ylabel("Severity of harm (S)"); ax.set_title(title,fontsize=9.5)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.tick_params(length=0)
    import matplotlib.patches as mp
    ax.legend(handles=[mp.Patch(fc=rgb(COL[k]),label=k) for k in COL],ncol=4,loc="upper center",bbox_to_anchor=(.5,-.14),frameon=False,fontsize=7.5)
    plt.tight_layout(); plt.savefig("../figs/"+fn,dpi=170); plt.close()
    im=Image.open("../figs/"+fn).convert("RGB").quantize(colors=24,dither=Image.NONE); im.save("../figs/"+fn,optimize=True)
matrix(5,6,"Risk matrix before mitigation (initial risk)","m_before.png")
matrix(8,9,"Risk matrix after mitigation (residual risk)","m_after.png")
from collections import Counter
fig,ax=plt.subplots(1,2,figsize=(7.2,2.8))
lv=["Low","Medium","High","Very high"]
a=Counter(level(r[5]*r[6]) for r in R); b=Counter(level(r[8]*r[9]) for r in R)
import numpy as np; x=np.arange(4)
ax[0].bar(x-.2,[a[l] for l in lv],.4,color="#D1495B",label="Before"); ax[0].bar(x+.2,[b[l] for l in lv],.4,color="#2E8B57",label="After")
ax[0].set_xticks(x); ax[0].set_xticklabels(lv); ax[0].set_ylabel("Number of hazards"); ax[0].legend(frameon=False); ax[0].set_title("Hazards by risk level",fontsize=9)
for s_ in("top","right"): ax[0].spines[s_].set_visible(False)
rs=sorted(R,key=lambda r:r[5]*r[6])[-10:]
ax[1].barh([r[0] for r in rs],[r[5]*r[6] for r in rs],color="#D1495B",label="Before",height=.4,align="edge")
ax[1].barh([r[0] for r in rs],[r[8]*r[9] for r in rs],color="#2E8B57",label="After",height=-.4,align="edge")
ax[1].set_xlabel("Risk score S x P"); ax[1].set_title("Ten highest initial risks",fontsize=9)
for s_ in("top","right"): ax[1].spines[s_].set_visible(False)
plt.tight_layout(); plt.savefig("../figs/bars.png",dpi=170); plt.close()
Image.open("../figs/bars.png").convert("RGB").quantize(colors=24,dither=Image.NONE).save("../figs/bars.png",optimize=True)
