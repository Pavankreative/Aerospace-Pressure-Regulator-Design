"""Axial half profiles mirrored about centreline. Dimensions in mm."""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np
pdf=PdfPages('cad/drawings/N2_profiles.pdf')
def sheet(name,profiles,dims,notes):
    fig=plt.figure(figsize=(11.69,8.27))
    ax=fig.add_axes([.05,.14,.63,.73])
    ink='#15364b'
    for p in profiles:
        for sign in [-1,1]:
            ax.add_patch(Polygon([(sign*x,y) for x,y in p],fc='#dcebef',ec=ink,hatch='///',lw=1))
    ax.axvline(0,ls='-.',lw=.6,color='tab:red')
    for (x,y),(X,Y),offset,label in dims:
        if y==Y:
            A,B=(x,offset),(X,offset)
            pos=((x+X)/2,offset)
            angle=0
        else:
            A,B=(offset,y),(offset,Y)
            pos=(offset,(y+Y)/2)
            angle=90
        for m,n in [((x,y),A),((X,Y),B)]:
            ax.plot(*zip(m,n),color=ink,lw=.5)
        ax.annotate('',xy=A,xytext=B,arrowprops=dict(arrowstyle='<->',color=ink,shrinkA=0,shrinkB=0))
        ax.text(*pos,label,rotation=angle,ha='center',va='center',fontsize=9,bbox=dict(fc='white',ec='none',pad=1))
    ax.autoscale()
    ax.margins(.13)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.text(.06,.92,name,fontsize=23,weight='bold',color=ink)
    fig.text(.71,.8,'FEATURE RECORD',color='teal',weight='bold')
    fig.text(.71,.75,notes,va='top',linespacing=1.65,fontsize=10)
    fig.text(.06,.065,'N2    /    01     •     AXIAL SECTION     /     mm     /     NTS                                      CONCEPT ONLY     •     TOLERANCES OPEN',color=ink)
    pdf.savefig(fig)
    plt.close()
sheet('01   Pressure body',[[(6,-26),(29,-26),(29,0),(20.3,0),(20.3,-.8),(18.7,-.8),(18.7,0),(18,0),(18,-12),(2,-12),(2,-14),(5,-14),(5,-16),(6,-16)]],
[((-29,0),(29,0),10,'Ø58'),((-18,0),(18,0),5,'Ø36'),((-6,-26),(6,-26),-31,'Ø12'),((29,0),(29,-26),35,'26'),((-18,0),(-18,-12),-34,'12')],
'316L   /   clamp face Z = 0\n6 × Ø4.4 THRU on Ø50 PCD\nFirst at +Y, 60° spacing\nOutlet Ø3 along +X at Z −4\nPorts and bolts off section\n\nInlet Ø12 to Z −16\nSeat Ø10 to Z −14\nThroat Ø4 to Z −12\nGroove Ø37.4 / Ø40.6 × 0.8\nGuide spans Z −9 to −7\n\nSeal squeeze unresolved.')
sheet('02   Vented bonnet',[[(18,0),(29,0),(29,5),(15,5),(15,28),(1,28),(1,24),(11,24),(11,3),(18,3)]],
[((-29,0),(29,0),-9,'Ø58'),((-18,0),(18,0),-4,'Ø36'),((-15,28),(15,28),33,'Ø30'),((15,28),(29,0),35,'28'),((-11,24),(-11,3),-35,'21')],
'316L   /   local base Z = 0\n6 × Ø4.4 THRU on Ø50 PCD\nClock to body pattern\nFlange 5 thick\nCounterbore Ø36 × 3\nSpring pocket Ø22 to Z 24\nAxial vent Ø2 THRU roof\n\nAssembly base Z +0.30.')
for i,(name,r,ri,t,note) in enumerate([('Diaphragm',21,0,.3,'301 spring stock / flat blank\nClamp boundary Ø36 assumed\nRigid boss Ø8 assumed'),('Seat',5,2,2,'PEEK / retention pending'),('Poppet',4,1,2,'316L / joint fit pending'),('Guide',18,1.05,2,'Bronze / 6 × Ø8 on Ø20 PCD\nFirst at +X, 60° spacing\nHoles omitted from section'),('Stem',1,0,18,'17-4PH / straight pin')],3):
    gap=max(r,t)*.3
    dims=[((-r,t),(r,t),t+gap,'Ø%g'%(2*r)),((r,0),(r,t),r+gap,'%g'%t)]
    if ri:dims.append(((-ri,0),(ri,0),-gap,'Ø%g'%(2*ri)))
    sheet('%02d   %s'%(i,name),[[(ri,0),(r,0),(r,t),(ri,t)]],dims,note)
pdf.close()
