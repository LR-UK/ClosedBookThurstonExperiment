Reweighting finitely many invariant vertical pieces
=================================================

This is a further independent directional-energy calculation. It
can make the limiting pushed density nearly uniform after changing
the base surface. It does NOT keep that new base near the minimum
of displacement, and that missing control is essential.

1. Positive reweightings are genuine finite-type flat structures.

Let q have unit area and let E_1,...,E_k be a finite measurable
partition, invariant under its vertical flow and symmetric under
the orienting involution. Put A_i=integral_(E_i)|q|>0, so sum A_i=1.
Take positive numbers k_i and set k(z)=k_i on E_i.

In a q-natural flow rectangle, invariance says k depends only on
the horizontal coordinate x. Replace x+i*y by

                         integral^x k(s) ds + i*y.

These charts have transition maps of the form plus/minus the
coordinate plus a constant. Positivity and boundedness of the
finitely many k_i make the change quasiconformal. The resulting
finite-area differential Q_k has

 V(Q_k)=sum_i k_i*G_i,  H(Q_k)=H(q),
 ||Q_k||_1=A(k)=sum_i A_i*k_i,

where G_i is the vertical transverse measure restricted to E_i.
Finite area and the unchanged finite prong structure extend the
differential across the marked/singular points. Its unit version
is Q_k/A(k). Only strictly positive weights are used below; a
zero-weight limit is not silently treated as quasiconformal.

2. Directional energy splits over finite invariant partitions.

On the fixed source Y of g:Y->O, let U_i=g^(-1)(E_i), ignoring
the discrete singular set. For an admissible map u to a fixed
foliation tree define V_i(u) by restricting its vertical energy
to U_i, and put J_i=inf_u V_i(u). Then

           inf_u sum_i k_i*V_i(u)=sum_i k_i*J_i                 (R1)

for every fixed set of positive weights. The inequality >= is
immediate. The reverse uses the following finite patching argument.

Choose an almost minimizer u_i for each J_i. By the same parabolic
and puncture cutoffs used for the directional-energy argument,
arrange that all u_i equal one reference section outside a common
compact set and near the finitely many relevant singularities.
This changes their individual vertical energies arbitrarily little.
On the compact region the maps may be chosen continuous and have
bounded pairwise distances; ordinary finite-energy approximation
does not change the directional infimum.

The indicators chi_i of U_i have vertical derivative zero in
every regular flow box. On a compact set away from Q's singular
points, mollify them transversely in flow boxes and combine with
a smooth partition of unity. The partition-derivative terms have
the form (partial_y zeta)*(chi_i,epsilon-chi_i), so they tend to
zero in L2. The approximating weights stay nonnegative and sum
to one. Small neighborhoods of the finitely many removed points
are handled by capacity-zero cutoffs; the maps' bounded pairwise
distance controls the interpolation error. Outside the compact
set all maps agree, so weight derivatives create no error there.

Take the tree barycenter of u_1,...,u_k with these smooth weights.
Its vertical speed is bounded by the weighted sum of the speeds
plus a constant times the pairwise-diameter bound times the sum
of the vertical weight derivatives. Thus its limiting vertical
energy is at most sum_i V_i(u_i). Its horizontal energy can grow,
but is finite for every fixed approximation. The maps remain
equivariant and admissible. This proves (R1); fixed positive
weights do not affect the approximation argument.

In particular J=sum_i J_i. An unweighted minimizing sequence
minimizes every V_i simultaneously. The unique speed limit A_*
from directional_minimizer_speed.md is therefore also the unique
speed limit for every positive weighted problem, in the equivalent
weighted L2 norm. On the orienting cover,

                    J_i=(1/2)*integral_(U_i) A_*^2 dmu.         (R2)

3. Exact energy change under the target deformation.

Let O_k be the reweighted target surface, and let Y_k=F(O_k).
The pulled-back natural-coordinate change has horizontal factor
k(g(z)). Expressed on the old source, its conformal energy is

 E_k(u)=integral [ |partial_x u|^2/k(g(z))
                         +k(g(z))*|partial_y u|^2 ].           (R3)

The directional infimum for a fixed foliation lambda is therefore

                             J(k)=sum_i k_i J_i.                (R4)

For lambda=H(q), the target horizontal extremal length is A(k).
If u_0 is its old source Hubbard-Masur collapse, of total energy
E_0, then (R1) gives V_i(u_0)>=J_i individually. Hence

 Ext_(Y_k)(H(q))
  <=J(k)+max(max_i k_i, 1/min_i k_i)*(E_0-J).                   (R5)

This bound is useful only with its displayed weight dependence.
Very small weights or reweighting a very small-area component can
destroy uniform control. It gives no upper bound on the full
displacement d(O_k,F O_k).

4. The fixed pushed density and an entropy calculation.

Suppose additionally that each E_i is an ergodic component for
area, and that lambda=H(q) has J>0. The fixed limiting target
density of the original ray is constant on E_i, with value

                             rho_i=J_i/(J*A_i).

For the reweighted unit ray Q_k/A(k), equations (R2)-(R4) give

 rho_i(k)=A(k)*J_i/(J(k)*A_i),
 target area of E_i = k_i*A_i/A(k).                             (R6)

Thus the component density ratios are fixed; reweighting changes
the amounts of target area assigned to them.

For epsilon>0 maximize

        log J(k)+epsilon*sum_i A_i*log k_i
        subject to k_i>0 and sum_i A_i*k_i=1.

The positive barrier has an interior maximizer. The objective is
concave; J(k)>0 throughout the positive simplex, and the logarithmic
barrier tends to minus infinity at its boundary. At the maximizer,
the Lagrange equations and their weighted sum give

 J_i/(J(k)*A_i)+epsilon/k_i=1+epsilon,
                   rho_i(k)=1+epsilon-epsilon/k_i.              (R7)

In particular k_i>=epsilon/(1+epsilon), and

 sum_i k_i*A_i*|rho_i(k)-1|
       <=epsilon*sum_i A_i*(k_i+1)=2*epsilon.                   (R8)

So the limiting pushed density can be made arbitrarily close to
one by a positive reweighting. Jensen's inequality also gives
sum A_i log k_i<=0, and comparison with k_i=1 yields J(k)>=J.

5. The missing control is explicit.

Equations (R7)-(R8) do not complete the radial argument. The new
base O_k need not have displacement close to delta, and the new
direction need not be an outward radial limit at that base.
Consequently the uniform companion-product estimate from
radial_busemann_sandwich.md does not automatically apply there.
The estimate (R5) alone controls only the horizontal companion,
not the vertical companion or the full marked displacement.

One cannot claim that optimizing the density preserves near-minimal
displacement. Nor can density/full measure of ergodic directions
replace a selection theorem. These remain unresolved requirements
before this reweighting calculation can advance the general
realization proof. No new source theorem or numerical test is
invoked; the auxiliary test count remains 82.
