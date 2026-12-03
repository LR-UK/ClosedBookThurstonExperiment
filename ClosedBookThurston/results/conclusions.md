The full assertion in task.md is proved in the assembled manuscript
[transcendental_thurston_proof.md](transcendental_thurston_proof.md).
The independent proof establishes that absence of Thurston obstructions
implies a fixed point of the pullback, and hence a transcendental entire
realization with the required marked isotopy. The converse is included.

The closing argument uses record predecessors of an escaping orbit to
force an invariant compatible foliation face with spectral radius at
least one (Lemma 5). Directional energy, component-area selection, and
marked finite-area comparison show that an unobstructed entire map
cannot have such a face (Lemma 11). The audit and source-scope record
are in [proof_audit.md](proof_audit.md). The cumulative diagnostic
record is 88 passing auxiliary tests; those tests do not verify the
general analytic theorem.

The material below is the historical progress record and retains its
earlier unresolved statements. They are superseded by the manuscript
and the final audit above. The supplied references themselves describe
the general converse as open:

- Prochorov-Thesis.pdf, physical p. 61, Remark 2.2.27: a Thurston multicurve obstruction prevents realization in infinite degree; “whether the converse is true remains unknown.”
- MPR.pdf, physical p. 3, introduction: the general obstruction problem for transcendental entire Thurston maps remains open.

The adopted conventions are orientation-preserving topologically holomorphic plane maps, \(P_f=\bigcup_{n\geq0}f^n(S_f)\), and sphere marking \(A=P_f\cup\{\infty\}\), with infinity fixed by the marking maps. Essential curves have at least two marked points on each side. A Thurston obstruction is a stable multicurve whose matrix of sums of reciprocal degrees has spectral radius at least one. References: MPR.pdf, physical pp. 9–13, Definitions 2.2, 2.7, 2.14–2.15; Prochorov-Thesis.pdf, physical pp. 59–61, §§2.2.4–2.2.5.

The parabolic hypothesis in the question supplies the standard pullback construction, not a fixed point. See MPR.pdf, physical p. 11, Definition 2.9 and Remark 2.10, and physical pp. 15–16, Propositions 2.21 and 2.24.

A full argument for the necessary direction is in derivation.md: realization gives a fixed point of a locally contracting pullback, which attracts every orbit. A multicurve with eigenvalue at least one instead gives nonempty forward-invariant regions with annuli of arbitrarily large prescribed moduli, disjoint from a neighborhood of that fixed point. This is impossible. The argument checks infinite-degree preimages and the equality case at eigenvalue one.

The further proof in levy_reduction.md shows that every recurrent component of a multicurve matrix is a weighted cycle. Consequently an obstruction exists exactly when a Levy cycle exists. In the absence of obstructions all multicurve matrices satisfy the uniform bound \(\rho(M_\Gamma)\leq2^{-1/(|P_f|-2)}<1\), for \(|P_f|\geq3\). This improves combinatorial control but does not itself bound the pullback orbit.

The independent analytic arguments establish uniform strict cotangent
contraction when the target markings stay in a compact configuration set,
even when the source markings degenerate. It follows that recurrence of
a pullback orbit in a compact moduli set implies a fixed point. Thus the
remaining case is an orbit that eventually leaves every compact moduli
set. With four sphere markings, such an orbit has one canonical short
curve. The new closed-form energy proof shows that this curve has a
degree-one lift, and hence is an obstruction. This completes sufficiency
for at most three finite postsingular points, using the independent
compact-configuration lemma. The arbitrary-marking case is still open
in this work.

For any number of markings, sublinear_modulus_reduction.md now proves
that the full sufficiency assertion follows from the explicitly stated
estimate (U): closed-lift contributions must bound new inverse curve
lengths up to an error sublinear in the largest inverse length. A
finite window at a first large record handles changing curve classes
using one matrix. Estimate (U) itself has not been proved, so this is
a conditional reduction rather than a completed characterization.

The general implication from absence of multicurve obstructions to existence of a fixed point remains unproved here. The local tests demonstrate why neither local contraction nor locally uniform approximation by maps having fixed points, alone, supplies that missing implication. The half-plane examples used for this purpose are not proposed counterexamples to task.md.

Saved outputs:

- derivation.md: definitions, necessary-direction proof, attempted routes, and exact unresolved implication.
- levy_reduction.md: disk-lift and nesting arguments, obstruction-to-Levy reduction, and uniform spectral gap.
- test_levy_graphs.py and levy_graph_test_results.json: five additional passing checks, including exhaustive examination of 262,144 abstract graphs on four laminar families and an exact check of the uniform matrix-power bound. These are auxiliary checks, not a search over entire functions.
- analytic_derivation.md: the inverse-branch proof of compact-configuration contraction and the deduction that recurrence in compact moduli implies a fixed point.
- uniform_target_contraction.md: the extension allowing degeneration of the source markings while keeping the target markings in a compact configuration set, with an explicit audit of the analytic steps. It does not exclude escape of the target configurations.
- pending_extension.md: the technical questions and unresolved thin-to-thin case in this approach.
- pushforward_models.md, test_pushforward_models.py, and pushforward_model_results.json: exact sine pushforward and thin-annulus calculations, with three additional passing tests and explicit series tail bounds.
- degenerating_exponential_family.md, its Python script, tests, and JSON output: realized exponential maps with deep annuli having no closed lifts and fixed-point derivatives tending to zero. Six tests pass. Two fixed-map paths show logarithmic new-node growth; one keeps the target configuration constant while its marking twists. Both have unbounded displacement. These limit global annulus estimates and the naive boundary-stratum extension; they are not counterexamples to the requested theorem.
- polynomial_equality_limits.md and its tests: an independent finite-pole-count bound for norm-preserving polynomial limits, sharp on Chebyshev examples. Two tests pass, including 1,788 ramification-count states. The lemma does not apply to infinite-mass annular models.
- four_marked_points_reduction.md: a canonical stable curve for an escaping orbit in the first positive-dimensional case, and the historical unproved annular-efficiency route, now bypassed in that dimension.
- four_marked_energy_proof.md: the completed four-marked special case. A compactly supported closed-form construction gives inverse-degree cylinder contributions and O(sqrt(H)) strip errors along a fixed cusp family. An elementary Schwarz-Pick inequality forces the stable lift to have degree one. This does not give the uniform orbit estimate for changing curves.
- test_cylinder_energy.py and cylinder_energy_results.json: six passing checks of periods, primitive support, torus energy, the double-lift factor, collar costs, the boundary-inequality sign, sheared-cylinder energy, and the necessary error term for arbitrary twists.
- fixed_multicurve_energy.md: the corresponding matrix estimate for an arbitrary fixed stable multicurve, with fixed complementary surfaces and twists. Four selected markings detect each dual-tree edge separately. Uniformity over an escaping orbit is still missing.
- twisted_multicurve_energy.md: the extension to arbitrary twists, using torus period energies. Escape with fixed stable pinching curves and compact complementary marked structures forces an obstruction. Changing curve classes or escaping complementary markings are not covered.
- directional_all_curves.md: for a fixed target cylinder family, only essential closed-lift classes can have source annular height of linear order. Every other source curve, including varying classes, has a common O(sqrt(H)) bound. Stability is unnecessary. Iterated leading heights tend to zero on each fixed rational ray, with an essential order-of-limits qualification. Two detector/energy tests pass in test_four_mark_detectors.py.
- critical_cosine_efficiency.md: an explicit norm-efficient sequence concentrating at a cosine critical point, including a six-pole, two-zero version. A companion odd differential with the same symmetric finite pole locations instead cancels exactly. Three tests pass; norm limits are proved analytically. The construction demonstrates the local phenomenon suggested by DS.pdf, Example 4.8, without asserting occurrence in a pullback orbit or identifying the paper's exact polygonal sequence.
- fat_component_budget.md: the audited extension to fat target components, allowing other markings to collide or escape. A finite pole budget and short-curve argument exclude initial fat mass in sufficiently long norm-efficient windows for an unobstructed map. Purely thin degeneration remains unresolved.
- critical_thin_efficiency.md: an actual entire example, g(z)=pi*cos(z), with four-pole differentials concentrating at its superattracting fixed point and retaining asymptotically full norm uniformly over all iterates. Their poles have infinite forward orbits and are not postsingular markings, so this is not a counterexample. Three new checks pass in test_critical_thin_efficiency.py.
- univalent_chain_reduction.md: any infinite essential degree-one pullback chain forces a Levy cycle. Bounded hulls of intersecting pairs provide the finite marked-set growth argument. Levy-freeness passes to iterates, and essential iterated-lift degrees tend to infinity for each fixed starting curve; no uniformity over all curves is claimed. infinite_univalent_chains.md gives the direct hyperbolic necessity argument and records the now-excluded counterexample route.
- slit_annulus_model.md and its three passing tests: exact norm-preserving models on slit domains with comparable annular heights and shrinking inverse branches. A spiral variant even has coefficient phase tending to positive 1. Their nontrivial monodromy exposes the missing global condition; these are explicitly not entire maps or counterexamples.
- sublinear_modulus_reduction.md: a conditional proof of the full sufficiency direction from the explicitly unproved estimate (U). A fixed matrix over a finite record-height window handles changing short curve classes; the missing step is analytic control of the error.
- annular_surplus_certificate.md: if an unobstructed orbit escapes, infinitely many steps have a positive discrepancy from the closed-lift height estimate at least a fixed fraction of the largest height. This is a necessary quantitative witness, not a construction or exclusion of one.
- recurrent_graph_cutoffs.md and tree_valued_cutoffs.md: recurrence gives uniform finite-support approximation for fixed-boundary scalar energies and for bounded tree-valued boundary problems. The latter also holds equivariantly when the outside monodromy fixes a common point of the tree; unrestricted nontrivial actions are not covered. compact_core_energy_route.md records the unresolved covering, boundary-control, and energy-obstruction issues in applying these lemmas to realization.
- thin_models_to_cylinders.md and thin_geodesic_rigidity.md: all-thin finite-pole models yield actual long flat cylinders carrying their mass; a fixed Teichmuller ray with asymptotically full cylindrical area must be Strebel. No identification of efficient derivative covectors with the ray differential, or of a general pullback orbit with such a ray, has been proved.
- duality_degeneracy_example.md: an eight-marked-point example shows that an almost norming covector can have only thin mass while the direction's defining differential has fat mass 1/2. Thus the missing identification cannot be inferred uniformly from almost norm equality alone.
- peripheral_tree_core.md: outside a fixed finite part of the monodromy graph, the induced action on a curve-dual tree fixes a vertex. Recurrence therefore gives finite-support approximation in that equivariant class. bounded_tree_competitors.md bounds optimizing boundary values without increasing any edge energy; essential_tree_energy_normalization.md makes the approximation uniform relative to a fixed positive baseline graph energy. Conformal comparison and an energy-to-obstruction criterion are not proved.
- marked_cosine_thin_windows.md: explicit realized maps, including one in the family lambda*cos(z) with critical preperiod 2, have arbitrarily long norm-efficient pullback windows with actual postsingular poles and bounded displacement. Their stable curve has degree two and its height decreases. This disproves a stronger uniform-derivative estimate, including DS.pdf Proposition 3.7 with its mass condition deleted; it does not contradict that proposition as stated or the requested characterization. Eight example checks pass, in addition to three new tree-cutoff checks.
- research_checkpoint.md: the current proof state and exact remaining analytic problem; additional_test_report.txt records the additional local checks.
- graph_to_conformal_gap.md: the precise remaining steps between the uniform graph-energy lemmas and conformal degeneration, including the changing normalization and the still-missing energy-to-Levy implication.
- relative_tree_energy_counterexample.md: one essential curve-dual action on a recurrent graph has uniform additive truncation error but unbounded relative error for degenerating positive weights. This disproves a proposed extension of the abstract graph lemma, not the characterization. Three independent finite-path and rational-bound checks pass.
- variational_displacement_reduction.md: a proper penalty minimization gives nearly stationary displacement points whose actual initial and pushed terminal differentials are L1-close. Equality of the endpoint fat capacities then excludes fat mass in an unobstructed case. The displacement directions themselves become fully cylindrical, but closed annular transfer remains unproved. Two half-plane first-variation checks pass.
- radial_resolution_ray.md: a radial Brouwer argument gives outward points at every radius and a fixed ray with finite total derivative length defect. It also gives nearly outward, nearly stationary points when the displacement infimum is positive. The different rays and displacement directions have not been uniformly identified.
- radial_energy_route.md: exact extremal-length identities for the horizontal and vertical companion foliations give a fixed-normalization test at the outward points. Its subsequent variational and fixed-Strebel advances are recorded in the following files.
- foliation_tree_energy.md: derives the finite-type conformal identity between foliation-dual-tree Dirichlet energy and extremal length, with its normalization and source scope. It does not equate that energy with a discrete network model.
- directional_energy_limit.md: proves that along a fixed target ray the normalized source extremal length converges to the infimum of vertical directional energy on the fixed finite marked source. A fixed-test-map argument gives upper semicontinuity as the initial differential changes; extremal-length duality controls changing test foliations. No finite-area hypothesis is imposed on the pulled-back differential.
- strebel_directional_energy.md: evaluates that infimum exactly for a fixed vertical Strebel direction as the reciprocal-degree sum over essential closed lifts. Sliding tree barycenters show that universal strip components have zero directional-energy infimum, with finite conformal energy and gluing checked.
- radial_strebel_obstruction.md: outward radial sequences whose limiting Strebel differential also has convergent Walsh profiles force a Levy cycle. A one-cylinder limit needs no additional profile assumption. Minimal components and general multicomponent profile degeneration remain unresolved.
- The same file shows that a general Strebel radial limit yields a finite stable hull and, if unobstructed, has limiting displacement at least log(2)/(2(|P|-2)). Thus bases with smaller displacement cannot select Strebel limits.
- flow_averaging_reduction.md: symmetric tree barycenters along the lifted vertical flow show that nonzero directional energy requires a positive finite flat-area invariant measurable set. Parabolic cutoffs and smoothing of vertical flow cuts make the averages admissible. A non-Strebel outward limit requires such a set over a minimal target domain. The missing step is turning this measurable information into a topological obstruction; it is not assumed.
- test_directional_energy.py and directional_energy_results.json: four passing checks of annular finite-element energies, strip averaging, tree barycenter transport, and a grouped-profile algebraic counterexample. The latter shows that grouping can invalidate the spectral-radius inference; it is not an entire-map counterexample.
- directional_limit_warnings.md: derives the free-end tilted-annulus example showing failure of a changing-direction liminf bound, and the exact grouped-profile algebraic warning, with their boundary conditions and limited scope.
- measurable_sheet_warning.md: a measurable skew-product example has a finite invariant graph and sheet count one without an open representative. This is not a holomorphic-cover example; it identifies the missing regularity hypothesis in a proposed inference.
- radial_base_energy_balance.md: radial covectors at nearly minimizing bases have norm-efficient pushforwards and source area measures close to the transported target measures. The stronger identification of the pushed differential with the target differential is still missing. Two finite calibration tests pass in test_radial_base_balance.py, with results in radial_base_balance_results.json.
- subharmonic_phase_rigidity.md: proves that a global subharmonic function aligned with an integrable-at-infinity differential is constant. Applying this to logarithmic potentials would require compactness and global direction estimates not yet obtained; no exclusion of the outstanding concentration mechanism is claimed.
- polynomial_phase_warning.md: an independent polynomial approximation construction shows that phase agreement alone does not yield nonconstant global logarithmic limits. Its exponential polynomials do not satisfy the fixed postsingular and pushforward assumptions. One finite two-disk diagnostic passes; it is not a numerical counterexample to the theorem.
- invariant_density_calibration.md: near saturation of directional energy gives a source probability close to a lifted-flow-invariant one. If the target vertical flow is area-ergodic, this yields actual L1 closeness of the pushed and target covectors. That ergodicity has not been established for the selected radial directions. Two finite projection tests pass.
- uniquely_ergodic_radial_profile.md: an arational uniquely ergodic radial limit has exact iterate profiles scaled by exp(2m*delta), a global extremal-length decrease for its vertical foliation, and asymptotic equality of the companion product. These estimates now feed the exclusion argument in uniquely_ergodic_radial_exclusion.md. The non-uniquely-ergodic cases remain unresolved.
- almost_intersection_stability_gap.md: records the original proposed stability statement and the vanishing-mass product warning. The needed marked injection has subsequently been supplied in marked_fat_embedding.md. No full distance control is claimed.
- fat_pole_configuration_control.md: bounded companion energies retain a fat piece's selected marked pole configuration after forgetting the other markings. Under near equality, the source component has a nonzero fat coefficient. Preservation of its individual poles, mass, and component decomposition is not established.
- global_extremal_gradient.md: a global decrease inequality for one foliation bounds the L1 difference between its source pushforward and target covectors. Along the uniquely ergodic radial construction this identifies all fixed levels with the same vertical foliation. Two scalar/half-plane checks pass.
- leaf_pair_core_route.md and leaf_pair_area.md: a missing-quadrant lemma and an intersection-area count put whole source rectangles in the canonical target leaf-pair image when the companion product approaches equality. The area proof avoids a quotient measure on nonintersecting leaf pairs. Two finite cone/grid tests pass; they do not verify the recurrent-leaf argument numerically.
- marked_fat_embedding.md: the resulting local maps give an injection of source fat pieces into target fat pieces, preserving mass, finite-pole capacity, and full marked outer curve classes. The infinity marking makes the limiting maps affine. Combined with the analytic efficient-pushforward budget, a nonempty fat family gives a Levy cycle without a bound on the full displacement.
- uniquely_ergodic_radial_exclusion.md: the preceding lemmas exclude an arational uniquely ergodic radial limit for an unobstructed fixed-point-free pullback. They do not show that such a limit must be selected; the general converse is still unresolved.
- radial_busemann_sandwich.md: without unique ergodicity, a global comparison with the ray Busemann function gives reciprocal vertical extremal-length bounds and companion products uniformly close to one at near-minimal bases. The two functions cannot generally be identified.
- directional_minimizer_speed.md: midpoint convexity makes the vertical speed of every directional minimizing sequence converge to the same invariant L2 function. It gives a fixed limiting pushed density along each ray, with a uniform error bound at near-minimal bases; the density need not be constant.
- ergodic_near_minimum_exclusion.md: no sequence of near-minimal bases of an unobstructed fixed-point-free map can select area-ergodic non-Strebel radial limits. Existence of such a selection remains unproved, so this is another conditional exclusion.
- invariant_reweighting.md: positive horizontal reweighting on a finite invariant partition makes directional energy linear in the weights. A concave barrier optimization can make the fixed pushed density nearly uniform. The new base is not known to retain the near-minimal displacement or vertical companion estimate needed for the realization argument.
- busemann_directional_profiles.md: every nonzero fixed-ray directional profile is a genuine Busemann profile, by a time-shifted almost-geodesic argument and Walsh's characterization. A partial boundary map preserves component inclusion and leads from the radial construction to an invariant finite compatible foliation face.
- boundary_face_operator.md: reweighting gives a nonnegative matrix on that face, with exact scalar normalization and extension to proper faces. A Perron eigenvector gives a fixed Busemann point and asymptotically equal companion products on its ray. The eigenvalue is not proved to be at least one, and minimal foliations are not yet excluded. Three metric/cone diagnostics pass; these do not verify the theorem.
- busemann_component_areas.md: convex selection and a small horizontal reweighting prescribe limiting component areas while fixing the Busemann point. This excludes a Perron eigenmeasure supported entirely on minimal pieces. An unobstructed invariant face has spectral radius equal to its curve block, hence at most 2^(-1/(|P|-2)). The displacement-zero case is excluded; a hypothetical fixed-point-free unobstructed map must have displacement infimum at least log(2)/(2(|P|-2)). Positive displacement above that threshold remains unresolved. One convex-model test passes.
- adapted_base_for_boundary_face.md: a contracting invariant face admits a base at which every direction in that closed face has horizontal directional energy below one and hence cannot be an outward radial limit. It is not known that radial limits at different bases stay in a common finite face; without that, this does not contradict absence of a fixed point.
- evidence.md: PDF page and equation/figure audit, source limitations, and uncertainty.
- calculations.py and test_calculations.py: local auxiliary calculations and fifteen passing tests.
- calculation_results.json and test_report.txt: outputs.
- render_evidence.py and page_checks/: five inspected 350 dpi crops with provenance.

No relied-on content remained unreadable after visual inspection. The uncertainty is mathematical: no full resolution of the general converse was obtained. The status quotations are limited to the supplied documents; no later literature was consulted.

The latest boundary-space audit confirms that Sel.pdf, physical pp.
17-19, Propositions 7.3-7.4 and 8.1, uses both finitely many deleted
preimages and a finite intermediate moduli cover. Those steps cannot be
imported as stated. Including the directional-energy checks, the
current total is 86 passing auxiliary tests.
None is a numerical verification of the general characterization.

Final update: the historical limitations above are resolved in
transcendental_thurston_proof.md. The record-orbit argument forces the
missing lower bound of one, and the minimal-component argument excludes
it for an unobstructed entire map. The theorem is proved under the
stated conventions. The final audit is proof_audit.md, and the cumulative
diagnostic count is 88. No unreadable detail is used.
