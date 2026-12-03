This file records the geometric reduction for three finite postsingular
points (infinity is the fourth marking), followed by the historical
unproved annular-efficiency route. That analytic route has now been
bypassed: four_marked_energy_proof.md proves the required degree-one
conclusion by closed-form energy and a direct Schwarz-Pick argument.
The special case is thereby completed using the compact-configuration
lemma, but the assertion for arbitrarily many markings is unresolved.

Proved reduction. Suppose an orbit tau_n=sigma_f^n(tau_0) eventually
leaves every compact subset of MODULI space. Then there is a single
essential curve class gamma such that

    length(gamma,tau_n) -> 0.                           (F1)

Every essential closed lift of gamma is isotopic to gamma. In the
no-poles setting, either there is no such lift or there is exactly one,
of a finite positive degree d. The resulting one-curve matrix is [0]
or [1/d]. The geometric reduction alone does not show that d=1.

Here is the proof. Normalize the four marked sphere as {0,t,1,infinity}.
Its moduli space is C minus {0,1}. Escape from every compact set makes
the shortest essential hyperbolic length tend to zero. This can also be
seen directly: near each of t=0,1,infinity an explicit round annulus has
modulus tending to infinity; outside these three neighborhoods the
configurations form a compact set with a positive systole.

Use d_T=inf log K, as in MPR.pdf, physical p. 15. Hyperbolic lengths
satisfy

    exp(-d_T(x,y))*length(alpha,x)
        <= length(alpha,y)
        <= exp(d_T(x,y))*length(alpha,x).                (F2)

The logarithmic Lipschitz statement, including its normalization, is
given in SY-Canonical.pdf, physical p. 6, section 3, and was checked
visually. The same page gives pi/length-1 < maximal annular modulus
< pi/length. HSS.pdf, physical p. 37, Corollary A.2(b), checked visually,
says that distinct simple closed geodesics shorter than

    ell_*=log(3+2*sqrt(2))

are disjoint; there are at most 3g-3+N of them. On this four-punctured
sphere there is therefore at most one such curve.

Put D=d_T(tau_0,tau_1). Nonexpansion bounds every consecutive step by D.
For all sufficiently large n, choose a shortest curve gamma_n with
length less than exp(-D)*ell_*/2. At tau_{n+1}, both gamma_n and
gamma_{n+1} have length less than ell_*. They must be the same class.
Thus the class is constant from that time onward, and its length tends
to zero. This proves (F1).

If delta is an essential closed lift of gamma of degree d_delta, then
the complete hyperbolic metric on the full unbranched preimage surface
makes the covering a local isometry. Filling in the unmarked preimages
decreases its hyperbolic metric by Schwarz's lemma. Consequently

    length(delta,tau_{n+1})
        <= d_delta*length(gamma,tau_n) -> 0.             (F3)

Uniqueness of the short class gives delta=gamma. The disk-lift argument
in levy_reduction.md makes distinct lifts of the same target curve
have disjoint bounded disks. Two such lifts cannot both be isotopic
to gamma: each would contain the same nonempty set of finite marked
points. Thus at most one essential closed lift exists.

The class in (F1) is independent of the starting point of the orbit.
Two orbits have uniformly bounded Teichmuller distance by nonexpansion;
(F2) transfers the vanishing length to the other orbit. This proves a
canonical short curve under the stated escape premise, but does not
prove that its Thurston multiplier is at least one.

The compact-target contraction argument in uniform_target_contraction.md
and the recurrent-compact-set argument in analytic_derivation.md,
section 6, supply the escape premise whenever the pullback has no fixed
point. These are independent analytic arguments written in those files;
the finite-degree realization theorem is not used for this implication.

The following historical analytic statement remains unproved, and is
no longer needed for this special case. It is an annular efficiency
claim, with all source and target markings retained:

  Let g_n be entire covering representatives of ONE fixed topological
  map along a ray approaching a fixed cusp, with all their singular
  values among four target sphere markings and with the finite source
  markings mapped into the finite target markings. Suppose the source
  and target four-punctured spheres each have a single degenerating
  annulus of maximal modulus H_source,n and H_target,n, respectively.
  Assume their ratio stays bounded above and away from zero. Let q_n be
  the unit-norm source quadratic differential (its space has complex
  dimension one), and suppose ||(g_n)_*q_n|| -> 1. Then, after a
  subsequence, the target annulus core has a closed lift in the source
  annulus class of bounded positive degree d, and

      H_target,n/H_source,n -> d.                       (F4)

This is an unproved claim, not a quoted result. A uniform assertion for
arbitrary varying topological maps would be stronger and is not needed
for the proposed application. The power-map models
pass it; the new-neck exponential examples do not violate it because
their norm contraction does not approach one. The difficult case is a
sequence whose inverse branches shrink relative to the source annulus
radius. The local limiting map can then be exponential. The argument
used for a compact target in uniform_target_contraction.md cannot
exclude this case because the target model now has a logarithmic flat
primitive. Comparable moduli and global mass transfer would have to
exclude it or force finite-degree closed lifts. This step is not supplied
by the pointwise phase identity alone.

For clarity, here is why (F4) would be enough in this special dimension.
Uniformize its Teichmuller disk by the upper half-plane, carrying the
canonical cusp gamma to infinity. If the pullback has no fixed point,
the Denjoy-Wolff and Julia-Caratheodory theorems would give, along a
vertical ray,

    sigma(iy)/(iy) -> A >= 1,
    sigma'(iy) -> A,
    hyperbolic derivative norm -> 1.

In cusp coordinates H_source/H_target tends to A. Thus (F4) would
give A=1/d; A>=1 would force d=1, producing a Levy fixed curve.
These one-variable boundary facts are standard prior model knowledge;
the present file records this as a conditional route and does not use
it to assert a theorem whose missing hypothesis (F4) has been proved.
The full higher-dimensional problem has the additional issue that
several disjoint short curves can change along an escaping orbit.
