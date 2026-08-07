import sys, numpy as np
from pathlib import Path
sys.path.insert(0, ".")
import lib_ladder as L, build_synth as B
SEED=0
full=L.load_real(); idx=B.alloc_index(full)
allp=sorted({p for ps in idx.parcels for p in ps}); g0=B.draw_g(allp,SEED)
base_v=np.array([sum(g0[p]*round(h,4) for p,h in zip(r.parcels,r.ha)) if r.real_units>0 else 0.0 for r in idx.itertuples()])
cnt={}
for r in idx.itertuples():
    if len(r.parcels)==1 and r.real_units>0 and r.ha[0]>0:
        cnt[r.parcels[0]]=cnt.get(r.parcels[0],0)+1
keep=np.array([len(r.parcels)==1 and r.real_units>0 and r.ha[0]>0 and cnt.get(r.parcels[0],0)>=2 for r in idx.itertuples()])
byp={}
for k,r in enumerate(idx.itertuples()):
    if keep[k]: byp.setdefault(r.parcels[0],[]).append(k)
def build(q,seed=SEED):
    rr=np.random.default_rng(seed); m=np.ones(len(idx))
    for p in sorted(byp):
        ks=byp[p]; low=0.5 if rr.random()<q else 0.75
        order=rr.permutation(len(ks)); m[ks[order[0]]]=1.0; m[ks[order[1]]]=low
        for j in order[2:]: m[ks[j]]=rr.choice([1.0,low])
    return m
lo,hi=0.0,1.0
for _ in range(40):
    q=(lo+hi)/2; m=build(q)
    h=float(np.sum((m*base_v)[keep]*m[keep])/np.sum((m*base_v)[keep]))
    if h>0.850: lo=q
    else: hi=q
mT=build((lo+hi)/2)
syn,_,_=B.synth_register(full,idx,mT,g_of=g0,keep_subset=keep,seed=SEED)
for tb in ("highest","lowest","mid"):
    A=L.register_tables(syn); A,S,g=L.estimate(A,tiebreak=tb)
    res=A[A.m.notna()]
    amb=(res.m_status!="ok").sum()
    print(f"{tb:8s} n={len(res):5d} H={L.H_of(res):.4f} ambiguous={amb} "
          f"units_amb={res.loc[res.m_status!='ok','area_units'].sum():.2f} "
          f"tot={res.area_units.sum():.2f}")

print("--- per-parcel density agreement, SURVIVES control ---")
Ah=L.register_tables(syn); Ah,Sh,gh=L.estimate(Ah,tiebreak="highest")
Al=L.register_tables(syn); Al,Sl,gl=L.estimate(Al,tiebreak="lowest")
common=set(gh)&set(gl)
diff=[p for p in common if abs(gh[p]-gl[p])>1e-6]
print(f"parcels with g: highest {len(gh)} lowest {len(gl)} common {len(common)} differing {len(diff)}")
import pandas as pd
tm=pd.Series(mT, index=range(len(idx)))
# map recovered m back to true m by (ref,dev_ref)
key=idx.assign(mtrue=mT).set_index(["ref","dev_ref"]).mtrue
for tb,AA in (("highest",Ah),("lowest",Al)):
    r=AA[AA.m.notna()].copy()
    r["mtrue"]=[key.get((a,b),float("nan")) for a,b in zip(r.ref,r.dev_ref)]
    r=r[r.mtrue.notna()]
    wrong=r[abs(r.m-r.mtrue)>1e-9]
    print(f"{tb:8s} exact-rung recovery {1-len(wrong)/len(r):.4f}  "
          f"units wrong {wrong.area_units.sum():.2f} of {r.area_units.sum():.2f}  "
          f"mean signed err {float((r.m-r.mtrue).mul(r.area_units).sum()/r.area_units.sum()):+.4f}")
