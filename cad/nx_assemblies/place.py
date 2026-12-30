"""NXOpen positioned components with common part origins. No mating constraints."""
import NXOpen,os,math,csv
from pathlib import Path
def main():
    s=NXOpen.Session.GetSession()
    root=Path(os.environ['N2_ROOT'])/'cad'
    path=root/'nx_assemblies'/'N2.prt'
    if path.exists():raise FileExistsError(path)
    part=s.Parts.NewDisplay(str(path),NXOpen.Part.Units.Millimeters)
    M=NXOpen.Matrix3x3()
    M.Xx=M.Yy=M.Zz=1.
    for row in csv.DictReader(open(root/'BOM.csv')):
        name=row['part']
        for i in range(int(row['qty'])):
            phi=i*math.pi/3
            r=25. if name in ('bolt','nut') else 0.
            pos=NXOpen.Point3d(-r*math.sin(phi),r*math.cos(phi),0.)
            file=str(root/'nx_parts'/(name+'.prt'))
            obj,status=part.ComponentAssembly.AddComponent(file,'Entire Part',name+str(i),pos,M,-1)
            status.Dispose()
    part.Save(NXOpen.BasePart.SaveComponents.TrueValue,NXOpen.BasePart.CloseAfterSave.FalseValue).Dispose()
if __name__=='__main__':main()
