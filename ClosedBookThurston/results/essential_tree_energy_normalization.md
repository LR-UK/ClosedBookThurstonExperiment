A fixed graph norm for essential curve-dual actions
==================================================

This builds on peripheral_tree_core.md and bounded_tree_competitors.md.
It proves a relative finite-support approximation with a FIXED graph
energy in the denominator. It does not supply the corresponding
comparison with a varying conformal target energy.

1. The peripheral fixed point is unique.

Let T_alpha be the tree dual to a nonempty weighted essential
multicurve on S=C\P. The peripheral element at infinity fixes the
vertex on the infinity side of the lifted curves. It fixes no edge.
Indeed the stabilizer of an edge is conjugate to the cyclic group
of the corresponding curve. This follows by lifting its annular
neighborhood to the universal cover; its stabilizer is its annular
fundamental group. The covering-group convention is the one already
checked in Hat.pdf, physical p. 76, Theorem 1.38.

The abelianization of pi_1(C\P) has the finite peripheral loops as
a free basis. The infinity loop has every coordinate -1. A bounded
essential curve has, up to orientation, coordinates 1 on a proper
nonempty subset of P and 0 on the other points; this subset contains
at least two points and omits at least one. No power of it, or of
a conjugate of it, can have the infinity loop's abelianization.
Thus the infinity element belongs to no edge stabilizer.

If it fixed two different points in the tree, it would fix the
segment between them, hence an edge segment and then an entire
edge. Consequently its fixed set is one vertex o. It sends each
direction out of o to a different direction, again because an
invariant adjacent edge would be fixed. Therefore, for every x,

                    d(x,g_infinity*x)=2*d(x,o).       (N1)

The same assertion holds for a conjugate peripheral element, at
its conjugate fixed vertex. All constants in (N1) are independent
of the curve classes and their positive weights.

2. Fixed finite test paths in the covering graph.

Keep the properly embedded recurrent covering graph G, finite core K,
and its finite boundary B from peripheral_tree_core.md. Its inclusion
into S induces a surjection on fundamental groups. To justify this,
the target bouquet is a deformation retract of C\P; its deformation
lifts through the covering to a deformation retraction of
C\f^(-1)(P) onto G. Inclusion of that punctured source into C\P
is surjective on pi_1: a representative loop is compact and can be
perturbed away from the finitely many additional preimages in a
compact neighborhood of it.

For each b in B choose a finite graph loop ell_b whose inclusion
represents the infinity peripheral element based at b, using the
outside annulus to fix its conjugacy convention. Its action on
the tree has unique fixed vertex o_b, the reference point for
the corresponding outside component. These finitely many test
loops can leave K; no change to the outside decomposition is needed.
Choose a base boundary vertex b_0 and, for each nonboundary core
vertex v, a fixed finite graph path gamma_v from b_0 to v.

Fix the baseline conductances a_e>0 from the recurrent network.
For a finite walk gamma let m_e(gamma) count how often it traverses
the unoriented edge e, and set

          C(gamma)^2=sum_e m_e(gamma)^2/a_e.          (N2)

This is finite. For any section w with energy E_a(w), its transported
path length along gamma is at most C(gamma)*sqrt(E_a(w)), by
Cauchy-Schwarz. Repeated edges require the SQUARE of m_e in (N2);
counting only its first power would not justify that inequality.

3. A reference section and two-sided energy bounds.

Set p(b)=o_b at boundary vertices, and set p(v) at a nonboundary
core vertex to be the parallel transport of o_{b_0} along gamma_v.
On each outside component use its fixed point. This defines a
reference section with zero transported displacement outside K.
Let

           L_alpha=max_{e in K} d(p(e-),h_e*p(e+)).   (N3)

For any finite-energy competitor w, (N1)-(N2) imply

 d(w(b),p(b))<=(1/2)*C(ell_b)*sqrt(E_a(w))

at boundary vertices. At a nonboundary vertex v, comparison along
gamma_v gives

 d(w(v),p(v))
  <=[(1/2)*C(ell_{b_0})+C(gamma_v)]*sqrt(E_a(w)).

Call the corresponding finite constants c_v. For each core edge,
the triangle inequality now gives

 d(p(v),h_e*p(w))
  <=[c_v+c_w+a_e^(-1/2)]*sqrt(E_a(w)).

Let C be the maximum of the brackets over the finite core edges,
and let A_K=sum_{e in K}a_e. Both depend only on the fixed graph,
chosen walks, and conductances, NOT on alpha. Taking the infimum
over competitors gives

       L_alpha^2/C^2 <= E_a(alpha) <= A_K*L_alpha^2.   (N4)

The upper bound uses the reference section itself. No minimizer
is assumed. For a nonempty essential multicurve L_alpha is positive:
if it vanished, the reference section would be parallel on every
edge, giving a global fixed point for the action of pi_1(G).
Surjectivity onto pi_1(S) would give a global fixed point for the
entire curve-dual action. That action is nonelliptic; loops on the
two sides of any essential edge have a product translating across
its lifts. Equivalently, the genuine annular splitting has no
globally fixed vertex. Hence E_a(alpha)>0 as well.

4. Relative approximation and continuity for graph weights.

Rescale the tree so E_a(alpha)=1. By (N4), its reference section
then has L_alpha<=C. The uniform bounded-competitor lemma supplies,
for every eta>0, ONE finite S for all these normalized actions and
all 0<=b_e<=a_e. Undoing the rescaling yields

 0<=E_b^S(alpha)-E_b(alpha)<=eta*E_a(alpha)             (N5)

for every nonempty weighted essential multicurve alpha.
Here E_b^S imposes the reference section outside S. For b<=A*a,
the right side can be taken as A*eta*E_a(alpha).

There is a useful uniform continuity consequence. For a fixed
finite S, the bounded-competitor modifications preserve the
condition of being the reference section outside S. Thus the
infimum can be restricted to sections within radius n*C of the
reference section everywhere, where n is the number of core
vertices. Every transported edge distance is then at most
(2*n+1)*C. Hence

 |E_b^S(alpha)-E_c^S(alpha)|
       <=[(2*n+1)*C]^2*sum_{e incident to S}|b_e-c_e|  (N6)

in the normalization E_a(alpha)=1. Compactness of the tree's
bounded balls is not needed: the same bound holds for every
competitor, so it also holds for the infima. Combining (N5)-(N6)
gives uniform equicontinuity, in the product topology of [0,a]^E,
of the functions E_b(alpha)/E_a(alpha). In particular their
supremum over the essential multicurve actions is a continuous
function of those bounded conductances.

5. Precise scope.

The denominator in (N5) is the energy for ONE fixed positive
baseline conductance assignment. This avoids the zero-denominator
counterexample for unrestricted scalar boundary data. It does not
give a relative approximation to E_b(alpha) itself when b degenerates.
It also does not identify the network conductances with target
conformal moduli, or prove that the resulting graph stretch detects
exactly Levy cycles. Those are still separate missing implications.

What is now established is uniform finite-core control, preserving
the curve-dual equivariant class, for this normalized graph-energy
problem. The earlier inability to bound freely optimizing boundary
values is resolved by the tree gap-closing argument, not assumed.
