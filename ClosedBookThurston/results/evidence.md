This audit records the supplied evidence used in derivation.md and distinguishes it from deductions and assumptions. Physical pages are counted from the first page of each original PDF. The supplied extraction script creates page_NNNN.txt and page_NNNN.png with that same one-based count.

Local text searches used ripgrep on the supplied extracted text, first for the general characterization and obstruction problem, then for the relevant definitions, parabolic type, pullback, annular moduli, and convergence arguments. The cited pages were subsequently read visually. Five smaller regions were rendered directly from the supplied PDFs at 350 dpi and inspected; their crop coordinates and filenames are in page_checks/manifest.json. No OCR interpretation was used to resolve an ambiguous mathematical symbol without looking at its page image.

| Original PDF | Physical page(s) | Location | Content checked visually and used |
|---|---:|---|---|
| MPR.pdf | 3 | Introduction, paragraph beginning “Thurston theory lays out…” | The general transcendental entire obstruction question is described as open; the text explicitly distinguishes special families from the general case. |
| MPR.pdf | 9 | Definition 2.2 | Orientation-preserving charts, local map \(z^d\), \(d\in\mathbb N\). |
| MPR.pdf | 10 | Proposition 2.6; Definition 2.7; Remark 2.8 | Pullback acts on the source complex structure; singular values are defined through evenly covered neighborhoods; deleting their full preimages yields a covering. |
| MPR.pdf | 11 | Definition 2.9; Remark 2.10 | “Stable parabolic” quantifies over target structures conformal to the plane; the finite-type restriction gives the stable type dichotomy. This is an invoked result as stated in the supplied reference, not an independently verified reading of the external works it cites. |
| MPR.pdf | 12 | Proposition 2.13; §2.4; Definition 2.14 | Isotopy lifting, the unnumbered formula \(P_f=\bigcup_{n\geq0} f^{\circ n}(S_f)\), the inclusion of \(n=0\), and the parabolic requirement in “entire Thurston map.” |
| MPR.pdf | 13 | Definition 2.15; Proposition 2.17 | Realization requires isotopic homeomorphisms, not just an arbitrary factorization; one postsingular point forces the polynomial case. |
| MPR.pdf | 15 | §§2.5–2.6; Proposition 2.21 and unnumbered diagram | The plane marking corresponds to adding infinity on the sphere; the metric is \(\inf\log K\), with no \(1/2\) in this reference's normalization. Source marking is \(\psi\), target marking is \(\phi\), and \(g_\phi=\phi\circ f\circ\psi^{-1}\). Diagram inspected again in a 350 dpi crop. |
| MPR.pdf | 16 | Proposition 2.22(1)–(2); Proposition 2.24; Remark 2.25 | Nonexpansion and a contraction factor \(1-\varepsilon_K\) on each compact set, with \(\varepsilon_K>0\); realization iff a fixed point; two finite postsingular values give a one-point Teichmüller space. |
| MPR.pdf | 34 | Corollaries 3.20–3.21 and proof of 3.21 | Bounded closed Teichmüller balls are compact. Corollary 3.21 assumes the limit map is already realized. Equation (1) has the additive error \(+\varepsilon_n\) and contraction term \(+(1-\varepsilon_B)r\); it does not give an a priori ball when no limit fixed point is known. |
| Prochorov-Thesis.pdf | 59 | §2.2.4 | Essential means at least two marked points on each side. This explicit criterion, also present in HSS.pdf, is the convention adopted; peripheral curves are excluded. |
| Prochorov-Thesis.pdf | 61 | §2.2.5, unnumbered matrix formula | Row \(i\) records the lifted class; column \(j\) is the target. Summands are \(1/\deg(f|_{\widetilde\gamma_k}:\widetilde\gamma_k\to\gamma_j)\), \(k=1,\ldots,K(i,j)\). Empty sum is zero; obstruction threshold is \(\lambda\geq1\). Inspected in a 350 dpi crop. |
| Prochorov-Thesis.pdf | 61 | Remark 2.2.27 | The infinite-degree necessary direction is stated, and the converse is explicitly described as unknown. Inspected in a 350 dpi crop. The preceding finite-degree exceptional discussion in Remark 2.2.26 is not a counterexample in the entire infinite-degree setting. |
| Hub.pdf | 139 | Exercise 10.8.1; Theorem 10.8.2 and proof | \(\operatorname{Mod}A=\operatorname{Mod}B/d\) for a degree-\(d\) annular covering. The theorem itself is stated for rational realization; derivation.md adapts its annulus argument using the supplied transcendental contraction result. |
| Hub.pdf | 140 | Lemma 10.8.3; equations (10.8.1)–(10.8.2); Figure 10.8.1 | Forward invariance and \(f_\Gamma(Cm)=C\lambda_\Gamma m\geq Cm\). The source orange annuli \(B'_{\gamma_1},B'_{\gamma_2},B'_{\gamma_3}\) share class \(\gamma_0\), and cover different red target annuli with degrees \(d_1,d_2,d_3\). Unmarked preimages can lie in the filled gaps. Figure inspected in a 350 dpi crop. |
| Hub.pdf | 141 | Figure 10.8.1 caption and displayed modulus sum | The contribution to row \(0\) is \(\operatorname{Mod}B_{\gamma_1}/d_1+\operatorname{Mod}B_{\gamma_2}/d_2+\operatorname{Mod}B_{\gamma_3}/d_3\). The containing annulus has modulus at least that sum. |
| MinskyExt.pdf | 5 | §§2.1–2.3 | Complete finite-area hyperbolic metric on the punctured surface and positive-length geodesic representative of an essential curve; puncture-parallel curves are excluded. |
| MinskyExt.pdf | 6 | Equation (2.1) and following paragraph | Extremal length is a supremum of infimal squared length divided by area. Annulus modulus is transverse extremal length \(H/L\); core extremal length is its reciprocal. No physical units occur: these quotients are dimensionless. |
| HSS.pdf | 4 | Definitions 2.1–2.3; diagram (1); Main Theorem 2.4 | This is a theorem for universal-cover topological exponential maps. Its postsingular set already includes infinity. Diagram (1) has \(\phi_2\) on the source and \(\phi_1\) on the target, equivalent to our \(\psi,\phi\). The theorem excludes degenerate Levy cycles. Diagram inspected in a 350 dpi crop. |
| Pr1.pdf | 3 | §1.2 and Figure 1 | Fundamental diagram: \(\omega_f\) maps Teichmüller space to the Hurwitz space; \(Y_f\) maps that space to the moduli space under the input \(\tau\), on the left; \(X_f\) maps it to the moduli space under \(\sigma_f(\tau)\), on the right. The opening paragraph calls the general characterization problem open. |
| Pr1.pdf | 4–5 | §1.2; conditions (A)–(C); Main Theorem A | The finite-degree \(Y_f\)-covering property is used for convergence in the classical argument. The new theorem imposes extra restrictions. In condition (C), the bar over \(f^{-1}(B)\) denotes closure; it is not omitted. Counts in these pages use the paper's sphere convention, which must not be confused with the finite-plane set \(P_f\) in task.md. |
| Sh.pdf | 32 | Proposition 1.1.16 | The no-poles obstruction-to-Levy reduction is stated for quasiregular maps. This supports the comparison in levy_reduction.md; its independent proof does not assume that f in the given coordinates is quasiregular. The neighboring multierror realization theorem is restricted to that family. |
| Hub.pdf | 80 | Proof of Theorem 10.3.7; Figure 10.3.4 | Innermost-curve geometry, the nested marked subsets, and the two candidate image curves were inspected. The independent proof uses actual simultaneous lifts when comparing nested disks. |
| Hub.pdf | 81 | Equations (10.3.7)–(10.3.8) | The cycle block has weights 1/d_i, including the corner entry 1/d_0, and characteristic polynomial t^m-1/(d_0...d_{m-1}). Equality at spectral radius one forces every degree to be one. |
| HSS.pdf | 6 | Section 3 | The finite-degree argument bounds the number of removed preimage punctures; the page explains why this estimate fails in infinite degree. This is a separate obstacle from a gap in matrix spectral radii. |
| HSS.pdf | 8–9 | Section 3.2; equation (3) | Cotangent L1 norm, pushforward sum q(z)/(g'(z))^2, and the general covering interpretation. The square is complex, not an absolute-value square in the differential coefficient. Absolute values enter only the mass estimate. |
| HSS.pdf | 22 | Definition 5.1 | Affine pullback normalization, L1 convergence for integrable models, and the annular model c_n dz^2/z^2 restricted to r_n<|z|<R_n with R_n/r_n tending to infinity. The restricted models can be measurable rather than globally meromorphic. |
| HSS.pdf | 23 | Figure 5 and caption | The lower tube A has length n and width 1/n, whereas tube B has length 1 and width 1/n. The doubled polygon has mass 26+2/n. Only A contributes a thin model with positive limiting mass; a large-modulus region by itself need not be such a model. These are stated schematic dimensions, not measured pixel lengths. |
| HSS.pdf | 24 | Theorem 5.2 | Finitely many disjoint positive-mass components recover all limiting mass. Alternatives are integrable meromorphic models and the annular dz^2/z^2 model; the bounded side of a thin component contains at least two poles. Used as an input to uniform_target_contraction.md. Its auxiliary contraction result does not complete the realization proof. |
| HSS.pdf | 37 | Corollary A.2(b) | With curvature -1 the short-geodesic threshold is log(3+2 sqrt(2)); there are at most 3g-3+N such curve classes. The footnote distinguishes curvature -4 and its halved threshold. Only the corollary is used; the introductory height wording does not enter the proof. |
| SY-Canonical.pdf | 6 | Section 3, unnumbered length statements; diagram (2) | log(length) is 1-Lipschitz for d_T=inf log K. The maximal annulus modulus lies strictly between pi/length-1 and pi/length. Diagram (2) pulls target structure back to the source; the finite-degree realization assertions elsewhere in the paper are not imported. |
| Wal.pdf | 1 | Theorem 1.1 | The theorem requires an initial UNIT-AREA quadratic differential. Its asymptotic formula has factor exp(-2t), numerator i(G_j,F)^2, and denominator i(G_j,H(q)). It is not applied to the infinite-area differential obtained by pulling back under an infinite-degree map. |
| BMW.pdf | 14 | Section 4; Proposition 4.1 | The synthetic package explicitly requires a finite-index domain for the virtual endomorphism. Its compactness argument uses that finite index. This hypothesis is not assumed for the infinite-degree map here. |
| BMW.pdf | 22 | Case 2, d>1 | The first-record argument uses both a matrix power bound and a separate finite-degree additive error b. The displayed series omits the identity term and the first line uses n-m where subsequent lines use n-p; neither line is used as an exact formula. The independent reduction in sublinear_modulus_reduction.md includes sum from s=0 to m-1. |
| Beliaev-Conformal.pdf | 39 | Theorem 3.2.5 | A normalized univalent image contains the disk of radius 1/4. |
| Beliaev-Conformal.pdf | 41–42 | Theorems 3.2.9 and 3.2.11 | Derivative bounds have denominators (1+r)^3 and (1-r)^3, respectively; the upper growth bound is r/(1-r)^2, for r<1. |
| Beliaev-Conformal.pdf | 9 | Theorem 2.2.5 | Local boundedness gives normality. The theorem statement is used; the neighboring proof's compact-exhaustion inequality has a sign error and is not used. |
| Hat.pdf | 70 | Propositions 1.32–1.33 | Sheet count equals subgroup index; the lifting criterion has inclusion of the induced source subgroup in the covering subgroup. Printed page is 61, so physical and printed pagination differ here. |
| Hat.pdf | 76 | Theorem 1.38 | Classification of path-connected covers by subgroups, with the stated local connectivity and semilocal simple connectivity hypotheses, all satisfied by the punctured surfaces used here. Printed page is 67. |
| Sel.pdf | 13 | Proposition 6.1; diagrams (6.1)-(6.2) | In the finite-degree setting the stratum for Gamma maps to the stratum for the essential closed lifts. In diagram (6.2), the source marking is h_1 composed with tilde h_1, in that order. The separate text line reverses these symbols; it is not used. The explicit exponential calculation in degenerating_exponential_family.md shows that the closed-lift stratum rule does not extend unchanged to infinite degree. |
| Sel.pdf | 17 | Propositions 7.2-7.4 and preceding annulus calculation | The lower modulus inequality uses reciprocal covering degrees. Proposition 7.3 assumes a FINITE deleted set of size p and states 1/l-2/pi-(p+1)/L < sum(1/l_i') < 1/l+2(p+1)/pi, with L<2 log(sqrt(2)+1). The source and target annulus direction agrees with the conventions here. |
| Sel.pdf | 18 | Proof of Proposition 7.4 | The additive upper bound uses #(f^{-1}(P_f) minus P_f)<=d_f #P_f. The vector estimate is Z(Gamma,tau_1)<M_Gamma Z(Gamma,tau)+c; the threshold denominator is delta'-delta. This finite-puncture bound has not been extended to infinite degree. |
| Sel.pdf | 19 | Proposition 8.1, diagram (8.1), and Remark 8.2 | The intermediate moduli cover pi_2 is FINITE; pi_1 goes from input Teichmuller space to the intermediate cover, and the induced pullback goes from there to output moduli. The compactification argument uses a finite-index subgroup. The diagram and all arrow directions were inspected. |

The relevant visuals were the pullback and equivalence diagrams, the annulus diagram, and the Hurwitz-space diagram listed above. No numerical graph or data table is needed for the mathematical argument, and none occurs in the relied-on passages. No numerical values were estimated from illustrations. The test degrees and moduli in calculations.py are chosen examples, not measurements extracted from Figure 10.8.1.

The source evidence and the independent deductions have different roles:

- The local definitions, pullback construction, stable type fact, compactness of Teichmüller balls, and compact-set contraction are inputs from the cited supplied references.
- Finiteness of the essential lifts in the entire setting, the fixed-point equivalence with its affine correction, the forward-invariant annulus argument, and the half-plane examples are worked out in derivation.md.
- The source-status statements are quotations from the supplied 2024 works. They do not establish anything about subsequent literature, which was not consulted.
- There is no additional bounded-geometry, finite-order, finite-tract, finite-critical-point, exponential-family, or special-postsingular-portrait assumption. Adding any of these without saying so would change the problem.
- The half-plane maps are counterexamples only to incomplete analytic arguments. They are not claimed to be pullback maps of a map satisfying task.md.

Boundary and normalization checks are recorded explicitly. The union defining \(P_f\) begins at \(n=0\). Essential curves require at least two markings on both sides, including the infinity marking. The spectral threshold includes equality at one. Covering degrees in the matrix are positive finite integers. The annulus formula assumes \(0<r<R<\infty\), and the source radii are \(r^{1/d},R^{1/d}\). A Perron vector may have zero coordinates, so only its positive support is used in the annulus construction. The exclusion of a fixed point uses the strict choice \(t>1/(v_i E_{\tau_*}(\gamma_i))\). The upper half-plane examples require \(\operatorname{Im}z>0\); their metric is explicitly \(ds=|dz|/\operatorname{Im}z\). There are no physical measurement units or differential-equation boundary conditions in this problem.

The local computations are reproducible from the workspace root:

    python results\calculations.py
    python results\test_calculations.py
    python results\render_evidence.py

The calculation output contains sixteen numerical checks of inverse-degree annular scaling, four numerical winding checks of positive power-map degree, an exact rational matrix-row calculation, 105 sampled strict-distance inequalities for \(z\mapsto z+i\), and orbit/fixed-point-escape samples. The test suite has fifteen passing tests, including exact rational checks at spectral radius one and for a reducible Perron vector with a zero coordinate. The numerical tests have finite scope; the algebraic derivations carry the corresponding mathematical claims.

No relied-on content remained unreadable after inspection. Some extracted text had damaged mathematical glyphs, and the initial PowerShell display of task.md used the wrong text encoding; task.md was reread as UTF-8. The page images, rather than those damaged text glyphs, determined signs, indices, fractions, and diagram arrows. No scientific conclusion is based on an unreadable region.

The additional file levy_reduction.md proves the no-poles obstruction-to-Levy reduction, the explicit uniform spectral gap, and a uniform power bound for each fixed matrix. Its auxiliary tests examine all 65,536 adjacency patterns for each of four laminar families, totaling 262,144 patterns. Of these, 1,327 satisfy the nesting constraints; 1,406 cyclic components were checked. Exact determinant evaluations verify the reciprocal product and negative sign of the cycle characteristic polynomial. Two further tests check the power bound in the presence of transient growth and the failure of a bound for mixed products to follow from individual spectral gaps. All five tests pass. The finite enumeration is not a proof of realization and does not test the analytic implication (D12).

The mathematical uncertainty remains the absence of a proof or counterexample for (D12). Necessary direction (D11) and the combinatorial reduction have been established here under the stated conventions. Those partial results do not fulfill the requested general characterization.

The analytic work adds a detailed inverse-branch compactness argument in
analytic_derivation.md. It is kept distinct from the source quotations and
from the still-unproved general sufficiency implication. The three tests in
test_pushforward_models.py pass: 18 truncated sine pushforward series agree
with the residue calculation within their proved tail bounds (maximum
observed error about 2.23e-15); the thin power-map model preserves mass; and
the finite-distance primitive has period 4*pi*i when its integer order is
greater than -2, whereas order -2 produces a logarithm with additive
monodromy. These checks do not verify a compactness theorem.

Two unrelated typographical inconsistencies were visible in newly inspected
pages and were not used: Beliaev-Conformal.pdf p. 42 describes a second
coefficient as having modulus 4 where its own preceding calculation gives
|f''(0)|=4 and hence coefficient modulus 2; HSS.pdf p. 24 gives a later
short-geodesic threshold with a missing factor 2 relative to the earlier
threshold on the same page. Neither disputed line enters the derivations.
On Beliaev-Conformal.pdf p. 9, the compact-exhaustion proof prints
dist(z,C minus Omega)<=1/n where the claimed exhaustion requires >=1/n.
Only its correctly stated local-boundedness Montel theorem is invoked.

The further boundary-space audit identifies two separate finite-degree
inputs in Sel.pdf: the finite-puncture estimate on physical pp. 17-18,
and the finite intermediate moduli cover on physical p. 19, Proposition
8.1 and diagram (8.1). Neither follows from the uniform matrix spectral
gap proved here. The page images are readable. On physical p. 18 the
paragraph after Proposition 7.4 prints ||M_11||<=delta<lambda_1; this
cannot hold for a matrix whose spectral radius is lambda_1. The
preceding Proposition 7.2 and the argument require lambda_1<delta<1.
That erroneous line is not invoked.

The new independent example in degenerating_exponential_family.md has
five passing numerical tests. It constructs already realized maps with
N=3 finite postsingular points, zero pullback displacement at their
fixed points, and annuli whose moduli tend to infinity, although the
annulus cores have no closed lifts. Their fixed-point derivative norms
tend to zero. This rules out an upper estimate with additive constant
depending only on N and displacement. The maps vary; this is explicitly
not an escaping orbit or a counterexample to task.md. The numerical
range includes k=10 through k=10^192. Huge imaginary arguments are
reduced using the exact integer-period identity, not floating-point
argument reduction. The largest observed annulus modulus is about
69.47; its derivative norm is about 0.002284. These numerical values
are illustrations; the asymptotic proof establishes the limiting claims.

The independently derived polynomial_equality_limits.md proves that
exactly norm-preserving polynomial pushforward satisfies
m(q)-2>=d*(m(p)-2), where m counts FINITE poles. Its two tests pass:
the Chebyshev pullback identity is checked exactly for degrees 1-40,
and 1,788 admissible ramification-count states satisfy the inequality.
The finite-pole qualification and the failure for infinite-mass
annular differentials are recorded explicitly. These seven new tests
bring the total auxiliary test count to 30; they do not resolve D12.

For the fixed-map degeneration (E8), the input annulus surrounds 0 and
t, while the output annulus surrounds the other pair u_R and 1. The
source modulus grows like log(R)/(2*pi), versus R/(2*pi) on the target.
This is a ray in the domain of one pullback map, not its forward orbit.
The fifth exponential-family test checks the formulas and their
sublinear ratio, without evaluating exp(-R) after floating-point
underflow would occur.

The inverse-branch proof and compact-target extension have now been
rechecked at each previously identified analytic issue. The audit is
written in uniform_target_contraction.md, section 6. The independently
derived auxiliary proposition gives recurrence-in-compact-moduli implies
fixed point; it does not supply a compact set containing the orbit.
The four-marked-point reduction uses the two visually checked geometric
facts above to obtain one stable curve from an escaping orbit. Its
annular-efficiency claim (F4) is explicitly unproved. In particular,
the proof does not silently infer a multiplier of one from stability.

Subsequently, the annular-efficiency claim was bypassed in the
four-marked case by the independent proof in four_marked_energy_proof.md.
Two additional source pages were searched in the local text and then
visually inspected individually: BMW.pdf, physical p. 24, final three
paragraphs (the torus/four-marked-sphere correspondence and Teichmuller
isometry); and FMarg.pdf, physical p. 330, printed p. 313, section 11.3.2
(C/Lambda uniformization and translation charts). No figure or table
appears in the portions invoked. The order k>=-1 and the displayed
quadratic-differential statements on the latter page are readable but
are not needed for the new energy estimate. The energy formulas and
Schwarz-Pick boundary inequality were derived independently; they are
not attributed to these two source pages.

Four new local tests pass, bringing the auxiliary total to 34. The
strip model uses rho=3(1-x^2)/4 on [-1,1], integral 1 and squared
L2 norm 3/5; the CDF difference has zero tails at BOTH ends. Exact
rational integration includes the normal energy in each cap collar.
These checks support signs and factors and do not certify the global
proof. The general realization theorem remains unresolved here.

The horofunction alternative was checked against Kar2.pdf, physical
pp. 8-9 (printed pp. 224-225), section 3 and subsection 3.1. These pages
were searched as text and then inspected individually as PNGs. The
unnumbered formulas define l=lim d(f^n x_0,x_0)/n,
h_P=log sup(E_P/Ext_x^(1/2))-log sup(E_P/Ext_x0^(1/2)), and show
h_P(f^k x_0)<=-l*k along an orbit. The stronger displayed inequality
h_P(f(y))<=h_P(y)-l on physical p. 9 is in the argument that explicitly
assumes P uniquely ergodic at the bottom of p. 8. That assumption has
not been proved for the present pullback. Therefore this source does
not justify replacing the one-dimensional boundary argument by a
general pointwise horofunction inequality. Its signs, square roots,
and the factor exp(2*l) were checked; none is used to claim a completed
higher-dimensional proof.

The independently derived slit-annulus model has two passing tests,
bringing the auxiliary total to 36. Its equations are verified in
logarithmic coordinates, including the minus sign in the target
differential, m inverse branches off the target cut, and the real
logarithmic monodromy -2*pi*kappa. It is not an entire map: the source
cut cannot be filled, and one branch is missing on the target cut.
No PDF is cited for this original calculation. The model is a warning
about the scope of local limit arguments, not a counterexample to the
requested statement.

The spiral-slit extension (S8)-(S10) was then derived and checked in a
third test. With c=n^2+i*n and m=n^4+n^2 the two heights equal n and
the coefficient phase |c|^2/c^2 tends to positive 1, while the slit
winds n^2 times. Monodromy still has logarithmic real part -2*pi*n.
The auxiliary total is now 37. This stronger local model does not
remove its stated failure to extend to an entire map.

Two pages of the supplied talk Sch.pdf were also inspected after
searching their extracted text: physical p. 23 (slide numbered 22),
which expressly starts with STRUCTURALLY FINITE transcendental maps,
and physical p. 26 (slide numbered 25), whose thin rational-case
argument uses a bounded number of critical points. The former displays
g_n=integral s_n(zeta) exp(lambda_n p_n(zeta)) d zeta with lambda_n->0;
the latter has 1/r<|z|<r, c dz^2/z^2, and a k:1 annular cover.
These qualifications cannot be dropped for the map in task.md, which
may have infinitely many critical points. No general theorem is
inferred from the slide sketches. Reinke-Thesis.pdf, physical p. 76,
section 5.1 continuing onto section 5.2, was likewise inspected: it
proposes the biset route and polynomial approximation, but does not
supply a general realization criterion. No external papers cited on
these pages were retrieved.

For the univalent-chain reduction, HSS.pdf physical p. 12 was searched
and visually inspected. Its final Remark uses the covering local
isometry and strict hyperbolic contraction of the inclusion after
unmarked preimages are filled. The proof in infinite_univalent_chains.md
extends that argument directly and supplies the finite-length-spectrum
step. No claim is made that the exponential realization theorem on
the same page applies to every entire map.

FMarg.pdf physical pp. 76 and 78 (printed pp. 59 and 61) were then
searched and visually inspected. Proposition 2.8 lists minimal
position, nonisotopy, and a condition on triples; Lemma 2.9 gives
simultaneous isotopy for collections satisfying those conditions.
The new proof uses it ONLY FOR A PAIR, for which the triple condition
is vacuous. Figure 2.8's hyperelliptic-involution example and Figure
2.9's noncanonical triple arrangement were inspected. The latter is
why the proof replaces one intersecting pair at a time instead of
asserting a canonical graph for a whole intersecting collection.
The independent no-poles winding argument checks the sign -1 that
would arise from sending an outer boundary to an inner boundary.

The arbitrary-twist energy extension is independently derived in
twisted_multicurve_energy.md. Its sheared form is
dx=d(Re w)-(k/H)d(Im w); the negative sign preserves transverse periods.
The exact cylinder energy is (p^2/L)(H+k^2/H). On the branched torus a
twist changes tau by 2k, because the sphere annulus has two lifts.
The target comparison requires an error O(1+sqrt(T)+T/H), T=H+k^2/H.
For the admissible model Im(tau_0)=2H+1 and k=H^3, the error divided
by sqrt(T) diverges, explicitly ruling out the smaller claimed bound.
Two additional exact-algebra/model tests pass; the auxiliary total is
39. These are original calculations and are not attributed to a PDF.
The automatic-stability argument in section 5 uses the already checked
covering/short-collar estimates and a direct extremal-length test metric
supported on an intersecting annulus. No new assertion about extending
the map across boundary nodes is used.

The all-source-curves extension in directional_all_curves.md uses
the already visually checked definition in MinskyExt.pdf, physical
p. 6, equation (2.1): supremum over conformal metrics of the infimum
of length squared divided by area. The following paragraph specifies
annular modulus H/L and the reciprocal for the core-curve family.
The flat test metric therefore gives Ext(alpha)>=i(alpha,delta)^2*m
for a crossing annulus of modulus m, and mu(alpha)<=1/Ext(alpha).
No reversed inequality or missing square is used. The two lifted
annuli in the torus energy calculation retain the factor 2.
The two new tests cover 9,189 edge detections in 3,018 laminar
families and 20,480 exact rational torus-energy cases; all pass.
The auxiliary total is now 41. The target multicurve is still fixed,
so these results do not establish the orbit-uniform estimate (U).

DS.pdf physical pp. 12-13 were searched locally and then visually
inspected. Example 4.8, Figure 5, and Remark 4.9 discuss a candidate
efficient sequence near the cosine critical point 0. Both polygonal
and plane panels of Figure 5 were inspected: the caption specifies
six poles, two zeros, and mass 4. The displayed coefficient has
denominator (z^2-a_n^2)(z^2-b_n^2)(z-1), with quadratic numerator.
For g(z)=1-z^2/2 the push-forward displayed on physical p. 13 sums
the coefficients at +sqrt(2-2w) and -sqrt(2-2w), divided by 2-2w.
The signs, square roots, and denominator are readable and agree with
direct differentiation. Figure 4 on physical p. 12 was also inspected;
its exponential radii and qualitative annular depiction are not used
as exact estimates in the new calculation.

critical_cosine_efficiency.md independently proves the phenomenon
with an explicit different family, first four poles and then six.
It does not identify its family with the exact polygonal family in
the source. Its limiting polynomial identity, exact cosine summation,
and the target differential scaling epsilon^4/4 are independently
derived. Two local tests pass, bringing the auxiliary count to 43.
The proof includes an L1 bound on ALL additional inverse branches.
Whether such concentration occurs in an escaping dynamical orbit
is not settled by this example. No newly relied-on content is unreadable.

The fixed-map exponential calculation was extended by taking
L=log(2)-2*pi*i*n in the same analytically continued branch. The target
position is exactly 1/2 at integers n, while the source separation
|1-u_n|=|c|/|log(2)+c-2*pi*i*n| tends to zero. Its source annulus has
modulus log(n)/(2*pi)+O(1). The new test uses the exact integer-period
identity instead of large floating-point exponential arguments.
All six exponential tests pass; the combined count is now 44.
This disproves a GLOBAL height-only moduli estimate for fixed f,
but not the bounded-displacement or single-orbit form of (U).
The calculation uses no new PDF result and does not resolve task.md.

The critical-cosine calculation now also includes an exactly cancelling
odd-numerator differential with the same four symmetric finite pole
locations. This prevents treating the source's geometric pole symmetry
as a sufficient analytic hypothesis. A direct area-formula argument
proves efficiency under mass concentration plus L1 approximate evenness.
The exact cancellation test passes; the critical-cosine file now has
3 passing tests and the combined auxiliary total is 45. None of this
identifies the exact polygonal sequence in DS.pdf Figure 5.

fat_component_budget.md uses the already inspected HSS.pdf physical
p. 24, Theorem 5.2, only for finite-pole fat/thin decomposition. Its
cluster tree is formed from the FINITE marking set, not all deleted
preimages. For V stable components, the count
sum(n_v-3)=N-V-1<=N-2 was independently checked by counting both ends
of each of the V-1 edges. The source-to-target finite-pole inequality
is m_source-2>=d*(m_target-2), with the pullback time direction reversed
when capacities are followed forward along the Teichmuller orbit.

The analytic audit allows only a positive portion of a source piece
to feed a compact part of a fat target component. All bad centers
have vanishing mass, which suffices for selection. Entire inverse
lifts are continued on fixed compact disks of the target component's
universal cover; escaped or colliding marking points avoid their
compact images eventually. The root cases and the actual degree-one
closed lifts are checked before using the previously verified collar
and length-distortion estimates. The result excludes initial FAT mass
in a long efficient window; it supplies no thin-to-thin conclusion.
No additional numerical tests or new unreadable source pages arise
from this argument. The auxiliary test count remains 45.

Further source audit and independently derived diagnostic:

- Thurston-Positive.pdf, physical p. 4, Figure 1 and Definitions 1.7-1.8 /
  Theorem 1.9, and physical p. 5, Figure 2 and equations (1.11)-(1.13) /
  Theorem 1.14, were searched locally and then inspected as PNGs. The
  stretch-factor ratio has target extremal length over source extremal
  length. The graph energy weights the SQUARE of edge multiplicity.
  Figure 2 thickens an edge of length alpha to an alpha by epsilon
  rectangle, with vertex ends glued according to cyclic order. Figure 1
  displays the chain of equivalences for a fixed branched self-cover.
  No extension of that setup to the required infinite graph cover is
  established or invoked here.
- DS.pdf, physical p. 8, Remark 3.6 and Proposition 3.7, were inspected.
  The proposition explicitly assumes the mass condition and strictly
  preperiodic critical points. Its displayed modulus is
  pi*k*exp(k*d_0)/log(3+2*sqrt(2)), with the factor k OUTSIDE the logarithm.
  The new critical-thin example has a periodic critical point and does
  not contradict that proposition.
- Bishop-QC.pdf, physical p. 134 (printed 129), Theorem 1.1, was inspected
  after text search. It asserts f in class B, S(f) contained in D(0,e^rho),
  agreement F=f o phi on Omega(2rho), quasiconstant O(rho^(-2)), and
  conformality of phi^(-1) except on Omega(rho/2,2rho). BOUNDED singular
  set is not FINITE singular set. Physical pp. 160 and 162, also inspected,
  show chapter headings for a folding theorem and Speiser examples but
  no theorem on those pages. An extension to finite-singular-value maps
  cannot be inferred from the stated model theorem. There are also
  unresolved '??' cross-references in the supplied notes; no missing
  theorem is silently supplied from them.

critical_thin_efficiency.md is independent of those source theorems.
For g(z)=pi*cos(z) near c=-pi, the local coefficient is +pi/2 and the
relative fourth-order correction is -1/12. The convergent conjugacy
product is derived directly, including its factor 2^(-k-1). The four-pole
differential has numerator -R^2, and its annular model has coefficient
+1/u^2. The image annulus under the mth iterate has degree 2^m,
coefficient 2^(-m), and logarithmic width 2^m*log(R/r); these factors
cancel exactly in the area integral. The normalized norm bound holds
uniformly over all m, but its poles have infinite forward orbits and
are not the finite postsingular markings in the task.

Three auxiliary tests pass. Root-sum errors were at most 2.3e-15 and
the local-conjugacy relative error at most 1.8e-16 on the recorded
samples. The annular integration is ordinary midpoint quadrature,
not interval certification, and is not used in the analytic proof.
The cumulative count is now 48. The general converse remains unresolved.

An additional calculation within those same three tests derives and
checks the exact annular norm. The orienting double cover has periods
4*i*K(t^2) and 2*K(1-t^2), t=r/R; its flat area is twice the source
quadratic-differential norm. Thus that norm is 4*K(t^2)*K(1-t^2).
The primitive cycle factor, the covering factor two, and the elliptic
PARAMETER convention are explicit in critical_thin_efficiency.md.
This gives an independent check of the two-dimensional quadrature and
corrects its small finite-mesh error. The three tests still pass, so
the cumulative count remains 48. No new general realization assertion
is inferred from this exact calculation.

Reinke-Thesis.pdf physical pp. 45 and 61 were searched and then inspected.
On p. 45, section 3.3.1, the Dirichlet energy weights squared endpoint
differences by CONDUCTANCE, and recurrence is equivalent to the
constant function being in the energy closure of finitely supported
functions. Lemma 3.3.4 gives the shorting implication from a recurrent
shorted network to the original one; the reverse implication is not
assumed here. Lemma 3.3.5 has a divergent SUM OF RECIPROCALS of boundary
conductances, not a divergent sum of conductances. On p. 61,
Lemma 4.2.14 states recurrence for the monodromy action of a Speiser
entire function. The proof uses the extended line complex and its
subnetwork; no recurrence statement for every arbitrary graph is being
inferred. The pages contain no diagrams or tables requiring separate
interpretation. Their formulas are readable. The independent cutoff
lemma in recurrent_graph_cutoffs.md fixes an unoriented-edge convention;
a factor of two from oriented-edge counting has no effect on its claims.

Thurston-Positive.pdf physical p. 31 was also inspected after local
search. Question 7.21 concerns a compatible virtual endomorphism of a
branched self-cover of HYPERBOLIC TYPE. The following paragraph obtains
the p=2 answer by combining Theorems 7.4 and 1, and explicitly remarks
on the absence of a direct proof in that discussion. The preceding
paragraph notes an energy lower bound of one when P has an unbranched
cycle. Consequently neither a universal energy-contraction criterion
nor an independent graph proof of no-obstruction sufficiency is being
imported for the present entire-map task.

The marked cosine calculation was checked against BMW.pdf physical
p. 24 (last three paragraphs: rectangular-torus/four-marked-sphere
Teichmuller isometry) and FMarg.pdf physical p. 330, printed p. 313,
section 11.3.2 (C/Lambda and constant quadratic differentials).
Both page PNGs were inspected again. The Legendre periods 4K and
4iK', norm factor 8, and the second family's norm factor 4 are
independent calculations, cross-checked by direct plane quadrature
and complete inverse-branch sums with tail estimates. K uses the
elliptic parameter, not the modulus. No formula was inferred from
an unreadable equation.

DS.pdf physical pp. 3, 4, 6 and 8 were locally searched and visually
inspected for the one-parameter comparison. Definition 2.1 on p. 3
requires the two critical values to have the same image; Figure 1
has alternating degree-two peripheral cycles on the infinite line.
Definition 2.2 includes the two critical values, their forward orbit,
and infinity; it does NOT add an extra marked critical point 0.
Physical p. 4, Example 2.7, is exactly the portrait of two singular
values entering one regular fixed point, with critical preperiod 2
and period 1. The unnumbered metric equation on p. 6 uses log K_qc,
so our half-log distances double when compared to that paper.
Proposition 3.7 on p. 8 explicitly assumes the mass condition; its
iteration count is the sum of critical preperiod and period. The
new example violates the proposed conclusion only if that assumption
is removed. Remark 3.6's suggested uniform critical-mass-loss route
cannot hold with a fixed iterate count in these actual marked windows.
No claim is made against the theorem with its stated hypothesis.
All relevant diagrams, signs and factors were readable.

The tree-bundle gap-closing and essential-action normalization in
bounded_tree_competitors.md and essential_tree_energy_normalization.md
are independent derivations. Their only source inputs are the already
audited recurrence statement and elementary covering classification.
The graph energy counts unoriented edges once. Test loops use squared
traversal multiplicities divided by conductance in their Cauchy-Schwarz
constant. Normalization is relative to a fixed positive graph energy;
no equality with a varying conformal extremal length is assumed.
The new edge-by-edge tests passed on 1,200 examples. The greatest
floating-point increases were about 3.13e-13 on line bundles and
2.28e-13 on tripod bundles, consistent with rounding at the tested
coordinate scales. The analytic inequalities, not these finite tests,
prove nonincrease. The cumulative auxiliary count is now 62.

BCT.pdf physical pp. 17-18 were searched locally and inspected as
PNGs for the finite-forgetting estimate. Lemma 2.6 explicitly takes
S'=S\Q with Q FINITE and q=#Q. Equation (2.5), on physical p. 17,
reads
  1/ell - 1/pi - (q+1)/L < sum_i 1/ell_i'
                             < 1/ell + (q+1)/pi.
The length threshold is L<2*log(1+sqrt(2)). The proof on physical
p. 18 decomposes a collar into at most q+1 annuli, separating the
pieces of modulus <=pi/L from those >pi/L. The minus signs, q+1
numerators, and distinct denominators L and pi were verified from
the images. Equations (2.3)-(2.4) on p. 17 give respectively
mod A<=pi/ell and mod collar>pi/ell-1. There are no diagrams on
these pages. No infinite-puncture version is inferred from this
finite count; a growing count can make its error comparable to
the full annular height.

HSS.pdf physical p. 8, Section 3.2, and BMW.pdf physical p. 12 were
searched locally and visually inspected for the displacement
variation argument. BMW's unnumbered distance formula is (1/2)log K,
and its displayed affine matrix is diag(lambda,1/lambda), with
lambda=sqrt(K). HSS's distance line instead uses log K; its cotangent
description is by integrable quadratic differentials with the L1
norm. variational_displacement_reduction.md explicitly uses the
half-log convention and pairing Re integral(q*mu), so a unit initial
differential pairs to one with mu=conj(q)/|q|. The variational penalty
selection and balanced-fat argument are independent derivations;
neither is attributed to these source pages. No diagrams occur on
the two pages. The displayed fractions and matrix entries were clear.

The endpoint first-variation signs and adjoint direction were checked
in 450 half-plane affine-map examples against independent central
finite differences. The tests also include inward near-stationary
directions for a map with an interior fixed point: small gradient
alone is not global minimality. The graph relative-error counterexample
was checked by a finite-path linear system and exact rational bounds;
the largest relative difference from its energy formula was about
2.17e-16. These five checks bring the total to 67 passing auxiliary
tests. The graph model is not claimed to come from an entire map.

FMarg.pdf physical pp. 354-355 (printed pp. 337-338), Proposition
11.17 and its proof, were searched and inspected for the pairing,
half-log metric, and compact-ball argument. The displayed pairing
is integral(phi*mu*|dz|^2); the distance is (1/2)log K. The initial
differential coordinate has norm (K-1)/(K+1)=tanh(d), so a finite
closed metric ball maps to a compact ball strictly inside the unit
ball. The page prints a strict inequality between (K-1)/(K+1) and
(1/2)log K while saying K>=1; at K=1 both sides are zero, so the
strict version has that harmless endpoint exception. The proof's
bounded-away-from-one consequence does not depend on strictness at
K=1. These pages state the closed-surface setting; our use for the
finite marked sphere explicitly uses its corresponding integrable
quadratic-differential Teichmuller coordinates. No source is claimed
to prove a new infinite-cover extension here.

Hat.pdf physical pp. 123-124 (printed pp. 114-115), Corollary 2.15,
was searched and visually checked for Brouwer's fixed-point theorem
in dimension n. The no-retraction proof uses reduced H_(n-1) of the
sphere and disk; the inclusions and the degree n-1 were readable.
The homology sequence displays on those pages were inspected; no
geometric figure is needed for the application. The radial map in
radial_resolution_ray.md is used only as a continuous retraction,
never assumed nonexpansive.

Wal.pdf physical pp. 1, 5, 6, and 30 were searched and inspected for
the radial energy route. Theorem 1.1 on p. 1 has e^(-2t) on the left
and a sum of i(G_j,F)^2/i(G_j,H(q)) on the right, with unit area
explicit in its hypothesis. Page 5 scales V by K and H by 1/K and
uses t=log K; that K is the linear stretch, not the quasiconformal
dilatation K^2 in our half-log convention. Page 6, Lemma 3.2, has
the lower-bound sign >=. Theorem 7.12 on p. 30 requires both
convergence of initial differentials and the stated condition on
indecomposable-component limits. These are finite-area statements;
no infinite-area extension is attributed to the paper. There are
no diagrams on these pages, and all relevant exponents, indices,
and denominators were readable.

HM.pdf physical pp. 2-4 (printed pp. 222-224) were searched and
inspected for the finite-type tree-energy derivation. The setup on
p. 2 is a compact surface of genus g>1 without boundary. The Main
Theorem on p. 4, Chapter I, Section 2, is the homeomorphism E_F->Teich.
The paper takes horizontal foliations, and our vertical version
uses -Q. Figure 1 on p. 3 was inspected: rectangles A, B, C are
glued into the illustrated three-prong local model; the text gives
k+2 rectangles at a zero of order k. The needed punctured-surface
statement is instead invoked from Ant.pdf physical p. 6, Theorem
5.1, after the finite-type definitions on p. 5; these two pages were
also searched and inspected. They explicitly give at most simple
poles, the L1 cotangent norm, the half-log distance, the identity
Ext_X(F(q))=||q||_1, and the vertical/horizontal flow scaling. No
finite-cover descent is assumed. Wal.pdf p. 6, Lemma 2.1 supplies
the extremal-length duality used for the energy lower bound. No
unreadable detail was used.

For the directional-energy argument, local text searches located
MiyInt.pdf physical pp. 20-21, equation (7.1), Lemma 6.1, Proposition
7.1 and equations (7.5)-(7.9); the page images were then inspected.
The equicontinuity estimate (7.5) is readable. In (7.1) on p. 20,
the first expression has an outer square-root exponent, but the
printed second expression appears to omit the square root on its
last extremal-length factor. In (7.9) on p. 21 an intermediate
extremal-length term similarly appears without the exponent.
These are readable printed discrepancies, not guessed OCR repairs.
The proof used here instead derives its normalization directly from
Wal.pdf physical p. 6, Lemma 2.1, whose squared intersection and
extremal-length denominator were inspected again. No diagram or
table occurs on the Miyachi pages used here.

Wal.pdf physical pp. 28 and 30 were searched and inspected for the
Strebel radial criterion. Lemma 7.8 on p. 28 permits repeated scalar
multiples of the same indecomposable foliation in its sum. Lemma
7.9 has the grouping inequality (sum g_j)^2/(sum h_j)<=sum g_j^2/h_j,
with positive denominators, and states when strictness occurs for
some test foliation. Theorem 7.12 on p. 30 requires BOTH convergence
of unit differentials at one base and the condition on limits of
their indecomposable vertical components; its proof treats vanishing
components separately. radial_strebel_obstruction.md uses convergence
of the Walsh functions as an explicit assumption, never drops that
condition, and separately proves the one-cylinder case by squeezing.
The exponents, summation indices, and inequality directions were
clear. There are no figures on these two pages.

The four new checks in test_directional_energy.py passed. The
independent triangular finite-element solution differs from the
tilted-annulus minimum by at most 1.75e-14 relatively. Strip-average
quadrature agrees with (2T*coth(2T)-1)/T^2 and tends to zero; 600
tripod barycenter comparisons obey the average-distance bound.
The grouped-profile matrix counterexample is checked with exact
Fractions. It is only an algebraic warning, not an entire-map
counterexample. The current auxiliary test total is 71.

Str.pdf physical pp. 61-62 (printed pp. 50-51) and physical p. 72
(printed p. 61) were located by local text searches and inspected
as PNGs for the recurrent-flow issue. Theorem 11.2 on physical
p. 61 is in Section 11, Compact Surfaces. Its proof on physical
p. 62 explicitly uses the bounded total length of all finite
critical trajectories to terminate its gap construction. Figure
28 on physical p. 61 shows the turn around a first-order pole P,
with transverse intervals beta_0 and beta_1 and opposite crossing
directions. Figures 29-30 on physical p. 62 show the adjacent
rectangle and the ordered transversal gaps I_1,I_2, points Q_1,Q_2,
and endpoints P_1,P_2 approaching P. These were inspected rather
than inferred from OCR. Theorem 13.1 on physical p. 72 assumes a
holomorphic differential of finite norm on the arbitrary surface;
the finite-norm hypothesis is explicit. The pulled-back Q has
infinite norm. Its measurable restriction to an invariant set is
not holomorphic, so neither result establishes the missing
measurable-to-topological step. The pages and figures were readable;
no higher-resolution crop was needed for the invoked scope check.

radial_base_energy_balance.md uses the finite-type energy and
foliation conventions already inspected in Ant.pdf physical pp.
5-6, Theorem 5.1, and Wal.pdf physical p. 6, Lemma 2.1. Its
quantitative calibration estimates are independent derivations,
not claims attributed to those sources. Two finite-model tests
passed, with maximum quasiconformal candidate-energy identity error
5.684341886080802e-14. The current auxiliary test total is 73.
No new unreadable source content was used for these calculations.

HSS.pdf physical pp. 30-31 were read in extracted text and then
inspected as individual PNGs. Section 6 explicitly identifies its
use of the precise exponential function. Proposition 6.1 on p. 30
has 0<||q||_C<infinity and concludes a_n->0 with the affine target
scaling a_n*exp(b_n)*z+exp(b_n). Its continuation on p. 31 uses
exp(2z)=(exp z)^2 and the inequality for the Q-iterate pushforward,
Q(z)=z^2. Proposition 6.2 has r_n<R_n^*<R_n, R_n^*->0, and the
mass ratio tending to one; its new radii are |exp(z_n)|*r_n and
|exp(z_n)|*R_n^*. These factors, indices, and inequalities were
readable. There are no diagrams or tables on these pages. The
independent lemma in subharmonic_phase_rigidity.md is not claimed
to provide the generalization missing from Section 6.

The polynomial approximation in polynomial_phase_warning.md is
derived from Cauchy integrals and explicit uniform geometric-series
pole moves, independently of external approximation references.
Its numerical diagnostic initially failed at degree 20; the retained
error threshold passes at degree 36 in an adapted polynomial basis
with condition number about 31.21. The finite test validates only
the two-disk calculation. No new PDF theorem or unreadable content
was invoked. The current auxiliary count is 74 passing tests.

invariant_density_calibration.md uses the already derived
flow-averaging inequality and independently checks its extension
to the finite-energy Hubbard-Masur collapse by cutoffs. Its complex
pushforward calculation distinguishes the real Jacobian |g'|^2
from the quadratic derivative (g')^2. The orientation-cover area
and energy factors are both two. Two finite cyclic-cover tests
passed, including a zero-defect nonergodic model whose pushed
density is not uniform. No new PDF result or unreadable content
was invoked. The current auxiliary test total is 76.

MiyInt.pdf physical pp. 27 and 29 were searched as extracted text
and inspected as individual PNGs. Proposition 9.1(3) on p. 27
states that a boundary null space contains a nonzero measured
foliation. Lemma 9.2 on p. 29 requires vanishing on the MF null
set of a simple curve or uniquely ergodic foliation G, and gives
E_p(F)=t*i(F,G) with t>0. E_p is the square-root extremal-length
profile, so uniquely_ergodic_radial_profile.md explicitly squares
this conclusion for its energy profile J. The adjacent proposition
about quasi-inverses is not invoked for the noninvertible pullback.
There are no diagrams or tables on these pages.

Kar2.pdf physical p. 7 (printed p. 223), Section 3, was searched
and inspected for Kerckhoff's formula. It has the factor 1/2 in
front of log and the ratio Ext_x(alpha)/Ext_y(alpha). The reversed
ratio used in the derivation follows by symmetry of distance.
The application also uses the previously inspected duality in
Wal.pdf physical p. 6, Lemma 2.1. No new unreadable content was
used, and no Julia-Caratheodory extension theorem is assumed.

The two new checks in test_uniquely_ergodic_profile.py passed in
0.137 seconds. They verify factors and signs in affine half-plane
models and an exact disconnected-product identity; neither model
is asserted to arise from an entire Thurston pullback. The proposed
marked stability in almost_intersection_stability_gap.md remains
explicitly unproved. The current auxiliary test total is 78.

Ant.pdf physical p. 13, Proposition 7.2 and equation (7.3), was
searched and visually inspected. The formula is the sum of
|Re(exp(i*theta/2)*v_i)|, with the half-angle and absolute values
explicit. The proof computes intersections on flat geodesic
segments and expressly uses length-minimizing representatives
when simple poles prevent an attained geodesic. Only this
projection-of-length calculation is used in
fat_pole_configuration_control.md; no uniqueness of a cylinder
core or uniform saddle-connection count is needed. There are no
figures or tables on p. 13. MinskyExt.pdf physical p. 6 was also
reinspected: equation (2.1) uses squared curve length over area,
and the annular paragraph gives modulus H/L and reciprocal core
extremal length. All relevant signs and fractions were readable.

global_extremal_gradient.md independently derives the two energy
bounds, their uniform Taylor remainder, and the sharper optimized
covector estimate. It uses the previously audited finite-type
Hubbard-Masur/energy conventions; no additional PDF theorem or
unreadable content is invoked. The unit-modulus Beltrami pullback,
the minus sign for the vertical companion, and the factor 1/2 in
log extremal length are explicitly checked. Two local tests passed
in 0.566 seconds: maximum scalar optimization error
5.568462357885551e-16 and maximum half-plane central-difference
gradient error 2.2788548825758426e-11. The current auxiliary total
is 80; none verifies the full characterization.

The leaf-pair route used local text searches followed by individual
PNG inspections of Ant.pdf physical pp. 5 and 11 and DLR.pdf
physical pp. 8-11 and 14-15. Ant p. 5 footnote 3 specifies finite
Whitehead moves followed by a transverse-measure-preserving
isotopy. Ant p. 11 states q -> (F(q),F(-q)), area equal to their
intersection, diagonal factors exp(t),exp(-t), and the extremal
length exponent 2(t-s). Theorem 7.3 there concerns actual geodesics;
it is not applied to the image of a ray under the pullback.

DLR p. 8 (printed p. 238), Section 2.1, expressly makes the
punctured universal-cover completion a geodesic CAT(0) space and
the completed projection infinitely branched at the markings.
Remark 8 on physical pp. 9-10 (printed pp. 239-240) requires
angles at least pi, including the single finite angle at a
completed puncture; it preserves homotopy data in the lifted
representative. Lemma 9 on pp. 10-11 has
ell_q=(1/2)*integral_0^pi i(nu_q^theta,alpha)dtheta,
where nu_q^theta uses exp(i*theta)*sqrt(q), so its angle is not
the half-angle parameter of exp(i*theta)q. The paragraph after
the proof on p. 11 counts essential intersections by linked
endpoints for curves. leaf_pair_area.md independently supplies
the generic-leaf extension and its area count.

DLR pp. 14-15, Section 2.6, treats punctures as holes and uses a
convex cocompact hyperbolic model. Lemma 14 on p. 15 is about
proper paths; it is not asserted to be a theorem about arbitrary
recurrent leaves. No figures or tables occur on these inspected
pages. All relevant formulas and hypotheses were readable.

The two finite-model checks in test_leaf_pair_core_models.py
passed in 0.852 seconds. They check 5,400 cone pairs and 1,110
finite grid cores, with maximum cone Manhattan-distance identity
error 3.197442310920451e-14. The current auxiliary total is 82.
They do not test the generic-leaf count or marked exhaustion.
The new UE radial exclusion is a mathematical argument depending
on those derived lemmas; the full characterization remains open
in this work.

radial_busemann_sandwich.md and directional_minimizer_speed.md
are independent deductions from the previously audited radial
profiles, duality, and midpoint/flow estimates. The new speed
calculation explicitly retains the degree-two orientation cover:
||A_u||^2=2V(u), and the midpoint defect coefficient is 1/8
before solving for the squared L2 difference. The pushed-density
comparison uses real area measures and the scalar covector ratio,
not a quadratic-tensor Jacobian substitution. The non-UE maximum
function is kept distinct from logarithmic extremal length.
No new PDF result or numerical test is invoked for these lemmas
or the near-minimum ergodic exclusion. The auxiliary total is 82.

invariant_reweighting.md is an independent finite-partition
energy calculation. Its coordinate change stretches the horizontal
coordinate by k_i, so the two energy coefficients are 1/k_i for
horizontal derivatives and k_i for vertical derivatives. The
entropy calculation retains the constraint sum A_i k_i=1 and has
multiplier 1+epsilon. Only strictly positive weights are used.
The vertical companion and full displacement after reweighting
are explicitly uncontrolled. No additional source result or
unreadable material is invoked; the auxiliary test total is 82.

New Busemann-profile source audit: local text searches preceded
visual inspection of Wal.pdf physical pp. 1-3, 21, 26, and 31-33.
Theorem 1.1 uses a squared intersection numerator divided by
i(G_j,H(q)); the profile itself is its square root. Theorems 1.3
and 1.4 identify the two compactifications and characterize
Busemann points. Theorems 1.7-1.8 give modular representatives
at each base. The almost-geodesic definition on p. 21 uses the
later time parameter t; the new proof shifts by the finite
distance offset before applying it. Proposition 5.1 retains the
base normalization and detour cost. Lemma 7.6 on p. 26 includes
zero coefficients in a fixed compatible foliation cone.

Lemma 8.1 on p. 31 separates projectively distinct compatible
indecomposable foliations by arbitrarily large intersection
ratios. Correction from the final image audit: the printed
Lemma 8.2 statement correctly displays E_q^2/E_q'^2, agreeing
with its proof on p. 32. The earlier claim here of an unsquared
ratio was a reading error in these notes. In the proof of
Theorem 8.3 on p. 32, the first display
has Psi_(E_q') where the next line and Proposition 5.1 require
Psi_(E_q). The support-inclusion direction in Theorem 8.3 and
the two half-log maxima in Corollary 8.4 were checked. These are
readable formulas; only the indicated Psi subscript discrepancy
is present here, not the previously alleged Lemma 8.2 discrepancy.
There are no figures or tables on the inspected pages.

Three new local diagnostics pass in 1.425 seconds. They check
the almost-geodesic time shift, a finite-offset path with
unbounded transverse displacement, and the positive-cone detour
inequality with its scalar offsets. Maximum half-plane identity
error: 5.276808072381752e-15. Maximum matrix inequality violation:
8.881784197001252e-16. A reducible matrix explicitly has no
positive left Perron vector on its positive right support.
Current total: 85 auxiliary tests. No numerical verification of
the realization theorem is claimed.

For busemann_component_areas.md, Wal.pdf physical pp. 6-7 were
searched and visually inspected again. Lemma 3.2 states
exp(-2t)Ext_(R(q;t))(F)>=E_q(F)^2. Its proof on p. 7 explicitly
uses mutually singular ergodic transverse measures and has area
sum_j rho_j^2 i(G_j,H(q)); the metric-length lower bound has
exp(t), which squares to the exponent 2t in extremal length.
There are no figures or tables and no unreadable details.
The area-gradient, convex minimization, and subsequent spectral
deductions are independent derivations. They do not establish
the missing lower bound rho>=1.

One new convex-model test passes in 0.834 seconds, using 16
weighted Lp approximations to a maximum and powers up to 4096.
The maximum final area L1 error is 0.0032953641028310634, and
the maximum first-order residual is 3.6794567215281404e-7.
The models include zero limiting component areas. They are not
calculations on Teichmuller space. Current auxiliary total: 86.

For adapted_base_for_boundary_face.md, MiyInt.pdf physical p. 29
was searched and visually inspected again. Section 9.3.1 states
that uniquely ergodic measured foliations are dense in MF. It
is used only to perturb a freely chosen auxiliary horizontal
foliation, after its intersection vector has been constructed
from actual quadratic differentials. It is NOT used to assert
that a Brouwer-selected radial limit is uniquely ergodic. The
quasi-inverse assumptions in the adjacent Proposition 9.3 are
irrelevant and are not imported. The statement is readable and
there are no figures or tables on that page. No test was added;
the auxiliary count remains 86.

Final assembly: transcendental_thurston_proof.md contains the complete
independent argument, with proof_audit.md recording dependencies and
scope. The record-predecessor construction closes the last eigenvalue
gap. Its new half-plane diagnostics, test_record_orbit_boundary.py,
pass both tests in 0.154 seconds. The finite-record limit error is
4.0000001311213396e-8; the operator-offset error is
2.7755575615628914e-15; both tested inequality violations are zero.
The cumulative record is now 88 passing auxiliary tests. These are
not numerical verification of the general analytic theorem.

In the final source pass, local text search preceded reinspection of
Wal.pdf physical pp. 1, 26, 31-32, HSS.pdf physical p. 24, DLR.pdf
physical p. 8, MPR.pdf physical pp. 16 and 34, and MiyInt.pdf physical
p. 12. The last page's equations (2.6)-(2.9) confirm intersection
duality, the one-half logarithm, the extremal-length ratio and the
factor exp(2d). The main manuscript cites its equation (2.8) for
the metric formula. All relevant content was readable; these pages
contain no diagrams or tables needing an additional interpretation.

The final image check corrected a mistake in the earlier notes:
Wal.pdf physical p. 31, Lemma 8.2 DOES print the squared profile
ratio. The wrongly alleged missing squares have been corrected
above and in the affected derivation/checkpoint. The separate Psi
subscript discrepancy in the p. 32 proof is readable and does not
affect the formula used. Intermediate inconsistent displays on
Wal.pdf p. 23 are not used for the metric normalization.

The conclusion is an independently derived proof under the task's
stated assumptions. The supplied references' statements that the
general converse was open remain evidence about those documents;
no later literature or external verification was consulted.
