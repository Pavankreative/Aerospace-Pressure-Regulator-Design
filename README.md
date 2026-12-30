# Direct-acting nitrogen pressure regulator

A spring-loaded diaphragm meters gaseous nitrogen through a 4 mm seat. The design study uses an assumed 320–600 kPa absolute supply and a 200 kPa absolute outlet target. No Skyroot specification is implied.

![Section rendered from STEP](figures/section.jpg)

**Design review remains open.** At 0.30 g/s the reduced model predicts 198.52–207.35 kPa across 27 combinations of temperature, inlet pressure and discharge coefficient. Low damping destabilizes the linearized model. Gas losses, contact behavior, retention and pressure containment need further work.

[Engineering record](docs/report.md) · [Verification matrix](docs/verification.csv) · [Assembly STEP](cad/step_exports/regulator.step) · [Drawing sheets](cad/drawings/N2_profiles.pdf) · [BOM](cad/BOM.csv) · [Solver handoff](docs/solver_handoff.md) · [File inventory](manifest.csv)

![Calculated performance](figures/performance.png)

## Execution record

| Deliverable | Status | Evidence |
|---|---|---|
| Python calculations, reduced dynamics, ideal throat stations and axisymmetric FE checks | COMPLETED AND VERIFIED | Ten tests and refinement results under results/ verify selected equations within their models |
| CadQuery parts and positioned assembly | COMPLETED AND VERIFIED | 12 part STEP round trips, 22 valid assembly solids, pairwise volume screen in cad/build.py |
| Concept drawings, BOM, section and exploded renders | COMPLETED — NOT INDEPENDENTLY VERIFIED | Seven axial sheets, two Blender views |
| Open fluid domain and three mesh inputs | COMPLETED — NOT INDEPENDENTLY VERIFIED | Single solid and generator topology checks, pending Fluent import |
| NX translation and placement journals, Fluent journals, MAPDL decks | PREPARED — EXECUTION PENDING | Python syntax checked where applicable |
| Native NX parts, assembly constraints, NX screenshots and production drawings | NOT COMPLETED | No NX runtime found |
| Workbench projects, Fluent solutions, Mechanical solutions and vendor screenshots | NOT COMPLETED | No ANSYS runtime found |
| Hardware and qualification | NOT COMPLETED | Concept only |

![Exploded model](figures/exploded.jpg)

## Reproduction

Run at the checkout root with Python 3.12.16. The last two lines use a temporary mesh file under /tmp and Blender 4.3.2. STEP headers, render noise, timings and PDF metadata can change on regeneration.

```bash
python -m pip install -r requirements.txt
export PYTHONPATH=src
python examples/run.py
python examples/stations.py
python -m reg.fem
python -m unittest discover -s tests -v
python cad/build.py
python cad/draw.py
python ansys/scripts/mesh.py
python cad/scene.py
blender -b -P cad/render.py
```

The STEP assembly uses closed coordinates. The open fluid domain uses a 40 µm displacement. Drawings and the local axisymmetric mesh use separately specified baseline dimensions and require revision after geometry changes. The two assembly images are renders of exported geometry. AI-assisted development and automated checks were carried out in a software workspace. No independent engineering review is claimed.
