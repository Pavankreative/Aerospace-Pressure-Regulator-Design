# Design and engineering verification of a direct-acting diaphragm pressure regulator for aerospace gaseous nitrogen feed systems

**Design review open · Independent portfolio study**  
A spring pushes a button against a diaphragm and stem to open the valve. Rising downstream pressure pushes the diaphragm back toward the closed position. This feedback depends on sustained contact, a guided valve and a defined return load. The model still needs physical retention and travel limits.

[Section drawing](CAD_NX/GA.pdf) · [BOM](CAD_NX/occurrences.csv) · [Closed STEP](cad/step_exports/regulator.step) · [Component sheets](cad/drawings/N2_profiles.pdf) · [Engineering review and interview notes](Review.md)

![Closed assembly section generated from component STEP geometry](CAD_NX/GA.png)

## Design question

Can a 4 mm seat meter 0.30 g/s at a 200 kPa absolute outlet across 320–600 kPa absolute supply and 280–320 K? The nominal comparison uses 500 kPa total inlet, 300 K and 40 µm fixed lift. The proposed upper lift is 90 µm. These are study assumptions. No customer requirements, endorsement, physical tests or qualification are claimed.

The [reduced model](src/reg/model.py) predicts 198.52–207.35 kPa at the specified demand across [27 cases](results/corners.csv). That estimate depends on the assumed discharge coefficient, diaphragm response and pressure-loaded area. [Low damping produces instability](results/stability.csv).

## Siemens NX 2606

| Closed position | Internal view with housing hidden |
|---|---|
| ![NX assembly](CAD_NX/NX18_closed.png) | ![NX internals](CAD_NX/NX18_internal.png) |

The working assembly reopened with 12 definitions, 22 occurrences, one fastener pattern and 18 active relationships. The [clearance report](CAD_NX/NX18_clearance.txt) covers 231 pairs, with 0 hard interferences, 26 touching and 11 soft. Local path information was removed from the public report. The [DOF audit](CAD_NX/Constraint_Audit.md) identifies the unconstrained spring and independent stem and poppet motion. The [three discrete lift checks](CAD_NX/travel.csv) use neutral geometry. No native motion sweep has been accepted.

Native Student Edition binaries remain local pending metadata review. The repository provides [neutral CAD](cad/step_exports/), [volume checks](CAD_NX/geometry.csv) and graphics exported by NX. The exploded image below was rendered from STEP.

![Exploded regulator](figures/exploded.jpg)

## Verification matrix

| Question | Evidence | Decision |
|---|---|---|
| Can the geometry be assembled at closure? | NX comparison and [BOM](cad/BOM.csv) | Static fit checked. Retention open |
| Does the pilot conserve mass? | [Fluent fluxes](ANSYS_evidence/reports.csv) and [residuals](ANSYS_evidence/residuals.csv) | Failed, 2.855% fine imbalance against <0.1% |
| Are mesh effects bounded? | [Three grids](ANSYS_evidence/mesh_checks.csv) and [sensitivity](ANSYS_evidence/sensitivity.csv) | No accepted grid-independent answer |
| Is the full flow path solved? | 5D, 10D, 20D fluid STEP variants reopened locally | Two 3D grids screened outside Fluent. Solver verification pending |
| Is structural adequacy established? | [Annular plate](Calculations_02/nonlinear.csv), [coil](Calculations_02/spring.csv), [joint](Calculations_02/joint.csv) | Reduced calculations only. No completed Workbench Mechanical solution |
| Are the operating assumptions robust? | [Original checks](docs/verification.csv) and [current review](Review.md) | Damping, support, seal and force assumptions unresolved |

### Fluent seat-region pilot

Steady compressible axisymmetric nitrogen with energy enabled, constant transport and laminar closure. The mesh terminates inside the downstream chamber. At 37,608 cells and 22 gap layers the solver reported convergence, yet 0.475195 g/s entered and 0.461627 g/s left. Reverse inflow at the cut reached 0.276955 g/s. The independently summed 5.991235 N poppet pressure load excludes the stem. No design force or choking plateau follows from this run.

![Diagnostic fields postprocessed from the preliminary Fluent run](ANSYS_evidence/fine_fields.png)

## Reproduce and review

Run `python verify.py` with Python 3 to sum [face exports](ANSYS_evidence/fine_faces.csv), compare against the solver reports and check reference calculations. A passing archive check leaves the CFD failure in place. For the original model, install [requirements](requirements.txt), set PYTHONPATH to src and run `python -m unittest discover -s tests -v` in a clean checkout. See [engineering record](docs/report.md) for assumptions. Original [solver inputs](ansys/) predate the local pilot. Raw solver databases are held locally. This branch supports review of extracted results only.

## History

- [Release 01 inventory](VERIFICATION/Release01.csv) preserves the original 59-file baseline. The original [manifest](manifest.csv) and [handoff](docs/solver_handoff.md) describe that snapshot.
- Release 02 added nonlinear diaphragm and support sensitivity calculations.
- Release 03 added staged NX assembly, an axisymmetric Fluent pilot and 3D domain studies. This review records the subsequent 16-to-18 constraint change.
- AI assistance was used for scripting, software interaction and documentation. Independent arithmetic checks are separate from external engineering review. The final release tag remains pending.
