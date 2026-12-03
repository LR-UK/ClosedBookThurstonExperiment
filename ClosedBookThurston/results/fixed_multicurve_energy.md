Directional modulus control for a fixed stable multicurve
========================================================

This is an extension of the independently derived closed-form argument
in four_marked_energy_proof.md. It applies to any finite number of
markings, but only to a family with one FIXED stable multicurve and
FIXED complementary bordered surfaces. It is not the unproved uniform
orbit estimate (U) in sublinear_modulus_reduction.md.

Let A=P union {infinity}, and let Gamma=(gamma_1,...,gamma_r) be an
f-stable multicurve. Fix disjoint annular neighborhoods of its curves,
with analytic boundary parametrizations. Remove their interiors and
fix the complex structures of all remaining bordered components.
For H_j>=H0>0 insert cylinders of circumference 1 and heights H_j,
with fixed twists and markings. Denote the resulting target sphere by
Y_H, where H=(H_1,...,H_r), and its pullback sphere by X_H.
Write M for the Thurston matrix, with source class indexing rows.
For a curve gamma let mu_X(gamma) be the supremum of the moduli of
embedded annuli in X minus A with core gamma.

There are constants C_i, independent of H, such that

 mu_{X_H}(gamma_i)
       <= sum_j M_ij H_j + C_i sqrt(max_j H_j)+C_i.      (G1)

Also, for constants D_i independent of H,

    H_i <= mu_{Y_H}(gamma_i) <= H_i+D_i.                (G2)

The constants can depend on f, the actual isotopy classes in Gamma,
the chosen complementary surfaces, and their boundary parametrizations.
No assertion of independence from those data is made.

1. Four markings that detect one edge.

Cut the marked sphere along Gamma and form the dual tree: edges are
curves, vertices are complementary components, and each marking is a
labeled leaf attached to its component. A vertex has at least three
incident edges and marked leaves in total. A vertex of valence two
without a marking would be an unmarked annulus between isotopic
curves; a vertex of valence one with at most one marking would make
its boundary curve peripheral. Both are excluded.

Fix the edge e_i corresponding to gamma_i. At each of its two
endpoints choose two distinct incident directions other than e_i.
Each chosen direction contains a marking (possibly the direction
itself is a marked leaf). Choose one marking in each of these four
directions, obtaining B_i subset A of cardinality four.

The curve gamma_i separates B_i into two pairs. Every other edge
e_j isolates at most one of the selected markings on one of its sides.
Consequently, after forgetting A minus B_i, gamma_i remains essential
and every other curve of Gamma becomes peripheral. This assertion is
about the actual disjoint curve system, not a claim that arbitrary
curves on a punctured sphere are determined by their puncture sets.

2. The source double cover.

Let E_{i,H}->X_H be the double cover branched exactly over B_i. It is
a compact torus. If infinity belongs to B_i there is one point above
source infinity; otherwise there are two. In either case every real
cohomology class has a closed smooth representative vanishing near
all points above infinity, by subtracting local exact forms with
cutoffs in disjoint disks.

Let a_i be an oriented lift of gamma_i and choose a closed representative
alpha_{i,0} with a_i-period 1 and compact support away from those points.
Transfer it to E_{i,H} by the cylinder stretchings, keeping all lifted
complementary components fixed. Its support meets only finitely many
lifted cylinders or universal strips; local finiteness and properness
away from infinity are proved in four_marked_energy_proof.md, section 2.

Stability of Gamma is used here. Every essential closed lift of a
target gamma_j is isotopic relative to ALL of A to some gamma_k in
Gamma. If k is not i, its core becomes peripheral after forgetting
A minus B_i, and every lifted core on E_{i,H} is null-homologous.
Closed lifts peripheral relative to A remain peripheral relative to
B_i as well. They also have zero period. The only nonzero cylinder
periods therefore occur for lifts isotopic to gamma_i. A degree-d
annulus of this type lifts to two cylinders of circumference d and
height H_j. Their core periods have absolute value 1, and their total
comparison energy is 2H_j/d.

Apply the exact-potential construction of four_marked_energy_proof.md,
section 3, separately to every active finite cylinder and strip.
On each strip choose the spreading width max(M0,sqrt(max_j H_j)).
The strip energy is O(H_j/sqrt(max H)), hence O(sqrt(max H)); each
fixed collar extension has energy O(sqrt(max H)). There are only
finitely many such terms. Zero-period finite cylinders cost only a
bounded amount in their collars. Thus a closed form alpha_{i,H}
with a_i-period 1 satisfies

 energy(alpha_{i,H})
      <= 2 sum_j M_ij H_j + C'_i sqrt(max_j H_j)+C'_i.  (G3)

Normalize the torus by E_{i,H}=C/(Z+tau_i Z), with a_i represented by
[0,1], and set v_i=Im tau_i. The real-one-form calculation (E2)-(E3)
gives v_i<=energy(alpha_{i,H}). Every embedded annulus of core gamma_i
in X_H minus A lifts to two annuli on this torus, each with a_i-period
1 for the form dx. Their combined energy is at least twice the
annulus modulus. Since energy(dx)=v_i, we obtain

    2 mu_{X_H}(gamma_i) <= v_i
                         <= energy(alpha_{i,H}).       (G4)

Equations (G3)-(G4) prove (G1), absorbing the factor 1/2 into C_i.

3. The target comparison.

The explicit inserted cylinder gives the lower inequality in (G2).
Apply the same torus construction directly to the target Y_H, with
branch markings B_i. It now has only finitely many cylinders, and no
infinite strips. Only the cylinder around gamma_i has nonzero core
periods. The finite-cylinder construction therefore gives

    v_i^{target} <= 2H_i+C''_i,

where all other cylinder heights disappear because their periods are
zero and the boundary primitives are independent of every H_j.
As before, 2 mu_{Y_H}(gamma_i)<=v_i^{target}. This proves (G2).

4. Consequence and precise limit of the result.

Writing mu(Y_H) for the vector of maximal annular moduli, (G1)-(G2)
imply

 mu(X_H)(Gamma)
    <= M mu(Y_H)(Gamma) + C sqrt(||mu(Y_H)(Gamma)||_infinity) 1+C 1.
                                                               (G5)

This is a sublinear-error estimate in a fixed cylinder family. For a
single fixed curve it is the estimate used in the completed
four-marked special case. The construction includes the cost in the
complementary surfaces and uses compact primitives at both horizontal
ends of each strip. It is not an application of a finite-area theorem
to the infinite-area differential f^*q.

An arbitrary pullback orbit has not been shown to remain in a family
of this kind with uniform constants. Curves may change, complementary
markings may diverge, and cylinder twists may grow. Replacing the C
in (G5) by one uniform along that orbit is not justified by the present
proof. Stability is also an actual hypothesis here, unlike in the
conditional finite-record-window argument for (U). Thus (G5) is not a
completion of the general sufficiency direction.

Update: twisted_multicurve_energy.md now handles arbitrary integer
twists in a fixed pinching family by replacing annular height with
the torus quantity |tau_i|^2/Im(tau_i). Its relative error tends to zero
when all the fixed cylinder heights tend to infinity, uniformly in
their twists. Consequently such an escaping orbit, with complementary
marked structures in a compact set, forces an obstruction. Changing
curve classes and escaping complementary markings remain uncontrolled;
the height-only statement (U) is still unproved.
