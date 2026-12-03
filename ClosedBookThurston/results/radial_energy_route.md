A fixed normalization for a possible radial energy argument
=========================================================

This file records the initial radial-energy proposal. The exact
variational limit and changing-test-foliation upper bound have now
been proved in directional_energy_limit.md. The fixed Strebel case
is evaluated in strebel_directional_energy.md, and a conditional
radial obstruction theorem is in radial_strebel_obstruction.md.
The general no-obstruction implication remains UNPROVED. The
earlier unresolved steps below should be read with those updates.

1. Exact companion-foliation identities.

Use the outward points of radial_resolution_ray.md at a FIXED base
O. Write X_R=R(q_R;R), where q_R is a unit-area differential at O,
and F(X_R)=R(q_R;R+d_R), with delta<=d_R<=Delta(O). Pass to a
subsequence so q_R converges to q and d_R converges to d_*.

Let V_R=V(q_R) and H_R=H(q_R) be the measured vertical and horizontal
foliations, with the conventions of Wal.pdf physical p. 5. The
Teichmuller stretch is diag(exp(t),exp(-t)); its terminal unit-area
differential has foliations exp(t)*V_R and exp(-t)*H_R.

For either foliation of a unit-area quadratic differential its
extremal length is one. One can verify the normalization directly:
Ant.pdf physical p. 6, Theorem 5.1, explicitly states the corresponding
identity Ext_X(F(q))=||q||_1 for finite-type punctured surfaces.
the flat metric gives the lower bound by intersection with the
transverse foliation, while integration of any competing conformal
metric along the leaves and Cauchy-Schwarz give the matching upper
bound. Scaling a transverse measure by a factor c scales extremal
length by c^2. Consequently the exact identities are

 Ext_(R(q_R;t))(H_R)=exp(2*t),
 Ext_(R(q_R;t))(V_R)=exp(-2*t).                         (E1)

In particular,

 exp(-2*R)*Ext_(F(X_R))(H_R)=exp(2*d_R)>=1,
 exp(-2*R)*Ext_(F(X_R))(V_R)=exp(-4*R-2*d_R)->0.       (E2)

The horizontal/vertical signs matter. The horizontal foliation with
its ORIGINAL measure has growing extremal length; the terminal
horizontal measure itself has been multiplied by exp(-t). There
is no need to choose an arbitrary maximizing curve separately at
each R to obtain (E2).

The companion H_R converges to H(q) at the fixed base. For the
finite-area Walsh function,

 E_q(H(q))^2=sum_j i(G_j,H(q))^2/i(G_j,H(q))=1,         (E3)

where the G_j are the indecomposable vertical components. Their
positive areas sum to one. Thus this particular companion avoids
an ambiguity in the value caused by grouping several components.
Wal.pdf physical p. 1, Theorem 1.1, is the finite-area asymptotic
formula; physical p. 6, Lemma 3.2, gives its lower bound for every
finite t. All of these formulas were checked against the images.

2. Why the fixed graph normalization is relevant again.

In flat q_R coordinates x,y on the base target, Dirichlet energy
after the Teichmuller stretch has conductivity diag(exp(-2R),
exp(2R)). Dividing the energy by exp(2R) leaves

                  diag(exp(-4R),1).                  (E4)

This tensor is bounded above by the base tensor and tends to the
rank-one tensor charging vertical derivatives. Its pullback under
the FIXED entire representative from F(O) to O is likewise bounded
by the conformal base tensor on the source, off the discrete
preimages of poles and zeros. Those discrete points do not affect
an almost-everywhere coefficient statement.

The comparison denominator in (E2) is fixed-base extremal length:
Ext_O(H_R)=1. Energies at O and F(O) are comparable by the fixed
factor exp(2*Delta(O)). Therefore the varying-denominator objection
in graph_to_conformal_gap.md is not, by itself, an objection to THIS
radial formulation. A uniform error relative to one fixed baseline
would be the right sort of error here.

This observation does not identify graph energy with conformal
energy. In particular, faces, filling punctures, and rank-one limits
remain to be treated. The graph-relative-error counterexample is
still valid; it addresses a different, varying-energy denominator.

3. A possible upper-bound route, still unproved.

One could try to express extremal length as the infimum of Dirichlet
energies of equivariant maps to the dual tree of H_R, then use (E4).
The finite-type identity needed for this rewriting is now derived
in foliation_tree_energy.md, with the energy normalization and the
closed-surface scope of the Hubbard-Masur source made explicit.
For a fixed compactly supported test map with finite base energy,
dominated convergence gives convergence of its normalized energy as
q_R->q. Recurrence supplies cutoffs for individually bounded tree
sections outside a finite core. To turn this into the required
upper bound, one must also justify approximation of the changing
H_R tree actions and the conformal energy problem after the infinitely
many unmarked punctures are filled. These steps have not been proved
in this work. No equality between the saved network energies and
extremal length is being assumed.

Even an established upper-semicontinuity result would not by itself
finish the argument. The limiting rank-one energy for the pullback
of q must then be characterized topologically. Closed vertical
cylinders should produce the reciprocal-degree terms already found
by the explicit closed-form construction. Other essential lifts,
which need not lie in the original cylinder family, would also have
to be handled. Minimal components and unbounded covering components
are not covered by that closed-cylinder calculation.

A one-step upper bound by one is not asserted: even a matrix with
spectral radius below one can increase a particular positive vector.
An argument must use the radial compatibility (including the second
identity in (E2)), or an appropriate iterate, before drawing a
spectral-radius conclusion. An arbitrary energy witness is not yet
a multicurve obstruction.

4. Boundary and infinite-area qualifications.

Walsh's Theorem 1.1 assumes a unit-area differential on a finite-type
surface. The pulled-back differential of an infinite-degree entire
map has infinite area, so that theorem cannot simply be applied to
it. A proposed directional-flow proof would have to distinguish
finite-area invariant portions of the lifted flow from infinite-
area portions. A finite invariant measurable portion is not already
a finite-sheeted topological covering component; that identification
would need proof. No ergodic decomposition assertion of that kind
is made here.

Nor may q_R->q be used to replace every normalized extremal-length
limit by the fixed-ray formula for q. Wal.pdf physical p. 30,
Theorem 7.12, requires an additional condition on limits of
indecomposable components for convergence of the Busemann points.
Thus the two limits (direction and distance along a ray) cannot
generally be interchanged. For example, formally grouping two
components with areas a_1,a_2 changes the expression for a test
foliation from x_1^2/a_1+x_2^2/a_2 to
(x_1+x_2)^2/(a_1+a_2); these are usually different. They agree for
the particular companion x_j=a_j in (E3), but that observation is
not a general continuity theorem.

The useful new point is the exact fixed-normalization test (E2).
The infinite-area directional-energy comparison and its reduction
to a Levy cycle remain research questions in this argument.
