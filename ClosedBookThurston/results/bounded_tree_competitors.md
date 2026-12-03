Uniformly bounded competitors in a tree bundle
=============================================

This removes the freely optimizing boundary-radius issue left open in
peripheral_tree_core.md. It is still a GRAPH energy theorem, not the
missing conformal annulus estimate or a realization theorem.

1. Hypotheses and conclusion.

Use the fixed locally finite recurrent network G of that file, with
positive baseline conductances a_e. There is a fixed finite core K,
with n vertices, and finitely many outside components. Cut at distinct
subdivision vertices so each boundary vertex is incident to just one
outside component. Consider a flat bundle of complete metric trees
with isometric edge transports h_e. On each outside component C all
transports fix a common point o_C in its chosen trivializations.

Fix a reference section p, equal to o_C on C and on its boundary.
Its core values can be chosen arbitrarily. Suppose

      d(p(v),h_e*p(w))<=L   on every core edge.        (B1)

On outside edges the same reference displacement is zero. Such a
reference was constructed for curve-dual actions in
peripheral_tree_core.md. Its L is finite because the core is finite.

Claim. Every section w can be modified, in the SAME equivariant
homotopy class, to a section w_bar such that

  d(w_bar(v),p(v))<=n*L   for every core vertex v,     (B2)

and the transported distance across EACH edge of G does not increase.
In particular all energies with nonnegative edge weights decrease
simultaneously. The modification does not require a lower bound on
any weight, a minimizer, or finite total energy of the input map.

2. Two elementary tree inequalities.

For a point p in a tree, let R_t^p(x) move x a distance min(t,d(x,p))
toward p. This map is 1-Lipschitz. One can check this by the lengths
of the common initial segments of [p,x] and [p,y], or by the formula

 d(x,y)=|r_x-r_y|+2*(min(r_x,r_y)-a)_+,

where r_x=d(p,x), r_y=d(p,y), and a is the length of their common
initial segment.

(i) Suppose d(p,q)<=L and d(x,p),d(y,q)>=L+t. Moving x toward p
and y toward q by the SAME distance t cannot increase their mutual
distance. Indeed the paths from y toward q and p coincide for their
first t units, since their divergence point lies on [p,q] and hence
at distance at most L from q. Thus both movements can instead be
viewed as applications of R_t^p. Its 1-Lipschitz property proves (i).

(ii) Suppose d(p,q)<=L and

                  d(x,p)>=d(y,q)+L+t.

Then moving x toward p by t, while leaving y fixed, decreases their
distance by exactly t. The distance d(y,p) is at most d(y,q)+L.
Consequently the branch point of [p,x] and [p,y] lies at depth at
most d(x,p)-t, and the initial t units of the path from x to p
are also the initial t units of the path from x to y.

For use outside the core, define the radial map S_{R,t} about a
fixed point o by replacing the radial distance r by

 s_{R,t}(r)=r                   if 0<=r<=R,
           R                   if R<=r<=R+t,
           r-t                 if r>=R+t.            (B3)

This radial map is also 1-Lipschitz and commutes with every isometry
fixing o. The scalar function is nondecreasing, 1-Lipschitz, fixes
zero, and is at most r. Substitution in the common-initial-segment
distance formula proves the assertion, including when the two
points lie on different branches. It fixes the ball of radius R.

3. Closing one large gap in the core radii.

Let r(v)=d(w(v),p(v)) at the n core vertices. Sort these numbers
as r_1<=...<=r_n and set r_0=0. If some gap r_{j+1}-r_j exceeds L,
put

          R=r_j,    t=r_{j+1}-r_j-L>0.

Call core vertices with r(v)>=r_{j+1} high, and those with
r(v)<=r_j low. There are no other core vertices. Move every high
vertex a distance t toward its reference point, and fix every low
vertex.

For a core edge joining two high vertices, compare their values
in one fiber. The two reference centers are at distance at most L
by (B1), and both radii are at least R+L+t. Inequality (i) applies.
For an edge joining a high and a low vertex, the radius gap is at
least L+t, so inequality (ii) applies. Edges joining two low
vertices do not change. The same proof includes loop edges, since
a high loop compares a point with its transported copy and the two
reference centers are still at distance at most L.

On each entire outside component apply S_{R,t} about its fixed point
o_C. It is equivariant for every outside transport and decreases
every outside edge distance. On its boundary it agrees with the
core modification: low radii are <=R, and high radii are >=R+L+t,
so respectively remain fixed or decrease by t. Therefore the
modifications fit into one section on G and preserve all transports.

The selected gap has now become exactly L. All higher gaps are
unchanged, because both of their endpoints decreased by t; all
lower gaps are unchanged. The order of the radii is preserved.
Closing each of the at most n gaps exceeding L terminates after
finitely many modifications with r_i<=i*L. This proves (B2).
The argument works also at L=0: closing positive gaps brings all
core values to the reference section without increasing energy.

All these movements take place along unique tree geodesics.
Performing them continuously gives a homotopy of sections in the
same flat bundle. In the covering formulation it is equivariant
throughout. Thus the distance reduction is compatible with the
specified homotopy data, rather than a change of representation.

4. Uniform finite-support approximation without fixed boundary data.

After (B2), project the values on each outside component into its
ball of radius n*L about o_C. This fixes the boundary and decreases
outside energy, since the projection is equivariant and 1-Lipschitz.
Now apply tree_valued_cutoffs.md with the UNIFORM radius n*L.

Let E_b be the energy infimum in this bundle, with 0<=b_e<=a_e.
Let E_b^S impose the reference value p outside a finite S containing
K. The reference section itself gives the uniform upper bound

              E_b<=L^2*sum_{e in K}a_e.               (B4)

For every eta>0 there is one finite S such that

                    0<=E_b^S-E_b<eta,                (B5)

simultaneously for every allowed weight assignment AND every such
tree bundle/reference section satisfying (B1) with the same L.

To check uniformity, start with a near-minimizer, apply the two
energy-decreasing modifications above, and cut off its outside
parts. For cutoffs with total scalar energy less than epsilon,
Young's inequality from (T4) bounds the added energy by

 delta*L^2*sum_{e in K}a_e
                 +(1+1/delta)*(n*L)^2*epsilon.        (B6)

One first chooses delta and then epsilon. The network, core,
boundary vertices, n, and L determine the supports; neither the
edge weights b, the individual tree, nor the section being
optimized enters that choice. Taking the near-minimizer error to
zero proves (B5). If L=0 the reference energy is zero and the
assertion holds directly.

5. Meaning for curve-dual actions, and the remaining gap.

For every curve-dual action in peripheral_tree_core.md there is
a reference section constant outside the SAME finite K. Normalize
the tree metric so its largest core reference displacement is at
most one. Then (B5) holds uniformly for all these normalized curve
actions and all conductances 0<=b_e<=a_e. This is a stronger
uniformity statement than the fixed-boundary approximation alone.

The reference displacement is an energy normalization on the fixed
graph. Its comparison with the changing conformal extremal-length
normalization has not been proved. In particular (B5) is additive,
not a relative estimate when normalized energies vanish. Nor has
an infinite-cover graph energy obstruction been reduced to a simple
Thurston multicurve. These remaining issues prevent inferring (U)
or realization from this lemma. The freely optimizing boundary
radii, however, no longer present a separate gap for this precise
tree-bundle energy problem.
