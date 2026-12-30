"""Run inside NX journal player, N2_ROOT absolute checkout. Requires STEP translator."""
import NXOpen,os
from pathlib import Path
def main():
    session=NXOpen.Session.GetSession()
    root=Path(os.environ['N2_ROOT'])/'cad'
    for src in sorted((root/'step_exports').glob('*.step')):
        if src.stem=='regulator':continue
        dest=root/'nx_parts'/(src.stem+'.prt')
        if dest.exists():raise FileExistsError(dest)
        job=session.DexManager.CreateStep214Importer()
        try:
            job.InputFile=str(src)
            job.OutputFile=str(dest)
            job.FileOpenFlag=False
            job.ProcessHoldFlag=True
            job.SettingsFile=os.path.join(os.environ['STEP214UG_DIR'],'step214ug.def')
            job.Commit()
        finally:job.Destroy()
        if not dest.is_file():raise RuntimeError('Translator did not write '+str(dest))
if __name__=='__main__':main()
