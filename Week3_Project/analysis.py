"""Statistical analysis and figures. Reads data/*.csv, writes figs/*.png and results.json."""
import json, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, scipy.stats as st
import statsmodels.api as sm, statsmodels.formula.api as smf
from statsmodels.stats.multicomp import pairwise_tukeyhsd
plt.rcParams.update({"font.size":9,"axes.spines.top":False,"axes.spines.right":False,"figure.dpi":170})
C1,C2,C3,C4="#1F3A5F","#D1495B","#2E8B57","#E0A100"
R={}
A=pd.read_csv("data/accuracy.csv"); B=pd.read_csv("data/alert_latency.csv"); P=pd.read_csv("data/power.csv")
D=pd.read_csv("data/reliability.csv"); E=pd.read_csv("data/leadoff.csv"); T=pd.read_csv("data/thermal.csv")
order=["Rest","Typing","Walking","Jogging"]
# ---- 1. HR agreement
A["e_ppg"]=A.hr_ppg-A.hr_ref; A["e_ecg"]=A.hr_ecg-A.hr_ref
def ba(e): return e.mean(),e.mean()-1.96*e.std(ddof=1),e.mean()+1.96*e.std(ddof=1)
R["ba_ppg"]=ba(A.e_ppg); R["ba_ecg"]=ba(A.e_ecg)
R["mape_ppg"]=float((A.e_ppg.abs()/A.hr_ref).mean()*100); R["mape_ecg"]=float((A.e_ecg.abs()/A.hr_ref).mean()*100)
R["ppg_by_act"]={a:dict(mae=float(A[A.activity==a].e_ppg.abs().mean()),sd=float(A[A.activity==a].e_ppg.std()),
    within5=float((A[A.activity==a].e_ppg.abs()<=5).mean()*100),loa=float(1.96*A[A.activity==a].e_ppg.std())) for a in order}
R["ecg_mae"]=float(A.e_ecg.abs().mean())
fig,ax=plt.subplots(1,2,figsize=(7.2,3.1),sharey=True)
for a_,e,c,t in [(ax[0],"e_ppg",C2,"PPG heart rate"),(ax[1],"e_ecg",C1,"ECG heart rate")]:
    m=(A.hr_ref+A[e.replace("e_","hr_")])/2; mu,lo,hi=ba(A[e])
    a_.scatter(m,A[e],s=4,alpha=.35,color=c)
    for y,ls in [(mu,"-"),(lo,"--"),(hi,"--")]: a_.axhline(y,color="k",ls=ls,lw=.8)
    a_.set_title(f"{t}\nbias {abs(mu) if abs(mu)<.05 else mu:.1f}, LoA [{lo:.1f}, {hi:.1f}] bpm",fontsize=8.5); a_.set_xlabel("Mean of device and reference (bpm)")
ax[0].set_ylabel("Device - reference (bpm)"); plt.tight_layout(); plt.savefig("figs/f1_blandaltman.png"); plt.close()
# ANOVA + Tukey (|error| ~ activity), regression on motion
an=st.f_oneway(*[A[A.activity==a].e_ppg.abs() for a in order]); R["anova_act"]=[float(an.statistic),float(an.pvalue)]
kw=st.kruskal(*[A[A.activity==a].e_ppg.abs() for a in order]); R["kruskal"]=[float(kw.statistic),float(kw.pvalue)]
tk=pairwise_tukeyhsd(A.e_ppg.abs(),A.activity); R["tukey_sig_pairs"]=int(tk.reject.sum())
ols=smf.ols("I(abs(e_ppg))~motion_g",A).fit(); R["motion_slope"]=[float(ols.params.motion_g),float(ols.conf_int().loc["motion_g",0]),float(ols.conf_int().loc["motion_g",1]),float(ols.rsquared)]
fig,ax=plt.subplots(1,2,figsize=(7.2,3.1))
ax[0].boxplot([A[A.activity==a].e_ppg.abs() for a in order],tick_labels=order,showfliers=True,flierprops=dict(markersize=2,alpha=.4),
   boxprops=dict(color=C1),medianprops=dict(color=C2)); ax[0].axhline(5,color=C4,ls="--",lw=1); ax[0].text(.6,5.6,"5 bpm target",color=C4,fontsize=8)
ax[0].set_ylabel("|PPG HR error| (bpm)"); ax[0].set_title("Error grows with activity")
ax[1].scatter(A.motion_g,A.e_ppg.abs(),s=4,alpha=.3,color=C1); xs=np.linspace(0,A.motion_g.max(),50)
ax[1].plot(xs,ols.params.Intercept+ols.params.motion_g*xs,color=C2); ax[1].set_xlabel("Motion index (g RMS)"); ax[1].set_ylabel("|PPG HR error| (bpm)")
ax[1].set_title(f"Slope {ols.params.motion_g:.1f} bpm/g, R²={ols.rsquared:.2f}"); plt.tight_layout(); plt.savefig("figs/f2_motion.png"); plt.close()
# outliers (>15 bpm)
R["ppg_outliers"]=[int((A.e_ppg.abs()>15).sum()),float((A.e_ppg.abs()>15).mean()*100)]
R["outlier_by_act"]={a:int(((A.activity==a)&(A.e_ppg.abs()>15)).sum()) for a in order}
# ---- 2. SpO2
A["e_spo"]=A.spo2_dev-A.spo2_ref
arms=lambda d:float(np.sqrt((d.e_spo**2).mean()))
R["arms_all"]=arms(A); R["spo_bias"]=float(A.e_spo.mean())
A["band"]=pd.cut(A.spo2_ref,[79,90,94,100],labels=["<90","90-94",">94"]); 
R["arms_band"]={str(b):[arms(g),int(len(g)),float(g.e_spo.mean())] for b,g in A.groupby("band",observed=True)}
R["arms_rest"]=arms(A[A.activity=="Rest"]); R["arms_move"]=arms(A[A.activity.isin(["Walking","Jogging"])])
A["tone"]=np.where(A.skin_tone>=5,"Fitzpatrick V-VI","Fitzpatrick I-IV")
g1,g2=A[A.tone=="Fitzpatrick I-IV"].e_spo,A[A.tone!="Fitzpatrick I-IV"].e_spo
tt=st.ttest_ind(g2,g1,equal_var=False); R["tone"]={"bias_lo":float(g1.mean()),"bias_hi":float(g2.mean()),"diff":float(g2.mean()-g1.mean()),"p":float(tt.pvalue),
  "arms_lo":arms(A[A.tone=="Fitzpatrick I-IV"]),"arms_hi":arms(A[A.tone!="Fitzpatrick I-IV"])}
# subject-level mean to avoid pseudo-replication
sub=A.groupby(["subject","tone"]).e_spo.mean().reset_index(); s1,s2=sub[sub.tone=="Fitzpatrick I-IV"].e_spo,sub[sub.tone!="Fitzpatrick I-IV"].e_spo
R["tone_subject_level"]=[int(len(s1)),int(len(s2)),float(st.ttest_ind(s2,s1,equal_var=False).pvalue)]
fig,ax=plt.subplots(1,2,figsize=(7.2,3.1))
ax[0].scatter(A.spo2_ref,A.spo2_dev,s=4,alpha=.3,color=C1); ax[0].plot([80,100],[80,100],"k--",lw=.8); ax[0].set_xlabel("Reference SpO₂ (%)"); ax[0].set_ylabel("Device SpO₂ (%)"); ax[0].set_title("Device over-reads at low saturation")
bands=list(R["arms_band"]); ax[1].bar(bands,[R["arms_band"][b][0] for b in bands],color=[C2,C4,C3]); ax[1].set_ylim(0,3.6); ax[1].axhline(3,color="k",ls="--",lw=1); ax[1].text(-.4,3.1,"ISO 80601-2-61 limit: 3.0 %",fontsize=8)
ax[1].set_xlabel("Reference SpO₂ band (%)"); ax[1].set_ylabel("Arms (%)"); ax[1].set_title("Accuracy by saturation band"); plt.tight_layout(); plt.savefig("figs/f3_spo2.png"); plt.close()
# ---- 3. latency
v0,v1=B[B.fw=="v1.0"].latency_s,B[B.fw=="v1.1"].latency_s
mw=st.mannwhitneyu(v0,v1); R["lat"]={k:{"median":float(v.median()),"p95":float(v.quantile(.95)),"p99":float(v.quantile(.99)),"max":float(v.max()),
  "pass5":float((v<=5).mean()*100),"n":int(len(v))} for k,v in [("v1.0",v0),("v1.1",v1)]}
R["lat_mw_p"]=float(mw.pvalue)
def wilson(k,n,z=1.96): p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return [float((c-h)*100),float((c+h)*100)]
R["lat_ci"]={k:wilson(int((v<=5).sum()),len(v)) for k,v in [("v1.0",v0),("v1.1",v1)]}
R["lat_channel"]={c:float(B[B.channel==c].latency_s.median()) for c in ["Buzzer","LED","BLE"]}
fig,ax=plt.subplots(1,2,figsize=(7.2,3.1))
bins=np.linspace(0,14,57)
for v,c,l in [(v0,C2,"v1.0"),(v1,C3,"v1.1")]: ax[0].hist(v,bins=bins,alpha=.6,color=c,label=l)
ax[0].axvline(5,color="k",ls="--",lw=1); ax[0].set_xlabel("Alert latency (s)"); ax[0].set_ylabel("Events"); ax[0].legend(frameon=False); ax[0].set_title("Firmware v1.0 has a long tail")
for v,c in [(v0,C2),(v1,C3)]: x=np.sort(v); ax[1].plot(x,np.arange(1,len(x)+1)/len(x)*100,color=c)
ax[1].axvline(5,color="k",ls="--",lw=1); ax[1].set_xlabel("Alert latency (s)"); ax[1].set_ylabel("Cumulative % of alerts"); ax[1].set_title("Share meeting the 5 s requirement"); plt.tight_layout(); plt.savefig("figs/f4_latency.png"); plt.close()
# ---- 4. power / control chart
rt=P[P["mode"]=="Continuous"].copy(); R["power"]={m:[float(g.current_mA.mean()),float(g.current_mA.std()),float(g.runtime_h.mean())] for m,g in P.groupby("mode")}
tt=st.ttest_1samp(rt.runtime_h,4.0); R["runtime_vs4"]=[float(rt.runtime_h.mean()),float(tt.pvalue)]
R["runtime_below4"]=int((rt.runtime_h<4.0).sum())
lots={l:g.current_mA.values for l,g in rt.groupby("lot")}; ft=st.f_oneway(*lots.values()); R["lot_anova_p"]=float(ft.pvalue)
R["lot_means"]={int(l):float(v.mean()) for l,v in lots.items()}
base=rt[rt.lot<3].current_mA; cl,sd=base.mean(),base.std(); R["spc"]=[float(cl),float(cl+3*sd),float(cl-3*sd)]
sig=sd; z=(rt.current_mA.values-cl)/sig; R["we_4of5"]=any(((z[i-4:i+1]>1).sum()>=4) for i in range(4,len(z)))
R["last6_above_cl"]=int((z[-6:]>0).sum()); R["mean_last6"]=float(rt.current_mA.values[-6:].mean()); R["sd_base"]=float(sd)
R["spc_out"]=[int(u) for u in rt[(rt.current_mA>cl+3*sd)|(rt.current_mA<cl-3*sd)].unit]
fig,ax=plt.subplots(1,2,figsize=(7.2,3.1))
ax[0].plot(rt.unit,rt.current_mA,"o-",ms=3,lw=.7,color=C1); 
for y,ls in [(cl,"-"),(cl+3*sd,"--"),(cl-3*sd,"--"),(cl+sd,":"),(cl-sd,":")]: ax[0].axhline(y,color=C2,ls=ls,lw=.9)
ax[0].set_xlabel("Unit (production order)"); ax[0].set_ylabel("Continuous-mode current (mA)"); ax[0].set_title("Control chart (limits from lots 1-2)")
for m,c in [("Continuous",C2),("Power-saving",C4),("Sleep",C3)]: ax[1].hist(P[P["mode"]==m].runtime_h,bins=12,alpha=.7,color=c,label=m)
ax[1].set_xscale("log"); ax[1].set_xlabel("Estimated run time (h, log scale)"); ax[1].set_ylabel("Units"); ax[1].legend(frameon=False); ax[1].set_title("Run time by mode"); plt.tight_layout(); plt.savefig("figs/f5_power.png"); plt.close()
# ---- 5. reliability: Kaplan-Meier + Weibull per mode
def km(t,e):
    o=np.argsort(t); t,e=t[o],e[o]; n=len(t); S=1; xs=[0]; ys=[1]
    for i,(ti,ei) in enumerate(zip(t,e)):
        if ei: S*=1-1/(n-i); xs+=[ti]; ys+=[S]
    xs.append(1000); ys.append(S); return xs,ys
xs,ys=km(D.hours.values,D.failed.values); R["rel"]={"failed":int(D.failed.sum()),"n":len(D),"modes":D[D.failed==1]["mode"].value_counts().to_dict(),"surv1000":float(ys[-1])}
# Poisson-exact CI on failures per unit-hour
th=D.hours.sum(); k=int(D.failed.sum()); lo=st.chi2.ppf(.025,2*k)/2; hi=st.chi2.ppf(.975,2*(k+1))/2
R["rel"].update({"unit_hours":float(th),"rate_per_1e6":k/th*1e6,"rate_ci":[lo/th*1e6,hi/th*1e6],"mttf_h":th/k})
f=D[D.failed==1].hours.values; sh,loc,sc=st.weibull_min.fit(f,floc=0); R["weibull_all"]=[float(sh),float(sc)]
fig,ax=plt.subplots(1,2,figsize=(7.2,3.1))
ax[0].step(xs,ys,where="post",color=C1); ax[0].set_ylim(0,1.02); ax[0].set_xlabel("Accelerated test time (h)"); ax[0].set_ylabel("Survival probability"); ax[0].set_title(f"Kaplan-Meier: {k}/{len(D)} failed by 1000 h")
mc=D[D.failed==1]["mode"].value_counts(); ax[1].barh(mc.index[::-1],mc.values[::-1],color=C2); ax[1].set_xlabel("Failures"); ax[1].set_title("Failure mode (Pareto)"); plt.tight_layout(); plt.savefig("figs/f6_reliability.png"); plt.close()
# ---- 6. lead-off false alarms
E["bin"]=pd.cut(E.impedance_kohm,[0,300,600,900,1500])
rho=st.spearmanr(E.impedance_kohm,E.false_alarms_8h); R["lead"]={"rho":float(rho.statistic),"p":float(rho.pvalue)}
pm=smf.glm("false_alarms_8h~impedance_kohm",E,family=sm.families.Poisson()).fit(); R["lead"]["irr_per100"]=float(np.exp(pm.params.impedance_kohm*100)); 
R["lead"]["irr_ci"]=[float(np.exp(pm.conf_int().loc["impedance_kohm",i]*100)) for i in (0,1)]
R["lead"]["mean_by_bin"]={str(b):float(g.false_alarms_8h.mean()) for b,g in E.groupby("bin",observed=True)}
R["lead"]["share_ge3"]=float((E.false_alarms_8h>=3).mean()*100); R["lead"]["share_ge3_hi"]=float((E[E.impedance_kohm>900].false_alarms_8h>=3).mean()*100)
fig,ax=plt.subplots(1,2,figsize=(7.2,3.1))
ax[0].scatter(E.impedance_kohm,E.false_alarms_8h+np.random.default_rng(1).uniform(-.1,.1,len(E)),s=5,alpha=.4,color=C1)
xs_=np.linspace(100,1500,50); ax[0].plot(xs_,np.exp(pm.params.Intercept+pm.params.impedance_kohm*xs_),color=C2); ax[0].set_xlabel("Electrode contact impedance (kΩ)"); ax[0].set_ylabel("False lead-off alarms per 8 h"); ax[0].set_title(f"Poisson fit: x{R['lead']['irr_per100']:.2f} per +100 kΩ")
tg=T.groupby("mode").dT_K; ax[1].boxplot([T[T["mode"]==m].dT_K for m in ["Power-saving","Continuous"]],tick_labels=["Power-saving","Continuous"],boxprops=dict(color=C1),medianprops=dict(color=C2))
ax[1].axhline(6,color=C4,ls="--",lw=1); ax[1].text(.55,6.15,"6 K comfort limit (assumed)",fontsize=8,color=C4); ax[1].set_ylabel("Case temperature rise at 60 min (K)"); ax[1].set_title("Self-heating"); plt.tight_layout(); plt.savefig("figs/f7_leadoff_thermal.png"); plt.close()
R["thermal"]={m:[float(g.mean()),float(g.std())] for m,g in tg}; R["thermal_over6_cont"]=float((T[T["mode"]=="Continuous"].dT_K>6).mean()*100)
R["thermal_t"]=float(st.ttest_1samp(T[T["mode"]=="Continuous"].dT_K,6).pvalue)
# ---- 7. FMEA
F=[("Motion corrupts PPG HR",8,7,5),("SpO₂ over-read when true SpO₂ low",9,5,6),("Alert latency tail >5 s (fw v1.0)",9,4,4),("False lead-off alarms",4,4,3),
   ("Electrode corrosion",6,5,4),("Battery swelling",10,2,5),("Strap-lug crack",7,3,3),("Firmware hang",8,3,4),("Case warming >6 K",5,5,2)]
R["fmea"]=[(n,s,o,d,s*o*d) for n,s,o,d in F]
json.dump(R,open("results.json","w"),indent=1,default=float)
fig,ax=plt.subplots(figsize=(7.2,3.1)); fm=sorted(R["fmea"],key=lambda x:x[4]); ax.barh([x[0] for x in fm],[x[4] for x in fm],color=[C2 if x[4]>=200 else C4 if x[4]>=100 else C3 for x in fm])
ax.set_xlabel("Risk priority number (S × O × D)"); ax.set_title("FMEA ranking from the data (red ≥ 200, amber ≥ 100)"); plt.tight_layout(); plt.savefig("figs/f8_fmea.png"); plt.close()
print(json.dumps(R,indent=1,default=float))
