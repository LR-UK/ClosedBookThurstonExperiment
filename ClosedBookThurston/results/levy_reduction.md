This is a further independent deduction under exactly the conventions of
derivation.md. It proves a combinatorial reduction and a spectral gap. It does
not prove that the pullback has a fixed point.

Write P=P_f, N=|P|, and A=P union {infinity}. Assume N>=3; the case N=2 is
already settled in derivation.md. A multicurve has at most N-2 members. For a
Jordan curve gamma in the plane, D(gamma) denotes its bounded complementary
disk. All isotopies fix A. The matrix convention remains: row = lifted class,
column = target class. No stability assumption is needed to define this
restricted matrix for a finite multicurve.

**Disk-lift lemma.** If delta is a closed component of f^{-1}(gamma), then
f maps D(delta) properly onto D(gamma), with degree equal to the positive
covering degree on the boundary. Distinct closed lifts of the same gamma
have disjoint bounded disks.

Proof. Use the assumed parabolic factorization f=h composed with u, where h
is entire and u is an orientation-preserving plane homeomorphism. Work in h
coordinates and choose a smooth gamma avoiding all singular values. Its
compact lifts are smooth Jordan curves. The argument principle counts zero
preimages in D(delta) for a point outside the closed target disk, and d>0
preimages, with multiplicity, for a point inside. Thus the image of the open
source disk is precisely the open target disk; its boundary maps to the
target boundary. Compactness of the closed source disk gives properness.
Nested distinct lifts of the same curve would contradict the assertion that
the interior maps into the open target disk. Transport these facts by u.

In particular, there is at most one closed lift in each essential isotopy
class of a fixed target curve. Indeed, two distinct such lifts would have
disjoint interiors, while each would have to enclose the same nonempty
subset of P. Consequently every nonzero entry of M_Gamma is a single
reciprocal 1/d, rather than a sum of several reciprocals.

**Nesting constraints.** For a multicurve Gamma={gamma_i}, put
S_i=P intersect D(gamma_i). The sets S_i are nonempty, pairwise different,
and laminar: two are either disjoint or one strictly contains the other.
These statements use disjointness of the representatives. We do NOT assert
that an arbitrary curve class is determined by its subset of punctures.

Make a directed graph with an arrow i -> j when M_ij>0. This arrow points
from the class of a preimage to the target, the reverse of a common matrix
graph convention; reversing all arrows does not change strong components.

(L1) If S_i is a proper subset of S_k and arrows i -> j and k -> l occur,
then S_j is a proper subset of S_l.

(L2) If arrows i -> j and i -> l occur with j different from l, then S_j
and S_l are strictly nested.

For (L1), choose the actual two lifted curves. They are disjoint because
their target curves are disjoint or identical, and their enclosed marked
sets force their bounded disks to be nested in the indicated order. The
disk-lift lemma maps these disks onto D(gamma_j) and D(gamma_l). Equality
of the target curves is impossible by the non-nesting statement for lifts
of one curve. Thus the target disks are strictly nested. Their marked sets
are strictly nested too: two distinct disjoint curves in Gamma with the
same enclosed marked set would cobound an annulus with no markings and
would be isotopic. For (L2), the actual lifted curves enclose the same
nonempty marked set, so their disks must be nested. Apply the same disk
mapping argument. Notice that all nesting arguments involve actual lifts
of the whole disjoint target multicurve, not arbitrary representatives
after unrelated isotopies.

**Strong-component lemma.** Every strong component containing an arrow on
a directed cycle is a single directed cycle; its internal edge weights
are reciprocals of positive integers.

Proof. Let C be such a strong component, and let I be its innermost members:
j belongs to I when no S_k with k in C is properly contained in S_j. Every
j in I has a predecessor i in C. If i were not innermost, choose k in C
with S_k properly contained in S_i and choose an outgoing arrow k -> l
within C. Such an arrow exists by strong connectivity, including the case
of a one-vertex component with a loop. By (L1), S_l would be properly
contained in S_j, a contradiction. Thus every arrow from C into I starts
in I. Strong connectivity now implies C=I: otherwise a path from C minus I
to I would have a first arrow entering I, contradicting the last sentence.

The disks of distinct members of C=I are disjoint. By (L2), a vertex of C
has at most one outgoing arrow within C. Strong connectivity supplies at
least one such arrow at every vertex and hence makes C a directed cycle.
The disk-lift lemma supplies the asserted weights. Components consisting
of one vertex without a self-loop contribute the zero eigenvalue only.

For a cycle C of length ell with degrees d_1,...,d_ell, its matrix block B_C
satisfies

    B_C^ell = (1/(d_1 ... d_ell)) I,                     (L3)
    det(t I-B_C) = t^ell-1/(d_1 ... d_ell),              (L4)
    rho(B_C) = (d_1 ... d_ell)^(-1/ell).                 (L5)

Permuting strong components puts M_Gamma in block triangular form. Hence
its spectral radius is the maximum of (L5) over its directed cycles, or
zero if there are none. In particular rho(M_Gamma)<=1 for every multicurve
in this pole-free setting. It equals 1 precisely when some cycle has all
d_i=1. The curves of such a cycle form a Levy cycle, and their bounded disks
are pairwise disjoint. Each selected lifted disk maps homeomorphically to
the next disk, so this is a degenerate Levy cycle as well.

**Compatibility with stable-obstruction conventions.** A Levy cycle need
not itself include every essential lift. Nevertheless it is contained in
a finite stable multicurve. To see this, let L(Gamma) be the collection of
essential isotopy classes among the closed lifts, with duplicate classes
discarded. It is finite by the disk-lift bound in derivation.md and is a
multicurve. Pullback of isotopy is well-defined relative to A, since the
target avoids S_f and f(P) is contained in P; see MPR.pdf, physical p. 12,
Proposition 2.13. It preserves inclusion of collections of curve classes.
For a Levy cycle Gamma_0 we have Gamma_0 subset L(Gamma_0). Induction gives

    Gamma_0 subset Gamma_1 subset Gamma_2 subset ...,
    Gamma_{n+1}=L(Gamma_n).

Every term is a multicurve, so has at most N-2 members. This increasing
sequence must become constant. The constant multicurve is stable and
contains the original degree-one cycle, so its spectral radius is 1 by
(L5). It is an obstruction in the adopted definition.

We have proved under the hypotheses in task.md that

    no stable Thurston obstruction <=> no Levy cycle.   (L6)

Moreover, if these equivalent conditions hold, every directed cycle has
degree product at least 2. Since ell<=|Gamma|<=N-2, (L5) implies the uniform
bound, including for multicurves which are not stable,

    rho(M_Gamma) <= 2^(-1/(N-2)) < 1.                   (L7)

The empty-multicurve case has no nonzero eigenvalues and may be assigned
spectral radius zero. All quantities above are dimensionless. The sign in
the exponent is negative; the reciprocal product in (L3)-(L5) is essential.

There is also uniform control of powers of each individual matrix, without
a bound on the topological degree of f. Put R=N-2. For a fixed start
vertex, a length-m directed walk crosses between strong components at
most R-1 times. Once those crossing times and the new vertices are
specified, its other steps are forced, since internal cyclic arrows are
unique. Thus the number of such walks is at most

    sum_{t=0}^{R-1} binom(m,t) R^t.

Along any one walk, remove its at most R-1 crossing edges and then remove
the incomplete traversal of each visited cycle. The total lengths of the
visited cycles are at most R, so the latter removal deletes at most R-1
additional edges. There remain complete cycles accounting for at least
m-2R+2 edges. Each complete cycle has length at most R and weight at most
1/2. All other edge weights are at most 1. Consequently the weight of
each walk is at most 4*2^(-m/R), including when this bound exceeds 1.
The row-sum norm therefore satisfies

    ||M_Gamma^m||_infinity
      <= 4*2^(-m/R) sum_{t=0}^{R-1} binom(m,t) R^t.       (L8)

The right side tends to zero. In particular an m depending only on N
makes this norm at most 1/2 for every unobstructed multicurve matrix.
This is a statement about powers of one fixed matrix. It does NOT bound
arbitrary products of different matrices; interchanging these statements
would introduce a new gap.

For example, the matrices [[0,1],[0,0]] and [[0,0],[1,0]] each have square
zero, whereas their product is [[1,0],[0,0]], an idempotent of spectral
radius one. This is only an algebraic warning about changing matrices;
it is not asserted to describe a pullback orbit of a counterexample.

**Source comparison.** Sh.pdf, physical p. 32, Proposition 1.1.16, states
that any multicurve obstruction for a quasiregular map of the plane without
poles contains a Levy cycle. The proof above works directly with the
topologically entire/parabolic hypothesis and does not require that f in
the original plane coordinates be quasiregular. Hub.pdf, physical pp. 79-81,
Theorem 10.3.7, proves the polynomial case by an innermost-curve argument.
The geometry in Figure 10.3.4 (physical p. 80) was inspected, including the
marked points inside the nested disks and the two proposed image curves.
The weighted cycle matrix in equation (10.3.7) and the characteristic
polynomial in equation (10.3.8), both on physical p. 81, agree with (L3)-(L5).
Those page images were checked for degree indices, reciprocal weights,
and the minus sign in the characteristic polynomial. The strong-component
formulation and explicit uniform bound (L7) are derived here.

**Remaining issue.** The gap (L7) is a gap for finite multicurve matrices.
It does not by itself give a contraction bound for the Teichmuller
derivative, an upper bound for all annular moduli along an orbit, or a
bounded pullback orbit. Deriving one of these analytic conclusions without
additional assumptions remains necessary to prove sufficiency. In
particular, this deduction improves the combinatorial control but is not
a proof of (D12) in derivation.md.
