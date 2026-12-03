Unfinished route through a compact branched cover
================================================

This is a research note, not a proved realization criterion. It records
a possible way to extend the closed-one-form construction and the exact
compatibility problems that remain. It must not be cited as a proof.

The four-marked energy arguments use a branched-double-cover torus.
Ordinary cohomology cannot detect all marking complexity for larger
marked sets: mapping classes in a Torelli or Brunnian kernel may act
trivially on the chosen finite collection of periods. An energy for a
map to a fixed closed hyperbolic surface could retain nonabelian
information that those periods lose. No properness or contraction
theorem for such an energy is being assumed here.

A promising topological feature is the following. On a finite branched
cover of the marked sphere, the point(s) over infinity can be filled.
The complement of a large compact subset is then a union of punctured
disks, each contained in an actual disk after filling. A comparison map
from that surface to itself can be homotoped to be constant on smaller
neighborhoods of these filled points. Thus its restriction to a locally
finite lifted graph can be constant outside a finite graph portion.
This is why compactly supported one-forms were available in the earlier
torus construction, despite infinitely many covering sheets.

There is an explicit finite cover available for every r=|A|>=5,
without an even-cardinality restriction. Let a,b,c be the three nonzero
elements of (Z/2)^2, with c=a+b. If r is odd, begin with monodromies
(a,a,a,b,c) and append pairs (a,a). If r is even, begin with
(a,a,b,b,c,c) and append pairs (a,a). In either case the peripheral
monodromies sum to zero and generate (Z/2)^2. They define a connected
regular four-sheeted cover of the punctured sphere, compactifying with
ramification index two over EVERY marking. The covering classification
used here is the already inspected Hat.pdf, physical p. 76, Theorem
1.38. Counting cells after lifting a triangulation gives

 chi(Y)=4*2-r*(4-2)=8-2r,       genus(Y)=r-3>=2.

Pure marking homeomorphisms preserve this abelian monodromy, since they
fix the peripheral homology generators. They consequently lift to this
cover. Small disks around the finitely many points above infinity can
be chosen equivariantly, and a comparison self-map can be homotoped to
be constant on smaller such disks. This does NOT assert that f lifts
between these covers; that separate issue is the one below.

However, there is a crucial failure of a naive commuting diagram.
Let pi_s:Y_A->sphere be a double cover branched at the chosen markings,
and try to lift f o pi_s to the analogous TARGET double cover. Such a
lift need not exist: the parity of winding about target branch points
is not forced by the source branching at A. At an unmarked preimage of
a target branch point the monodromy may still be nontrivial. There are
infinitely many such preimages in general.

Taking a fiber product with the target branched cover repairs the
commuting diagram, but creates another problem. Its projection to the
source cover is now a covering branched at additional preimages. It is
not the conformal embedding used in the finite-degree graph criterion.
The domain may have infinitely many handles, and a curve-energy
obstruction there need not immediately project to a simple multicurve
on the original sphere. No reduction of these extra obstructions to
Thurston multicurves has been proved.

Another issue remains even for a graph comparison map that is constant
outside a finite graph portion. One cannot simply discard the rest of
the covering graph. Paths may leave that finite portion and return at
another boundary vertex, with different labels under the covering
projection. Collapsing all these excursions changes which curves close
and changes their energy. For quadratic edge-count energy, replacing
each excursion by one shortest path is also unjustified: multiple
excursions can share edges, and the energy counts the SQUARE of their
combined multiplicity. Alternative paths farther out may lower that
congestion. Controlling this infinite network, perhaps using recurrence
or parabolicity, is a further missing step. No finite-state reduction
has been obtained merely from finite support of the comparison map.

One could instead consider a compact hyperbolic cone orbifold with
order-two cone points at the markings. That retains the finite-order
monodromy at infinity, but the underlying cone metric is not an ordinary
nonpositively curved surface metric. A harmonic-map existence,
properness, and energy-duality argument would need its own justification.
Replacing that argument by a theorem for smooth closed surfaces would
silently discard the cone-point and lifting issues.

The supplied Thurston-Positive.pdf, physical pp. 4-5, Figure 1,
Figure 2, and Theorem 1.14, were inspected for the finite graph energy
and stretch-factor framework. The finite-cover and embedding hypotheses
in that framework are not removed by the observations above. Likewise,
the B-class model theorem in Bishop-QC.pdf, physical p. 134, does not
construct a finite-singular-value counterexample: it gives bounded
singular values only.

There is a further source-level limitation. Thurston-Positive.pdf,
physical p. 31, Question 7.21 and its following paragraph, explicitly
obtains the p=2 equivalence between absence of p-obstructions and
asymptotic energy below one by combining Theorem 7.4 with Theorem 1.
It is not supplied as a separate direct graph proof of the difficult
no-obstruction implication. The same page notes that an unbranched
cycle in P already forces the stated graph asymptotic energy to be
at least one. Thus that particular graph energy cannot simply be used
for every postsingularly finite entire map, which may have unbranched
periodic cycles. The page was inspected visually. Both issues would
need to be addressed by any new compact-cover energy criterion.

At present this route yields no new theorem about the full pullback
orbit. The established partial results and the quantitative remaining
annular witness are recorded in research_checkpoint.md and
annular_surplus_certificate.md.

Subsequent graph progress (not a completion of this route).
peripheral_tree_core.md uses curve-dual trees directly. Outside a
fixed finite core, inclusion into the punctured source plane has
peripheral monodromy at infinity, fixing a tree vertex. Thus the
equivariant cutoff does apply without lifting f to an auxiliary
branched cover. bounded_tree_competitors.md controls optimizing
boundary values by closing gaps in their distances from a reference
section. essential_tree_energy_normalization.md then proves uniform
finite-support approximation relative to a fixed positive baseline
graph energy, for all essential multicurve actions and bounded
normalized conductances. These results resolve those specified graph
issues. Uniform comparison to degenerating conformal energies and
an energy-to-Levy/realization criterion remain unproved.
