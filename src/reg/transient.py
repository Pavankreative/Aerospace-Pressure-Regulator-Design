from .model import *
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
mass=.018
volume=.00025
demand=flow(supply,target,x0)
def run(c=25,step=5e-5):
    positive(c,step)
    q=1.5*demand
    eq=brentq(lambda x:flow(supply,pressure(supply,x),x)-q,0,stroke)
    def rhs(t,y):
        x,v,p=y
        return [v,((area-seat)*(target-p)-(kd+ks)*(x-x0)-c*v)/mass,
                R*T/volume*(flow(supply,p,np.clip(x,0,stroke))-q)]
    sol=solve_ivp(rhs,[0,.25],[x0,0,target],rtol=1e-9,atol=[1e-13,1e-10,1e-4],max_step=step,
                  t_eval=np.linspace(0,.25,2501))
    assert sol.success and sol.y[0].min()>0 and sol.y[0].max()<stroke
    # Choked equilibrium only
    assert pressure(supply,eq)/supply<critical
    roots=np.roots([mass,c,kd+ks,(area-seat)*R*T/volume*q/eq])
    return sol,pressure(supply,eq),roots
