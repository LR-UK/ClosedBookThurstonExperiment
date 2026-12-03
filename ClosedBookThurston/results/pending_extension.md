Historical research checklist. The compact-target extension described
below has since been written out and audited in
uniform_target_contraction.md, including the rational-factor argument.
The conditional wording in this early checklist records the earlier
questions; it does not identify additional current gaps in that auxiliary
proposition. The compact-configuration proof is in analytic_derivation.md.
The general sufficiency assertion in task.md remains unresolved. Its
current missing case is a degenerating TARGET, discussed near the end
of this file and more precisely in four_marked_points_reduction.md.

Keep S(g_n) and images of all source poles in target sets B_n converging
to a separated finite B. Let q_n be rational integrable quadratic
differentials with at most N poles and ||q_n||=1, allowing their pole
configurations to degenerate. If p_n=(g_n)_*q_n has norm tending to one,
compactness of B_n still gives p_n->p in L1, with ||p||=1. The source
defect delta_n in (A3)-(A4) of analytic_derivation.md still has weighted
integral tending to zero.

HSS.pdf, physical p. 24, Theorem 5.2 (visually checked), decomposes the
source mass into finitely many positive-mass pieces, each with either
an integrable limit after affine rescaling or a thin annular limit. Its
Definition 5.1 is on physical p. 22. Figure 5 on physical p. 23 was also
inspected: its region C warns that a large-modulus annulus need not carry
the dz^2/z^2 model, so one must use the actual mass decomposition.

For a thick source piece of mass alpha>0, affine rescaling should reduce
the argument to a nonzero integrable rational limit q of mass at most 1.
Choose a compact part of that piece carrying, say, at least alpha/2 mass,
and a target compact set V with |p|(Y minus V)<alpha/8. The same source
maximal-defect selection finds a point in this source compact part whose
image lies in V and whose local average defects tend to zero. One does
not require the source piece to carry all mass.

The inverse-branch argument should then again produce either

    q=c G^*p on U,  integral_C |q|<infinity,

or a rescaling with G^*p=C dz^2. The latter is excluded by the
finite-distance end at target infinity. The former gives a finite-degree
polynomial limit; all target singular values remain bounded, so the
monodromy argument excludes that limit too. The point needing precise
verification is the passage from a restricted measurable thick piece in
Theorem 5.2 to local convergence of the ORIGINAL rational q_n on the
compact sets used for phase rigidity. This should follow from the
bounded number of poles and local holomorphic estimates after choosing
the compact sets away from all limiting poles, but it must be stated and
proved explicitly.

For a thin source piece, write its model as

    c_n dz^2/(z-b_n)^2 on r_n<|z-b_n|<R_n,
    log(R_n/r_n)->infinity,
    2*pi*|c_n|*log(R_n/r_n)->alpha>0.

There should be a choice of z_n in this annulus such that:

  (i) w_n=g_n(z_n) stays in the fixed target compact V;
  (ii) in logarithmic coordinates around z_n-b_n, the cancellation
       defects have small averages on all centered disks;
  (iii) |z_n-b_n| lies a logarithmic distance tending to infinity from
        both annulus boundaries and from every modulus of a zero or
        pole of q_n relative to b_n;
  (iv) after z=b_n+(z_n-b_n) zeta,
       q_n/c_n converges locally to d zeta^2/zeta^2 on C*.

To support (ii), work with cylinder area d(log r) d(theta). The thin
model density is constant |c_n| in these coordinates. A weak maximal
estimate bounds the model mass of points with large average defect by
the total weighted defect divided by the chosen threshold. This tends
to zero if the threshold tends to zero slowly enough. The finite number
of zero and pole scales permits (iii): deleting neighborhoods of width
L_n about those scales removes at most O(N L_n) cylinder area, and one
can choose L_n->infinity with L_n/log(R_n/r_n)->0.

However, the L1 approximation in Definition 5.1 applies to the restricted
piece, not automatically to the full rational q_n. To justify (iv), one
possible method is to factor the rational coefficient into its finitely
many zero and pole factors. Away from all their logarithmic scales,
that coefficient is, after rescaling, uniformly asymptotic on compact
subsets of C* to K_n zeta^m for a bounded integer m. The L1 agreement
with the thin model on a positive proportion of a small logarithmic
neighborhood should force m=-2 and K_n/c_n->1. This selection-and-factor
argument needs a careful proof; treating L1 convergence alone as uniform
convergence would be unjustified.

Assuming (i)-(iv) have been verified, at least two actual source poles
lie at scale o(|z_n-b_n|): m=-2 means there are two more inner poles
than inner zeros. Let a_n=1/g_n'(z_n). Koebe's quarter theorem for an
inverse branch on the fixed target disk then bounds

    |a_n/(z_n-b_n)| <= C.

Indeed the inverse image disk omits an actual source pole close to b_n,
so its quarter-theorem disk cannot have arbitrarily large radius relative
to the distance from z_n to that pole.

If a_n/(z_n-b_n) has a nonzero limit, continue and normalize inverse
branches by the scale z_n-b_n. The putative limiting covering G:U->Y
has U contained in C* (Hurwitz applied to a source pole tending to zero)
and should obey

    G^*p=C d zeta^2/zeta^2.                              (E1)

If that ratio tends to zero, normalize by a_n instead. The source model
is locally constant, so the limit should obey G^*p=C d zeta^2, as in
the shrinking case already considered in analytic_derivation.md.

Both end models contradict an integrable target p at infinity. For
(E1), a source flat primitive is log(zeta). A target flat primitive
near infinity has finite limit and finite monodromy, because its order
there is at least -1. Thus the source inclusion on an end is an
exponential of an affine function of that finite target primitive. A
universal end would be periodic and fail to be injective. A finite end
extends to a nonzero finite source point, at which G has a pole. Entire
approximants cannot converge on a circle around such a pole. The
constant-source model is excluded by the argument already written in
analytic_derivation.md.

If this extension is completed, it would give uniform cotangent
contraction whenever the INPUT of the Thurston pullback has compact
moduli: that input is the TARGET configuration of the entire map.
The source (the output of the pullback) could then be allowed to
degenerate. This would strengthen the compact-orbit implication; it
would still not prove that an unobstructed orbit remains in compact
moduli.

The unresolved thin-to-thin case is qualitatively different. If the
target model is dw^2/w^2, its square-root primitive is logarithmic.
Finite-degree monomials and local exponential limits are compatible with
the flat-metric equation. The explicit model z->z^d in
pushforward_models.md preserves mass for every positive integer d while
dividing modulus by d in the pullback direction. A complete argument
must use this direction and control changing curve classes over time.
Individual uniform matrix-power bounds (L8) do not control arbitrary
mixed products; the nilpotent-matrix example in levy_reduction.md records
that distinction.

Further paths considered but not established:

- A local upper modulus estimate near a degenerating multicurve might
  combine with (L8) to exclude new record-large moduli. The classical
  estimate counts removed punctures; that count is infinite here.
- An invariant horofunction from the nonexpanding pullback might force
  an invariant multicurve. The supplied boundary results do not, by
  themselves, identify a boundary point with a multicurve. This inference
  must not be assumed, especially for non-Busemann boundary points.
- Polynomial approximation yields maps and pullbacks locally, but fixed
  points can escape. A uniform spectral gap for individual matrices
  does not alone prevent that escape.
- Thurston-Positive.pdf was searched locally. Its positive criterion is
  for finite-degree branched covers and, in Theorem 1, hyperbolic type.
  Its graph-cover definition has finite index. No extension to the
  present infinite-degree setting has been proved here, and its theorem
  is not being invoked for this task.
