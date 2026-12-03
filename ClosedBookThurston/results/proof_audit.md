# Final proof audit

The assembled proof is transcendental_thurston_proof.md, with eleven
lemmas and equations (1)–(59). This file records the logical dependencies
and verification scope. Earlier derivation files retain their historical
status statements; the assembled proof and this audit supersede those
statements.

## Assumptions and supplied evidence

The assumptions on the map are exactly those in task.md: infinite degree,
topologically entire, finite postsingular set, and parabolic source type.
The conventions are stated in §1 of the proof. There is no hypothesis
of unique ergodicity, zero displacement infimum, bounded orbit,
bounded full marked displacement, or a finite-sheeted invariant domain.

The supplied literature establishes the pullback construction, finite-type
Teichmüller and measured-foliation facts, the Busemann profile and detour
formulas, bounded-pole mass decomposition, and standard covering and
univalent-function estimates. It does not state the general sufficiency
assertion proved in the manuscript. The new lemmas are proved there.

All source citations refer to original PDF filenames and physical
one-based pages. Relevant equations were searched in local extracted
text and inspected in the corresponding PNGs. The final pass rechecked:

* Wal.pdf p. 1, Theorem 1.1 and finite indecomposable decomposition;
  p. 26, equation (11) and Lemma 7.6; pp. 31–32, Lemmas 8.1–8.2 and
  Theorem 8.3.
* HSS.pdf p. 24, Theorem 5.2, including the disjoint measurable
  restrictions and the distinction between integrable and thin models.
* DLR.pdf p. 8, §2.1, the completion and infinite branching at punctures.
* MPR.pdf p. 16, Propositions 2.22 and 2.24; p. 34, compact balls in
  the proof of Corollary 3.21.
* MiyInt.pdf p. 12, equations (2.6)–(2.9). Equation (2.8) has the
  factor one half and ratio Ext_y/Ext_z; the manuscript uses symmetry
  to reverse that ratio.

No relevant content remained unreadable. The earlier evidence record
contains the diagram inspections, including HSS.pdf p. 4 diagram (1),
MPR.pdf p. 15 pullback diagram, Hub.pdf p. 80 Figure 10.3.4 and pp.
140–141 Figure 10.8.1. Their roles are specified in the manuscript.

The former claim in the notes that Wal.pdf p. 31, Lemma 8.2 omitted
the squares was wrong. Its image correctly displays E_q^2/E_q'^2.
The notes and evidence record have been corrected. The Psi subscript
in the first proof display of Theorem 8.3 on p. 32 is inconsistent
with the following line; the proof uses the stated theorem and its
explicit squared-ratio computation. The manuscript's metric formula
is cited to the unambiguous MiyInt.pdf p. 12, equation (2.8), rather
than the inconsistent intermediate displays in Wal.pdf p. 23.

## Dependency checks

1. **Fixed points and realization.** §1 uses uniformization and the
   fixed-point equivalence, not a compactness assertion about all
   pullback orbits. Bounded orbit implies a fixed point by properness
   and strict distance decrease.

2. **Curve direction and spectral gap.** Lemma 1 uses source rows,
   target columns, reciprocal degrees, and the bounded-disk property
   of a pole-free map. Stable hulls are finite. No-obstruction excludes
   every unit-degree cycle, including spectral radius exactly one.

3. **Directional-energy limit.** Lemma 2 works on a fixed finite
   marked source with finite-energy competitors. The infinite-area
   pullback differential supplies directions, not a finite-area
   compactness assumption. The tensor is e^(-4t)H+V after normalizing
   extremal length by e^(-2t).

4. **Energy splitting.** Lemma 4 proves the reverse infimum inequality
   by invariant measurable weights, transverse mollification, and
   capacity cutoffs. The horizontal energies need only be finite
   separately; no uniform bound on them is claimed.

5. **Busemann images.** Lemma 3 retains the finite time offset before
   invoking the almost-geodesic definition. The one-sided cost has
   the direction H(b,b')<infinity iff components(b') are contained
   in components(b).

6. **Boundary weights and scalars.** Equation (18) combines upper
   semicontinuity with detour comparison. It proves the extension
   to zero coordinates on a fixed compatible face and retains
   the denominator C_O(w). It is not a general changing-direction
   lower-semicontinuity assertion.

7. **Record predecessors.** The function in (21) is a supremum, not
   an infimum. Record offsets are nonpositive. Intersection estimate
   (22) places all limit components in one finite compatible family.
   The operator in (25) is order preserving, and A h >= h. Equations
   (27)–(28) give the lower spectral bound without assuming that
   displacement infimum is zero.

8. **Fixed density.** Lemma 6 proves a unique L2 limit for speed
   magnitudes. The orienting-cover factor two appears in (30)–(33).
   The complex phase comparison is made through complex measures
   with the real Jacobian. Cylinder densities are used only through
   their total mass.

9. **Marked finite-area injection.** Lemma 8 uses the actual leaf
   trees, the missing-direction argument, and signed area on the
   canonical target surface. It does not use a measure on the
   nonproper quotient of nonintersecting leaf pairs. Equivariance
   preserves full marked loop classes. The infinity marking forces
   the limiting Möbius map to be affine.

10. **Analytic transfer.** Inverse branches are normal on fixed
    target disks by Koebe, with every-centered-disk phase estimates
    available at shrinking scales. A thin source cannot supply
    integrable target mass. A finite-area source that does so has
    a polynomial limit and supplies that entire target component
    proportionally. Other target singular values may escape.

11. **Capacity equality.** Finite pole capacity, not total pole count,
    obeys (47). The geometric injection gives the reverse inequality.
    Equality yields degree-one polynomial limits; root exclusions
    and actual inverse disks give a Levy cycle if any component remains.

12. **Actual cylinders.** The restricted thin models are upgraded by
    finite factorization and periodic natural coordinates. The area
    statement concerns a union, so overlapping model annuli are not
    counted twice.

13. **Area prescription.** Lemma 9 derives the gradient of C_X from a
    continuous subgradient selection. Convex minimization prescribes
    limiting areas; positive horizontal changes restore the exact
    endpoint. It does not assume a prescribed filling pair exists.

14. **Final diagonal choice.** Lemma 11 uses a left Perron vector
    with zero cylinder coordinates, which exists because the
    cylinder block has radius below one. Lemma 10 supplies arbitrarily
    late area deficits. Times are selected after the fixed-ray
    companion and density errors are small. Thus both hypotheses
    of Lemma 8 hold on the same sequence.

The proofs of these steps are in the assembled manuscript; the longer
working derivations are retained beside it. No unresolved mathematical
premise is used to connect Lemmas 5 and 11.

## Calculations and their limits

The two new tests in test_record_orbit_boundary.py pass in 0.154 s.
They independently check the record shifts, supremum, invariant
inequality, and infimum-operator offset against exact half-plane
examples. They include the parabolic case with spectral radius
exactly one. Numerical results are in record_orbit_boundary_results.json.

Together with the previously recorded diagnostics, there are 88 passing
auxiliary tests. This is a cumulative record, not a claim that an
automated checker has verified the analytic proof. In particular, the
leaf-pair endpoint and marked exhaustion arguments are mathematical
arguments, not consequences of the cone or grid calculations.

format_proof_math.py and proof_formatting_report.json record the
inline-math formatting repair and verification of the 59 consecutive
equation tags. This formatting check is not counted as a mathematical
test. No network access, downloads, external references, escalation,
or delegated agents were used in this final construction.
