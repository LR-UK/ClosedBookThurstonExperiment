Peripheral tree actions and a finite graph core
=============================================

This is an auxiliary topological and energy statement for a FIXED
covering graph. It is not a realization criterion or estimate (U).
It avoids the incompatible branched-cover diagram discussed in
compact_core_energy_route.md by using a tree dual to a curve directly.

1. The fixed embedded graph.

Let P be the finite marking set in the task and S=C\P. Choose a
bouquet of finitely many simple peripheral generator loops in S,
based at a regular point t. Its lift under the covering

       f:C\f^(-1)(P) -> C\P

is a connected, locally finite graph G, embedded in C\P. Each edge
is the lift of a compact loop segment avoiding the singular values.
In an evenly covered neighborhood its lifted arcs are disjoint.
Consequently every compact subset of the source plane meets only
finitely many vertices and edges. One can equivalently first use
the entire covering representative furnished by parabolicity and
then transport the graph back by its plane homeomorphism. This
ensures the required proper local finiteness without imposing an
analytic structure on the original coordinates.

The graph is the fixed monodromy/Schreier graph. Its recurrence is
the supplied result audited in recurrent_graph_cutoffs.md:
Reinke-Thesis.pdf, physical p. 61, Lemma 4.2.14, together with the
energy formulation on physical p. 45, section 3.3.1. Count each
unoriented edge once; loops and multiple edges cause no change.

Choose a topological closed disk D containing P in its interior,
whose boundary meets G transversely in finitely many nonvertex
points. Subdivide G at those points. Subdividing finitely many
edges and changing their positive conductances by fixed factors
preserves recurrence, directly by the finite-support energy
criterion. The part in D is a finite graph K. Every component
of G outside its interior has a finite boundary in K; only
finitely many such components occur, since G is connected and
the set of crossing edges is finite. Their induced networks are
recurrent: restrict the cutoffs for G to each component. Finite
components can simply be included in a larger finite core.

2. The tree dual to an essential curve.

Fix a weighted essential simple closed curve alpha in S. It can
be represented inside D: pushing a curve out of a smaller
neighborhood of infinity is an isotopy relative to P and infinity.
In the universal cover of S, cut along all lifts of alpha. Make
one vertex for each complementary component and one edge for each
lift, giving the edges the specified positive weight. The result
is a tree T_alpha. To see that it has no cycle, note that every
lift of alpha separates the simply connected covering surface;
the corresponding edge therefore separates the dual graph.
Connectedness follows from connectedness of the surface. The
tree with these equal-length edges is a complete metric tree.

The group pi_1(S) acts on T_alpha. A component of the inverse
image of the outside annulus C\D lies on the infinity side of
every adjacent lift of alpha. The subgroup represented by loops
in that outside annulus preserves that component of the
complement, and hence fixes its vertex in T_alpha. Equivalently,
the peripheral subgroup at infinity is elliptic in this action.
This does not assert that it is the identity subgroup.

Compose the inclusion G->S on fundamental groups with this tree
action. This specifies the equivariance data for maps from the
universal cover of G to T_alpha. On every outside component C,
the image of its fundamental group is conjugate into the
peripheral subgroup at infinity. Its action thus fixes a point
o_C. After a choice of trivializations, all edge transports on C
can be taken to fix o_C. This is exactly the common-fixed-point
case proved in tree_valued_cutoffs.md, not the case of an
arbitrary nontrivial action.

The disk D and finite graph K were chosen independently of alpha.
The tree and its fixed points do depend on alpha. The same
construction works for a weighted multicurve, since its dual
graph in the simply connected cover is again a metric tree and
the outside peripheral subgroup still fixes a vertex.

3. Equality with finite-support energy infima.

Give G fixed positive baseline conductances a_e for which the
network is recurrent (for example the unit conductances above), and allow
0<=b_e<=a_e. Define the energy of an equivariant map using one
representative for each quotient edge, or, equivalently, using
the flat tree bundle on G:

        E_b(w)=sum_e b_e*d(w(e-),h_e*w(e+))^2.       (P1)

All homotopies below are in this fixed equivariant class. There
exists a finite-energy map constant at o_C on each sufficiently
distant outside component. For example, collapse the complement
of a small annular neighborhood of alpha to the corresponding
vertices of T_alpha, lift this collapse, and restrict it to G.
The annular neighborhood is compactly contained in D. Only
finitely many edges can then have nonconstant image. Smooth or
piecewise linear parametrizations are irrelevant to (P1), which
only uses endpoint distances.

Let E_b be the infimum of (P1) in the class, and E_b^(fin) the
infimum over maps constant at the chosen o_C outside some finite
enlargement of K. Then

                        E_b^(fin)=E_b.              (P2)

Proof. Choose a competitor w of finite energy within eta of E_b.
Keep its values on K fixed. For each outside component C its
boundary is finite, so those boundary values lie in a finite
ball about o_C, of some radius D_C depending on w. Project the
values on C into that ball, fixing its boundary values. This
projection commutes with the transports fixing o_C and cannot
increase any energy on C. Apply the equivariant cutoff estimate
(T4)-(T5) of tree_valued_cutoffs.md to this projected map. Choose
the cutoff errors with total less than eta over the finitely
many components. The resulting map equals the original w on K,
is constant outside a finite enlargement of K, remains in the
same equivariant homotopy class, and has energy at most
E_b(w)+eta. Hence E_b^(fin)<=E_b+2*eta. The opposite inequality
holds by inclusion of competitors. Let eta decrease to zero.

No existence of an energy minimizer is used. Likewise, no claim
is made that an outside component can simply be deleted: its
finite boundary may have different values, and its connections
still contribute to the infimum in (P2).

4. Remaining uniformity and geometric issues.

Equation (P2) is an equality of infima for each specified action
and conductance assignment. The finite enlargement can depend
on the chosen competitor and its boundary radii D_C. The cutoff
is uniform over weights and boundary values only when these
radii have already been bounded, as in (T2). No such uniform
bound was established by the cutoff argument alone for freely
optimizing maps. This particular graph issue is now resolved in
bounded_tree_competitors.md: with n core vertices and reference
edge displacements <=L, every competitor can be replaced by one
whose boundary radii are <=n*L, without increasing any edge energy.
essential_tree_energy_normalization.md further makes the resulting
approximation relative to one fixed positive baseline graph energy.
The comparison with varying conformal markings remains unproved.

Even uniform ADDITIVE approximation of a boundary energy would
not automatically give uniform RELATIVE approximation. On the
unit line graph with boundary values 1 at -1 and 1, the full
energy infimum is 0, attained by the constant function 1. If
one forces value 0 outside [-R,R], its infimum is 2/R. Thus no
finite R gives a multiplicative approximation to that zero
energy. This is the exact example already calculated in
recurrent_graph_cutoffs.md, and is relevant when normalized
geometric conductances are allowed to vanish.

Finally, the graph energy in (P1) has not here been identified
with the conformal extremal-length quantity needed in (U),
uniformly over degenerating target structures. A tree dual to
alpha naturally measures transverse motion across alpha; it
must not silently be identified with the inverse extremal
length of alpha. The equivalence between an energy obstruction
for this infinite covering correspondence and a simple Levy
multicurve also remains unproved.

The conclusion is limited but precise: recurrence permits
finite-support approximation in the actual curve-dual
equivariant class. The outside homotopy data need not be lost,
and no auxiliary branched cover of the sphere is required for
this particular graph statement. The missing conformal geometric
and obstruction implications remain missing.
