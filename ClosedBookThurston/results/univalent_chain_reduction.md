Infinite univalent chains force a Levy cycle
===========================================

This is a new independent topological reduction. It rules out the
candidate counterexample route left open in infinite_univalent_chains.md.
It does not establish the analytic sufficiency assertion of task.md.

Let f be as in the task, let P be its finite forward-invariant set of
finite markings containing every finite singular value, and put N=|P|.
All curves below are essential relative to P union {infinity}.
The proof uses the no-poles covering topology and finite P; the
parabolic conformal-type hypothesis is not needed for this reduction.

We prove:

  (i) A periodic degree-one pullback curve, even if its intermediate
      curve classes intersect, implies a Levy cycle consisting of
      disjoint curve classes for f.

 (ii) An infinite chain of essential degree-one closed pullbacks
      implies a Levy cycle for f.

(iii) If f has no Levy cycle, then, for every fixed essential curve
      gamma and every finite B, there is an n_0(gamma,B) such that
      every essential closed lift of gamma under f^n, n>=n_0, has
      degree greater than B.

The last conclusion is pointwise in the starting curve. It supplies
no uniform n_0 over all curve classes.

1. Two preliminary facts.

A closed degree-one lift bounds a disk mapping homeomorphically onto
the bounded disk of its target curve. This was proved by the
argument-principle/disk-lift argument in levy_reduction.md.

No bounded disk can be such a degree-one component over a disk
containing ALL singular values of an infinite-degree entire covering.
Indeed choose a regular value in the target disk. Its unique preimage
in this component is fixed by every monodromy generator around the
singular values: all generator loops can be taken inside that disk.
Those loops generate the fundamental group of the plane minus the
finite singular set. The whole regular covering is connected, so its
monodromy is transitive. A singleton invariant fiber would force
total degree one, a contradiction. In particular the target disk of
a degree-one closed lift cannot contain all of P.

These facts hold for every iterate f^k as well. Its singular values
lie in P, it has infinite degree, and it has the same no-poles
orientation property. Iteration here is topological; only its covering
outside P and local positive degrees are needed.

For curve classes alpha,beta, write i(alpha,beta) for geometric
intersection number. If alpha',beta' are specified degree-one lift
classes, then

    i(alpha',beta') <= i(alpha,beta).                   (C1)

To see this, choose target representatives in minimal position and
lift them to the specified components. Each intersection point of
the first target curve with the second has only one lift on the
selected first component. At most that point also lies on the
selected second component. Their actual number of intersections
is therefore at most i(alpha,beta), and geometric intersection is
at most their actual intersection count.

2. The bounded hull of an intersecting pair.

For distinct intersecting curve classes alpha,beta, take transverse
minimal representatives. A small connected regular neighborhood of
their union is a compact planar surface with boundary. Fill its
bounded complementary disks, including those containing marked
points, and let H(alpha,beta) be the isotopy class of its outer
boundary. This boundary may initially be peripheral, but it always
encloses the bounded disks of both original curves.

The class H(alpha,beta) is well defined. For TWO nonisotopic curves
in minimal position, simultaneous isotopy of their representatives
follows from FMarg.pdf, physical p. 78 (printed p. 61), Lemma 2.9,
with the three conditions stated on physical p. 76, Proposition 2.8.
The condition concerning triples is vacuous for a pair. Both page
images were inspected, including Figures 2.8 and 2.9. The warning
about triples on physical pp. 77-78 is important: we use only pairs,
not a purported canonical graph for an arbitrary curve collection.
An isotopy fixing infinity preserves the distinguished outer boundary.

Suppose alpha and beta each enclose k finite markings. Then

    H(alpha,beta) encloses at least k+1 markings.        (C2)

If their bounded marked sets differ, their union already has at
least k+1 elements. If the two marked sets are equal to S and the
hull enclosed no additional marking, each curve would be nested
inside the hull boundary with no marked point in the intervening
annulus. Both would be isotopic to the hull boundary, contrary to
their positive geometric intersection number. This proves (C2).

3. Equality of intersection counts lifts the hull with degree one.

Suppose alpha',beta' are degree-one lifts and

    i(alpha',beta') = i(alpha,beta) > 0.                (C3)

Choose target representatives as in (C1). Equality forces every
target intersection to be the common image of an intersection of
the two selected lifts, with no extra intersections. The covering
therefore maps the union of the two selected lift curves
homeomorphically onto the target union. Since the graph is compact
and contains no critical point, this homeomorphism extends to a
homeomorphism between sufficiently small regular neighborhoods of
the two graphs.

The outer boundary of the source neighborhood must map to the outer
boundary of the target neighborhood. If it mapped instead to an
inner boundary, orienting both neighborhoods by the plane would
make the positively oriented source outer boundary trace that target
inner boundary clockwise. A point in its bounded complementary disk
would then have winding number -1. This is impossible for an
orientation-preserving topological entire map with no poles: all
local degrees in the bounded source disk are nonnegative. Thus the
outer boundary maps to the target outer boundary with degree +1.

Applying the disk-lift fact gives a homeomorphism between the bounded
hull disks. In isotopy classes,

    H(alpha',beta') is a degree-one lift of H(alpha,beta). (C4)

Neither hull in (C4) can enclose all of P: the target would then
contain all singular values, contrary to section 1, and injectivity
maps the source marked set into the target marked set. The hulls
contain at least two markings and omit at least one finite marking,
so they are essential. This also explains the necessity of the
no-poles hypothesis in the argument.

4. A periodic univalent curve yields a disjoint Levy cycle.

Suppose a finite cyclic list gamma_0,...,gamma_{m-1} has a specified
degree-one lift gamma_{j+1} of gamma_j, with indices modulo m.
Repeated classes are allowed and disjointness is not assumed.
The bounded marked sets have the same cardinality k: their
cardinalities cannot increase under degree-one pullback, and the
inequalities close around a cycle.

If all the distinct classes in the list are pairwise disjoint, the
finite directed graph of its degree-one arrows contains a simple
directed cycle. Its distinct classes form a Levy cycle. By the
stable-hull argument in levy_reduction.md this gives a Thurston
obstruction.

Otherwise choose an offset s for which gamma_j and gamma_{j+s}
intersect for some j. Applying (C1) repeatedly around the cyclic
list shows that all these intersection numbers are equal and
positive. Define

    beta_j=H(gamma_j,gamma_{j+s}).

Equations (C3)-(C4) give a new cyclic list of essential degree-one
pullbacks beta_j. By (C2), its bounded marked sets have cardinality
at least k+1; again their cardinalities are equal around the cycle.
Repeat this operation whenever the new list has an intersecting pair.
The common cardinality increases strictly each time and can never
exceed N-1. The process therefore terminates with a pairwise
disjoint list, which gives a Levy cycle as above. This proves (i).

In particular, if an iterate f^p has a Levy cycle, then f has one:
expand one period into its intermediate closed degree-one lifts
under f and apply (i). Thus Levy-freeness passes to every iterate.

5. An infinite univalent chain yields a periodic one after hull growth.

Suppose gamma_0,gamma_1,... is an infinite degree-one pullback chain.
If S_n is the bounded marked set of gamma_n, then
f(S_{n+1}) is a subset of S_n and |S_{n+1}|<=|S_n|. After discarding
a finite initial part, these cardinalities equal a fixed k>=2 and
f(S_{n+1})=S_n.

Every point of these sets has arbitrarily long prehistories inside
the finite functional graph f:P->P. It is therefore periodic. On
the periodic part of P, f is a permutation. Passing to a subsequence
whose step is the order of that permutation, and replacing f by
the corresponding iterate F, gives an infinite chain eta_n with
one constant bounded marked set S, |S|=k.

By (C1), the nonnegative integers i(eta_n,eta_{n+1}) are nonincreasing.
Discard another finite initial part so that they are constant.
If the constant is zero, consecutive curves are disjoint and enclose
the same nonempty marked set. They are nested with no marked point
between them and are isotopic. Thus there is a degree-one periodic
curve for F, and (i) gives a Levy cycle for the original f.

If the constant is positive, put beta_n=H(eta_n,eta_{n+1}).
By (C4), beta_{n+1} is a degree-one lift of beta_n under F. This is
another infinite essential chain, and every bounded marked set now
has at least k+1 elements. Apply the preceding procedure to this
new chain: stabilize cardinality, pass to an iterate to fix the
marked set, and stabilize the consecutive intersection number.

Every time a periodic curve is not produced, the stabilized
cardinality increases by at least one. Since it is at most N-1,
after finitely many repetitions a periodic degree-one curve must
be produced. Part (i) turns it into a Levy cycle for f. This proves (ii).

6. Degrees on essential pullback paths tend to infinity.

First note that an essential closed lift cannot have a peripheral
closed curve as an intermediate image. A target disk containing
no marked point has unbranched disk preimages with no source marking.
A target disk containing one marked point has at most one marked
preimage in a finite proper disk component: after deleting the
preimages of that point, it covers a once-punctured disk, so a
connected finite cover is itself a once-punctured disk. A bounded
target disk containing all finite markings has no finite-degree
component, by the monodromy argument of section 1 (with the whole
finite fiber in place of the singleton). These exhaust peripheral
curves on the marked sphere. Thus every intermediate image of an
essential closed iterated lift remains essential.

For a fixed initial gamma, its essential closed pullback paths form
a finitely branching tree. Finiteness at each vertex follows from
the disjoint bounded-disk argument in levy_reduction.md. If there
were paths of arbitrarily large length with degree product at most B,
their prefixes would form an infinite finitely branching tree. Choose
successively a child with arbitrarily deep descendants to obtain an
infinite path with bounded degree product. Its positive integer
degrees would eventually all equal 1. Part (ii) then supplies a Levy
cycle. This proves (iii) by contraposition.

The reduction excludes the proposed infinite-univalent-ray
counterexample and shows that Levy-freeness persists under iteration.
It still does not control annuli formed by filling infinitely many
unmarked preimages, nor does it prove a uniform bound over the
changing starting curves of a degenerating pullback orbit.
