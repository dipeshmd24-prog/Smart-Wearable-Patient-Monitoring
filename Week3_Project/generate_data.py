"""Synthetic dataset for the wearable ECG/PPG monitor (seed fixed). All data are SIMULATED."""
import numpy as np, pandas as pd
rng=np.random.default_rng(2026)
# A. HR/SpO2 agreement: 40 subjects x 4 activities x 15 epochs
act=["Rest","Typing","Walking","Jogging"]; mot={"Rest":.05,"Typing":.25,"Walking":.6,"Jogging":1.1}
hr0={"Rest":68,"Typing":74,"Walking":95,"Jogging":140}; rows=[]
for s in range(1,41):
    tone=rng.integers(1,7); sb=rng.normal(0,.6)
    for a in act:
        for e in range(15):
            ref=rng.normal(hr0[a],7)
            m=max(mot[a]*rng.lognormal(0,.3),0)
            ppg=ref+rng.normal(0,1.2+4.5*m)+(rng.random()<.04*m)*rng.choice([-1,1])*rng.uniform(15,35)
            ecg=ref+rng.normal(0,1.0)
            spo_ref=np.clip(rng.normal(97,1.2) if rng.random()>.2 else rng.uniform(86,94),80,100)
            bias=.3+(94-spo_ref)*.15*(spo_ref<94)+.35*(tone>=5)
            spo=spo_ref+bias+rng.normal(0,1.0+1.6*m)
            rows.append((s,tone,a,round(m,3),ref,ppg,ecg,spo_ref,spo))
A=pd.DataFrame(rows,columns="subject skin_tone activity motion_g hr_ref hr_ppg hr_ecg spo2_ref spo2_dev".split())
A.to_csv("data/accuracy.csv",index=False)
# B. Alert latency (s): firmware v1.0 vs v1.1, 600 events each
def lat(n,sig,tail): 
    x=rng.lognormal(np.log(2.2),sig,n); k=rng.random(n)<tail; x[k]+=rng.uniform(3,9,k.sum()); return x
B=pd.DataFrame({"fw":["v1.0"]*600+["v1.1"]*600,"latency_s":np.r_[lat(600,.35,.06),lat(600,.28,.01)]})
B["channel"]=rng.choice(["Buzzer","LED","BLE"],1200,p=[.4,.4,.2]); B.loc[B.channel=="BLE","latency_s"]+=rng.gamma(2,.4,(B.channel=="BLE").sum())
B.to_csv("data/alert_latency.csv",index=False)
# C. Power: 30 units x 3 modes (mA) + runtime, production lots
rows=[]
for u in range(1,31):
    lot=1+(u>15)+(u>24); off=.0 if lot<3 else 9
    for mode,mu,sd in [("Continuous",104,5),("Power-saving",47,3),("Sleep",6.5,.8)]:
        i=rng.normal(mu,sd)+(off if mode!="Sleep" else off*.15)
        rows.append((u,lot,mode,i,500*.85/i))
C=pd.DataFrame(rows,columns="unit lot mode current_mA runtime_h".split()); C.to_csv("data/power.csv",index=False)
# D. Reliability: 40 units, 1000 h accelerated test, Weibull with 3 failure modes
modes=["Electrode corrosion","Battery swelling","Strap-lug crack","Firmware hang"]
shape=[2.6,3.2,1.8,.9]; scale=[2400,3500,6000,9000]
rows=[]
for u in range(1,41):
    t=[scale[i]*rng.weibull(shape[i]) for i in range(4)]; i=int(np.argmin(t))
    rows.append((u,min(t[i],1000),int(t[i]<=1000),modes[i] if t[i]<=1000 else "None"))
D=pd.DataFrame(rows,columns="unit hours failed mode".split()); D.to_csv("data/reliability.csv",index=False)
# E. Lead-off false alarms per 8h wear vs electrode contact impedance (kOhm), 25 volunteers
imp=rng.uniform(100,1500,300); fa=rng.poisson(.4+ .0000035*imp**1.9/ 10)
E=pd.DataFrame({"impedance_kohm":imp,"false_alarms_8h":fa,"skin":rng.choice(["Dry","Normal","Moist"],300)})
E.to_csv("data/leadoff.csv",index=False)
# F. Case surface temp rise (K) after 60 min
F=pd.DataFrame({"mode":["Continuous"]*30+["Power-saving"]*30,"dT_K":np.r_[rng.normal(7.0,1.1,30),rng.normal(3.1,.6,30)]})
F.to_csv("data/thermal.csv",index=False)
print(A.shape,B.shape,C.shape,D.shape,E.shape,F.shape)
