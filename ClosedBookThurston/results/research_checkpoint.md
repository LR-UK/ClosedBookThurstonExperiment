Final mathematical status: the objective in task.md has been achieved.
The complete assembled proof is results/transcendental_thurston_proof.md;
the dependency and source audit is results/proof_audit.md.

The last gap was the eigenvalue lower bound. The record-predecessor
construction in Lemma 5 gives a forward-invariant Lipschitz function
within bounded distance of one Busemann face. Its metric infimum
operator forces spectral radius at least one. Lemma 11 excludes this
for an unobstructed entire map by balancing the component areas of
a Perron boundary point and applying the marked finite-area comparison.
This yields a fixed point and the required entire realization.

The two new half-plane tests pass, giving 88 passing auxiliary tests
in the cumulative record. The new proof is analytic, not a numerical
certification. The falsely alleged missing squares in Wal.pdf p. 31,
Lemma 8.2, were corrected after reinspection.

The material below is the chronological research checkpoint. Its
earlier unresolved status statements are historical and superseded
by the assembled proof and final audit.

The necessary direction and the no-poles obstruction-to-Levy reduction
are in derivation.md and levy_reduction.md. The latter includes a uniform
spectral gap and a uniform bound for powers of each fixed multicurve
matrix. Arbitrary mixed products are not controlled by that argument.

The independent compact-target contraction proof has now been audited.
Its source may degenerate, but its target must remain in a compact set
of marked configurations. See uniform_target_contraction.md, especially
section 6, together with analytic_derivation.md. The latter also proves
that infinitely many returns of a pullback orbit to a compact moduli set
give a fixed point. Consequently a fixed-point-free orbit must eventually
leave every compact moduli set. This still does not extract an obstruction.

For exactly three finite postsingular points,
four_marked_points_reduction.md proves that an escaping orbit has one
canonical stable short curve. The new four_marked_energy_proof.md
excludes multiplier 0 and 1/d with d>=2, completing this special case
using the compact-configuration contraction lemma. It bypasses the
historical annular-efficiency statement (F4), which is still unproved.
The new proof uses a branched-double-cover torus, compactly supported
closed real one-forms, and an elementary Schwarz-Pick boundary
inequality. Finite cylinders contribute 2H/d to the comparison energy;
infinite strips contribute O(sqrt(H)) after widening their forms and
including the energy of exact extensions into fixed cap collars.
The periods, compact primitive, cap cost, and factor two are explicit.
The constants depend on a fixed curve and fixed caps, so the argument
does not yet prove estimate (U) for an arbitrary orbit.

The same construction has now been extended to any FIXED stable
multicurve in fixed_multicurve_energy.md. Choose four markings for each
dual-tree edge so that only that edge remains essential after forgetting
the other markings. The resulting torus comparison gives
mu_source(Gamma)<=M_Gamma H+O(sqrt(max H)), while
H_i<=mu_target(gamma_i)<=H_i+O(1), for fixed complementary surfaces and
fixed twists. This is a proved directional estimate. Its constants
are not proved uniform over changing curves or changing complementary
markings, and stability is an actual hypothesis. Arbitrary twists are
now handled in twisted_multicurve_energy.md using the torus quantity
B_i=|tau_i|^2/Im(tau_i). For T_i=H_i+k_i^2/H_i and h=min H_i, the
source bound becomes B_source<=M B_target+O(1+sqrt(max B)+max B/h).
The last error term is necessary for very large twists. It follows
that escape with one fixed stable pinching multicurve and compact
complementary marked structures forces an obstruction, even with
unbounded twists. Section 5 shows stability follows automatically
for an orbit of this form: an essential closed lift becomes short,
so it cannot cross the pinching curves or lie essentially within a
compact complementary structure. The latter exclusion follows by
testing extremal length on a fixed intersecting annulus. This still
does not discharge (U).

The further extension directional_all_curves.md removes stability
for a fixed cylinder-stretching family. Let Delta be all essential
closed-lift classes of its target multicurve Gamma. It gives the
usual reciprocal-degree upper bound for Delta and a COMMON O(sqrt(H))
bound for every source curve outside Delta. Curves disjoint from
Delta are detected by one of finitely many four-marked torus covers
on which all Delta become peripheral; two fixed cohomology classes
detect every primitive slope. Curves intersecting Delta have a
uniform modulus bound from an intersecting flat cylinder. Thus the
source curve in this result may vary with H; the target multicurve
and its complementary data remain fixed. Combining this with the
pointwise iterated-lift degree growth gives
lim_n limsup_t V(sigma^n(Y_t))/V(Y_t)=0 on each fixed rational
cylinder ray, where V is the largest annular modulus. Interchanging
these limits or allowing the target multicurve to vary remains
unjustified.

A further exact diagnostic model is in slit_annulus_model.md. On a
SLIT annulus, G(z)=exp(i*kappa*Log z) has m inverse branches almost
everywhere when kappa*L=2*pi*m. Unit-norm thin differentials push
forward with no mass loss, and their coefficient ratio has a negative
sign. With m=kappa^2, source and target annular heights both equal
kappa, while the inverse scale tends to zero. The model has nontrivial
monodromy exp(-2*pi*kappa), is not a covering of the full target annulus,
and cannot extend to an entire map. It is NOT a counterexample to the
task or to (F4) for actual entire maps. It makes explicit why local
phase, comparable heights, and mass conservation do not by themselves
settle the remaining global covering argument. A spiral-slit variant
now also gives comparable heights and a coefficient phase tending to
positive 1: take c=n^2+i*n, m=n^4+n^2, and slit slope n. The two heights
equal n and the slit winds n^2 times, but monodromy remains nontrivial.
Thus an asymptotically positive phase alone does not fix the local
argument. Three tests pass for these models.

There is also a new completed topological reduction in
univalent_chain_reduction.md. ANY infinite essential degree-one
pullback chain forces a Levy cycle, even when its curve classes
intersect. For a pair whose intersection count is preserved under
degree-one lifting, the bounded hull's outer boundary also lifts
with degree one; no poles rules out an outer-to-inner boundary map.
Minimal-position pair uniqueness is supplied by FMarg.pdf physical
p. 78, Lemma 2.9 (conditions on p. 76). Taking pair hulls increases
the number of enclosed markings. This first converts a periodic
univalent curve into a disjoint Levy cycle, and then converts an
infinite chain into a periodic one after finitely many cardinality
increases. Thus Levy-freeness passes to iterates, and for each fixed
initial curve the minimum degree of essential n-fold closed lifts
tends to infinity. The convergence is NOT proved uniform over curves.
infinite_univalent_chains.md retains the direct hyperbolic-length
proof of necessity, but its proposed counterexample route is now
excluded. This still does not control annuli created by filling
infinitely many unmarked preimages.

Two new independent calculations clarify the degenerating case:

- degenerating_exponential_family.md constructs realized exponential
  maps with a three-point finite postsingular set and arbitrarily deep
  annuli having no closed lifts. The derivative norm at their fixed
  points tends to zero. For one fixed member, a ray pinching an input
  curve creates a different output node with logarithmic growth. Thus
  neither a universal additive annulus bound nor the naive finite-degree
  boundary-stratum rule can be used.
  A further fixed-map path, (E9)-(E10), keeps the target configuration
  exactly {0,1/2,1,infinity} at integer times while its marking twists
  around 0. Its source configuration degenerates, with annular modulus
  log(n)/(2*pi)+O(1). Thus NO height-only bound in terms of target
  moduli alone can hold globally even for a fixed map. The displacement
  tends to infinity, so this does not refute the orbit-restricted (U).
- polynomial_equality_limits.md proves that an exactly norm-preserving
  polynomial pushforward obeys m(q)-2>=d*(m(p)-2), where m counts finite
  poles. This bounds branching along chains of integrable polynomial
  limits. Chebyshev examples show sharpness. Annular infinite-mass
  limits have m=2 and evade this bound.

The current technical issue is the shrinking-inverse-branch alternative
for a thin source and a thin target. With a compact target, a finite flat
distance to target infinity produced a contradiction. For dw^2/w^2 the
primitive is logarithmic, so local exponential limits are permitted.
One must use global mass transfer, comparable moduli, and the fixed
topological covering to obtain a closed lift or a definite loss of norm.
Neither the local phase identity nor stability of a short multicurve
alone proves this.

There is now also a conditional reduction for ALL numbers of markings
in sublinear_modulus_reduction.md. Its unproved estimate (U) bounds each
new inverse hyperbolic length by the contributions from short target
curves plus r(H), with r(H)=o(H). Assuming (U), the full sufficiency
direction follows: at a first record height C, take the curve classes
whose final heights exceed sqrt(C), retain this same multicurve for
m(N) preceding steps, and bound all omitted terms by O(sqrt(C)). The
uniform fixed-matrix power bound gives the contradiction. This resolves
the changing-curve issue conditional on (U); it does not prove (U).
The weaker statement only along one fixed orbit is enough, and no
uniform estimate over varying topological maps is required.

The cylinder-stretching idea now works for a fixed curve in the
four-marked case by the closed-form argument just described. An
alternative attempt using the infinite-area differential f^*q remains
unjustified. Wal.pdf, physical p. 1, Theorem 1.1 explicitly assumes an
initial unit-area differential on a finite-type surface. The page and
formula were checked visually; for an infinite-degree map and nonzero
integrable q, integral|f^*q|=infinity. No infinite-area analogue has been
established. The successful special-case proof does not invoke one.

All new source pages were searched as local text and then inspected as
PNGs. Sel.pdf, physical pp. 13 and 17-19, identifies the finite-degree
stratum construction, finite-puncture estimate, and finite intermediate
moduli cover. HSS.pdf, physical p. 37, Corollary A.2(b), and
SY-Canonical.pdf, physical p. 6, supply the checked short-curve and
length-distortion constants. The evidence log records typographical
inconsistencies without using those lines.

The new critical_cosine_efficiency.md supplies an explicit local
model related to DS.pdf physical pp. 12-13, Example 4.8 and Figure 5.
The differential epsilon^2 dz^2/[(z^2-epsilon^2)(z^2-4epsilon^2)]
has its mass near the critical point 0 and cosine push-forward norm
ratio tending to one. After scaling, the exact limit is z^2 with
Q=1/[(z^2-1)(z^2-4)] and P=1/[2w(w-1)(w-4)], F^*P=2Q.
A six-pole, two-zero modification adds poles at 1 and infinity with
only O(epsilon) L1 change. The proof controls every other cosine
inverse branch by the source tail; local Taylor approximation alone
is not used to infer norm convergence. It also gives a general local
branching version and stability for relative o(epsilon) pole changes.
No dynamical occurrence along a pullback orbit is claimed. This
confirms that critical-point concentration alone does not imply
definite norm loss, and is consistent with the finite-pole degree bound.
An odd-numerator model with the SAME four symmetric finite pole
locations instead pushes forward to zero exactly. Symmetry of pole
locations alone is therefore insufficient; the coefficient and zeros
matter. A direct sufficient criterion is concentration near 0 together
with L1 convergence to even symmetry under z->-z.

The finite-pole inequality bounds degree products only AFTER a chain
of integrable polynomial limits has been obtained. No coherent chain
of such pieces along the full pullback orbit has been extracted here.
In particular, the new critical-point example must not be used to
declare the general degeneration analysis complete. Thin cylinder
models have double poles and infinite mass; the finite-pole budget
does not control them. The remaining gap is still global control of
one orbit's changing degenerations, or a valid replacement for (U).

The argument in fat_component_budget.md has now been audited and
extended explicitly beyond the compact-target hypothesis. In a fat
target chart, other markings may collide at finite nodes or escape
to infinity. Positive thin-to-fat mass transfer is excluded by the
same finite-flat-distance end argument; positive fat-to-fat transfer
has a polynomial limit. Only a positive source mass portion is needed
for good-point selection, since the bad centers have mass tending
to zero. Inverse lifts are defined on compact disks of the fixed
universal cover of C minus the finite limiting marking positions,
so no unproved convergence of varying universal covers is invoked.
The finite-piece mass accounting and compatibility with the finite
marked-point cluster tree are written out.

On that tree the sum of finite-pole capacities m_v-2 is at most
R=N-2. Efficient polynomial transfer makes this integer budget
nondecreasing along pullback. An R*(R+1)-step window with positive
initial fat mass has R+1 consecutive affine steps. Root cases are
excluded by the all-singular-values monodromy argument or injectivity
on all N marked points. The remaining proper cluster boundaries
are simultaneously short actual degree-one lifts, forcing a Levy
cycle. Thus in the absence of obstructions, the EARLIEST differential
in a sufficiently long norm-efficient window has only thin mass.
This does not exclude norm-efficient purely thin windows, prove (U),
or finish the general theorem.

There are 48 passing auxiliary tests: the prior 30, one additional
fixed-target twist test in test_degenerating_exponential_family.py, six in
test_cylinder_energy.py, three in test_slit_annulus_model.py, two in
test_four_mark_detectors.py, three in test_critical_cosine_efficiency.py,
and three in test_critical_thin_efficiency.py,
with their corresponding JSON outputs.
They check exact periods and compact primitives, torus/cylinder factors,
the O(sqrt(H)) energy including both collars, and the Schwarz-Pick
rearrangement. The two latest checks verify sheared-cylinder transverse
periods and energy, and demonstrate why the arbitrary-twist comparison
requires the T/H error term. The detector tests check 9,189 edges in
3,018 disjoint multicurve models and 20,480 torus slope/energy cases.
The cosine checks verify the exact inverse-branch sum with a tail
bound, the degree-two identity, and the scaled limit with its signs.
They also check exact cancellation for the odd-numerator example.
They do not formally verify the geometric proofs.
No external source, network, download, escalation, or delegated agent
was used. No relied-on content remains unreadable. The outstanding
uncertainty is mathematical.

Two further reductions and diagnostics have been saved. The file
annular_surplus_certificate.md makes the missing estimate quantitative:
if an unobstructed orbit has unbounded annular height, then at infinitely
many steps an essential source curve exceeds the closed-lift prediction
by at least H_j/(4K), where K=sum_{s=0}^{m-1}R^s and ||M^m||<=1/2.
The witness curve is short in BOTH structures, and comes from a common
multicurve in a fixed-length first-record window. This is a consequence
of existing matrix control, not a proof that such witnesses are impossible.

critical_thin_efficiency.md constructs an ACTUAL entire diagnostic:
g(z)=pi*cos(z), c=-pi, and four-pole rational differentials with poles
c+/-r_n,c+/-R_n, where R_n->0 and log(R_n/r_n)->infinity. A directly
constructed local conjugacy h satisfies h(g(c+u)-c)=h(u)^2. Comparing
the differential with h^*(dv^2/v^2) on a long annulus costs O(1) L1
mass before normalization. That annular model preserves all mass
under EVERY iterate, while its degree grows as 2^m. Thus
inf_{m>=0}||(g^m)_*q_n||->1. This is thin concentration and escapes
the integrable fat pole budget. The four poles are NOT in P_g={-pi,pi}
and have infinite forward orbits; the example cannot be turned into
finite marking data by adding finitely many orbit points. It is not a
counterexample to task.md or to DS's strictly preperiodic statement.
It rules out an overly general nondynamical critical-mass-loss shortcut.
The three checks verify both parity cases of the monomial pushforward,
the annular L1 comparison numerically, and the local conjugacy product.

Additional source scope checks: Thurston-Positive.pdf physical pp. 4-5,
Figures 1-2 and Theorem 1.14, were inspected; no extension of its finite
graph setup to an infinite cover has been obtained. Bishop-QC.pdf
physical p. 134 (printed 129), Theorem 1.1, only gives a B-class entire
function with BOUNDED singular set. It does not assert a FINITE singular
set. The provided physical pp. 160 and 162 contain chapter headings
for folding and Speiser examples, without a theorem on those pages.
These images were inspected. No Speiser extension or counterexample
construction is being inferred from that B-class theorem.

The current alternative route is recorded separately in
compact_core_energy_route.md. A regular four-sheeted cover branched
with index two at every sphere marking exists for r>=5: assign the
nonzero (Z/2)^2 monodromies (a,a,a,b,a+b) for r=5, or
(a,a,b,b,a+b,a+b) for r=6, then append pairs (a,a). Its genus is r-3.
It permits comparison maps constant near the filled points over
infinity. But f need not lift between these covers; a fiber product
repairs the diagram at the cost of extra branching and loss of the
embedding property. Nor can infinite excursions in a graph simply be
discarded because a comparison map is constant outside a finite core.
Quadratic congestion energy depends on those excursions.

recurrent_graph_cutoffs.md adds a proved scalar lemma relevant to that
route. Reinke-Thesis.pdf physical p. 61, Lemma 4.2.14, gives recurrence
of the fixed Speiser monodromy graph; p. 45, section 3.3.1, characterizes
recurrence by finite-support approximation to 1 in Dirichlet energy.
The PNGs of both pages were inspected. On a FIXED recurrent graph,
one may choose a finite-support u=1 on a chosen finite core with
D_a(u)<epsilon. The same u has D_b(u)<A*epsilon simultaneously for
all conductances b_e<=A*a_e. This uniform scalar cutoff does not yet
control changing curve markings or preserve lifted-curve homotopy.
No graph-based proof of the realization implication has been obtained.

The cutoff file also proves uniform approximation of scalar boundary
energies: for fixed finite B, boundary values in [-1,1], and ALL weights
0<=b_e<=a_e, the infimum energy over finitely supported extensions in
one sufficiently large finite set differs from the unrestricted infimum
by less than any chosen eta, uniformly. Multiplication by a low-energy
cutoff gives the explicit error
delta*C_B+(1+1/delta)*epsilon. This makes the finite-boundary response
continuous in the product topology of bounded edge weights, even at
zero weights. It does not preserve nonabelian homotopy constraints,
so it still does not establish the graph-energy realization route.

tree_valued_cutoffs.md extends the finite-boundary approximation to
maps into a metric tree with boundary values in a fixed ball. Radial
contraction by the scalar cutoff gives the error
delta*C_B+(1+1/delta)*D^2*epsilon. This preserves relative homotopy
after lifting an outside graph component ONLY when its induced
fundamental-group map is trivial and its lifted boundary values are
fixed and bounded. It is not an equivariant cutoff for a general
nontrivial group action. These restrictions remain open issues in
the proposed global energy argument.

The energy source audit was extended to Thurston-Positive.pdf physical
p. 31, Question 7.21 and the final explanatory paragraph (PNG checked).
For p=2 its no-obstruction/energy equivalence is obtained by combining
the rational characterization and positive criterion, rather than by
a stand-alone direct graph argument. Its graph energy is also >=1
if P has an unbranched cycle. The original task permits such cycles.
These restrictions prevent treating the new cutoff lemmas as the
missing implication of an already available general energy theorem.

thin_geodesic_rigidity.md adds an independent fixed-ray lemma. On a
unit-area translation surface evolving by diag(e^t,e^-t), if the area
covered by flat cylinders of modulus >=one fixed M>1 tends to one,
then the contracted-direction foliation is completely periodic.
Intersecting cylinder moduli have product <=1/i^2. A nonvertical
cylinder of positive area eventually drops to modulus one, at which
time no M-long cylinder can cover any of its area. A uniform bound on
the number of disjoint cylinders yields the contradiction if positive
area remains outside vertical cylinders. The result passes to simple-
pole quadratic differentials through their orienting double cover.

This does NOT yet apply to the pullback orbit. A bounded-displacement
efficient-window result has not been transferred to all points of a
single geodesic ray. A pointwise invariant horofunction inequality is
also not available without additional hypotheses. The subsequent
model-to-cylinder upgrade is described below; the dynamical and
duality bridges remain missing, so the new lemma does not extract
a general obstruction.

The restricted-model-to-cylinder upgrade mentioned immediately above
has subsequently been proved in thin_models_to_cylinders.md. Delete
o(L_n)-width neighborhoods of the bounded number of zero/pole radii,
factor the rational coefficient on the remaining circular bands, and
use angular phase to discard nonzero exponents. The restricted L1 error
also discards bands whose constant coefficient differs from one.
On each surviving whole band, q=c_n(1+o(1)) dz^2/z^2 uniformly. Dividing
its square-root primitive by its mean period gives u+J(u), with J
periodic and uniformly o(1) one unit inside the band. Its annular image
contains a round subannulus of log width L_band-2-o(1), giving an actual
flat cylinder and recovering all thin mass. This completes that specific
upgrade; it does not prove the dynamical premise of the ray lemma.

An additional warning is explicit: efficient derivative norming
covectors can concentrate on only one thin component even while the
geodesic-defining differential has fat area elsewhere. Almost equality
in the norm pairing has not been shown to identify their component
masses uniformly in a degeneration. Thus fat_component_budget.md cannot
simply be applied to the ray differential. Together with the missing
bounded-displacement/shadowing or pointwise horofunction premises,
this prevents the new fixed-ray results from proving realization.

duality_degeneracy_example.md now makes the last warning explicit in
the actual finite-dimensional sphere cotangent spaces. Let F be a
unit integrable differential with poles 1,2,3,infinity and T_n the
unit thin four-pole differential at +/-e^(-2n),+/-e^(-n). Then
U_n=(F+T_n)/||F+T_n|| has fat mass 1/2, while
mu_n=overline{U_n}/|U_n| is its unit Teichmuller tangent and
Re integral(mu_n*T_n)->1. The pointwise defect is bounded by both
2|F| and 2|T_n|, proving the assertion by separating a small disk
about zero. T_n has only thin mass. Both covectors lie in Q(A_n) for
the same eight-point marking set. This rules out a uniform mass-
identification inference from almost norm equality; it is not a
constructed pullback derivative or a single-ray sequence.

peripheral_tree_core.md supplies a further fixed-graph statement.
The monodromy graph embeds properly in C\P and has a finite part
inside a disk containing P. On every outside component, inclusion
into C\P sends monodromy into a conjugate of the peripheral subgroup
at infinity. That subgroup fixes a vertex in the tree dual to any
essential curve (or weighted multicurve) represented inside the disk.
Thus the new common-fixed-point equivariant cutoff applies. The
infimum of this graph energy equals the infimum over maps constant
outside finite enlargements of the core, in the same equivariant
class. No branched-cover lift of f is needed for this statement.
Uniform bounds for freely optimizing boundary values, a uniform
conformal comparison, and an energy-to-Levy criterion are still absent.

marked_cosine_thin_windows.md now provides actual marked pullback
examples, unlike the earlier unmarked-pole critical-thin example.
The first has three finite postsingular points and pullback branch
F_m(x)=arcsin(sqrt(2*x/(1+x)))/(pi*m) on configurations {-x,x,1}.
For one fixed realized map, the stable curve has matrix [1/2],
one-step displacement tends to (log 2)/2 in the half-log convention,
and every fixed-iterate derivative norm tends to one at x->0.
All cotangent poles are actual postsingular markings.

Section 6 gives an example specifically in the family lambda*cos(z).
Choose B=2*pi*m and d*cot(d/2)^2=B, 0<d<pi/2, then lambda=B+d,
p=B-d. Both critical values +/-lambda map to the regular fixed
point p. In normalized markings {-1,1,s}, theta=arccos s,
the pullback sends s to (B-theta)/(B+theta). With epsilon=1-s,
its displacement tends to (log 2)/2 and all fixed-iterate norms
again tend to one. The full pushforward coefficient for
q_s=dz^2/[(z^2-1)*(z-s)] is sin(theta)/(2*theta).

This refutes DS.pdf Proposition 3.7 WITH THE MASS CONDITION DELETED,
not the proposition as stated. The example has critical preperiod 2
and period 1, no Levy cycle, and ||D sigma^3||->1 at bounded
displacement. Its actual marked thin mass concentrates around a
cosine critical point. Both examples move away from the pinching
boundary: leading height decreases by 1/2. They do not refute (U)
or the characterization. They show why eliminating all long thin
efficiency is too strong, even with finite postsingular poles and
strictly preperiodic critical points. Eight numerical example tests
and three tree-cutoff checks now bring the auxiliary total to 59.

The remaining free-boundary issue for the fixed tree-bundle problem
has subsequently been resolved in bounded_tree_competitors.md.
For n core vertices and a reference section p with edge displacements
<=L in the core and zero outside, sort radii d(w(v),p(v)). Whenever
a consecutive gap (including from zero) exceeds L, move all higher
core values inward by the excess. Two-center tree geometry decreases
every core edge distance. Outside, the radial function fixing [0,R],
collapsing [R,R+t] to R, and shifting larger radii inward by t is
equivariant and 1-Lipschitz. It matches the boundary modifications.
After at most n gap closures every core radius is <=n*L. Thus the
finite-support approximation is uniform over all weights b<=a and
all such tree actions with uniformly bounded reference displacements.

essential_tree_energy_normalization.md gives a fixed normalization
for essential multicurve actions. Infinity's peripheral element has
one fixed vertex and moves any x by exactly 2*d(x,o): it cannot fix
an edge since its abelianization differs from every essential edge
group's cyclic generator. Fixed finite graph loops representing that
element bound each boundary radius by C*sqrt(E_a). Fixed test paths
then bound the reference edge displacements L_alpha by C'*sqrt(E_a).
The reference section gives the reverse upper bound E_a<=A_K L_alpha^2.
Consequently, normalizing the fixed baseline energy to one bounds L
uniformly and yields E_b^S-E_b<=eta*E_a simultaneously for all essential
multicurve actions and b<=a. Finite-support energies are uniformly
Lipschitz in their finitely many edge weights, so normalized full
energies are equicontinuous in the product topology of [0,a]^E.

This resolves that graph normalization/boundary-control issue. It
does NOT compare these normalized conductances to arbitrary changing
conformal target structures, give a relative approximation to a
vanishing E_b, or identify its energy obstructions with Levy cycles.
Those are still missing. Three new edge-by-edge checks pass on 1,200
random line/tripod bundles, including nonelliptic core translations
and elliptic outside transports. The auxiliary total is now 62.

The normalization issue is sharper than a missing bound. The explicit
relative_tree_energy_counterexample.md fixes the essential tree for a
four-marked sphere curve. Core holonomies are infinity, a finite
peripheral a, and gamma=ab; the first two have adjacent unique fixed
vertices, and gamma fixes their joining edge. Attach a recurrent ray
with identity transports, and weight the first two loops t^2 and t.
Projection to that edge reduces the problem exactly to a scalar one.
The full energy is 4*t^2/(1+t), while fixing the tail after R steps
gives 4*t*(4*t^2+1/(R+1))/(4*t+4*t^2+1/(R+1)). For every fixed R
their ratio grows as 1/t, despite an additive difference at most
1/(R+1). Thus relative truncation fails under the abstract graph
hypotheses even for a fixed essential action and positive weights.
No conformal/entire realization of this graph model is claimed.
Three independent checks pass, including an actual finite-path
linear solve and exact Fraction arithmetic.

variational_displacement_reduction.md now bypasses the arbitrary
almost-norming-covector issue at selected near-minima of displacement.
With half-log distance, Delta(X)=d(X,sigma X), choose Z with
Delta(Z)<inf Delta+epsilon^2 and minimize Delta(X)+epsilon*d(X,Z).
Properness gives X_epsilon and the global slope inequality
Delta(Y)>=Delta(X_epsilon)-epsilon*d(Y,X_epsilon). Endpoint first
variation then gives ||D sigma^*(r)-q||_1<=epsilon, where q,r are
the ACTUAL initial and terminal unit differentials of the displacement
geodesic. The initial sign is minus; the terminal sign is plus.

The displacement lengths are bounded and converge to inf Delta.
The bounded affine Teichmuller stretch gives corresponding fat
components of q,r with equal pole capacities and masses. The pushed
terminal differential is L1-close to q, so the one-step fat-transfer
lemma has equal total source and target capacities. Its arrows are
therefore a bijection of affine limits. Root components are excluded
as before. The nonroot outer curves give a finite permutation by
actual degree-one lifts, hence a Levy cycle if any fat piece exists.
An unobstructed no-fixed-point example must consequently have all
mass of these actual displacement directions in long flat cylinders.
The endpoint cylinders have the same classes and individual areas.

This is stronger than all-thin efficient covectors in arbitrary
windows. It still does not identify these varying displacement
segments with one fixed ray, or show that their thin mass transfers
through closed annular lifts. The spiral-slit warning remains.
Two checks of the first-variation formula pass against independent
finite differences in the half-plane (450 affine-map cases), including
both inward and outward displacement directions. The total is 67
passing auxiliary tests. The main assertion remains unresolved.

radial_resolution_ray.md supplies complementary metric information.
For every radius R about a fixed O, Brouwer applied to P_R o sigma
gives, in the absence of a fixed point, X_R on the boundary with
sigma X_R farther along the SAME ray. Its displacement d_R lies
between delta=inf Delta and D=Delta(O). The image-ray length deficit
up to R is at most D-d_R. Compactness of the unit differentials at O
therefore gives one fixed ray r with integral_0^infinity
[1-||D sigma(r(t))r'(t)||]dt <=D-delta.

Choosing a near-minimal base O_epsilon and then penalty-perturbing
the radial point by at most epsilon gives ||D Delta||<=epsilon and
triangle excess relative to O_epsilon at most 2*epsilon+epsilon^2.
For delta>0 this is small relative to the displacement; for delta=0
it is NOT. The base can vary, and no uniform identification of its
radial direction with the all-thin displacement differential has
been proved. Nor is displacement bounded along the limiting fixed
ray. These reductions do not bypass the remaining thin/closed-lift
gap. The test count remains 67; these added lemmas are analytic.

The same radial limiting ray actually satisfies finite total length
defect for EVERY fixed iterate: d(X_R,sigma^m X_R)<=mD and
d(O,sigma^m O)<=mD imply image-endpoint distance >=R-2mD, and hence
integral[1-||D sigma^m(r(t))r'(t)||]dt<=2mD. This uses the same ray
for every m, not separately chosen rays. Its projection to moduli
must escape all compact sets: infinitely many compact returns give
disjoint fixed-length thick windows and a uniform positive loss,
contradicting the finite integral. Divergent non-Strebel rays are
still possible. No bounded displacement along this ray is proved.

radial_energy_route.md records a possible way back to fixed-baseline
energy estimates. For the exact outward points X_R=R(q_R;R), take
the companion foliations H_R=H(q_R), V_R=V(q_R), which converge at
the fixed base O. Exact Teichmuller scaling gives
e^(-2R) Ext_(sigma X_R)(H_R)=e^(2d_R)>=1 and
e^(-2R) Ext_(sigma X_R)(V_R)=e^(-4R-2d_R)->0.
The normalized conductivity is diag(e^(-4R),1) in target flat
coordinates, and its pullback is bounded by the fixed source base
tensor. Here a FIXED energy denominator is appropriate; the earlier
relative-error counterexample does not directly rule out this
formulation. Conformal/tree-energy comparison is still unproved.

The finite-area Walsh formula gives E_q(H(q))^2=1 for the companion,
independently of component grouping. General q_R-to-q asymptotic
interchange is not valid without further hypotheses (Walsh 7.12).
The pullback q has infinite area, so Walsh 1.1 does not directly apply.
A proposed leafwise-averaging proof would also have to show that
finite invariant measurable portions of the lifted flow correspond
to finite topological components; this is NOT established. One-step
energy increase need not be an obstruction since a spectral-radius-
less-than-one matrix can still increase some vectors. No completion
or actual counterexample has resulted from this route yet.

foliation_tree_energy.md supplies the finite-type conformal identity
E_X(lambda)=Ext_X(lambda), with energy lacking a factor 1/2. For any
equivariant tree map, its upper-gradient metric has area E and all
curve lengths >=i(lambda,gamma); Gardiner-Masur duality gives the lower
bound. The Hubbard-Masur collapse map gives the matching upper bound
and energy integral|Q|. The supplied HM source is closed genus>1;
Ant.pdf physical pp. 5-6, Theorem 5.1, explicitly gives the needed
finite-puncture version and Ext(F(q))=||q||_1. A draft finite-cover
descent explanation was removed because equivariant descent of
foliation equivalence would need justification; it is unnecessary
with this direct supplied statement. This is NOT a graph-energy
comparison or an infinite-cover degeneration theorem. Those steps
remain open in the route.

New directional-energy reductions (current auxiliary test total 71).
directional_energy_limit.md now proves, on the fixed finite marked
source Y=F(O), the identity

 e^(-2t) Ext_(F(r_q(t)))(lambda)
   =inf_u [e^(-4t) H_(g^*q)(u)+V_(g^*q)(u)]
   -> J_(g,q)(lambda):=inf_u V_(g^*q)(u).

The competitors have finite BASE conformal energy; the pulled-back
differential may have infinite area. Infima can be interchanged by
fixing one competitor before taking t to infinity. For q_n->q and
t_n->infinity, dominated convergence for each fixed competitor gives
the limsup upper bound by J_(g,q). No lower semicontinuity is claimed.
Duality gives e^(-t)|sqrt Ext_X(lambda)-sqrt Ext_X(lambda')|
<=sup_(Ext_B nu=1)|i(lambda,nu)-i(lambda',nu)| when d(B,X)<=t.
This removes the changing-tree issue from the radial upper bound.
The outward companion therefore satisfies J_(g,q)(H(q))>=e^(2d_*)
>=1. The companion vertical limit zero does NOT imply J_(g,q)(V(q))
=0, since the proved limiting inequality points the other way.

strebel_directional_energy.md evaluates J for a fixed completely
periodic vertical q. If a target cylinder has width a and circumference
L, a degree-d annular lift contributes a/(d L)*i(lambda,alpha)^2.
Universal strip lifts contribute zero. On a strip, slide and average
an admissible tree map over vertical intervals [-T,T]. Barycenter
transport bounds control its vertical derivative by convolution of
the original derivative norm with the box kernel, whose L2 norm
tends to zero. A horizontal-only cutoff glues the map to the original;
the distance bound ||d(u_T,u_0)||_2<=T||partial_y u_0||_2 keeps its
horizontal energy finite. Modify only finitely many components
carrying nearly all the original energy. This proves the exact
closed-lift formula without extending Walsh's finite-area theorem.

radial_strebel_obstruction.md then treats a genuine dynamical case:
if the outward directions q_n converge to a Strebel q AND their
Walsh functions E_(q_n) converge to E_q, the source radial profile
is exactly e^(2d_*) E_q^2. Its upper bound by the closed-lift formula
forces Gamma subset Delta (all essential lift classes). Dual curves
for each Gamma component give e^(2d_*) m<=M_Gamma m. The restricted
multicurve theorem yields rho=1, d_*=0, and a Levy cycle. A single-
cylinder limit needs no extra convergence assumption, since the
Cauchy lower bound i(V(q),lambda)^2 equals E_q(lambda)^2 there.

The convergence assumption cannot simply be deleted from this
argument. The exact algebraic example m=(100,1), M=[[0,1],[1/2,0]],
a=(10,30)/sqrt(901) has area sum a_i^2/m_i=1 and rho(M)=sqrt(1/2),
yet 2*a*a^T is dominated by diag(M*m). Thus a grouped profile can
satisfy even an outward factor-two energy inequality without the
componentwise matrix inequality. No entire realization of this
algebraic example is claimed. The outstanding cases remain minimal
vertical components and multicomponent profile grouping.

Four local checks passed in 0.285 seconds: independent P1 finite-
element minimization on tilted periodic annuli (maximum relative
energy error 1.75e-14), scalar strip-average quadrature, 600 tripod
barycenter transport comparisons, and exact rational principal
minors for the grouped-profile example. The annulus experiment also
shows why only limsup is justified for changing rank-one directions.
These checks bring the current total to 71. They do not verify the
general realization theorem. No new unreadable source content was
used; readable apparent exponent typos in MiyInt are audited in
evidence.md and avoided by the independent duality derivation.

Further radial and flow consequences, with no additional numerical
tests (current total stays 71). Even without convergent Walsh profiles,
a Strebel radial limit satisfies Gamma subset all essential lifts of
Gamma, by the Cauchy lower bound i(V(q),lambda)^2 and the exact upper
Strebel formula. The nested pullback families stabilize to Gamma_hat.
For every fixed k, d(F^k X_n,F X_n)<=(k-1)d_n, so the iterate formula
gives e^(-2(k-2)d_*)<=sum_i(A^k m_hat)_i*i(alpha_i,H(q))^2.
Taking k-th roots yields e^(-2d_*)<=rho(A). With no Levy cycle this
forces d_*>=log(2)/(2R), R=|P|-2. A base with smaller displacement
therefore cannot select any Strebel radial limit. In particular
this applies to a suitable base if inf displacement is zero.

flow_averaging_reduction.md extends strip averaging to the full
lifted vertical flow on the orientation double cover of g^*q.
Construct an equivariant reference section u_0 with compact gradient,
constant near all finite markings, infinity, and the finitely many
Q-singularities in its core. Its flat-coordinate derivative A is
bounded and L2. Symmetric flow barycenters u_T descend through the
orientation involution, satisfy |partial_y u_T|<=B_T A and
d(u_T,u_0)<=T sup A. Hilbert-space time averaging converges in L2
to P_inv A. The averaged sections can jump along vertical flow
cuts; they are NOT simply declared admissible. Parabolic cutoffs
near infinity and the finite punctures use the bounded displacement;
capacity-zero cutoffs excise cut endpoints; horizontal-only gluing
across finitely many remaining cuts in the compact core adds
arbitrarily little vertical energy and finite horizontal energy.
This proves J_(g,q)(lambda)<=1/2*||P_inv A||_2^2.

Thus nonzero J implies a positive finite flat-area invariant
measurable set. If no such set occurs over any minimal target
domain, only finite annular lifts contribute, and the closed-lift
formula plus the radial zero-set argument forces q to be Strebel.
A non-Strebel radial limit therefore requires a finite invariant
area set over a minimal target domain. Over an ergodic target flow
component its sheet-count pushforward is a finite integer d almost
everywhere. This is MEASURABLE sheet selection only: no openness,
proper finite covering, or finite-pole capacity conclusion has
been proved. This distinction is the outstanding topological step.

directional_limit_warnings.md records the exact free-end annulus
minimum with tensor R_theta diag(epsilon,1) R_theta^T. It is
(a ell^2/L)*epsilon/(epsilon cos^2 theta+sin^2 theta), and has
different positive/zero limits as theta=epsilon^p varies. The
natural boundary condition is zero conormal derivative at the
annulus ends. This supports only the claimed limsup statement.
The same file derives the grouped-profile algebraic warning. Neither
finite model is an entire-map counterexample. Full task.md remains
unresolved; the active goal is not complete.

The latest local source audit checked Str.pdf physical pp. 61-62
(printed 50-51), Theorem 11.2, including Figures 28-30: its compact-
surface proof uses bounded total length of finite critical
trajectories to terminate a transversal-gap construction. That
bound is unavailable for Q=g^*q with infinitely many poles. Physical
p. 72 (printed 61), Theorem 13.1, allows an arbitrary surface but
requires a holomorphic differential of finite norm. Restricting Q
to the finite invariant measurable set by an indicator does not
make a holomorphic differential. Thus these supplied trajectory
theorems do not complete the outstanding regularity step.

measurable_sheet_warning.md supplies an elementary countermodel to
the bare measurable-to-open inference. Over irrational rotation T,
use an unbounded integer function h, with h=1_C on a positive-
measure nowhere-dense Cantor set in half the circle, and the cocycle
c=h o T-h. The measure-preserving skew product (x,k)->(Tx,k+c(x))
has invariant graph k=h(x), measure one and sheet count one, but
that graph is not open even modulo null sets. Its roof-one
suspension is a flow version. This is ONLY a measurable extension;
no finite-IET, holomorphic, or entire realization is claimed. It
prevents treating the current measurable conclusion as a covering
component without proving an additional geometric statement.

radial_base_energy_balance.md adds a calibration at bases O_n with
D_n=d(O_n,F(O_n))->delta=inf displacement. Taking the outward-radius
limit separately at each base gives q_n with
exp(2delta)<=J_n<=E_n=Ext_(F(O_n))(H(q_n))<=exp(2D_n)=K_n.
The normalized source differential r_n is defined by
H(r_n)=H(q_n)/sqrt(E_n). Its collapse map has horizontal energy
at most K_n-exp(2delta), so its pushforward p_n is norm efficient
and Re integral p_n*conj(q_n)/|q_n|->1.

For an extremal marking h_n from O_n to F(O_n), intersection
calibration gives the AREA-MEASURE estimate
|| |r_n|-(h_n)_*|q_n| ||_1
 <=2*sqrt(1-E_n/K_n)+2*(1-E_n/K_n)->0.
This balances the fat masses and pole capacities of r_n and q_n.
It does not identify p_n with q_n: phase pairing can ignore regions
where q_n has vanishing mass, and source fat feeding target thin
has not been excluded. Thus the displacement-covector permutation
argument cannot yet be applied to these radial covectors.

test_radial_base_balance.py adds two passing tests: 1,200 complex
coefficient intersection calibrations and 900 linear quasiconformal
energy/area comparisons. The maximum energy identity error was
5.684341886080802e-14. The tests passed in 0.764 seconds, bringing
the current auxiliary total to 73. They check the finite algebraic
calibrations, not the full characterization theorem. The general
sufficiency implication remains unresolved.

subharmonic_phase_rigidity.md proves an independent potential
lemma: a globally subharmonic u on C which is constant along one
specified foliation of a meromorphic Q integrable at infinity is
constant. After at most a double cover, a natural coordinate near
infinity is v^k with k>=1; almost every vertical arc reaches one
of finitely many compact boundary transversals. Thus u is bounded
above near infinity, and subharmonic Liouville applies. The double-
pole example Q=dz^2/z^2, u=log^+|z| shows the threshold is essential.

This would rule out a nonconstant global logarithmic limit of
c_n*log|g_n-a_n|-b_n with the indicated direction. The phase estimate
currently gives neither global L1 compactness nor direction control
over all target pieces, so no fat-to-thin exclusion is inferred.
The HSS exponential-specific step was searched and inspected again
on physical pp. 30-31; it does not supply that missing extraction.
There are no additional numerical tests for this analytic lemma;
the current auxiliary total remains 73. The full task is unresolved.

polynomial_phase_warning.md proves that phase agreement alone
cannot supply the missing logarithmic compactness. For any nonzero
integrable rational Q, take a fixed measurable square root s,
analytic off an area-zero set. Separated squares carry arbitrarily
nearly all |Q|-area. Cauchy integrals, uniform finite sums, and
moving their poles through the connected complement to infinity
give polynomials H_n approximating s on those squares. Thus H_n->s
locally in measure and H_n^2 has weighted phase defect tending to
zero relative to Q. Put G_n=exp(A_n), A_n'=H_n. If any positive
normalization c_n*Re A_n-b_n had a nonconstant finite L1_loc limit,
harmonic interior estimates would give a nonzero entire derivative
limit for c_n H_n. For c_n->c in (0,infinity) its square would be
c^2 Q, impossible at Q's finite poles; c_n->infinity is incompatible
with local boundedness; c_n->0 gives only a constant limit.

These exponential polynomials have finitely many singular values
individually, but no uniform count, fixed portrait, actual marked
poles, or efficient pushforward identity is established. They are
NOT counterexamples to task.md. The construction only demonstrates
the need to use those extra hypotheses in a compactness argument.

One two-disk numerical diagnostic passes in 0.081 s, bringing the
current auxiliary test total to 74. A first degree-20 fit failed
its root-error threshold; degree 36 in a well-conditioned adapted
polynomial basis passes the same threshold. Full details and the
historical failure are saved in polynomial_phase_warning.md and
additional_test_report.txt. The full characterization is unresolved.

invariant_density_calibration.md is a further quantitative result.
For the radial companion collapse u at Y, put E=H+V and J=inf V.
The averaging inequality extends from compact-gradient reference
maps to u by finite-energy puncture and Q-singularity cutoffs.
Writing A=|partial_y u| on the orientation cover and P_inv for
its flow-invariant L2 projection gives
||A-P_inv A||^2<=2(V-J).
With B=sqrt(E)*sqrt(|r|/|Q|), ||B-A||^2<=2H and ||B||^2=2E.
Consequently the source probability |r| is within
2*(sqrt(H/E)+sqrt((V-J)/E)) of a flat-flow-invariant probability nu.
Its pushforward is rho*|q| with rho target-flow-invariant. The
complex measure r*conj(Q)/|Q| pushes exactly to p*conj(q)/|q|,
p=g_*r, and its phase error from |r| is at most 2*sqrt(H/E).
Hence ||p-rho*q||_1<=2*sqrt(5)*sqrt((E-J)/E).

If the target vertical flow is area-ergodic, rho=1 exactly, so
the radial pushforward is L1-close to q at near-minimal bases.
Together with the already established balanced q/r fat capacities,
the previous capacity-permutation argument excludes fat mass in
this CONDITIONAL case. No ergodicity of the selected radial q_n
has been proved; density of ergodic directions is insufficient
because the directional lower bound arose by upper semicontinuity.
Closed thin transfer also remains unproved. The general statement
only gives an invariant measurable multiplier rho, not p=q.

Two tests pass in 0.340 s (1,000 finite cyclic-cover comparisons,
plus a nonergodic two-component warning), bringing the current
auxiliary total to 76. They are finite probability/projection
models, not entire-map counterexamples or a verification of task.md.

The radial fixed ray also has a metric estimate, now stated in
radial_resolution_ray.md: (t-s)-(D-d_*)<=d(F r(s),F r(t))<=t-s.
For F^m the lower error is 2mD. This follows by removing the two
endpoint pieces from the outward image path before passing to the
limit. It does not imply bounded d(r(t),F r(t)) or a Teichmuller
fellow-traveling theorem. The goal remains active and unresolved.

uniquely_ergodic_radial_profile.md adds exact conditional information.
For an ARATIONAL UNIQUELY ERGODIC radial limit q at a fixed base,
the general lower bound for every iterate is
J_m(lambda)>=exp(-2(m-2)d_*)*i(V(q),lambda)^2.
The nonzero profile sqrt(J_m) is a GM boundary point. MiyInt.pdf
physical p. 27 Proposition 9.1(3) supplies a nonzero MF null vector;
the lower bound forces it to be V(q). Physical p. 29 Lemma 9.2
then gives J_m=c_m*i(V(q),.)^2. Both pages were visually inspected.

Uniform convergence on a compact MF section, Kerckhoff's formula,
and duality give d(Z,F^m r(t))-t -> (1/2)log c_m+h(Z),
h=(1/2)log Ext_Z(V(q)). Nonexpansion implies
h(F^m Z)<=h(Z)-(1/2)log c_m. The drift ell satisfies
delta>=ell>=(1/2)log c_1>=d_*>=delta, hence all are equal.
In particular Ext_(FZ)(V(q))<=exp(-2delta)Ext_Z(V(q)) globally.
For all m the drift gives c_m<=exp(2m delta); the intersection
inequality and the iterated global bound give the reverse bound.
Thus c_m=exp(2m delta) exactly, and the two companion extremal
lengths along F^m r(t) are exp(+/-2(t+m delta))*(1+o(1)).

Shifting ANY fixed ray's base to t leaves its normalized companion
directional infimum J_m(H(q)) unchanged, whereas its base energy
decreases to J_m(H(q)). If this constant is positive and the vertical
flow is area-ergodic, invariant_density_calibration.md therefore
gives ||(g_(m,t))_*r_(m,t)-q_t||_1->0. In the uniquely ergodic
radial case positivity holds for every m. This overcomes the
covector-identification gap conditionally, without claiming bounded
displacement along the ray.

The next unproved candidate is geometric stability of almost
equality Ext_Y(V_n)*Ext_Y(H_n)->1: with Ext_Y(H_n) bounded above
and below, does it match the marked FAT components of the target
q_n and the source H_n-Hubbard-Masur differential, allowing arbitrary
distortion on zero-mass regions? This has NOT been proved. A possible
route through simultaneous maps to the two foliation trees also
requires controlling their common surface core; no such projection
or energy comparison is assumed. Without this or a step bound,
the current fat-window argument cannot finish even this conditional
case. Non-uniquely-ergodic radial limits remain another gap.
There are no additional tests for these analytic deductions; the
current auxiliary total remains 76. The full theorem is unresolved.

almost_intersection_stability_gap.md records the next geometric
candidate without claiming it. Under a_n=Ext_Y(H_n) bounded above
and below and a_n*b_n->1, the two unit source differentials
H(r_n)=H_n/sqrt(a_n), V(s_n)=V_n/sqrt(b_n) satisfy
||r_n-s_n||_1<=2*sqrt(2*(1-1/sqrt(a_n*b_n)))->0.
Matching them to target q_n fat pieces still requires a marked
geometric argument across nodes. A joint-flat-length / Lipschitz-
forgetting-map route may give compactness of selected pole
configurations, but preservation of poles, masses, and components
has not been proved. No product-tree projection is assumed.

The same file derives a two-component product warning: weights
1-epsilon, epsilon and a stretch L in the latter give
A*B-1=4*epsilon*(1-epsilon)*sinh(L)^2. With epsilon=exp(-4L),
the product tends to 1 while the product-metric displacement is L.
This is only a disconnected model, not a connected-surface or
entire-map construction. Two new checks (including 600 half-plane
profile/metric examples) passed in 0.137 s. The current auxiliary
test total is 78. No complete proof or counterexample has been
obtained; the goal remains active.

fat_pole_configuration_control.md proves a partial replacement
for the still-unproved near-intersection stability statement.
If q_n has a fat model Q, retain one actual marked label from
each Q-pole cluster (at least four). Bounded Ext_Y(H(q_n)) and
Ext_Y(V(q_n)) bound the Teichmuller distance between X_n and Y_n
after forgetting all other labels. The proof uses
ell_q(alpha)<=i(V(q),alpha)+i(H(q),alpha), checked against Ant.pdf
physical p. 13 Proposition 7.2, equation (7.3), including poles.

A uniform flat Lipschitz homeomorphism to the fixed Q-pole model
is built on the convergent compact core. Problem disks are mapped
to sufficiently small disks, using finite cone-metric charts with
constants allowed to depend on n before shrinking; transitions use
flat radius. They remain homeomorphisms, so no nonmarked point is
sent to a selected puncture. Joint intersection inequalities bound
full-source curve extremal lengths below by the fixed model's.
A single-curve Strebel annulus after forgetting can be divided by
the k forgotten points into at most k+1 annuli, giving the lower
bound on forgotten-surface extremal lengths needed for Kerckhoff.

If the companion product tends to one, the two source unit
differentials r_H and s_V are L1-close. The selected labels lie
on one stable source component W. If both differential limits
vanished there, a compact representative separating two selected
labels from two others would have both intersection lengths
tending to zero, contradicting the positive Q-model systole.
Thus W has a nonzero source fat differential.

This retains the selected MARKED POINTS and a nonzero coefficient,
not its poles or mass. A selected target pole might still be
regular in the source limit, and several target pieces might
merge. Those possibilities are not excluded by this partial
lemma. Preservation of full pole capacities/masses/components
is still the geometric gap. No new numerical tests were added;
the current auxiliary total remains 78. The main goal is unresolved.

global_extremal_gradient.md derives a uniform estimate from a GLOBAL
foliation inequality h(FX)<=h(X)-kappa, h=(1/2)log Ext_X(Lambda).
For phi=h-hF-kappa>=0 and unit vertical Hubbard-Masur differentials
q_X,q_FX, the candidate energy bounds give
||g_*q_FX-q_X||_1<=2*sqrt(1-exp(-2*phi))<=sqrt(8*phi).
The proof deforms by tanh(t)*nu, uses the cosh/sinh energy formulas,
and optimizes with tanh(2t)=||g_*q_FX-q_X||_1/2. The uniform Taylor
bound |h(X_t)-h(X)+t*Re integral q_X*nu|<=t^2 is also derived.
It does not rely on Ekeland or continuity of a second HM derivative.

In the uniquely ergodic radial case, phi(F^j r(t))->0 for each fixed
j. Thus the exact efficient pushforward window is L1-close at EVERY
level to the unit differential with the same vertical foliation
Lambda, scaled by that level's extremal length. This strengthens
the earlier composed-push identification. It still does not provide
bounded marking displacement or full marked fat-component matching.
Two new tests passed in 0.566 seconds (3,000 scalar energy cases,
1,200 half-plane gradient checks); current auxiliary total 80.
The full theorem remains unresolved, with the goal still active.

Latest geometric advance (82 passing auxiliary tests):

leaf_pair_core_route.md proves an abstract missing-quadrant lemma:
a closed subset C of a product of trees, onto each factor, with
complete convex fibers and paths monotone in both coordinates,
has complement covered by products of tree directions. A missing
point at margin eta in a product rectangle forces at least eta^2
of missing area. The original audit questions remain in that file
for provenance; leaf_pair_area.md supplies the subsequent arguments.

For an integrable flat Q, its completed punctured universal cover
U is complete geodesic CAT(0), explicitly DLR.pdf physical p. 8.
Completed foliation leaves are convex. Projection of a flat
geodesic to each actual leaf tree has no backtracking; the sum of
tree distances equals its flat Manhattan length and lies between
its Euclidean length and sqrt(2) times that length. Thus the
canonical leaf-pair image C_Q is closed and satisfies the quadrant
lemma. Use ACTUAL leaf spaces with peripheral critical points,
not arbitrarily adjoined unrealized tree-completion points.

The generic-leaf endpoint argument truncates small peripheral
cone disks. A noncritical geodesic chord has angular separation
theta<pi, and its boundary detour costs a factor
theta/(2*sin(theta/2))<=pi/2. Thus generic leaves are quasigeodesics
in the compact-with-boundary model. MF equivalence preserves their
endpoint labels and transverse parameters, including cylinder
parameters. Canonical crossing pairs have signed source count one.
On the essential-pair locus, the ordinary local area formula gives
D_core=int_X N*|Q|>=||Q||, D_core-||Q||=2*int N_-*|Q|.
Consequently raw area outside C_Q is <=D-||Q||. Crucially, this
does NOT define a quotient measure on nonintersecting leaf pairs,
whose deck action need not be proper.

For unit q at X and unit r_H,s_V at Y with companion energies a,b,
affinely deform q by coordinate factors 1/sqrt(b),1/sqrt(a). Its
area is I=1/sqrt(ab), its pair is exactly V(s),H(r), and raw source
intersection area is <=1. Thus all bad/duplicate/negative area
is controlled by 1-I. If ab->1 and r,s have a common nonzero fat
coefficient R, local source tree rectangles have fixed size. The
quadrant lemma puts their inner rectangles wholly inside C_Q.
The inverse leaf-pair map gives compatible local h_n with K_n->1,
h_n^*Q_n->R, and the ORIGINAL marked pi_1-equivariance.
Negative orientation and duplicate images of fixed disks contradict
the vanishing intersection-area excess.

marked_fat_embedding.md completes the geometric injection. On each
source fat compact set h_n is eventually injective. Local Beltrami
correction and univalent normalization produce a nonzero integrable
rational target fat limit. Exhaustion gives a univalent holomorphic
map H between the finite-pole models with R=H^*Q; isolated-singularity
removability/pole arguments make it Mobius. The infinity marking
forces H to be AFFINE: if H(infinity)=b finite, a large source CCW
circle maps to a small CLOCKWISE circle at b. Its positive vector
of finite-mark winding numbers cannot equal the target nonpositive
vector, contradicting marked equivariance. Hence finite-pole counts,
mass, and the actual outer curve conjugacy/isotopy classes match.
Distinct source fat components cannot map to the same target fat
component, since their limits cover it and would give duplicate area.
This is an injection, sufficient for the entire-map application.

For an efficient g_*r~q, the geometric capacity inequality C_Y<=C_X
and the earlier analytic inequality C_Y>=C_X force equality. Every
analytic fat arrow is affine and the fat components permute after
the geometric marked identification. Root exclusion plus Rouche
gives a Levy cycle if there is any target fat component. This now
uses one balanced step and NO full displacement bound.

uniquely_ergodic_radial_exclusion.md applies this to a fixed ray
whose radial limit is ARATIONAL UNIQUELY ERGODIC. Its exact scales
a_t->exp(2delta), b_t->exp(-2delta), together with the global
gradient estimate, give g_*r_H-q_t->0. No target fat piece can
occur for an unobstructed map. Every tail sequence is then all-thin;
actual-cylinder extraction and the fixed-ray rigidity lemma make
the ray Strebel, contradicting the assumed unique ergodicity.
Thus this radial branch is excluded. Minimal non-uniquely-ergodic
and mixed limits remain; selecting a UE limit has NOT been proved.
The general realization goal is still ACTIVE and UNRESOLVED.

Two new tests passed in 0.852 s: 5,400 independent cone/tree-distance
comparisons and all 1,110 connected convex-fiber 4-by-4 grid cores,
including 7,168 missing-point quadrant checks. Maximum cone identity
error 3.197442310920451e-14. These are finite geometric diagnostics,
not a numerical proof of the leaf-area or main realization theorem.

Two further GENERAL lemmas, and a broader conditional exclusion,
have been saved. No new numerical tests were added; total stays 82.

radial_busemann_sandwich.md uses the general radial lower bound
J_m(lambda)>=exp(-2(m-2)d_*)*i(Lambda,lambda)^2. Define
B_m(Z)=(1/2)log sup J_m(lambda)/Ext_Z(lambda), which equals
lim_t[d(Z,F^m r(t))-t] by uniform profile convergence and
Kerckhoff. Nonexpansion gives B_(m+1)(FZ)<=B_m(Z) and
B_m(F^m Z)<=B_0(Z). Duality gives B_m>=h-(m-2)d_*, where
h=(1/2)log Ext(Lambda). Hence GLOBAL h(FZ)<=B_0(Z)-d_*.
Since h(r(t))=B_0(r(t))=-t, this gives
Ext_(F r(t))(Lambda)<=exp(-2t-2d_*), without any UE assumption.

The companion bounds are therefore UNIFORM IN t:
exp(2d_*)<=a_t<=exp(2D), exp(-2D)<=b_t<=exp(-2d_*),
1<=a_t*b_t<=exp(2(D-d_*)). Thus near-minimal bases have nearly
equal companion products all along their selected fixed rays.
Do not iterate the global inequality as hF<=h-d_*: B_0 need
not equal h. The product example B_0(s)=|s| versus
h(s)=(1/2)log cosh(2s) shows the missing uniform quadratic bound.
The exact support description is sqrt(J_m(lambda))=max_(k in K_m)
i(k,lambda), B_m(Z)=(1/2)log max_(k in K_m)Ext_Z(k). K_m is a
Hausdorff limit of {Ext_(F^m r(t))(k)<=exp(-2t)}, in a compact
Ext_O ball. If J_m(nu)=0, K_m is contained in the MF null set
of nu. No linear structure of all MF or null-cone classification
has been assumed.

directional_minimizer_speed.md proves a fixed limit for vertical
SPEEDS on the orienting cover of Q=g^*q. With ||A_u||^2=2V(u),
pointwise tree midpoints yield
||A_u-A_v||^2<=4(V(u)+V(v)-2J). All minimizing sequences hence
have the same L2 limit A_*, ||A_*||^2=2J, and
||A_u-A_*||^2<=4(V(u)-J). Flow averaging makes A_* invariant.
For J>0, nu_*=A_*^2/(2J) mu is a FIXED source probability.
For the fixed-ray HM minimizer, e_t=V+exp(-4t)H->J and
eta_t=(e_t-J)/e_t. Its pulled-back unit area measure tends in
full-L1 TV to nu_*, with bound 2*sqrt(2eta_t)+2eta_t.

For lambda=H(q), pushing nu_* gives rho_*|q| on the fixed target,
rho_* invariant, nonnegative, integral one. The covector ratio
p_t/q_t pulled back by the affine ray marking tends to rho_*
in L1(|q|), with bound (2+2sqrt(2))*sqrt(eta_t)+2eta_t.
At radial bases eta_t<=1-exp(-2(D-d_*)) for ALL t. The density
is fixed along each ray; no uniform bounds across bases or
positivity on every invariant component are claimed. A weighted
version of the fixed-ray cylinder argument applies to any fixed
absolutely continuous probability: if its long-cylinder mass
tends to one, it is supported on vertical cylinders. Convergence
of the maps themselves or their horizontal derivatives is NOT
claimed.

ergodic_near_minimum_exclusion.md now rules out a SEQUENCE of
near-minimal bases whose selected radial directions are AREA-
ERGODIC and non-Strebel. This is broader than unique ergodicity.
For each fixed such ray rho_*=1, so its pushed horizontal source
covector approaches q_t. Every cylinder-free vertical ray has
arbitrarily late times with area outside modulus>=M cylinders
at least 1/(2J_cyl), uniformly in the zero stratum. Choose those
times so the covector error is <1/n. The uniform companion-product
bound tends to one as the bases approach inf displacement, so
the marked fat lemma excludes fat, while the fixed area deficit
forces fat via the thin-to-cylinder upgrade: contradiction.

Thus a hypothetical unobstructed fixed-point-free map has a
near-minimal region where no radial limit can be area-ergodic
non-Strebel. A one-cylinder limit was excluded earlier. There is
NO proof that some radial limit in that region must be ergodic;
full measure/density of ergodic directions does not justify such
a selection. Nonergodic mixtures, and the general closed-annulus
transfer issue, still remain. Main goal ACTIVE and UNRESOLVED.

invariant_reweighting.md records an additional finite-partition
calculation. Strictly positive horizontal factors k_i on invariant
pieces define a quasiconformal target deformation. Finite-energy
tree competitors can be patched across invariant measurable sets
with arbitrarily small added vertical energy, giving
J(k)=sum_i k_i J_i. The old horizontal companion bounds the new
horizontal energy by J(k)+max(max k_i,1/min k_i)*(E_0-J).
For finitely many area-ergodic pieces, the fixed pushed density is
rho_i(k)=A(k)J_i/(J(k)A_i). Maximizing log J(k) plus the positive
barrier epsilon*sum A_i log k_i at sum A_i k_i=1 gives
rho_i(k)=1+epsilon-epsilon/k_i and weighted L1 error <=2epsilon.
The deformation can therefore balance this density, but it is NOT
known to preserve near-minimal displacement, outward radial
selection, or the vertical companion bound. No zero-weight limit
or finite area-ergodic decomposition of a cylinder is assumed.
This is not a completion of the nonergodic case. No tests were
added with that derivation; the auxiliary total remains 82.

NEW BUSEMANN REDUCTION (subsequent work; test total now 85).

busemann_directional_profiles.md observes that any 1-Lipschitz
path x(t) with d(x(0),x(t))-t->beta finite becomes an almost-geodesic
after the time shift gamma(u)=x(u-beta). If e(t)=d(x0,xt)-t-beta,
the defining triangle expression minus v lies between e(v-beta)
and e(u-beta). For F r_q(t), nonzero directional profile J and
uniform profile convergence imply the required finite offset.
Wal.pdf physical p. 2, Theorems 1.3-1.4, and pp. 1,3, Theorems
1.1,1.7-1.8, then imply J=c E_p^2 for a genuine finite-type
quadratic differential p: a sum of squares of INDECOMPOSABLE
foliation intersections. This excludes arbitrary grouped terms
from the actual fixed-ray profiles, although the old algebraic
warning remains valid under its weaker assumptions.

All horofunctions are normalized at one common base B. For a ray
r with target/source endpoints b,c and offsets alpha_r,beta_r,
nonexpansion gives h_c(FZ)+beta_r<=h_b(Z)+alpha_r. Wal p. 21,
Prop. 5.1, gives
H(c,c')<=H(b,b')+beta_r-beta_s+alpha_s-alpha_r.
If H(b,b') is finite and the image of b' exists, the image of b
exists as well (distance growth >=t-C). Equal target endpoints
give equal source endpoints and equal beta-alpha. Thus there is
a partial Busemann boundary map T with scalar offset ell(b),
and delta(Tb,Tb')<=delta(b,b') on finite-detour faces.

The direction of support inclusion matters: H(b,b')<infinity
means components(b') subset components(b). The domain of T is
therefore upward closed, and T preserves inclusion. The radial
lower bound J_1>=exp(2d_*) i(Lambda,.)^2, together with
E_q^2<=i(Lambda,.)^2/min_i A_i, implies G_0 subset G_1=T(G_0).
The resulting nested compatible finite families stabilize. This
produces an invariant OPEN Busemann face, not yet a multicurve.

boundary_face_operator.md combines that result with finite
invariant-partition reweighting. In a fixed target basis L_i and
source basis L'_j of squared indecomposable intersections,
L_k=sum k_i L_i and J_k=sum k_i J_i=L'_(M k), with M>=0.
Separating curves from Wal p. 31 Lemma 8.1 give coefficient
independence and positivity. On the invariant face M is square
with no zero row. It is NOT identified with a Thurston matrix.

Crucial scalar normalization: C(k)=sup L_k/Ext_B. The image
profile of the ray based at B is exactly L'_(M k)/C(k), by the
beta-alpha identity. This removes dependence on the varying
base of the original horizontal reweighting.

The formula extends to ALL nonnegative k, including proper faces,
without treating a zero-weight deformation as quasiconformal.
For positive k_n->v, modular representatives at B converge
(Wal p. 26 Theorem 1.7 proof/Lemma 7.6). Upper semicontinuity
gives J_v>=L'_(Mv)/C(v). If J_v nonzero, finite one-sided detour
puts its components among G'_j; write J_v=L'_w. The detour
inequality cancels all normalizers and gives
max_j w_j/(Mk_n/C(k_n))_j <= max_i (v/C(v))_i/(k_n/C(k_n))_i.
Thus w<=Mv/C(v), proving equality. If Mv=0, a nonzero J_v
would give the same contradiction, so it is zero. This is
continuity on the FIXED compatible face only.

The boundary comparison works for finite-offset 1-Lipschitz
almost-geodesics too, giving composition of T and addition of
offsets. A nonnegative Perron eigenvector v of the invariant
M, with rho>0, consequently gives T(b_v)=b_v and
h_bv(FZ)<=h_bv(Z)-(1/2)log rho. For its unit representative q
at any base, Lambda=V(q),H=H(q), duality and the Walsh sum give
exp(-2t)Ext_(F r(t))(H)->rho and
exp(2t)Ext_(F r(t))(Lambda)->1/rho.
The companion product tends to ONE without UE or a near-minimal
base. This is a boundary fixed point, not a Teichmuller fixed point.

Outstanding issues are explicit. rho has NOT been proved >=1.
Minimal components have NOT been eliminated. In basis
L_i=i(G_i,.)^2, let h_i=i(G_i,H(q)),u_i=h_i^2, so
V(q)=sum v_i h_i G_i and sum v_i u_i=1. The fixed pushed
density on a minimal area-ergodic piece is
rho_i=(M^T u)_i/(rho u_i). A positive left Perron u would
balance it, but existence of a conformal base with these
intersection numbers has NOT been proved. Reducible matrices
may have no strictly positive left Perron vector on the right
support. For cylinders the displayed formula gives an average,
not yet pointwise constancy.

New source audit: Wal physical pp. 1-3,21,26,31-33 searched then
visually inspected. FINAL AUDIT CORRECTION: Lemma 8.2's printed
statement on p. 31 correctly uses E^2/E'^2, as does its proof.
The earlier alleged missing squares were a reading error in
these notes. The first proof display of Theorem 8.3 has a
Psi subscript typo (q' instead of q); the following formula fixes
the intended quantity. All relevant content readable; no figures
or tables on these pages. No external cited papers were accessed.

test_busemann_profile_models.py: 3 tests PASS in 1.425 s.
2,000 half-plane offset checks, maximum identity error
5.276808072381752e-15; 2,500 positive-cone detour checks,
maximum violation 8.881784197001252e-16. A curved unit-speed
Euclidean path has finite offset -0.9795585738821511 but vertical
displacement 220.806 at time 1e7, illustrating that the argument
does NOT imply bounded fellow travelling. A reducible matrix
has positive right vector (1,2/3) and left vector (1,0), exposing
the balancing limitation. Current total 85 auxiliary tests.
Main realization goal ACTIVE and UNRESOLVED.

FURTHER AREA/SPECTRAL REFINEMENT (auxiliary total now 86).

busemann_component_areas.md supplies the area balancing that
boundary_face_operator.md left open. For compatible G_i, set
L_w=sum w_i i(G_i,.)^2 and C_X(w)=sup L_w/Ext_X. If q_(X,w)
is the unit modular representative, its horizontal foliation H
gives a CONTINUOUS subgradient l_i=i(G_i,H)^2 of C_X. Two
subgradient inequalities show C_X is differentiable with this
gradient. Component areas are w_i partial_i C_X(w)/C_X(w).

Fix v>0 with C_X0(v)=1, follow its ray X_t, and put
F_t(w)=exp(2t) C_Xt(w). Wal p. 6 Lemma 3.2 plus p. 31 Lemma 8.1
give F_t(w)->max_i w_i/v_i, locally uniformly on the positive
cone. Given u>=0 with v.u=1, minimize on a small closed ball
about v the convex function
F_t(w)-u.w+(1/2)||w-v||^2.
Its limit has unique minimum v. The minimizers w_t->v are
interior, and grad F_t(w_t)=u-(w_t-v)->u. Their modular
representatives at X_t have areas ->v_i u_i. Horizontal
reweighting by k_i=v_i/w_(t,i)->1 restores EXACT profile v at
a base Y_t with d(Y_t,X_t)->0 and preserves those limiting
areas. Thus EVERY probability vector on a fixed positive
profile's components is a limiting area vector at suitable
bases, including zero limiting entries. No zero-weight QC map
or arbitrary filling-pair realization is used.

For Mv=rho v restrict to support(v), where v>0, and choose a
left Perron u>=0 with v.u=1. At the engineered bases define
u_(n,i)=i(G_i,H(q_n))^2/C_Bn(v); then u_n->u. The limiting
pushed density on a minimal area-ergodic piece is
(M^T u_n)_i/(rho u_(n,i)); its area-weighted L1 defect is
(1/rho)sum v_i |(M^T u_n-rho u_n)_i| ->0.
On cylinders the same formula gives total mass. If u vanishes
on every cylinder, both target and pushed cylinder mass tend
to zero, so the FULL density defect tends to zero.

For each fixed n the boundary eigenray has companion product
->1 and scales rho,1/rho. Its vertical minimal area tends to
one across n. Choose arbitrarily late times with a uniform
area deficit outside long cylinders, after the companion and
covector errors are <1/n. The marked-fat/analytic-capacity lemma
excludes fat, while thin-to-cylinder extraction contradicts
that deficit. Hence an unobstructed map has no such Perron
eigenmeasure supported entirely on minimal pieces.

Cylinder inputs have only cylinder outputs, by the exact
single-cylinder directional formula and the extension to
faces. In order (minimal,cylinder), M=[[A,0],[B,D]]. D is
diagonally conjugate to the reciprocal-degree matrix of a
stable multicurve. If rho(M)>rho(D), a left Perron vector on
the positive right support satisfies D^T u_C=rho(M)u_C and
therefore u_C=0, the excluded case. Thus rho(M)=rho(D), and
for an unobstructed map rho(M)<=2^(-1/(|P|-2)). An invariant
face with no cylinder is impossible.

Combining this with the radial iterate lower bound and the
matrix composition rule gives rho(M)>=exp(-2d_*), hence
delta=inf d(X,FX)>=log(2)/(2(|P|-2)) for a hypothetical
fixed-point-free unobstructed map. In particular the case
delta=0 is now excluded. NO proof that delta=0, or that some
invariant-face eigenvalue is >=1, has been obtained. Positive
displacement above this threshold remains the central gap.

Wal physical pp. 6-7 were searched and visually checked again:
exp(-2t)Ext>=E_q^2, measurable ergodic transversal partition,
and area sum rho_j^2 i(G_j,H(q)) all readable; no figures/tables.
test_busemann_area_selection.py adds 1 PASS in 0.834 s on 16
weighted Lp smooth-max models, powers 16 through 4096, including
zero desired limiting areas. Maximum final area L1 error
0.0032953641028310634; coefficient error 0.0012442167467854315;
stationarity residual 3.6794567215281404e-7. This tests the
convex selection mechanism, not Teichmuller geometry. Total 86.
Main goal still ACTIVE and UNRESOLVED.

adapted_base_for_boundary_face.md gives a further conditional
reduction. For an invariant M with rho(M)<1, choose positive u
with M^T u<theta u, theta<1. Area engineering supplies actual
horizontal foliations whose squared intersection vectors with
G_i approximate u. Perturb one FREELY CHOSEN auxiliary foliation
to a uniquely ergodic H, preserving a strict subeigen inequality;
MiyInt physical p. 29 Section 9.3.1 states this density and was
searched/visually checked. This does not select a UE radial limit.

Along a ray with vertical H, duality gives the exact identity
C_X(w)=max_{c_i>=0,sum c_i^2/w_i<=1} Ext_X(sum c_i G_i), with
c_i=0 when w_i=0. Uniform Walsh convergence makes
exp(-2t) C_Xt(w)->sum w_i i(G_i,H_unit)^2 uniformly on compact
parts of the CLOSED nonnegative cone. Convexity bounds
grad C_X(w).Mw by [C_X(w+eps Mw)-C_X(w)]/eps. Thus at one
finite base B the quantity
J_(g_B,q_(B,w))(H(q_(B,w)))=grad C_B(w).Mw/C_B(w)
is uniformly <1 for ALL nonzero w in the closed face. Such a
base has no outward radial limit in that face (the radial bound
is >=1). This includes boundary weights and kernels of M.

THE GLOBAL GAP: after replacing the base by this adapted base,
the new Brouwer radial limit need not lie in the old invariant
face. There is no proof that all radial limits over all bases
are in one compatible finite foliation family. Do not infer
that common-family statement from density, from bounded
distance between sequences, or from a changing-direction
liminf. The file is a conditional reduction, not a contradiction.
No tests added; current total 86. Full theorem remains unresolved.
