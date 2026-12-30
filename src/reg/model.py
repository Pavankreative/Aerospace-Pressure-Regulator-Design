"""SI, absolute pressures. Positive displacement opens the valve downwards."""
from math import pi,sqrt,log,isfinite
import numpy as np
R=8.314462618/.0280134
g=1.4
critical=(2/(1+g))**(g/(g-1))
ambient=1e5
supply=5e5
target=2e5
T=300.
diam=.004
seat=pi*diam**2/4
stroke=90e-6
x0=40e-6
a,b,h=.018,.004,.0003
E,nu=193e9,.3
D=E*h**3/(12*(1-nu**2))
wire,coil,turns,G=.0018,.012,6,77e9
ks=G*wire**4/(8*coil**3*turns)
def positive(*args):
    if not all(isfinite(z) and z>0 for z in args):
        raise ValueError('finite positive input required')
def gas(p,t):
    positive(p,t)
    return p/(R*t),sqrt(g*R*t),g*R/(g-1)
def flow(up,p,x,t=T,cd=.72):
    positive(up,p,t,cd)
    if not 0<=x<=stroke or cd>1: raise ValueError('lift or Cd')
    if p>=up: return 0.
    q=max(critical,p/up)
    area=min(pi*diam*x,seat-pi*.001**2)
    return cd*area*up*sqrt(2*g/(R*t*(g-1))*(q**(2/g)-q**((g+1)/g)))
def plate(p,F):
    """Upward gauge load on annulus and boss, downward central force F.
    Return downward travel and maximum surface von Mises over radial samples.
    Use u=r/a. Upward deflection W = H u^4 + J u² log u + B u² + C log u + K.
    """
    H=p*a**4/(64*D)
    J=-F*a*a/(8*pi*D)
    v=b/a
    B,C=np.linalg.solve([[2,1],[2*v,1/v]],[-4*H-J,-4*H*v**3-J*v*(2*log(v)+1)])
    K=-H-B
    u=np.linspace(v,1,501)
    radial=12*H*u*u+J*(2*np.log(u)+3)+2*B-C/u**2
    hoop=4*H*u*u+J*(2*np.log(u)+1)+2*B+C/u**2
    sr,sh=[6*D*z/(h*a)**2 for z in (radial+nu*hoop,hoop+nu*radial)]
    return -(H*v**4+J*v*v*log(v)+B*v*v+C*log(v)+K),np.max(np.sqrt(sr**2+sh**2-sr*sh))
kd=1/plate(0,1)[0]
area=-kd*plate(1,0)[0]
preload=(target-ambient)*area+(supply-target)*seat+(ks+kd)*x0
def pressure(up,x):
    return (preload+ambient*area-up*seat-(ks+kd)*x)/(area-seat)
def spring(F):
    positive(F)
    c=coil/wire
    return ((4*c-1)/(4*c-4)+.615/c)*8*F*coil/(pi*wire**3)
def wall(p,ri,ro,limit):
    positive(p,ri,ro,limit)
    if ri>=ro or p>=limit: raise ValueError('geometry or limit')
    return p*(ro**2+ri**2)/(ro**2-ri**2),ri*(sqrt((limit+p)/(limit-p))-1)
