A nonnegative operator on an invariant Busemann face
===================================================

This builds on busemann_directional_profiles.md and the positive
reweighting lemma. It produces a fixed Busemann point, not a
fixed point of the pullback in Teichmuller space. The distinction
is essential. The sign of its boundary drift and the treatment
of minimal components remain unresolved.

Subsequent refinement: busemann_component_areas.md supplies the
asymptotic area balancing left open in Section 6. It excludes
a Perron eigenmeasure supported on minimal pieces and bounds
the invariant-face spectral radius by the curve-block radius.
The missing lower bound of one remains unresolved.

1. Linearity on an open face.

Fix a quadratic differential q whose vertical indecomposable
components are G_i, with A_i=i(G_i,H(q))>0. Partition its area
into the cylinders and the measurable area-ergodic pieces of
the minimal components. Critical trajectories have area zero.
This is a finite partition; an entire cylinder is one part,
not a claim that its area flow is ergodic.

For positive k_i, the horizontal reweighting of
invariant_reweighting.md has target ray profile

            L_k(lambda)=sum_i k_i i(G_i,lambda)^2/A_i.         (F1)

Its source profile is exactly J_k=sum_i k_i J_i, by the finite
invariant-partition patching argument. The boundary-map lemma
shows that every positive k has a nonzero image whenever one
does, and all image endpoints have the same finite set G'_j of
indecomposable components. Thus J_k lies in the span of
L'_j(lambda)=i(G'_j,lambda)^2, with positive coefficients.

These functions are linearly independent. To isolate a coefficient,
apply Wal.pdf physical p. 31, Lemma 8.1, making intersection with
one G'_j arbitrarily large relative to all the others. Since J_k
depends linearly on k, its coefficient vector does also. Taking
k->e_i through positive vectors shows that each column is
nonnegative. Consequently there is a nonnegative matrix M with

                             J_k=L'_(M k).                    (F2)

The denominator A_i in (F1) is a choice of basis only. On the
invariant face supplied by (B10) in the preceding file, use the
same fixed basis on both sides, so M is square and has no zero
row. This M is not asserted to be a Thurston multicurve matrix.

2. Normalize at one fixed base before taking boundary weights.

For a fixed base B put C(k)=sup L_k(lambda)/Ext_B(lambda).
For the image basis use C'(w)=sup L'_w(lambda)/Ext_B(lambda).
Both are continuous, positive on the respective nonzero cones,
and homogeneous of degree one. A unit ray from B representing
[sqrt(L_k)] has target profile L_k/C(k).

The reweighted ray used in (F1) starts at a different base, but
the exact offset identity (B6) in busemann_directional_profiles.md
shows that the source profile of the ray from B is

                             L'_(M k)/C(k).                   (F3)

Indeed the target offset is (1/2)log C(k), the source offset is
(1/2)log C'(M k), and their difference is independent of the
representing ray. This step controls the scalar as well as the
projective endpoint; mere equality of boundary points would not
justify (F3).

3. Extension to zero weights: no degenerate coordinate map is used.

Let v>=0, v!=0, and let k_n>0 tend to v. Walsh's modular
representatives at B converge to the representative q_v of
[sqrt(L_v)]; the closed-face continuity is in the proof of
Theorem 1.7 and Lemma 7.6, Wal.pdf physical p. 26.

The fixed-test-map argument for directional energy is upper
semicontinuity in the initial differential. Hence the actual
source profile J_v satisfies

                             J_v>=L'_(M v)/C(v).               (F4)

If Mv!=0, J_v is nonzero and is a Busemann profile. Moreover
H(b_(k_n),b_v) is finite, so the one-sided boundary inequality
implies H(Tb_(k_n),Tb_v)<infinity. Its component inclusion puts
the components of J_v among the fixed G'_j. Write J_v=L'_w.

Use the squared-profile coefficient formula for detour cost in
the inequality (B5). The normalization terms cancel, leaving

 max_j [w_j / ((M k_n)_j/C(k_n))]
       <= max_i [(v_i/C(v))/(k_(n,i)/C(k_n))].                 (F5)

The maximum on the right includes zero ratios at v_i=0.
Multiplying out and passing to the limit gives w<=Mv/C(v).
Conversely, (F4) and the separating curves of Lemma 8.1 give
w>=Mv/C(v). Therefore

                             J_v=L'_(M v)/C(v).               (F6)

If Mv=0 but J_v were nonzero, the same finite-detour and
coefficient argument would give w<=0, a contradiction. Thus
(F6) also holds when Mv=0.

This is a continuity conclusion on this FIXED compatible
foliation face. It does not assert a changing-direction liminf
for arbitrary directions. It uses the detour comparison in
addition to upper semicontinuity, and never treats a zero-weight
horizontal deformation as a quasiconformal map.

4. Composition and a fixed Busemann point.

The comparison of representing rays also works for a 1-Lipschitz
almost-geodesic x(t) with a finite distance offset. If its
endpoint b is in the domain of T, (B7) forces F x(t) to have a
finite offset. It is again an almost-geodesic. Applying the
two-sided comparison gives endpoint T(b) and adds ell(b) to
the input offset. This proves the composition rule, including
the scalar offsets, whenever the profiles are nonzero.

On an invariant face, iterated source profiles are consequently
L_(M^m v)/C(v). A square nonnegative M with no zero row has a
directed cycle and hence Perron eigenvalue rho>0. Choose a
nonnegative Perron eigenvector v!=0. Equation (F6) applies even
if v is on a proper face. It gives

                T(b_v)=b_v,  ell(b_v)=(1/2)log rho,
                h_(b_v)(FZ)<=h_(b_v)(Z)-(1/2)log rho.         (F7)

No inequality rho>=1 has been established. Positivity alone is
insufficient. Nor does (F7) identify a multicurve obstruction.

5. Exact companion balance along a fixed boundary ray.

At any base choose the unit q representing b_v, and put
Lambda=V(q), H=H(q), i(Lambda,H)=1. The Walsh sum and
Cauchy-Schwarz give E_q(lambda)^2>=i(Lambda,lambda)^2.
Duality therefore implies

                   h_(b_v)(Z)>=(1/2)log Ext_Z(Lambda),

with both sides zero at that base and equal to -t on r_q(t).
Equation (F7) gives Ext_(F r(t))(Lambda)<=exp(-2t)/rho.
Equation (F6) gives exp(-2t)Ext_(F r(t))(H)->rho. Their
intersection inequality then squeezes the reciprocal rate:

 exp(-2t) Ext_(F r(t))(H) -> rho,
 exp( 2t) Ext_(F r(t))(Lambda) -> 1/rho.                       (F8)

Thus the companion product tends to one on this ray, with finite
nonzero limiting scales. This no longer requires the ray's
vertical foliation to be uniquely ergodic, or the base to be
near the minimum of displacement. The pushed unit covector can
still tend to a nonconstant invariant density times q_t.

6. Algebra of that density; an explicit remaining requirement.

For this paragraph take the basis L_i(lambda)=i(G_i,lambda)^2
on the support of v. Write h_i=i(G_i,H(q)), u_i=h_i^2, so
V(q)=sum_i v_i h_i G_i after normalizing sum_i v_i u_i=1.
The target area of piece i is v_i u_i. Differentiating (F2)
under horizontal reweighting shows that its source directional
energy contribution for H(q) is v_i (M^T u)_i. On every minimal
area-ergodic piece, the fixed pushed density is therefore

                        rho_i=(M^T u)_i/(rho u_i).             (F9)

For cylinders this formula gives the average over the cylinder;
pointwise constancy would need the separate closed-lift argument.
If u were a positive left Perron vector, (F9) would be one.
But it has NOT been proved that a conformal base with precisely
these horizontal intersection numbers exists. Reducible M can
also have no positive left Perron vector on the full right
Perron support. One must not infer this balancing from the
Perron theorem alone.

Equations (F7)-(F9) improve the reduction but leave the general
realization theorem unresolved. No unproved geometric realization
of a desired area vector is used in (F1)-(F8).
