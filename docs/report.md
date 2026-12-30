# N2 direct-acting regulator | engineering record

## Basis and load path

The initial repository contained a README only. No customer calculations, operating points or test results were supplied. See [design basis](../calculations/envelope.md). All quoted gas pressures are absolute unless marked differential. The vented bonnet reacts the spring through a button onto the diaphragm and stem. Downward motion opens an upstream poppet. Inlet differential across the nominal port opposes opening. Downstream pressure acts upward over the diaphragm. The spring is fixed by installed height. There is no adjustment screw or independent relief function.

## Gas and capacity

Use a calorically perfect gas near room temperature as a first screen. R = 8.314462618 / 0.0280134, γ = 1.4, ρ = p/(RT), c² = γRT. No real-gas correction was validated. The controlling area is the smaller of πdx and the annular bore around the stem. At the minimum supply, 320 K and Cd = 0.6 the 0.30 g/s target needs 57.16 µm at the target pressure by linear scaling of the 90 µm capacity. A 4 mm throat leaves a 1 mm radial passage around the 2 mm stem. This selection leaves curtain travel for an uncertain Cd. The flat land has finite radial length and may introduce much larger viscous losses. Cd range 0.60–0.84 is a sensitivity assumption, without calibration.

With q = max(pout/pin, [2/(γ+1)]^(γ/(γ−1))), mass flux is pin times the square root of 2γ(q^(2/γ) − q^((γ+1)/γ))/(RT(γ−1)). Multiply by Cd and area. The alternative station calculation uses enthalpy drop and ρv. At 500 kPa, 300 K and 40 µm, predicted sonic conditions are 264.14 kPa, 250 K and 322.31 m/s. These are ideal throat values. No spatial CFD fields are inferred.

## Elastic response

An axisymmetric Kirchhoff plate represents the 0.30 mm diaphragm between rigid radii 4 and 18 mm. For upward deflection use D∇⁴w = p − pamb, D = Eh³/[12(1−ν²)]. Zero outer deflection and slope, zero slope at the button and integrated transverse shear fix the four constants in model.plate. The button load includes the pressure over the central disk. Unit force and unit pressure solutions give kd = 154.06 kN/m and effective area 370.93 mm². Local slip or separation could change both. Surface stresses use bending moments multiplied by 6/h². At bias x/h = 0.133. At full travel 0.30 warrants a nonlinear check. The 27 equilibrium cases reach 237.90 MPa maximum. Material temper, forming and clamp stress remain open.

A separate displacement FE implementation uses cubic Hermite annular elements with four-point Gauss integration and a distributed pressure plus equivalent central force. Linear radial elements check the plane-stress ring. The plate peak changes by 0.118% from 64 to 128 elements. The ring peak changes by 0.145%. These are numerical comparisons within the same idealizations. Neither model resolves bolt holes, outlet drilling or contact.

## Mechanical screens

- Spring rate Gd⁴/(8Dcoil³N) uses 77 GPa, 1.8 mm wire, 12 mm mean diameter, six active turns and two end turns. The CAD helix represents eight uniform turns in 22 mm. Closed and ground ends remain to be detailed. Wahl-corrected shear reaches 304.24 MPa with 2.81 MPa alternating amplitude over the travel range. Solid clearance uses all eight turns. No fatigue life follows without condition-specific S–N data and duty cycle.
- Lamé inner hoop p(ro²+ri²)/(ro²−ri²) uses 0.5 MPa differential on the largest bore as a fault screen. The inverse at a provisional 80 MPa stress ceiling gives only 0.113 mm ideal wall. The actual 11 mm radial stock accommodates the clamp and bolt circle. Local ligaments govern. The ideal result is unsuitable as a manufacturing minimum.
- A 2 mm stem with assumed pinned 14 mm span carries the full preload conservatively in axial compression. Euler load is a slender-column reference only. For this short stem check yield, eccentricity and guide wear before using a buckling margin. Six nominal M4 bolts take 1 kN each plus one sixth of pressure thrust over the 36 mm bore. Assumed tensile area 8.78 mm² and half-cylinder thread shear area at 3.55 mm pitch diameter and 4 mm engagement are preliminary. Hexes and shanks omit thread forms. No torque recommendation.
- Four independent illustrative half-widths in µm are seat depth 4, stem projection 4, poppet face 3 and button datum 3. The signed closure chain is stem plus poppet minus depth minus button. Worst-case magnitude 14 µm and RSS 7.07 µm assume shimming to nominal. RSS is not a measured distribution. A single 14 mm member at 16 µm/(m K) changes 4.48 µm over 20 K. Fully restrained uniaxial stress EαΔT is 61.76 MPa. Actual differential growth and gradients remain unknown.
- Candidate 316L offers corrosion resistance and machinability for wetted housings. Spring-temper 301 suits a thin flexible disk, 17-7PH a high elastic range coil, and hardened 17-4PH against bronze separates sliding materials. PEEK provides a conforming seat and FKM a static seal candidate. Verify creep, permeability, low-temperature behavior, alloy state and cleanliness before selection. E = 193 GPa and ν = 0.30 are generic steel assumptions. Material values and internal screens are not certified allowables.

## Regulation and stability

For positive downward travel, m x'' + c x' + (ks+kd)x = F0 − Aeff(p−pamb) − Aseat(pin−p). The initial balance fixes F0 at 47.415 N. Equilibria use a bracketing root of inflow minus demand. An isothermal receiver uses p' = RT(inflow−demand)/V, ignoring swept volume, line delay, friction, seat impact, flow reaction and heat exchange dynamics. A 0.25 L external receiver dominates the small internal cavity. The 18 g effective mass and 25 N s/m viscous term are hypotheses. No physical damper was designed.

At choked bias the characteristic polynomial is m s³ + c s² + (ks+kd)s + (Aeff−Aseat)RT(dṁ/dx)/V. Thus c(ks+kd) must exceed m times the constant coefficient. The low-damping cases fail this condition. Nominal RK45 integration to 250 ms gives 192.065 kPa toward a 190.858 kPa equilibrium after a 50% load increase. The solver used relative tolerance 1e−9, component absolute tolerances 1e−13 m, 1e−10 m/s and 1e−4 Pa. Halving the 50 µs step ceiling changed sampled pressures by less than 1e−7 Pa. This says nothing about the accuracy of the assumed damping.

## Design disposition

Hold for design iteration. Define the seat and guide retention, poppet joint, boss load spreading, external fittings, fastener seating, travel stop and mounting. Verify the force area of the finite seat land. Establish damping experimentally before relying on stability. Investigate lock-up, leakage, regulator failure, downstream overpressure and independent protective provisions separately. No fabrication, pressure test, oxygen service, flight qualification or certification is claimed.

## Reference basis

- [NIST nitrogen gas data](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7727379&Type=JANAFG) for molecular weight and heat capacity context.
- [NASA Glenn compressible mass flow](https://www.grc.nasa.gov/www/K-12/BGP/mflchk.html) for the sonic limit.
- [Ansys PLANE182](https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/ans_elem/Hlp_E_PLANE182.html) and [Fluent file commands](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_tcl/tgd_tcl_tui_file.html) for pending solver setup.

### Seal revision

The original 0.8 mm circular section had zero squeeze in the 0.8 mm groove. The released model assumes a 1.0 mm free section on a 39 mm mean diameter. A 1.25 × 0.80 mm installed ellipse preserves section area and gives 20% geometric squeeze with about 61% gland fill. This is an imposed envelope. Compression force, extrusion, leakage and interaction with the diaphragm clamp are unresolved.
