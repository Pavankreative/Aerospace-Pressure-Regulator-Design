"""Small independent axisymmetric FE checks. SI. No external FE library."""
from .model import *
def solve(n,plate_case):
    inner,outer=(b,a) if plate_case else (a,.029)
    m=2 if plate_case else 1
    L=(outer-inner)/n
    C=np.array([[1,nu],[nu,1]])*(D if plate_case else E/(1-nu**2))
    K=np.zeros((m*(n+1),)*2)
    f=np.zeros(len(K))
    f[0]=preload-ks*x0-seat*(supply-target)-(target-ambient)*pi*b*b if plate_case else 5e5*2*pi*a
    def basis(t,r):
        if not plate_case:
            N=np.array([1-t,t])
            return N,np.array([np.array([-1,1])/L,N/r])
        N=np.array([1-3*t*t+2*t**3,L*t*(1-t)**2,3*t*t-2*t**3,L*t*t*(t-1)])
        d=np.array([6*t*(t-1),L*(1-4*t+3*t*t),6*t*(1-t),L*(3*t*t-2*t)])/L
        dd=np.array([12*t-6,L*(6*t-4),6-12*t,L*(6*t-2)])/L**2
        return N,np.array([dd,d/r])
    points,weights=np.polynomial.legendre.leggauss(4)
    for i in range(n):
        sl=slice(i*m,(i+2)*m)
        for t,w in zip((points+1)/2,weights/2):
            r=inner+L*(i+t)
            N,B=basis(t,r)
            dv=2*pi*r*w*L
            K[sl,sl]+=B.T@C@B*dv
            if plate_case:f[sl]-=N*(target-ambient)*dv
    free=np.arange(len(f))
    if plate_case:free=np.delete(free,[1,-2,-1])
    u=np.zeros_like(f)
    u[free]=np.linalg.solve(K[np.ix_(free,free)],f[free])
    residual=np.linalg.norm((K@u-f)[free])/np.linalg.norm(f[free])
    stress=[]
    for i in range(n):
        for t in [0,1]:
            sr,sh=C@basis(t,inner+L*(i+t))[1]@u[i*m:(i+2)*m]
            stress.append(sqrt(sr*sr+sh*sh-sr*sh)*6/h**2 if plate_case else sh)
    return u[0],max(stress),residual
if __name__=='__main__':
    print('case,elements,inner_m,peak_Pa,relative_residual')
    for case in [False,True]:
        for n in [8,16,32,64,128]:
            print('plate' if case else 'ring',n,*solve(n,case),sep=',')
