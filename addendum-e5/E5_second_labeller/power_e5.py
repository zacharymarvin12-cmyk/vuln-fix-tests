"""E5 planning power (assumption-based; iid packets). Scenarios set labeller-vs-classifier error rates per arm."""
import numpy as np, json
rng=np.random.default_rng(20261125); N=50; B=2000; R=500
# y=1 share and classifier NEWTEST rate within y=1 (planning inputs from E3_RESULTS: P(NEWTEST|arm) / P(y=1|arm) approx)
py={'sec':0.63,'ctl':0.49}; q={'sec':0.485/0.63,'ctl':0.315/0.49}
def kappa(a,b):
    po=(a==b).mean(); pe=a.mean()*b.mean()+(1-a.mean())*(1-b.mean()); return (po-pe)/(1-pe) if pe<1 else np.nan
def sim(fn,fp,label):
    # fn: P(clf=0 | truth=1); fp: P(clf=1 | truth=0) per arm. truth prevalence chosen so clf rate = q
    res=[]
    for _ in range(R):
        L=[];C=[];A=[]
        for arm in ('sec','ctl'):
            t=(q[arm]-fp[arm])/(1-fn[arm]-fp[arm]); y=rng.random(N)<t
            c=np.where(y,rng.random(N)>fn[arm],rng.random(N)<fp[arm]); L+=list(y);C+=list(c);A+=[arm]*N
        L=np.array(L,int);C=np.array(C,int);A=np.array(A)
        ks=[];ds=[]
        for _b in range(B//4):
            i=rng.integers(0,2*N,2*N); l,c,a=L[i],C[i],A[i]; ks.append(kappa(l,c))
            d=0
            for arm,sg in (('sec',1),('ctl',-1)):
                m=a==arm; ppv=l[m&(c==1)].mean() if (m&(c==1)).any() else 1; npv=1-l[m&(c==0)].mean() if (m&(c==0)).any() else 1
                d+=sg*py[arm]*(q[arm]*ppv+(1-q[arm])*(1-npv))
            ds.append(d)
        k=kappa(L,C); klo,khi=np.nanpercentile(ks,[2.5,97.5]); dlo,dhi=np.percentile(ds,[2.5,97.5])
        go=k>=0.60 and klo>=0.40 and dlo>0; kill=khi<0.40 or dhi<0.085
        res.append((k,klo,dlo,dhi,go,kill))
    r=np.array(res,float)
    return {'scenario':label,'kappa_mean':round(r[:,0].mean(),3),'kappa_ci_lo_mean':round(r[:,1].mean(),3),'Dcorr_ci_mean':[round(r[:,2].mean(),3),round(r[:,3].mean(),3)],
            'P_GO_kappa_and_D':round(r[:,4].mean(),3),'P_KILL':round(r[:,5].mean(),3)}
out=[sim({'sec':0.13,'ctl':0.10},{'sec':0.0,'ctl':0.0},'E3-like (FN .13/.10, FP 0)'),
     sim({'sec':0.20,'ctl':0.20},{'sec':0.10,'ctl':0.10},'moderate, non-differential (FN .20, FP .10)'),
     sim({'sec':0.35,'ctl':0.10},{'sec':0.0,'ctl':0.25},'differential: errors favour sec'),
     sim({'sec':0.05,'ctl':0.05},{'sec':0.6,'ctl':0.6},'poor construct (FN .05, FP .60)')]
json.dump(out,open('power_e5.json','w'),indent=1); [print(o) for o in out]
