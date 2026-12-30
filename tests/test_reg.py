import unittest
from reg.transient import *
from reg.fem import solve
class Verification(unittest.TestCase):
    def test_gas(self):
        rho,c,cp=gas(1e5,T)
        self.assertAlmostEqual(c*c,g*1e5/rho)
        self.assertAlmostEqual(cp/(cp-R),g)
    def test_invalid(self):
        for args in [(0,target,x0),(supply,-1,x0),(supply,target,stroke*2),(supply,target,float('nan'))]:
            self.assertRaises(ValueError,flow,*args)
        self.assertRaises(ValueError,wall,1,2,1,10)
    def test_sonic(self):
        ts=T*2/(g+1)
        rho,c,_=gas(supply*critical,ts)
        self.assertAlmostEqual(demand,.72*pi*diam*x0*rho*c,13)
        self.assertEqual(flow(supply,1e4,x0),demand)
    def test_subcritical(self):
        self.assertTrue(0<flow(supply,4e5,x0)<demand)
        self.assertEqual(flow(supply,supply,x0),0)
        self.assertEqual(flow(supply,target,0),0)
    def test_corners(self):
        for up in (320000,500000,600000):
            for temp in (280,300,320):
                for cd in (.6,.72,.84):
                    self.assertGreater(flow(up,target,stroke,temp,cd),.0003)
                    x=brentq(lambda x:flow(up,pressure(up,x),x,temp,cd)-.0003,0,stroke)
                    self.assertLess(abs(pressure(up,x)-target),15000)
    def test_force(self):
        self.assertAlmostEqual(pressure(supply,x0),target)
        self.assertGreater(pressure(supply,0),target)
        self.assertGreater(area,seat)
    def test_plate(self):
        x,vm,res=solve(64,True)
        self.assertLess(abs(x/x0-1),1e-5)
        self.assertLess(abs(vm/plate(1e5,kd*x0+area*1e5)[1]-1),.002)
        self.assertLess(res,1e-7)
    def test_ring(self):
        _,stress,res=solve(128,False)
        self.assertLess(abs(stress/wall(5e5,.018,.029,80e6)[0]-1),.002)
    def test_spring(self):
        self.assertGreater(.022-stroke,wire*(turns+2))
        self.assertGreater(spring(preload),spring(preload-ks*stroke))
    def test_step(self):
        s,p,r=run()
        self.assertLess(max(r.real),0)
        self.assertLess(abs(s.y[2,-1]-p),1500)
        self.assertLess(max(abs(s.y[2]-run(step=2.5e-5)[0].y[2])),.1)
