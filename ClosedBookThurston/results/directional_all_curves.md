Directional control of every source annulus
==========================================

This is an independent extension of the energy construction in
four_marked_energy_proof.md. Unlike fixed_multicurve_energy.md, the
target multicurve need not be stable. The constants still depend on
that FIXED multicurve and on fixed complementary structures and
twists. It does not prove the orbit-uniform estimate (U).

1. Statement.

Let Gamma=(gamma_1,...,gamma_r) be any fixed multicurve. Form target
structures Y_H by inserting cylinders of circumference 1 and heights
H_j>=H0>0 into fixed marked bordered caps, with fixed twists. Set
H=max H_j, and let X_H=sigma_f(Y_H).

Let Delta be the multicurve of all distinct essential isotopy classes
of closed lifts of members of Gamma. Distinct lifts are disjoint, so
this is a multicurve with at most |A|-3 members. Define

 M_{delta,j}=sum 1/d,

over closed degree-d lifts of gamma_j isotopic to delta. The sums are
finite. Let mu_X(alpha) be the supremal embedded annular modulus for
an essential curve class alpha. There is a constant C such that

 mu_{X_H}(delta) <= sum_j M_{delta,j} H_j+C sqrt(H)+C,
                                                     delta in Delta; (A1)

 mu_{X_H}(alpha) <= C sqrt(H)+C,
                                                     alpha notin Delta. (A2)

The constant in (A2) is uniform over ALL source curve classes alpha,
including classes depending on H. No stability assumption is used.

2. Detecting a curve on a branched torus.

For any four-element subset B of A, let E_B(X) be the double cover of
X branched over B. Choose once and for all an oriented homology basis
(a_B,b_B), and smooth closed real one-forms eta_B,theta_B with periods
(1,0) and (0,1). They may be taken to vanish near every point over
infinity, by the local primitive/cutoff argument already proved.

Suppose a sphere annulus of core alpha separates B into two pairs.
It lifts to two annuli, each of the same modulus, with cores
representing +/- (p a_B+q b_B), where (p,q) is a primitive nonzero
integer vector. For any representatives of the two cohomology classes,
the flat-annulus Cauchy-Schwarz estimate gives

 energy(eta_B) >= 2 mu(alpha) p^2,
 energy(theta_B) >= 2 mu(alpha) q^2.

Taking suprema over embedded annuli therefore gives

 2 mu_X(alpha) <= energy(eta_B)+energy(theta_B),        (A3)

because p^2+q^2>=1. The factor 2 is from the two lifts, not from an
energy convention; energy here is integral |one-form|^2, without 1/2.

There are only finitely many possible B. Thus any energy bound for
these finitely many pairs of forms controls ALL essential sphere
curves detected by them, regardless of their homology slopes.

3. Branch markings that erase every closed lift.

Suppose alpha is disjoint from Delta and is not isotopic to a member
of Delta. Apply the dual-tree construction of fixed_multicurve_energy.md
to Delta union {alpha}. Select two distinct marked directions at each
endpoint of the edge alpha. Their four markings form B such that
alpha separates B into two pairs while every member of Delta becomes
peripheral after the other markings are forgotten.

Consequently every closed component over every target cylinder has
zero period for BOTH eta_B and theta_B: its sphere core is either
peripheral relative to A or belongs to Delta, and in either case is
peripheral relative to B. Its torus lifts are null-homologous.

Transfer each of these two compactly supported forms from the source
at heights H0 to the source at heights H. On finite cylinders remove
the exact form completely; on universal strips spread its horizontal
integral across width max(M0,sqrt(H)), and extend the compact primitive
into the fixed cap collars. The construction gives

 energy(eta_{B,H})+energy(theta_{B,H}) <= C_B sqrt(H)+C_B. (A4)

Every nonzero-period finite-cylinder term has disappeared. There are
only finitely many possible four-element sets B for which all Delta
are peripheral. Choose arbitrary fixed bases/forms for all of them
at the start, and take the maximum of their finitely many constants.
Equations (A3)-(A4) prove (A2) uniformly for alpha disjoint from Delta
and not in Delta. This finite-family step is what makes the bound
uniform over alpha, although the target multicurve remains fixed.

4. Curves that intersect a closed lift.

For each delta in Delta choose one actual degree-d_delta lift of a
target gamma_{j(delta)}. Its source cylinder has modulus
H_{j(delta)}/d_delta>=H0/d_delta. If i(alpha,delta)>0, put the
circumference-one flat metric on this cylinder and zero metric
elsewhere. Every alpha representative crosses the cylinder at least
i(alpha,delta) times. The extremal-length definition gives

 Ext_{X_H}(alpha) >= i(alpha,delta)^2 H0/d_delta.

For any embedded alpha annulus of modulus m, monotonicity of extremal
length gives Ext_X(alpha)<=1/m. Hence

 mu_{X_H}(alpha) <= d_delta/(i(alpha,delta)^2 H0)
                  <= d_delta/H0.                     (A5)

Taking the maximum of the finitely many d_delta/H0 proves a uniform
bound for every alpha intersecting Delta. Together with section 3,
this proves (A2). In case Delta is empty, section 3 alone applies to
every essential curve, choosing any two markings on each side.

5. The closed-lift classes themselves.

Fix delta in Delta. Choose four markings B_delta detecting its dual
edge in Delta and making all other Delta edges peripheral. On the
source torus choose a closed compactly supported form with period 1
on a lift of delta. Finite cylinders isotopic to delta contribute
2H_j/d; every other finite cylinder has zero core period. Universal
strips and the collars contribute O(sqrt(H))+O(1). Thus

 energy(eta_{delta,H})
       <= 2 sum_j M_{delta,j} H_j+C_delta sqrt(H)+C_delta.

The two lifts of every embedded delta annulus each have period 1,
so 2 mu_X(delta)<=energy(eta_{delta,H}). This proves (A1).

6. Scope.

This proves that on a fixed cylinder-stretching family only essential
closed-lift classes can have source annular moduli of linear order in
the largest target height. All other source classes have a common
sublinear bound, even if those classes vary with H. In particular,
if there are no essential closed lifts, the largest source annular
modulus is O(sqrt(H)). New nodes remain possible, consistently with
degenerating_exponential_family.md.

The coefficients and constants may depend on f, Gamma, the complementary
MARKINGS, the fixed twists, and chosen base forms. Their uniformity
under changes of those data has not been proved. Arbitrary twists
replace H_j by H_j+k_j^2/H_j in the energy construction, which is
insufficient to assert the height-only estimate (U). The fixed-family
period estimate in twisted_multicurve_energy.md remains valid in its
stated scope. No conclusion about a general escaping orbit follows
from (A1)-(A2) alone.

7. Iterates on a fixed rational degeneration.

There is a further consequence of univalent_chain_reduction.md. Assume
f has no Levy cycle. Fix Gamma, the caps and twists as above, and fix
positive numbers a_j. Set H_j=t*a_j and let V(X)=sup_alpha mu_X(alpha),
the largest modulus over all essential source curve classes. If the
marked sphere has positive Teichmuller dimension, V(Y_t) is comparable
to t (the lower bound is from an inserted cylinder, and the upper
bound is the same finite-torus-form argument directly on the target).

For each n, apply (A1)-(A2) to the infinite-degree map f^n. Its
pullback is sigma_f^n; its singular values lie in P and its source
is parabolic for the relevant quasiconformal structures. The proof
only needs the finite forward-invariant marking P, rather than P
being the minimal postsingular set for the iterate.

For clarity about parabolicity here, a uniformizing target marking
may be replaced by a quasiconformal representative of its isotopy
class relative to the finite marking P. The isotopy fixes the
singular values and lifts through the covering, extending across
critical points and to its ends. It gives the same pulled-back
conformal type. Induction therefore identifies the iterated pullback
with that for f^n; it does not presume that an arbitrary homeomorphism
of the plane is itself quasiconformal.

Let d_n be the minimum degree among all essential closed lifts of
members of Gamma under f^n, with d_n=infinity when there are none.
By univalent_chain_reduction.md, section 6, d_n->infinity: this is
pointwise in each gamma_j, and there are only finitely many gamma_j.
For each target curve there are at most R=|A|-3 essential closed
components (not just classes), because their bounded disks are
disjoint and each contains at least two finite markings. Therefore

 limsup_{t->infinity} V(sigma_f^n(Y_t))/t
          <= r*R*(max_j a_j)/d_n.                     (A6)

Taking n->infinity gives

 lim_{n->infinity} limsup_{t->infinity}
       V(sigma_f^n(Y_t))/V(Y_t) = 0.                  (A7)

The order of limits matters. For each fixed n, the O(sqrt(t))
constant in (A1)-(A2) may depend on f^n and Gamma. Neither a uniform
bound in n nor an interchange of the two limits has been proved.
Equation (A7) is consequently not a fixed-point theorem. It proves
eventual loss of leading annular height on each fixed rational
degeneration, but does not control an orbit's changing degeneration.

Source use: the definition of annular modulus and extremal length is
the one checked in MinskyExt.pdf, physical p. 6, equation (2.1) and
the following annular-modulus paragraph. The torus
construction uses the correspondence checked in BMW.pdf, physical
p. 24, final three paragraphs, and FMarg.pdf, physical p. 330,
section 11.3.2. The estimates (A1)-(A5) are derived here, rather than
quoted from any reference. There are no new unreadable source details.
