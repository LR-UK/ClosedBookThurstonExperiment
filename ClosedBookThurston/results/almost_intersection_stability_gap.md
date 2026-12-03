Almost equality of the companion product: a geometric gap
=========================================================

The arational uniquely ergodic radial argument now gives the exact
scales and near equality described in uniquely_ergodic_radial_profile.md.
The original geometric issue and the limitation below are retained
for provenance. The subsequent leaf-pair argument in
leaf_pair_area.md and marked_fat_embedding.md supplies the source-to-
target marked fat injection needed in the efficient-pushforward
application. A full marking-distance bound is still neither claimed
nor needed. The historical proposed statement below was stronger
than the injection actually used.

1. The proposed weaker stability statement.

Let q_n be unit integrable differentials on marked spheres X_n,
with V_n=V(q_n), H_n=H(q_n), i(V_n,H_n)=1. Let Y_n be other marked
spheres, and assume

 a_n=Ext_(Y_n)(H_n) is bounded above and below by positive constants,
 a_n*b_n->1, where b_n=Ext_(Y_n)(V_n).

Let r_n and s_n be the unit differentials on Y_n defined by
H(r_n)=H_n/sqrt(a_n) and V(s_n)=V_n/sqrt(b_n). The intersection
calibration already proved gives

 ||r_n-s_n||_1 <= 2*sqrt(2*(1-1/sqrt(a_n*b_n))) ->0.              (M1)

The candidate additional conclusion is that q_n and r_n have the
same MARKED fat components and pole capacities, with matching
masses, after the stretch dictated by a_n. Distortion on components
whose q_n mass tends to zero would be unrestricted. This matching
has not been deduced from (M1), which compares differentials only
on Y_n, not between X_n and Y_n.

2. Why a bound on the full marking distance is too strong to assume.

In a product model with two independent components, give the first
area 1-epsilon and the second area epsilon. Stretch only the second
component by Teichmuller distance L. The two companion energies are

 A=(1-epsilon)+epsilon*exp(2L),
 B=(1-epsilon)+epsilon*exp(-2L).

Their product obeys the exact identity

 A*B-1=4*epsilon*(1-epsilon)*sinh(L)^2.

For epsilon=exp(-4L), A and B both tend to one, their product defect
is asymptotic to exp(-2L), and the product-metric displacement is L.
The disappearing component remains geometrically unconstrained.
This is a DISCONNECTED PRODUCT MODEL, not a constructed connected
surface family or an entire-map counterexample. It explains why
the desired stability statement was formulated for fat components
and why the full distance bound is not being assumed.

3. Ingredients that might establish the weaker conclusion.

One possible route would use the joint transverse length of V_n,H_n
on a fat component. The required ingredients would have to be
proved with the following details, rather than asserted by analogy.

* Show that the joint transverse length controls the q_n flat
  length of curves, including simple-pole punctures and limiting
  geodesics through their metric completions.
* Build uniform Lipschitz forgetting maps from a target fat piece
  to its compact finite-pole model. Small disks about its special
  points and zeros can be collapsed; the homotopy class relative
  to the selected marked poles must be checked.
* Use the intersection inequalities on Y_n to bound extremal
  lengths from below in that model. To pass through a forgetting
  map, an annulus in the surface with fewer punctures can be split
  by the remaining finitely many markings; one subannulus retains
  at least a fixed fraction of its modulus. This would give a
  marked compactness assertion for the selected pole configuration.
* Finally prove that no poles or positive masses can disappear,
  split, merge, or change their marked component in the source
  limiting differentials. The preceding compactness assertion and
  (M1) do not by themselves prove this last step. Restrictions of
  measured-foliation classes across nodes and possible Whitehead
  moves must be controlled, not replaced by convergence of local
  coefficients alone.

Another possible route combines the two collapse maps into the
product of the foliation trees. Their separate energies are known,
and (M1) gives local agreement of their differentials. But there
is no established nonexpansive projection of that product to the
marked surface represented by the two foliations. A simultaneous
surface map with the needed area and energy bounds has not been
constructed. This gap must be resolved before invoking conformal
compactness or an area-rigidity argument.

No item in this section is used as an established replacement for
the bounded-step hypothesis in the earlier fat-window proof.

Subsequent partial result: fat_pole_configuration_control.md proves
the joint-length and marked-configuration compactness steps above,
and under (M1) proves nonvanishing of a source fat coefficient on
the component containing the selected points. It does not prove
that all those points remain poles, or that masses and components
match. The proposed full stability statement remains unproved.

4. Local checks.

test_uniquely_ergodic_profile.py verifies the product identity and
its scale separation. It also checks the factors and signs in the
radial profile on 600 affine holomorphic half-plane models
F(z)=a*z+b+i*c, a>=1, c>0. Their infimum displacement is
delta=(1/2)log a, their m-th radial profile scale is a^m, and
h(Fz)<=h(z)-delta for h(z)=-(1/2)log Im z. The source companion
product is exactly 1+(Re F^m(z)/Im F^m(z))^2 on a vertical ray.
These are auxiliary metric models, not asserted Thurston pullbacks.
Both checks passed in 0.137 seconds. The full realization theorem
and the proposed marked fat-component stability remain unresolved.
