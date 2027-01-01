"""Recompute diagnostic metrics from the archived axisymmetric face export."""
from pathlib import Path
from math import pi, sqrt, fsum, isclose
import csv
root=Path(__file__).resolve().parent
def table(p):
    with (root/p).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))
faces=table("ANSYS_evidence/fine_faces.csv")
def total(zone,key):
    return fsum(float(r[key]) for r in faces if r["zone"]==zone)
a=-1000*total("inlet","mass_out_kg_s")
b=1000*total("plenum-cut","mass_out_kg_s")
rev=-1000*fsum(min(0,float(r["mass_out_kg_s"])) for r in faces if r["zone"]=="plenum-cut")
p=sum(total(z,"axial_pressure_N") for z in ("pop-bottom","pop-top","pop-side"))
imb=100*abs(a-b)/a
print("Fine inlet, outlet, reverse [g/s], imbalance [%], poppet [N]",a,b,rev,imb,p)
report=table("ANSYS_evidence/reports.csv")[-1]
for x,k in zip((a,b,imb,p),("inlet_g_s","outlet_g_s","imbalance_pct","pressure_N")):
    assert isclose(x,float(report[k]),abs_tol=1e-5),k
gamma=1.4
crit=(2/(gamma+1))**(gamma/(gamma-1))
area=pi*.004*40e-6
ideal=area*500000*sqrt(gamma/(296.803*300))*crit**((gamma+1)/(2*gamma))*1000
print("Critical ratio, curtain mm2, ideal g/s, Cd 0.72 g/s",crit,area*1e6,ideal,.72*ideal)
print("Equivalent diameter mm at assumed 300 kPa drop",1000*sqrt(4*p/(pi*300000)))
for n in (6,8):
    k=77000*1.8**4/(8*12**3*n)
    print(n,"active turns, N/mm",k)
    assert isclose(k,float(next(r["rate_N_m"] for r in table("Calculations_02/spring.csv") if int(r["active"])==n))/1000)
assert len(table("CAD_NX/occurrences.csv"))==22
assert len(table("CAD_NX/geometry.csv"))==12
print("Archive consistency checks passed. Steady CFD acceptance failed.")
