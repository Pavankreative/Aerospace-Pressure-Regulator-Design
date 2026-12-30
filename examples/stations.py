"""Ideal stagnation-to-minimum-area stations with effective area Cd*A."""
from reg.model import *
import csv
with open('results/stations.csv','w') as f:
    w=csv.writer(f)
    w.writerow('inlet_Pa station_Pa K density_kg_m3 speed_m_s Mach flow_kg_s'.split())
    for up in [320000,500000,600000]:
        p=max(target,up*critical)
        temp=T*(p/up)**((g-1)/g)
        rho,c,cp=gas(p,temp)
        v=sqrt(2*cp*(T-temp))
        m=.72*pi*diam*x0*rho*v
        assert abs(m-flow(up,target,x0))<1e-12
        w.writerow([up,p,temp,rho,v,v/c,m])
