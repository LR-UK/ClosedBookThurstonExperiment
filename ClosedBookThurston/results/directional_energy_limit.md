Directional energy on the fixed source of an entire covering
===========================================================

This proves an exact variational limit and an upper-semicontinuity
statement. It does NOT identify the resulting energy with a
multicurve matrix or complete the realization argument.

Use d=(1/2)log K. Fix a target surface O, its source Y=F(O), and
the entire representative g:Y->O of the topological map. The source
has only the prescribed FINITE marked set removed; all other
preimages of target markings remain filled. Let q be a unit-area
integrable quadratic differential on O. Put Q=g^*q. The meromorphic
differential Q on the plane generally has infinite total area and
infinitely many poles or zeros. Its vertical and horizontal line
fields are nevertheless defined almost everywhere.

For a measured foliation lambda on the finite marked source, use
its dual tree action and the admissible equivariant maps of finite
BASE conformal energy on Y. Denote that class by A(lambda). The
energy convention has NO factor 1/2, as in foliation_tree_energy.md.
In a conformal coordinate z on Y, choose Euclidean unit vectors
v_Q and h_Q along Q's vertical and horizontal line fields. Define

 V_Q(u)=integral |du(v_Q)|^2 dx dy,
 H_Q(u)=integral |du(h_Q)|^2 dx dy,
 J_(g,q)(lambda)=inf_{u in A(lambda)} V_Q(u).       (D1)

These expressions do not depend on the choice of conformal
coordinate: the unit-vector normalization and area transform with
opposite factors. The arbitrary signs of v_Q,h_Q do not matter.
Their sum is the usual base energy E_Y(u). In particular both are
finite for each admissible u. No integration with respect to the
infinite area |Q| is asserted in (D1).

1. Exact formula along a fixed target ray.

Let r_q(t) be the target Teichmuller ray, stretching the horizontal
coordinate of q by exp(t) and its vertical coordinate by exp(-t).
The Beltrami coefficient pulled back through g is that same
Teichmuller coefficient in Q coordinates, off a discrete set.
For every admissible u its source energy at F(r_q(t)), expressed
on the fixed source Y, is exactly

 E_t(u)=exp(-2t) H_Q(u)+exp(2t) V_Q(u).             (D2)

For each finite t the coefficient tensor is positive definite
and comparable to the base tensor. Hence the class of finite-energy
maps is exactly A(lambda), even though the comparison constants
depend on t. Applying the finite-type conformal tree-energy identity
to this source surface gives

 exp(-2t) Ext_(F(r_q(t)))(lambda)
    =inf_{u in A(lambda)} [exp(-4t)H_Q(u)+V_Q(u)].  (D3)

Every expression on the right is at least J_(g,q)(lambda). Given
eta>0, choose a SINGLE admissible u with V_Q(u)<J+eta. Its finite
H_Q(u) makes the displayed expression at most J+2eta for all
sufficiently large t. Thus

 lim_(t->infinity) exp(-2t) Ext_(F(r_q(t)))(lambda)
                       =J_(g,q)(lambda).           (D4)

The left side decreases with t. This is an interchange of TWO
infima, justified explicitly above; no compactness of minimizing
maps and no bound on their horizontal energy is used. The filled
unmarked preimages do not introduce a new boundary condition: all
the competitors in (D3) are maps on the SAME finite-type source.
The tensor is defined almost everywhere there, which suffices.

For g the identity, (D4), together with Wal.pdf physical p. 1,
Theorem 1.1, identifies J with the finite-area Walsh formula. For
an infinite-degree g, (D4) supplies a variational representation
only. The finite-area Walsh formula has NOT been extended to Q.

2. Upper bound for changing directions.

Suppose unit differentials q_n at O converge to q and t_n->infinity.
On every compact set away from poles, q_n and their coefficients
converge locally uniformly. On the fixed source, the normalized
energy tensors in (D3) therefore converge almost everywhere to
the vertical rank-one tensor of Q. They are bounded above by the
fixed base conformal tensor. For every fixed u in A(lambda),
dominated convergence, with its base energy density as dominator,
gives convergence of its normalized energies to V_Q(u). Taking
the infimum AFTER this test-map estimate proves

 limsup_n exp(-2t_n) Ext_(F(r_(q_n)(t_n)))(lambda)
                         <=J_(g,q)(lambda).        (D5)

No converse inequality for varying q_n is claimed. A fixed test
map suffices for (D5), so uniform cutoffs or approximation of
varying tree actions are not needed here.

3. A direct uniform continuity estimate in the test foliation.

For a fixed base surface B set

 I_B(lambda,lambda')=
   sup_{Ext_B(nu)=1} |i(lambda,nu)-i(lambda',nu)|.

The unit-extremal-length section of measured-foliation space is
compact. Continuity of intersection implies I_B(lambda_n,lambda)
->0 whenever lambda_n->lambda. By Gardiner-Masur duality,

 sqrt(Ext_X(lambda))=
   sup_{Ext_B(nu)=1} i(lambda,nu)/sqrt(Ext_X(nu)).

If d(B,X)<=t, extremal-length distortion gives
sqrt(Ext_X(nu))>=exp(-t) on this section. Subtract the two suprema
and reverse the roles of lambda and lambda' to obtain

 exp(-t)*|sqrt(Ext_X(lambda))-sqrt(Ext_X(lambda'))|
                         <=I_B(lambda,lambda').    (D6)

This derivation uses only duality and distortion. Its source
duality formula was visually verified in Wal.pdf physical p. 6,
Lemma 2.1: the numerator is the SQUARE of intersection and the
denominator is Ext_X of the test foliation. The independent broader
equicontinuity statement is MiyInt.pdf physical p. 21, Proposition
7.1, equation (7.5). No equation with an uncertain exponent from
that paper is needed for (D6).

Since d(Y,F(r_(q_n)(t_n)))<=t_n, (D6) applies with B=Y. Therefore
(D5) holds also when its left-hand test foliation lambda_n varies
and converges to lambda. More explicitly, the normalized SQUARE
ROOTS differ by at most I_Y(lambda_n,lambda); their boundedness
then gives the same assertion for the normalized extremal lengths.

4. Consequence for the outward radial points.

Use radial_resolution_ray.md with FIXED base O. If F has no fixed
point, the radial points satisfy

 X_n=r_(q_n)(R_n),  F(X_n)=r_(q_n)(R_n+d_n),
 R_n->infinity,     0<d_n<=Delta(O).

Pass to q_n->q and d_n->d_*. Let H=H(q), V=V(q), and H_n=H(q_n),
V_n=V(q_n). The exact identities of radial_energy_route.md and
(D6), applied to the source base Y, give

 exp(-2R_n) Ext_(F(X_n))(H) -> exp(2d_*),
 exp(-2R_n) Ext_(F(X_n))(V) -> 0.                  (D7)

Consequently (D5) yields the genuine necessary inequality

                    J_(g,q)(H(q))>=exp(2d_*)>=1.  (D8)

The second limit in (D7) does NOT give J_(g,q)(V(q))=0: (D5)
has the wrong inequality direction for that inference. Nor does
(D8) alone imply a Thurston obstruction. A single step of an
acyclic nonnegative matrix can increase some vectors despite
spectral radius below one. The missing step is a topological
description of J, with the additional radial/iteration constraints.

Source audit note.
MiyInt.pdf physical pp. 20-21 were searched and visually inspected.
On physical p. 20, equation (7.1), the printed second equality
appears to omit the square-root exponent on its last extremal-length
factor; the first expression has exponent 1/2. Likewise equation
(7.9) on p. 21 appears to drop that exponent in an intermediate
expression. These are readable printed discrepancies, not OCR-based
corrections adopted as assumptions. The independent proof (D6)
avoids them. The norm and metric conventions used in (D2) agree
with Ant.pdf physical pp. 5-6, including Theorem 5.1 and its stated
diagonal Teichmuller flow. No diagrams or tables occur on the new
Miyachi pages used here.
