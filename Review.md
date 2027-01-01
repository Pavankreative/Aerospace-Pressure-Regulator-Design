# Regulator design review | Revision A

**Decision** Keep the assembly at concept-review status. The first design issue is continuity of the force path. In a rigid translation test, opening the seat by 90 µm separates the stem from the stationary diaphragm by the same amount. A contact pair cannot pull the poppet back. Define a captive joint or demonstrate continuous compressive contact over operating and fault states before assigning shared travel. Check assembly access, retained load, available section and leakage before selecting a joint.

## Evidence register

Classes are 1 executed and checked, 2 preliminary, 3 prepared only and 4 missing. The [historical register](VERIFICATION/Release01.csv) maps the original manifest labels to those numbers. Class 1 there means historical checks, without external certification. The manifest itself is class 2. The updated README supersedes the historical execution summary.

| Item | Class | Scope |
|---|---:|---|
| NX closed-position clearance and 12 component volume checks | 1 | Native report reread, all 231 pairs checked. STEP volumes within 0.1% of BOM |
| Native mechanism, conceptual sheets and GA | 2 | Spring location, closure force and travel stops open |
| Archive arithmetic and Python unit suite | 1 | Independent face sums and 10 local baseline tests passed |
| Pilot fields and loads | 2 | Convergence rejected |
| Extended geometry and two generated grids | 2 | STEP solid validity checked, cell checks external to Fluent |
| Third 3D grid, 3D solution, outlet and pressure sweeps | 4 | No accepted solver evidence |
| Mechanical decks and Workbench setup | 3 | Attempt stopped before solution. No linked project verified |
| Structural response calculations | 2 | Reduced model sensitivities only |
| Native motion sweep, component FEA, release drawings and tests | 4 | Required before broader claims |

## Mechanics and operating point

The spring opens the valve against downstream gauge pressure, diaphragm restoring force and fluid closing load. At the baseline 370.93 mm² diaphragm effective area, a 100 kPa differential produces 37.093 N. At 40 µm, 154.06 N/mm adds 6.162 N. A 300 kPa drop over a 4 mm disk adds 3.770 N. The sum is 47.025 N, consistent with the six-turn spring assumption. This is an assumed force balance. The 8 mm disk would give 15.080 N alone. Replacing either disk with a measured load requires a consistent free body including stem ends, exposed annuli, reference pressure and contact reactions.

The eight-turn STEP spring spans 22.000 mm. With 1.8 mm wire, 12 mm mean diameter and assumed shear modulus 77 GPa, six active turns give 9.745 N/mm and eight give 7.309 N/mm. At equal nominal compression the bias load drops from 47.03 to 35.27 N. The six-turn peak Wahl shear is 304.24 MPa. Define inactive end lengths, actual spring seats, free length and end grinding before choosing a rate. A uniform helix does not establish two dead turns.

The order-12 annular Ritz model with 193 GPa modulus, Poisson ratio 0.30, 4 mm rigid boss and 18 mm clamp predicts 39.00 and 84.56 µm for loads selected to produce linear travel of 40 and 90 µm. Peak face stresses are 215.0 and 292.8 MPa. These are [calculated responses](Calculations_02/nonlinear.csv). Compare a large-deflection model against these loads with consistent treatment of pressure on the central disk. Vary clamp slip, boss radius and separation, refine through thickness and check reactions against applied resultants.

At 0.5 MPa differential, a smooth 18/29 mm inner/outer radius cylinder gives 1.127 MPa bore hoop stress. The radial port, guide shoulder and bolt ligaments invalidate a smooth-ring peak estimate there. Use pressure on actual wetted faces, port closure thrust, fastener preload and flange contact. Require force and moment balance and local refinement. Delay assembly FEA until guide, seat, return load and fastening paths are defined. No inferred fatigue life or pressure rating.

## Flow and numerical checks

The 40 µm curtain area πdx is 0.50265 mm². For ideal nitrogen at 300 K with γ=1.4 the sonic pressure ratio is 0.52828. The boundary ratio 0.4 supports an ideal nozzle estimate of 0.57672 g/s or 0.41524 g/s at an assumed coefficient of 0.72. The 0.47519 g/s pilot inlet exceeds that latter estimate by 14.4%. A radial-slot calculation at prescribed Darcy factors 0, 0.03 and 0.06 gives 0.57672, 0.51686 and 0.47491 g/s. Agreement with one assumed loss factor is insufficient to calibrate a valve.

| Cells | Gap layers | Inlet g/s | Net out g/s | Imbalance % | Poppet pressure N |
|---:|---:|---:|---:|---:|---:|
| 7,528 | 10 | 0.47795 | 0.50599 | 5.868 | 6.058 |
| 16,938 | 15 | 0.47649 | 0.47129 | 1.092 | 6.012 |
| 37,608 | 22 | 0.47519 | 0.46163 | 2.855 | 5.991 |

The final fine continuity residual was 7.949×10⁻⁴. Gross reverse flux was about 58% of inlet flow at the truncated outlet. The bottom and top pressure contributions were +23.562 and −17.571 N. Axial viscous force was +0.000851 N. The inferred 5.043 mm equivalent diameter depends on the assumed 300 kPa reference drop. Do not use it as a drawing dimension.

The separate 3D scenarios include a 12 mm inlet, six 8 mm guide holes, 0.050 mm radial clearance, a 3 mm side outlet and a flat-diaphragm pocket at fixed lift. Reimported volumes for 5D, 10D and 20D extensions were 12003.228, 12109.257 and 12321.315 mm³. The 10D grids have 138076 and 266538 cells, 8 and 10 gap layers, 4 and 5 guide layers. One connected component was reported per mesh. Maximum face skew increased from 0.8751 to 0.9001. Minimum normal alignment was 0.4611 and 0.5141. These generator metrics cannot certify Fluent orthogonal quality. Require solver-side checks and a third mesh before solving.

Test variable nitrogen transport, energy, laminar and transition sensitivity around the estimated gap Reynolds number of 4220. Move the pressure boundary downstream, track reverse flux and compare integrated forces and outlet recovery. Reduce downstream pressure at fixed inlet total conditions and lift to test for a mass-flow plateau. For persistent oscillations check time-step refinement and include stored mass in the balance.

## Manufacturing review and failure modes

Proposed datum A is the body clamp plane, B the functional guide locating bore axis and C a clocking feature referenced to the outlet. Confirm there is a repeatable locating feature before assigning C. Control seat position relative to B and face parallelism relative to A. Set limits only after allocating error to bore size, runout, guide tilt, thermal growth and contamination.

| Failure | Effect | Proposed inspection or design gate |
|---|---|---|
| Stem binds | Loss of feedback | Gauge both diameters and coaxiality. Worst radial margin is half the minimum bore minus half the maximum shaft, less eccentricity and thermal loss |
| Seat migrates or guide turns | Leakage or altered passage alignment | Specify retention and extraction load, assess creep and inspect axial location |
| Seal lacks compression | External leak | Verify free section and gland depth. Historical 20% estimate remains unconfirmed |
| Spring ends tilt | Side load and hysteresis | Check end squareness and installed load at multiple heights |
| Overtravel | Diaphragm overload | Derive stop stack from measured travel and worst-case tolerances |
| Damaged sealing land | Internal leakage | Inspect flatness and surface texture against leakage-derived requirements |

The nominal 50 µm radial margin and 40 µm axial bias act in different directions. The earlier 14 µm axial budget plus a 4.48 µm thermal estimate would consume 46% of bias if additive. Rebuild the axial chain through seat, poppet, stem, diaphragm and clamp under preload. Candidate 316L housing, 301 diaphragm, 17-7PH spring, bronze guide, PEEK seat and FKM seal require temper, compatibility, wear and temperature review.

Provisional sequence for an assembly review only. Verify bore and land geometry, resolve seat and guide retention and insertion access, check the moving pair for free stroke, locate the seal and diaphragm, then locate the button, spring and bonnet with controlled preload. Inspect the six fastener stations and recheck travel. No torque, finish or test pressure has been released.

## Interview prompts

- **Why direct acting?** The diaphragm senses outlet pressure directly, avoiding a separate pilot circuit. Spring travel causes droop and an unbalanced poppet couples supply pressure to the set point.
- **Why leave rotations in NX?** Clocking an axisymmetric stem arbitrarily adds no functional information. Guide rotation deserves a separate check because passage alignment can affect flow.
- **Why reject the solver flag?** The inlet and outlet differ by 0.01357 g/s. Steady conservation and sensitivity checks take precedence over an automatic stop.
- **How would you model contact?** Separate sliding guidance, unilateral seating and captive attachment. Bonding the moving stack would suppress separation and change its reaction load.
- **What would you inspect first?** The axial stack and guide alignment. A small stack error can consume much of the nominal opening even if the housing passes a stress screen.
- **Which evidence is still needed?** A retained mechanical design, verified nonlinear models, a conservative 3D flow study and instrumented pressure, flow, hysteresis and leakage tests.
