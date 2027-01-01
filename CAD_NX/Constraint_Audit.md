# Nitrogen regulator | Native NX assembly audit

**Partially complete.** Closed configuration of Parts/N2_R03_work.prt, Designcenter Student Edition. Open this copy with its Parts directory intact. The name matches the original. The source directory Release_03/CAD/Staged/Parts and pre-existing N2_R03_native.zip in Staged were retained. The Parts directory was copied before editing. Only the top-level assembly relationships changed. No solid geometry or occurrence structure changed.

## Constraint history

NX displayed 16 existing relationships. All were retained.

- Fix on body.
- Ten Align relationships covering bonnet to body twice (axis and clocking), stem to guide, guide to body, seat to stem, poppet to stem, bolt to body, nut to bolt, button to body and body to diaphragm.
- Five Distance relationships in mm between body and guide (7), body and seat (14), nut and body (26), body and bonnet (0.300), bonnet and bolt (3). The assembly also has one pattern.

NX accepted two additions at the existing nominal position. Distance from diaphragm top to body clamp plane used the NX-inferred 0.300 mm. Touch with center/axis selection aligned the face seal with the body axis. Neither represents a load or an elastic response.

## Occurrence audit and bill of materials

T/R counts describe rigid-body translations and rotations reported by NX per occurrence. They cannot be summed to determine mechanism mobility. Initial values use available Release 03 checks. H indicates an earlier 14-constraint reading, S a sampled fastener at that stage. Individual initial readings at 16 constraints were incomplete. Final values use Show Degrees of Freedom after reopening, including each unpacked fastener. Numbers in parentheses are identifiers from the closed clearance run and may change across NX sessions.

| Component | Initial DOF T/R | Final DOF T/R | Constraints applied or retained | Engineering justification |
|---|---|---|---|---|
| body.prt (25) | 0/0 H | 0/0 | Fix retained | Primary reference |
| bonnet.prt (71) | 0/0 H | 0/0 | Two aligns and distance retained | Maintain clamp space and hole clocking |
| button.prt (210) | 1/1 | 1/1 | Body align retained | Allow axial following. Preload unresolved |
| diaphragm.prt (215) | 1/1 | 0/1 | Added 0.300 mm distance to existing align | Register clamped rim. Center flexure requires deformable analysis |
| face_seal.prt (220) | 3/3 H | 1/1 | Added axis Touch | Center seal. Axial seating and squeeze unresolved |
| guide.prt (225) | 0/1 H | 0/1 | Body align and distance retained | Rotation immaterial to nominal fit. Retention unresolved |
| poppet.prt (230) | 1/1 H | 1/1 | Stem align retained | Keep travel independent pending joint definition |
| seat.prt (235) | 0/1 H | 0/1 | Stem align and body distance retained | Locate seat without inventing retention |
| spring.prt (240) | 3/3 H | 3/3 | No constraint | Imported helix lacks a verified locating datum. Lateral drift remains possible |
| stem.prt (245) | 1/1 | 1/1 | Guide align retained | Axial slide with spin |
| bolt.prt 1 (364) | 0/1 S | 0/1 | Body align and bonnet distance via seed | Axial seating preserved. No arbitrary hex clocking |
| bolt.prt 2 (428) | 0/1 S | 0/1 | Body align and bonnet distance via pattern | Axial seating preserved. No arbitrary hex clocking |
| bolt.prt 3 (441) | 0/1 S | 0/1 | Body align and bonnet distance via pattern | Axial seating preserved. No arbitrary hex clocking |
| bolt.prt 4 (454) | 0/1 S | 0/1 | Body align and bonnet distance via pattern | Axial seating preserved. No arbitrary hex clocking |
| bolt.prt 5 (467) | 0/1 S | 0/1 | Body align and bonnet distance via pattern | Axial seating preserved. No arbitrary hex clocking |
| bolt.prt 6 (480) | 0/1 S | 0/1 | Body align and bonnet distance via pattern | Axial seating preserved. No arbitrary hex clocking |
| nut.prt 1 (369) | 0/1 S | 0/1 | Bolt align and body distance via seed | Axial seating preserved. No arbitrary hex clocking |
| nut.prt 2 (423) | 0/1 S | 0/1 | Bolt align and body distance via pattern | Axial seating preserved. No arbitrary hex clocking |
| nut.prt 3 (436) | 0/1 S | 0/1 | Bolt align and body distance via pattern | Axial seating preserved. No arbitrary hex clocking |
| nut.prt 4 (449) | 0/1 S | 0/1 | Bolt align and body distance via pattern | Axial seating preserved. No arbitrary hex clocking |
| nut.prt 5 (462) | 0/1 S | 0/1 | Bolt align and body distance via pattern | Axial seating preserved. No arbitrary hex clocking |
| nut.prt 6 (475) | 0/1 S | 0/1 | Bolt align and body distance via pattern | Axial seating preserved. No arbitrary hex clocking |

Ten single parts, six bolts and six nuts give 22 occurrences from 12 definitions. The body and bonnet form the diaphragm clamp. No separate clamp ring was identified.

## Save and inspection evidence

Saved and closed the assembly and components. Reopened the final path with no observed load error. NX showed 23 nodes including the root, 18 green constraints and one pattern. No visible displacement or change in clearance totals appeared. A numerical comparison of all occurrence transforms was not performed.

R03_CLOSED completed at 100% before closing (v4) and after reopening (v5). Both runs showed 37 reported pairs, zero hard, 26 touching and 11 soft.

- Touching pairs include body with diaphragm, guide, seat and six nuts, bonnet with diaphragm and six bolts, six bolt/nut pairs, button with diaphragm, diaphragm with stem, poppet with seat and poppet with stem.
- Soft pairs include six body/bolt pairs, guide/stem, seal against body and diaphragm, and spring against button and bonnet. These are proximity results. They do not establish preload, sealing or retention.
- Files exported from NX include NX18_clearance.txt, NX18_closed.png and NX18_internal.png. The internal graphics view hides the housing and fasteners. The PNGs are native graphics exports. A subsequent text readback confirmed 231 of 231 pairs checked, zero exclusions and zero changed pairs. The public copy omits the workstation path. Native part paths refer to the local archive.

## Limits on engineering acceptance

Release_03/CAD/Staged/NX_verification.md provides prior dimensional evidence. The 2.10 mm bore and 2.00 mm stem give 0.050 mm radial clearance. The 4.40 mm hole and 4.00 mm shank give 0.20 mm radial clearance. Prior seat planes at 24.30 and 2.30 mm give 22.00 mm installed spring space. These are inherited nominal values, not new tolerance measurements. The spring requires an axis tied to its actual helix and defined end support before its alignment can be guaranteed. Do not lock it to both seats as a rigid link.

Release_03/CAD/Verification/travel.csv records prior STEP checks at 0, 40 and 90 µm with stem and poppet translated together in the opening direction. Seat gaps were 0, 0.040 and 0.090 mm. A stationary diaphragm leaves a corresponding gap to the stem. The new NX check covers closure only. Positive stem attachment, diaphragm compliance, travel stop, seat and guide retention, seal compression and spring location remain unresolved. A contact pair alone cannot transmit tension. Verify these interfaces and rerun a native motion and clearance sweep before accepting the mechanism.
