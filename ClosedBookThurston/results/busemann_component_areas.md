Prescribing limiting component areas at a fixed Busemann point
=============================================================

This supplies the asymptotic area control that was left open in
Section 6 of boundary_face_operator.md. It keeps the Busemann
point fixed while allowing its conformal base to vary. It does
not control displacement at those new bases.

1. The profile norm and its gradient.

Fix mutually compatible, projectively distinct indecomposable
measured foliations G_1,...,G_k. Write

 L_w(lambda)=sum_i w_i i(G_i,lambda)^2,
 C_X(w)=sup_(lambda!=0) L_w(lambda)/Ext_X(lambda),  w>=0.

For w>0 let q_(X,w) be the unit modular representative of
[sqrt(L_w)] at X, and H_(X,w)=H(q_(X,w)). Since
L_w=C_X(w) E_q^2 and E_q(H_q)^2=Ext_X(H_q)=1, the vector

                     l_i(X,w)=i(G_i,H_(X,w))^2                (A1)

is a subgradient of the convex function C_X at w. The modular
representative depends continuously on w (Wal.pdf physical
p. 26, Theorem 1.7 proof and Lemma 7.6). Thus l is a continuous
subgradient selection. This makes C_X differentiable: the two
subgradient inequalities sandwich C_X(w+h)-C_X(w) between
l(X,w).h and l(X,w+h).h. Consequently

                partial_i C_X(w)=i(G_i,H_(X,w))^2.             (A2)

The i-th component of V(q_(X,w)) is
(w_i/C_X(w))*i(G_i,H_(X,w))*G_i. Its area is therefore

                   a_i(X,w)=w_i partial_i C_X(w)/C_X(w).       (A3)

Their sum is one, also by Euler's identity for the degree-one
homogeneous function C_X. This identifies a gradient with areas;
it does not identify an arbitrary positive vector with the
horizontal intersections of a foliation without proof.

2. A limiting maximum norm along one ray.

Fix v>0, choose its unit representative q_0 at X_0, and scale v
so that C_(X_0)(v)=1. Let X_t=r_(q_0)(t). Define

                            F_t(w)=exp(2t) C_(X_t)(w).

Wal.pdf physical p. 6, Lemma 3.2, gives
Ext_(X_t)(lambda)>=exp(2t)L_v(lambda). Therefore

                      F_t(w)<=max_i w_i/v_i.                  (A4)

The normalized extremal lengths converge to L_v by Theorem 1.1.
For a fixed lambda with L_v(lambda)>0, take the limit in its
quotient defining F_t(w), and then take the supremum over lambda.
The separating curves of Lemma 8.1, physical p. 31, give

                      F_t(w)->F_infty(w):=max_i w_i/v_i.       (A5)

This is locally uniform on the positive cone: convexity and the
local uniform bounds in (A4) give equicontinuity on compact
subsets of its interior. Also F_t(v)=1 exactly, since X_t lies
on the geodesic to the Busemann point [sqrt(L_v)].

3. Select any desired area vector by a small change of coefficients.

Let u>=0 satisfy sum_i v_i u_i=1. Thus desired component areas
are a_i=v_i u_i. On a fixed closed ball around v contained in
the positive cone, minimize

          F_t(w)-u.w+(1/2)||w-v||_Euclidean^2.                 (A6)

The limiting function has unique minimum at v. Indeed
F_infty(w)>=u.w, since u.w is a convex combination of w_i/v_i,
and equality holds at v; the quadratic term is strictly positive
away from v. Local uniform convergence implies that the minimizers
w_t tend to v. They are interior for large t, and (A2) gives

                         grad F_t(w_t)=u-(w_t-v)->u.           (A7)

Thus the unit differential q_t'=q_(X_t,w_t) has component areas
w_(t,i) partial_i F_t(w_t)/F_t(w_t) tending to v_i u_i.
The argument allows u_i=0; every w_(t,i) remains strictly positive.

4. Restore the exact fixed Busemann point.

On each vertical invariant piece of q_t', stretch the horizontal
coordinate by k_(t,i)=v_i/w_(t,i). These positive factors tend
uniformly to one. The resulting conformal base Y_t is at
Teichmuller distance tending to zero from X_t. Horizontal
reweighting multiplies the i-th Walsh coefficient by k_(t,i),
so the resulting unit differential p_t represents EXACTLY the
fixed Busemann point [sqrt(L_v)]. Its component areas are

 a_i(p_t)=k_(t,i) a_i(q_t') / sum_j k_(t,j) a_j(q_t')
                       ->v_i u_i.                            (A8)

This proves: for a fixed compatible positive profile v, every
probability vector on its components occurs as a limit of the
component areas of its unit representatives at suitable bases.
No zero-weight quasiconformal map is used. No prescribed
intersection vector or prescribed filling pair is assumed to
be realizable.

5. Application to a Perron boundary point.

Let Mv=rho v, rho>0, and restrict to the positive support of v.
This is a forward-invariant face, because M>=0. Choose a
nonnegative left Perron vector u, normalized by v.u=1. It can
have zero entries. Use (A8) to obtain bases B_n whose fixed-
profile representatives have areas tending to v_i u_i.

Put h_(n,i)=i(G_i,H(q_n)) and
u_(n,i)=h_(n,i)^2/C_(B_n)(v). Equation (A3) implies u_n->u.
The density calculation in boundary_face_operator.md, now with
all normalizations displayed, gives on every minimal area-
ergodic piece

 rho_(n,i)=(M^T u_n)_i/(rho u_(n,i)),
 sum_(minimal i) area_(n,i)|rho_(n,i)-1|
      =(1/rho)sum_(minimal i) v_i |(M^T u_n-rho u_n)_i| ->0.   (A9)

For a cylinder, the same formula specifies its total pushed mass.
If u has zero entries on every cylinder, both the target area
and the pushed invariant mass of all cylinders tend to zero.
Their total L1 contribution is at most the sum of those masses.
Thus, in this case, the FULL limiting pushed density approaches
one in L1, without a pointwise assertion on individual cylinders.

For each fixed n, the boundary eigenray has companion product
tending to one and scales tending to rho and 1/rho. Its pushed
horizontal source covector tends to its fixed density times the
target differential. Since the vertical minimal area tends to
one, the weighted cylinder-rigidity argument supplies arbitrarily
late times with a uniform positive area outside long cylinders.
Choose those times after the companion and density errors are
less than 1/n.

The marked-fat injection plus analytic efficient-pushforward
budget then excludes all fat pieces for an unobstructed map.
The thin-to-cylinder upgrade contradicts the fixed area deficit.
Therefore an unobstructed map cannot have such a fixed Busemann
point with a left Perron vector supported entirely on minimal
components. This uses the previously derived geometric lemmas;
it is not a standalone numerical argument.

6. Consequence for the spectral radius of an invariant face.

A cylinder input has only cylinder outputs, by the exact fixed-
Strebel directional-energy formula and the extension to faces.
In the order (minimal pieces, cylinders), M has block form

                         [ A  0 ]
                         [ B  D ].                            (A10)

The curve block D is diagonally conjugate to the ordinary
reciprocal-degree multicurve matrix. The family is stable,
because the whole face is invariant and all essential closed
lifts occur in the single-cylinder profile.

If rho(M)>rho(D), a left Perron vector on the positive support
of a right Perron vector has zero cylinder coordinates: its
cylinder equation is D^T u_C=rho(M)u_C. This is the excluded
case of Section 5. Consequently, for an unobstructed map,

                         rho(M)<=rho(D).                       (A11)

Since D is a principal block, the opposite inequality always
holds, so in fact equality holds whenever such an invariant
face exists. A face with no cylinders is impossible.
The no-Levy spectral bound gives

                     rho(M)<=2^(-1/(|P|-2))<1                 (A12)

in the positive-dimensional cases under discussion.

This still does NOT supply the lower bound rho(M)>=1 required
for a contradiction. The radial iterate lower bound presently
gives only rho(M)>=exp(-2d_*). Combining them excludes a
fixed-point-free unobstructed map when its displacement infimum
is zero, and more generally implies the necessary gap

              inf_X d(X,FX)>=log(2)/(2(|P|-2))                 (A13)

for a hypothetical fixed-point-free unobstructed map. The case
of positive displacement above that threshold is unresolved.
No assertion that the displacement infimum is zero is made.

7. Source and scope audit.

Wal.pdf physical pp. 6-7 were searched and visually inspected
again. Lemma 3.2 has exp(-2t) Ext>=E_q^2, with the indicated
direction and square. Its p. 7 proof uses a Borel decomposition
of a transversal into mutually singular ergodic measures; the
area is sum rho_j^2 i(G_j,H(q)). This also confirms why the
invariant pieces may be measurable rather than open. There are
no figures or tables, and the relevant formulas are readable.
The convex selection and base adjustment above are independent
derivations, not statements attributed verbatim to Walsh.
