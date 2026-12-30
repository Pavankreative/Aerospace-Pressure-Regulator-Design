from reg.transient import *
import csv
import matplotlib.pyplot as plt
def table(name,header,rows):
    with open('results/'+name+'.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(header.split())
        w.writerows(rows)
def checks():
    hoop,tmin=wall(5e5,.018,.029,80e6)
    load=5e5*pi*a*a/6+1000 # per bolt incl assumed preload
    f=preload
    # Separate dimensional chain after nominal shimming
    tol=np.array([4,4,3,3])*1e-6
    return dict(R_J_kgK=R,rho_in_kg_m3=gas(supply,T)[0],sound_m_s=gas(supply,T)[1],
        cp_J_kgK=gas(supply,T)[2],critical_ratio=critical,area_m2=area,kd_N_m=kd,ks_N_m=ks,
        preload_N=f,compression_m=f/ks,free_length_m=.022+f/ks,
        solid_clearance_m=.022-stroke-8*wire,shear_Pa=spring(f),
        shear_amplitude_Pa=(spring(f)-spring(f-ks*stroke))/2,
        hoop_Pa=hoop,min_wall_m=tmin,stem_Pa=f/(pi*.001**2),
        pin_pin_Euler_N=pi**2*E*pi*.002**4/(64*.014**2),
        bolt_Pa=load/8.78e-6,thread_shear_Pa=load/(.5*pi*.00355*.004),
        free_growth_m=16e-6*20*.014,restrained_Pa=E*16e-6*20,
        stack_wc_m=tol.sum(),stack_rss_m=np.linalg.norm(tol),bias_kg_s=demand)
table('checks','metric value',checks().items())
rows=[]
for up in [320000,500000,600000]:
    for t in [280,300,320]:
        for cd in [.6,.72,.84]:
            def net(x):return flow(up,pressure(up,x),x,t,cd)-.0003
            x=brentq(net,0,stroke) if net(stroke)>=0 else np.nan
            p=pressure(up,x)
            stress=plate(p-ambient,preload-ks*x-(up-p)*seat)[1]
            rows.append([up,t,cd,flow(up,target,stroke,t,cd),x,p,p/up<=critical,stress])
table('corners','Pa_in K Cd capacity_kg_s lift_m equilibrium_Pa choked stress_Pa',rows)
s,eq,r=run()
fine=run(step=2.5e-5)[0]
table('step','seconds lift_m velocity_m_s pressure_Pa',zip(s.t,*s.y))
table('stability','damping_Ns_m max_real_per_s',[(c,max(np.roots([mass,c,ks+kd,(area-seat)*R*T/volume*demand/x0]).real)) for c in [.05,.1,.2,1,5,25]])
print('equilibrium Pa, roots /s, peak pressure difference Pa',eq,r,max(abs(s.y[2]-fine.y[2])))
fig,ax=plt.subplots(1,2,figsize=(10,4),layout='constrained')
for up in [320000,500000,600000]:
    xx=np.linspace(0,stroke,100)
    ax[0].plot(xx*1e6,[flow(up,target,x)*1000 for x in xx],label=f'{up/1000:g} kPa')
ax[0].axhline(.3,ls=':',color='k')
ax[0].set(xlabel='Lift (µm)',ylabel='Capacity (g/s)',title='Fixed 200 kPa outlet • 300 K')
ax[0].legend()
ax[1].plot(s.t*1000,s.y[2]/1000,color='teal')
ax[1].axhline(eq/1000,ls=':',color='k')
ax[1].set(xlabel='Time after demand step (ms)',ylabel='Absolute pressure (kPa)',title='50% load increase • reduced model')
for z in ax:z.grid(alpha=.2)
fig.savefig('figures/performance.png',dpi=160)
