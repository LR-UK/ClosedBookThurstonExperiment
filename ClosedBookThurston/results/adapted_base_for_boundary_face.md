A base that excludes radial limits in one contracting face
==========================================================

This is a further consequence of component-area selection. It
does not show that all outward radial limits belong to the same
face. That missing global assertion is stated explicitly below.

Let G_1,...,G_k be a fixed compatible indecomposable family on
which the boundary profile operator is a nonnegative square M.
Assume rho(M)<1. Write L_w=sum_i w_i i(G_i,.)^2 and
C_X(w)=sup L_w/Ext_X, as in busemann_component_areas.md.

1. Choose a strict positive left subeigenvector.

Choose rho(M)<theta<1. The convergent series

                     u=sum_(n>=0) (M^T/theta)^n 1

has strictly positive entries and satisfies M^T u=theta(u-1),
so M^T u<theta u. Fix any positive v and normalize v.u=1.
The area-selection lemma supplies unit representatives q_n of
the fixed profile v at bases B_n with

             i(G_i,H(q_n))^2/C_(B_n)(v) ->u_i.

Thus the scaled foliations H(q_n)/sqrt(C_(B_n)(v)) have squared
intersection vectors approaching u. Choose one far enough along
this sequence and perturb that measured foliation to a uniquely
ergodic H. Density is used here for a FREELY CHOSEN auxiliary
foliation, not for the radial directions selected by Brouwer.
Continuity of intersection and strictness preserve, for some
theta'<1, the inequalities

             M^T a<=theta' a,  a_i=i(G_i,H)^2>0.              (D1)

The supplied statement of density is MiyInt.pdf physical p. 29,
Section 9.3.1; its text and image were checked. None of the
quasi-inverse hypotheses of the adjacent proposition is used.

2. Make the profile norm approach this linear functional.

At an arbitrary finite base choose a unit differential with
vertical foliation proportional to H, and follow its ray X_t.
Absorb that common proportionality constant into a. Since H is
indecomposable, Walsh's Theorem 1.1 gives, locally uniformly in
K in measured-foliation space,

                 exp(-2t)Ext_(X_t)(K)->i(H_unit,K)^2.

For w>=0 there is an exact duality identity

 C_X(w)=max { Ext_X(sum_i c_i G_i):
                   c_i>=0, sum_(w_i>0) c_i^2/w_i<=1,
                   c_i=0 when w_i=0 }.                       (D2)

Indeed the maximum of i(sum c_i G_i,lambda)^2 over that
ellipsoid is L_w(lambda), by weighted Cauchy-Schwarz. Interchange
the two suprema and apply extremal-length duality. The family of
ellipsoids for w in a compact set is uniformly compact. Thus

                         exp(-2t) C_(X_t)(w)->a.w             (D3)

uniformly on compact subsets of the CLOSED nonnegative cone.
No arbitrary desired filling pair is assumed to exist; the
auxiliary H was obtained from actual quadratic differentials.

3. The horizontal source energy is uniformly below one.

For w!=0, let q_(X,w) be the unit modular representative at X.
The gradient formula extends continuously to the nonzero faces
from within the cone: its supporting linear functional is
partial_i C_X(w)=i(G_i,H(q_(X,w)))^2, including missing indices.
The same two-subgradient argument proves the derivative in any
nonnegative direction. The exact boundary operator formula gives

 J_(g_X,q_(X,w))(H(q_(X,w)))
                      =grad C_X(w).(M w)/C_X(w).              (D4)

Normalize w by sum w_i=1. Convexity, for a fixed epsilon>0,
gives

 grad C_X(w).(M w)
       <=[C_X(w+epsilon M w)-C_X(w)]/epsilon.                  (D5)

Use (D3) uniformly on the simplex and its displayed perturbations.
The scaled right side tends uniformly to a.(M w), at most
theta' a.w. The denominator tends uniformly to a.w, bounded
below by min a_i>0. Therefore at some single finite base B=X_T,

 sup_(w>=0,w!=0) J_(g_B,q_(B,w))(H(q_(B,w))) <1.              (D6)

This includes boundary faces and kernels of M. An outward radial
limit at B must satisfy J_(g_B,q)(H(q))>=1. Hence NO such limit
can have Busemann profile in this particular closed face.

4. The remaining global problem.

The earlier radial construction supplies an invariant compatible
face starting from a radial limit at a chosen base. This file
constructs a different base where that face supplies no radial
limit. It has NOT been shown that every radial limit at the new
base must belong to the old face, or even that all radial limits
over all bases form one compatible finite family.

Thus (D6) is not a contradiction to the existence of a
fixed-point-free map. Proving such a common-family statement,
or otherwise excluding a change of face when the base changes,
would complete this particular route. It cannot be replaced by
density of uniquely ergodic directions or by continuity of
arbitrary changing-direction energy limits.

No new numerical test is needed for this deduction; the current
auxiliary count remains 86. The general theorem is unresolved.
