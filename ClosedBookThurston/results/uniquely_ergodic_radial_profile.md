An arational uniquely ergodic radial limit has an exact profile
=============================================================

This is a conditional refinement of the radial construction. It
does not assert that its selected limit is uniquely ergodic, and
does not prove the general characterization.

Its subsequent application is now in
uniquely_ergodic_radial_exclusion.md: the leaf-pair marked-fat
argument rules out this radial branch for an unobstructed
fixed-point-free pullback. The historical geometric questions
at the end of this file are retained as provenance, with the
new argument supplying the injection actually needed there.

Let F have no fixed point, choose a fixed base O, and take outward
points X_n=r_(q_n)(R_n), F(X_n)=r_(q_n)(R_n+d_n), with q_n->q and
d_n->d_*. Let D=d(O,F(O)) and delta=inf_X d(X,F(X)), so
delta<=d_*<=D. Put V_0=V(q), H_0=H(q), and assume that V_0 is
ARATIONAL and uniquely ergodic: it has positive intersection with
every essential simple closed curve and its null set in MF is
exactly its nonnegative ray. In particular its vertical area flow
is ergodic. No rational one-cylinder case is included under this
terminology.

For the entire representative g_m:F^m(O)->O of the iterated
pullback, write J_m(lambda)=J_(g_m,q)(lambda). The representative
need not be the analytic iterate of the first g.

1. The profile has rank one.

For every fixed m>=1, nonexpansion gives
d(F^m(X_n),F(X_n))<=(m-1)*d_n. The finite-time extremal-length
lower bound, followed by weighted Cauchy-Schwarz in the Walsh
sum, gives

 e^(-2R_n) Ext_(F^m(X_n))(lambda)
       >=e^(-2(m-2)d_n)*i(V(q_n),lambda)^2.

Apply the fixed-test-map upper bound in directional_energy_limit.md
to F^m and pass to the limit. This proves, for all lambda,

           J_m(lambda)>=e^(-2(m-2)d_*)*i(V_0,lambda)^2.           (U1)

In particular J_m is nonzero. Along the fixed ray r=r_q its
definition gives

           e^(-2t) Ext_(F^m(r(t)))(lambda)->J_m(lambda).          (U2)

The square-root equicontinuity estimate (D6), on a compact section
of MF based at F^m(O), makes this convergence uniform on that
section. The nonzero square root of J_m therefore represents a
Gardiner-Masur boundary point: Ext(H_0) grows exponentially, so
the source sequence escapes, and its projective profiles converge.
No finite-area assumption on g_m^*q is used in this reasoning.

Every such boundary profile vanishes on some nonzero measured
foliation, by MiyInt.pdf physical p. 27, Proposition 9.1(3).
By (U1), such a foliation must be a multiple of V_0. Hence
J_m(V_0)=0. Its square root vanishes on the entire MF null set of
V_0. MiyInt.pdf physical p. 29, Lemma 9.2, then identifies it with
a multiple of intersection with V_0. Consequently

              J_m(lambda)=c_m*i(V_0,lambda)^2,
              c_m=J_m(H_0)>0.                                   (U3)

Both cited page images were inspected; Lemma 9.2 is stated for
the square-root profile E_p, so squaring is required in (U3).
In particular c_1>=exp(2d_*). No general continuity assumption for
moving Walsh profiles has been inserted into this argument.

2. A global extremal-length inequality and the exact scale.

For any fixed point Z, Kerckhoff's formula and the uniform
convergence in (U2) give

 d(Z,F^m(r(t)))-t
    ->(1/2)log sup_lambda J_m(lambda)/Ext_Z(lambda)
     =(1/2)log c_m+(1/2)log Ext_Z(V_0).                            (U4)

The last identity is extremal-length duality. Its normalization
uses Ext_O(V_0)=Ext_O(H_0)=i(V_0,H_0)=1. Kerckhoff's half-log
formula is printed in Kar2.pdf physical p. 7 (printed p. 223),
Section 3; distance symmetry permits the numerator and denominator
order used here. Duality is Wal.pdf physical p. 6, Lemma 2.1.
Thus (U4) is obtained directly, without requiring a separate
extension theorem for F on a compactification.

Apply nonexpansion to d(F^m(Z),F^m(r(t)))<=d(Z,r(t)), subtract t,
and use (U4) and the corresponding identity-map ray limit. With
h(Z)=(1/2)log Ext_Z(V_0), this yields

              h(F^m(Z))<=h(Z)-(1/2)log c_m.                       (U5)

Let ell=lim_k d(O,F^k(O))/k, which exists by subadditivity.
For every Z, comparison of the two orbits gives ell<=d(Z,F(Z)),
so ell<=delta. On the other hand, iterating (U5) for m=1 and
using that h is 1-Lipschitz gives

 ell >= (1/2)log c_1 >= d_* >= delta.

All these quantities must be equal. Thus

             ell=delta=d_*,   c_1=exp(2delta),
             Ext_(F(Z))(V_0)<=exp(-2delta)*Ext_Z(V_0).            (U6)

For a general fixed m, applying the same drift argument to F^m
gives (1/2)log c_m<=m*ell=m*delta. Conversely iterate (U6), and
evaluate at Z=r(t). Since Ext_(r(t))(V_0)=exp(-2t),

             Ext_(F^m(r(t)))(V_0)<=exp(-2t-2m*delta).

The intersection inequality gives
Ext_(F^m(r(t)))(V_0)*Ext_(F^m(r(t)))(H_0)>=1. Combining this
with (U2)-(U3) forces c_m>=exp(2m*delta). Therefore

                        c_m=exp(2m*delta)                         (U7)

for every m>=1. These identities do not assume delta is positive.

3. Equality of the companion product in the limit.

The same squeeze now proves the TWO rates

 Ext_(F^m(r(t)))(H_0)=exp(2t+2m*delta)*(1+o(1)),
 Ext_(F^m(r(t)))(V_0)=exp(-2t-2m*delta)*(1+o(1)).                 (U8)

Their product tends to i(V_0,H_0)^2=1. With the unit differentials
q_t along the target ray, H(q_t)=exp(-t)H_0 and
V(q_t)=exp(t)V_0, this means

 Ext_(F^m(r(t)))(H(q_t))->exp(2m*delta),
 Ext_(F^m(r(t)))(V(q_t))->exp(-2m*delta).                          (U9)

This is stronger than the earlier normalized vertical limit zero.
It uses the uniquely ergodic boundary identification and the
global inequality (U6); it is not inferred from the direction of
an upper-semicontinuity inequality alone.

4. Actual pushed-covector identification along the fixed ray.

More generally, for ANY fixed target q and iterate m with
J_m(H_0)>0, shift the base to O_t=r_q(t). The forward continuation
of its unit q_t is the same ray, and H(q_t)=exp(-t)H_0. Thus the
directional infimum at the shifted base is exactly

             J_(g_(m,t),q_t)(H(q_t))=J_m(H_0).                   (U10)

Its base energy E_(m,t)=exp(-2t)*Ext_(F^m(r(t)))(H_0) decreases
to that same positive number. Consequently its relative defect
(E_(m,t)-J_m(H_0))/E_(m,t) tends to zero. This conclusion is a
direct change of the two time variables in the defining limit.

Let r_(m,t) be the unit source differential whose horizontal
foliation is H(q_t)/sqrt(E_(m,t)). When q has ergodic vertical
area flow, that property persists under the Teichmuller stretch.
The calibration in invariant_density_calibration.md therefore gives

             ||(g_(m,t))_*r_(m,t)-q_t||_1 ->0                    (U11)

for every fixed m with J_m(H_0)>0. In the present arational uniquely
ergodic radial case, (U1) supplies positivity for ALL m. This is
an identification of actual covectors, conditional on the stated
flow assumption. It does not come from almost norming duality
alone.

5. What is still missing.

Neither (U8) nor (U11) has yet been shown to bound
d(r(t),F(r(t))). Nearly attaining the extremal-length intersection
inequality can fail to control components carrying vanishing
quadratic-differential mass, so a uniform Teichmuller-distance
conclusion is not asserted. The existing fat-window proof used a
bounded step to identify short curve classes at adjacent levels.
It cannot simply be applied to this ray without that input.

A useful precise candidate for a weaker replacement is the following
UNPROVED stability statement. If unit q_n on X_n has foliations
V_n,H_n, a_n=Ext_(Y_n)(H_n) stays bounded above and below, and
Ext_(Y_n)(V_n)*a_n->1, then the unit H_n-Hubbard-Masur differentials
on Y_n should have the same marked fat components, capacities,
and masses as q_n, after the stretch determined by a_n. Large
distortion on zero-mass regions would be allowed. No proof of this
stability statement is supplied, and it is not used above.

If a uniform step bound along the present ray WERE available,
(U11) with m=(|P|-2)(|P|-1) would let the earlier fat-window lemma
exclude fat mass in an unobstructed case. The fixed-ray cylinder
rigidity would then force a Strebel ray, contradicting the present
arational uniquely ergodic hypothesis. Without such a bound or a
proved replacement, this remains conditional. In addition, the
radial construction need not select a uniquely ergodic limit.

No complete proof or counterexample to task.md results from these
refinements. The new source pages contain no figures or tables;
the hypotheses, square-root profile, and normalization were readable.
