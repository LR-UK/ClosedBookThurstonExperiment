Finite-support approximation for a tree-valued boundary problem
==============================================================

This is an auxiliary extension of recurrent_graph_cutoffs.md. It is
not a theorem about the full Thurston pullback. In particular, the
equivariance qualification at the end must not be omitted.

Let (V,E,a) be the fixed recurrent, locally finite network of that file.
Fix a finite boundary B and a complete metric tree T. Prescribe values
v:B->T in a fixed ball of radius D about o in T. The tree Dirichlet
energy of a map w:V->T is

 D_b(w)=sum_e b_e*d_T(w(e+),w(e-))^2,
                           0<=b_e<=a_e.               (T1)

Let E_b(v) be its infimum over extensions of the boundary values, and
E_b^S(v) the infimum when w=o outside a finite S containing B.
Then for any eta>0 one finite S works simultaneously for all such
weights and all such boundary data:

                  0<=E_b^S(v)-E_b(v)<eta.             (T2)

Proof. Projection to the closed ball about o of radius D is
1-Lipschitz on a tree and fixes all boundary values. Therefore
competing maps can be restricted to that ball. The map equal to v
on B and to o elsewhere gives
E_b(v)<=C_B=4*D^2*sum_{e incident to B}a_e.

Choose a scalar cutoff chi=1 on B with 0<=chi<=1, finite support S,
and D_a(chi)<epsilon, as proved in recurrent_graph_cutoffs.md.
For w in the ball let w_chi(x) be the point at fraction chi(x) on
the segment from o to w(x). Radial contraction by a common fraction
t is t-Lipschitz on a tree. Combining this with motion along the
second radial segment gives

 d_T(w_chi(x),w_chi(y))
   <=chi(x)*d_T(w(x),w(y))+D*|chi(x)-chi(y)|.           (T3)

Both statements can be checked by the common initial segment of
[o,w(x)] and [o,w(y)]; no differentiability of the tree is involved.
Thus for delta>0,

 D_b(w_chi)<=(1+delta)*D_b(w)
                         +(1+1/delta)*D^2*epsilon.

Taking near-minimizers for E_b(v) yields

 0<=E_b^S(v)-E_b(v)
   <=delta*C_B+(1+1/delta)*D^2*epsilon.                (T4)

This tends to zero by first choosing delta small and then epsilon
small. The cutoff support depends on B,D,eta and the baseline network,
not on b or the individual boundary values. This proves (T2).

What this can say about homotopy.

Suppose an outside component of a covering graph maps to a finite
metric graph, and the prescribed homotopy class there has TRIVIAL
induced fundamental-group map. After choosing one lift, the map
lifts to the universal covering tree. Fixing its finitely many lifted
boundary values fixes the relative homotopy data on that component.
The radial deformation above fixes those boundary values and is a
homotopy in the tree, so it descends without changing those data.
If all lifted boundary values lie in a fixed ball, (T4) supplies a
uniform finite-support energy approximation for this component.

For a finite collection of outside components with those properties,
choose the errors so that their sum is less than eta. This supplies
the corresponding finite-support comparison while leaving the finite
core map fixed.

Equivariant version with a common fixed point.

The trivial-monodromy hypothesis can be weakened in one precise way.
Let a group H act on T by isometries and fix o. Give a graph G a
flat T-bundle: after choosing a trivialization at each vertex, each
oriented edge e=(x,y) has a transport isometry h_e in H, with
h_reverse=h_e^(-1). The energy of a section is

 D_b(w)=sum_e b_e*d_T(w(x),h_e*w(y))^2.               (T5)

The sum again counts each unoriented edge once. This includes an
equivariant map on a graph covering, with energy counted over quotient
edges. The network on the quotient G, rather than on its universal
cover, is the one required to be recurrent.

Projection onto the ball about o commutes with every h_e. So does
radial contraction toward o. Consequently the same proof gives

 d_T(w_chi(x),h_e*w_chi(y))
  <=chi(x)*d_T(w(x),h_e*w(y))+D*|chi(x)-chi(y)|.

The zero section w=o is well defined, and the boundary comparison map
has the same bound C_B. Thus (T2)-(T4) hold verbatim for (T5), uniformly
over the transports in the point stabilizer of o. In the covering
description, lift chi from the quotient; the resulting radial homotopy
is equivariant and fixes the boundary fibers throughout. This preserves
the specified equivariant homotopy data.

One may also start with an action whose image has a common fixed point
and choose trivializations in that stabilizer. No assumption that the
image group is itself trivial is needed. For the universal cover of an
ordinary metric graph the deck action is free, so in that particular
application a common fixed point still forces trivial image. Trees
dual to measured foliations can have nontrivial point stabilizers;
applying this observation to them would require the relevant bundle
and bounded boundary data to be established separately.

What it does NOT say.

If the map has nontrivial induced monodromy on the outside component,
its lift is equivariant rather than an ordinary map into the tree.
Radial contraction about o is generally not equivariant unless the
image action fixes o. Applying (T3) without this condition would change the
homotopy class. Even when outside monodromy is trivial, freely varying
the finite core map can make its required lifted boundary values
unbounded; (T2) then gives no uniform estimate without a further bound.

The compact branched-cover route still has to supply a compatible
covering correspondence, the relevant homotopy and equivariance
conditions, and an obstruction criterion for the resulting energy.
No such complete criterion has been proved here. This lemma addresses
only the stated fixed-boundary cases with trivial monodromy or with
outside monodromy fixing a common point of the tree.

Subsequent extension. bounded_tree_competitors.md now controls the
freely optimizing boundary values when there is a fixed finite core
and a reference section constant at the fixed points outside it.
Closing gaps between core radii bounds them by n times the largest
reference edge displacement, with no increase in any edge energy.
It yields a uniform finite-support theorem for that full tree-bundle
problem. It does not make radial contraction equivariant for an
outside action lacking a common fixed point.
