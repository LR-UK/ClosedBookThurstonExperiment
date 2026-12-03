Extremal length as conformal energy of a foliation-dual tree action
=================================================================

This supplies a FINITE-TYPE conformal energy identity. It does not
identify a discrete network energy with that conformal energy and
does not characterize the degenerate infinite-area limit in
radial_energy_route.md.

Let S be the finite marked sphere, lambda a nonzero measured
foliation, and T_lambda its metric dual tree with the pi_1(S) action.
The translation length of a closed curve gamma in that tree is
i(lambda,gamma): lifting a representative gives a path between a
point and its translate, whose length is its transverse measure;
tightening gives the infimum. Use Dirichlet energy WITHOUT a factor
1/2. In a local complex coordinate, the scalar energy is
integral(|u_x|^2+|u_y|^2) dx dy. The same convention is used for a
map to a tree through its metric differential.

Then the infimum of energy of equivariant maps to T_lambda, in
the indicated action, is

                         E_X(lambda)=Ext_X(lambda).  (T1)

1. Lower bound.

Take a finite-energy equivariant map u, initially locally Lipschitz
away from the punctures. Its metric differential into a tree has
rank at most one almost everywhere: a two-dimensional nondegenerate
seminorm would give a non-tree infinitesimal quadrilateral. Thus its
operator norm squared equals its trace energy density. Equivalently
one may work with local scalar coordinates on target arcs and use
their weak derivatives. Put rho equal to the square root of this
energy density. The upper-gradient/length inequality gives, for
each essential curve gamma,

                         L_rho(gamma)>=i(lambda,gamma).

This can also be phrased using the pointwise local Lipschitz bound,
then approximation; exceptional curves of zero conformal modulus
do not change extremal length. For general finite-energy maps use
the corresponding Sobolev upper gradients. The inequality does not
depend on an energy minimizer existing.

Since A(rho)=E(u), the definition of extremal length implies

                 E(u)>=i(lambda,gamma)^2/Ext_X(gamma).

Take the supremum over curve classes (or their measured-foliation
limits). Gardiner-Masur duality then gives E(u)>=Ext_X(lambda).
The precise supplied statement of that duality is Wal.pdf physical
p. 6, Lemma 2.1; its denominator is Ext_X of the test foliation.

2. Matching upper bound.

Take the Hubbard-Masur differential Q on X with V(Q)=lambda. The
collapse map to its dual tree is locally u=Re integral sqrt(Q),
up to an additive constant and a sign. Its energy density is |Q|,
so its energy is integral_X |Q|. The flat metric and transverse
intersection calibration give

                         Ext_X(lambda)=integral_X |Q|.

More explicitly, after scaling Q to have area one, its horizontal
and vertical foliations have intersection one. The flat Q metric
gives the lower bound one. For an arbitrary conformal density rho,
integration along the given foliation bounds its representative
length by integral rho*sqrt(|Q|); Cauchy-Schwarz bounds the square
of this by A(rho). This proves the upper bound one. Rescaling gives
the displayed formula. The collapse map therefore attains (T1).
At a simple pole its derivative is of size O(r^(-1/2)); its energy
is locally integrable. No boundary energy is added at a puncture.

3. Scope of the supplied Hubbard-Masur statements.

HM.pdf physical p. 4, Chapter I, Section 2, Main Theorem, states the
homeomorphism E_F->Teich for a fixed foliation. The paper's setup
on physical p. 2 is a CLOSED surface of genus greater than one.
Physical p. 3, Figure 1 and its following local-coordinate paragraph,
describe the k+2 prongs of a zero of order k. These pages were
searched and inspected. The paper uses horizontal foliations;
replacing Q by -Q switches the horizontal and vertical convention.

For the needed punctured-surface statement, the supplied Ant.pdf
physical pp. 5-6 is explicit. Page 5 defines Q(X) on T_(g,n) using
finite L1 mass, hence at most simple poles at punctures. Theorem 5.1
on p. 6 states that q->F(q) is a homeomorphism from Q(X) minus zero
to MF_(g,n), and states Ext_X(F(q))=||q||_1. Its F(q) is V(q), with
transverse measure |Re sqrt(q)|. These are the hypotheses and
normalizations used above. The same page gives the diagonal flow
and the pair (exp(t)*F(q),exp(-t)*F(-q)).

Thus no additional branched-cover descent assertion is needed.
An initially drafted finite-cover explanation was removed because
ordinary foliation equivalence upstairs would require a separate
equivariant-descent justification. The explicit finite-type theorem
in Ant.pdf supplies the desired statement directly, within the
user's supplied references.

4. What remains in the radial application.

For each finite R, (T1) permits writing the two extremal lengths in
(E2) of radial_energy_route.md as conformal energy infima. After
pullback to the fixed base source, their normalized conductivity
is the pullback of diag(exp(-4R),1). That exact rewriting does not
give uniform truncation, convergence under changing tree actions,
or a formula for the rank-one infimum when the pulled-back quadratic
differential has infinite area. Those are additional variational
and topological steps. In particular (T1) must not be replaced by
one of the earlier discrete graph energies without a comparison
proof.
