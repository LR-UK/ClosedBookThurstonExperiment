I do not have a proof or a counterexample for the full equivalence in task.md. The supplied references explicitly leave its general converse open. What follows establishes the necessary direction, checks that the stated parabolic assumption fits the standard definitions, and identifies the missing implication. It does not claim to settle that implication.

All PDF page citations below are physical, one-based PDF pages, not inferred journal pagination. No web sources, network access, downloads, or additional references were used. The mathematical argument below is assembled from the stated standard inputs and direct deductions; numerical checks are auxiliary.

Let \(S^2=\mathbb R^2\cup\{\infty\}\). Adopt the definition of a topologically holomorphic map from MPR.pdf, physical p. 9, Definition 2.2: in orientation-preserving local charts it is \(z\mapsto z^d\), with \(d\geq1\). “Topologically entire” means that both surfaces are the plane (MPR.pdf, physical p. 10, following Remark 2.8). The map need not extend continuously to infinity.

The finite singular set \(S_f\subset\mathbb R^2\) is the complement of the regular values, where regular means admitting an evenly covered neighborhood; see MPR.pdf, physical p. 10, Definition 2.7. In finite type its elements are critical or asymptotic values (MPR.pdf, physical pp. 11–12, Proposition 2.11 and the paragraph following Proposition 2.12). Use
\[
 P_f=\bigcup_{n\geq0}f^n(S_f),\qquad A=P_f\cup\{\infty\}.                 \tag{D1}
\]
This is the unnumbered displayed definition in MPR.pdf, physical p. 12, §2.4. The index starts at zero: the singular values themselves are marked. Since the union is assumed finite, adding a closure would not change it.

All marking homeomorphisms preserve orientation and send infinity to infinity. An isotopy relative to \(A\) keeps the image of each \(a\in A\) constant throughout the isotopy; it need not send a finite marked point to itself in the target coordinates. In particular, its endpoints agree on \(A\). This is MPR.pdf, physical p. 13, Definition 2.15, together with the plane/sphere identification on physical p. 15, §2.5. HSS.pdf, physical p. 4, Definition 2.2 and diagram (1), makes the convention at infinity explicit.

Call a simple closed curve in \(S^2\setminus A\) essential when each complementary component contains at least two points of \(A\). Thus peripheral curves are excluded. This is the first explicit definition in Prochorov-Thesis.pdf, physical p. 59, §2.2.4, and HSS.pdf, physical p. 4, Definition 2.3. A multicurve is a finite set of pairwise disjoint essential curves in distinct isotopy classes. It is \(f\)-stable when every essential closed component of the preimage of each member is isotopic relative to \(A\) to a member. Only closed components are meant here, not proper lines or universal covers.

For \(\Gamma=\{\gamma_1,\ldots,\gamma_r\}\), use the matrix
\[
 (M_\Gamma)_{ij}
   =\sum_{\substack{\delta\ {\rm a\ closed\ component\ of}\ f^{-1}(\gamma_j)\\
                    \delta\simeq_A\gamma_i}}
           \frac{1}{\deg(f:\delta\longrightarrow\gamma_j)}.             \tag{D2}
\]
The column \(j\) is the target curve; the row \(i\) is the class of a lifted curve. Empty sums are zero, and the degrees in the sum are positive finite integers. A Thurston obstruction is a nonempty stable multicurve with
\[
                         \rho(M_\Gamma)\geq1.                          \tag{D3}
\]
Equality is included. These are exactly the unnumbered matrix formula and spectral-radius criterion in Prochorov-Thesis.pdf, physical p. 61, §2.2.5. The formula and inequality were checked both in the supplied PNG and in a 350 dpi crop.

The matrix is finite in this entire setting. Here is a direct justification, which also addresses the issue of infinitely many sheets. By the given parabolic assumption and pullback of complex structure, write \(f=h\circ u\), where \(u\) is a plane homeomorphism and \(h\) is entire. This factorization is the content of MPR.pdf, physical p. 10, Proposition 2.6, followed by uniformization as on physical p. 11.

Choose a smooth representative of a target Jordan curve \(\gamma\) avoiding the singular values. A closed lift \(\delta\) under \(h\) is a finite covering of \(\gamma\). Let \(D\) and \(V\) be their bounded complementary domains. For \(w\) outside \(\overline D\), the argument principle gives no preimages in \(V\), since the image of its boundary has winding number zero about \(w\). For \(w\in D\), the winding number is the positive covering degree; a negative winding number is impossible for a holomorphic function without poles. Openness then gives \(h(V)\subset D\). Consequently, two distinct closed lifts of this same \(\gamma\) cannot be nested: an inner lift would lie in \(V\) while mapping to \(\partial D\). Their bounded interiors are disjoint. Every lift essential relative to the marked set encloses at least two finite marked points, so there are at most \(\lfloor |P_f|/2\rfloor\) essential closed lifts of a fixed target curve. Transport this observation by \(u\). This is a finiteness argument, not an assertion that all preimage components are compact.

The parabolic assumption is exactly the type restriction used for entire Thurston maps. Finite \(P_f\) implies finite \(S_f\). For finite-type topologically entire maps, parabolic type is stable under changing the target plane complex structure: MPR.pdf, physical p. 11, Definition 2.9 and Remark 2.10. Thus parabolicity for the standard target structure in the question supplies the parabolicity needed for Definition 2.14 on physical p. 12.

Let \(T=\operatorname{Teich}(\mathbb R^2,P_f)\), equivalently the Teichmüller space of the sphere marked by \(A\), with the normalization at infinity. For a marking \(\phi\), uniformization gives a marking \(\psi\) such that
\[
       g_\phi=\phi\circ f\circ\psi^{-1}
       \quad\hbox{is entire},\qquad
       \sigma_f([\phi])=[\psi].                                      \tag{D4}
\]
The precise well-definedness result is MPR.pdf, physical p. 15, Proposition 2.21 and its unnumbered commutative diagram; isotopy lifting is Proposition 2.13 on physical p. 12. The diagram has \(\psi\) on the source row and \(\phi\) on the target row.

There is a realization exactly when \(\sigma_f\) has a fixed point. This can be checked directly. A realization has \([\phi]=[\psi]\), so gives a fixed point. Conversely, if \([\phi]=[\psi]\), choose an affine map \(L\) such that \(L\circ\psi\) is isotopic to \(\phi\) relative to the markings. Then
\[
 \phi\circ f=(g_\phi\circ L^{-1})\circ(L\circ\psi)
\]
is the required realization. The affine correction changes the entire function as well as the source marking. Since the topological degree is infinite, the resulting entire function is transcendental. Agreement of the markings on \(P_f\), together with the equation, conjugates the dynamics on that finite set and sends \(S_f\) to the singular set of the realizing function. Hence its postsingular set is exactly the image of \(P_f\). This is also MPR.pdf, physical p. 16, Proposition 2.24.

The following is a proof of the necessary direction using this pullback construction.

1. For a transcendental entire Thurston map, \(\sigma_f\) is nonexpanding and locally uniformly contracting in the Teichmüller metric: MPR.pdf, physical p. 16, Proposition 2.22(1)–(2). Use the metric normalization \(d_T=\inf\log K\) from physical p. 15. Closed bounded balls in this finite-dimensional Teichmüller space are compact; the justification is given in MPR.pdf, physical p. 34, proof of Corollary 3.21.

   If \(\tau_*\) is a fixed point, every orbit converges to it. Indeed, the ball
   \(B=\overline B(\tau_*,d_T(\tau,\tau_*))\) is forward invariant by nonexpansion. On this compact ball Proposition 2.22 gives \(q_B<1\), and hence
   \[
        d_T(\sigma_f^n(\tau),\tau_*)\leq q_B^n d_T(\tau,\tau_*)
                       \longrightarrow0.                            \tag{D5}
   \]
   This argument assumes the fixed point already exists.

2. Suppose \(\Gamma\) is an obstruction. Perron–Frobenius gives a nonzero vector \(v\geq0\) with \(M_\Gamma v=\lambda v\), where \(\lambda=\rho(M_\Gamma)\geq1\). The relevant nonnegative eigenvalue fact is stated with the definition in Prochorov-Thesis.pdf, physical p. 61. No irreducibility or strict positivity of all coordinates is assumed. Put \(I=\{i:v_i>0\}\).

   For \(t>0\), let \(U_t\subset T\) consist of marked surfaces admitting pairwise disjoint embedded annuli \(B_i\), \(i\in I\), in the classes \(\gamma_i\), with
   \[
                           \operatorname{Mod}B_i\geq t v_i.           \tag{D6}
   \]
   These sets are nonempty for every finite \(t\): choose disjoint collars of the multicurve and stretch each collar in its transverse direction to obtain the required modulus. This is a finite quasiconformal deformation, with no uniform bound on its dilatation as \(t\) increases. The same construction is described in Hub.pdf, physical pp. 139–140, proof of Theorem 10.8.2.

3. We have \(\sigma_f(U_t)\subset U_t\). To see this, use the holomorphic representative \(g_\phi\) in (D4) and lift the annuli in (D6). They avoid all singular values, so an annular component covering \(B_j\) with degree \(d\) satisfies
   \[
                    \operatorname{Mod}\widetilde B
                         =\frac{\operatorname{Mod}B_j}{d}.           \tag{D7}
   \]
   For example, \(z\mapsto z^d\) maps
   \(r^{1/d}<|z|<R^{1/d}\) onto \(r<|z|<R\), and
   \(\operatorname{Mod}\{r<|z|<R\}=\log(R/r)/(2\pi)\), which proves the direction of the factor. The general annular-cover version is Hub.pdf, physical p. 139, Exercise 10.8.1. Components that universally cover an annulus have no closed core and do not enter (D2).

   Group the finitely many essential annular lifts with core isotopic to a given \(\gamma_i\). They are in series in a puncture-free annular region on the sphere with only the marked points deleted. Filling the gaps yields an annulus whose modulus is at least the sum of their moduli. For completeness, this series inequality follows from extremal length: give each subannulus a flat metric of circumference one and height equal to its modulus, and put zero density in the gaps. Every curve joining the two boundary components crosses each subannulus. If the moduli sum to \(s\), this metric has area \(s\) and every such curve has length at least \(s\), giving extremal length at least \(s^2/s=s\). The extremal length of this family is the modulus of the containing annulus; see MinskyExt.pdf, physical p. 6, the paragraph after equation (2.1).

   The filled annuli for distinct isotopy classes can be chosen disjoint. Otherwise an intervening essential core in a different class would lie in a puncture-free annulus and would have to have the same class. Thus their modulus vector \(b'\), restricted to \(I\), obeys
   \[
       b'_i\ \geq\ \sum_{j\in I}(M_\Gamma)_{ij}\operatorname{Mod}B_j
                \ \geq\ t(M_\Gamma v)_i
                \ =\ t\lambda v_i\ \geq\ t v_i,\qquad i\in I.          \tag{D8}
   \]
   This verifies forward invariance, including the case \(\lambda=1\). The mechanism and index directions agree with Hub.pdf, physical p. 140, equations (10.8.1)–(10.8.2), and Figure 10.8.1 on physical p. 140 with its caption and modulus sum on physical p. 141. The figure was inspected at higher resolution; the three lifted orange annuli are in the source class \(\gamma_0\), while their target red annuli have classes \(\gamma_1,\gamma_2,\gamma_3\).

4. A fixed point cannot lie in the closure of \(U_t\) for sufficiently large \(t\). Write \(E_\tau(\gamma)\) for the extremal length of its full curve class on the marked surface. The definition is equation (2.1) in MinskyExt.pdf, physical p. 6. If an annulus \(B\) has that core, restriction of the curve family gives
   \[
                       E_\tau(\gamma)\leq
                             \frac1{\operatorname{Mod}B}.             \tag{D9}
   \]
   At an interior point of Teichmüller space, \(E_\tau(\gamma)>0\) for an essential curve. One direct lower bound uses the complete finite-area hyperbolic metric:
   \(E_\tau(\gamma)\geq\ell_\tau(\gamma)^2/\operatorname{Area}_\tau>0\).
   Existence of this metric and the essential geodesic representative is recalled in MinskyExt.pdf, physical p. 5, §§2.1–2.3.

   Extremal length is continuous in \(\tau\): a \(K\)-quasiconformal marking change distorts it between \(K^{-1}\) and \(K\). This follows from pulling back a conformal metric in its defining length-squared/area quotient and using the singular-value bound for that quasiconformal map, in both directions. Taking representatives with \(K\to1\) proves the stated continuity.

   Choose \(i\in I\). If a fixed point \(\tau_*\) existed, select
   \(t>1/(v_i E_{\tau_*}(\gamma_i))\). Every \(\tau\in U_t\) would satisfy
   \[
                  E_\tau(\gamma_i)\leq\frac1{t v_i}
                                     < E_{\tau_*}(\gamma_i).          \tag{D10}
   \]
   Continuity excludes \(\tau_*\) from \(\overline{U_t}\). But \(U_t\) is nonempty and forward invariant, whereas (D5) says every orbit converges to \(\tau_*\). This is a contradiction.

Consequently,
\[
 f\text{ has an entire realization}\quad\Longrightarrow\quad
 \rho(M_\Gamma)<1\text{ for every stable multicurve }\Gamma.           \tag{D11}
\]
This proof is the annulus argument with all infinite-degree issues above made explicit. Its conclusion is independently corroborated by Prochorov-Thesis.pdf, physical p. 61, Remark 2.2.27.

There is a small-marked-set boundary case. If \(|P_f|=2\), then \(|A|=3\), there are no essential curves, and \(T\) is a single point. The pullback fixes it, so the desired equivalence holds in that case; see MPR.pdf, physical p. 16, Remark 2.25. An infinite-degree entire Thurston map cannot have \(|P_f|=1\), by MPR.pdf, physical p. 13, Proposition 2.17. Nor can it have no singular values, since then it would be a connected covering of the simply connected plane and therefore a homeomorphism.

The remaining step would be to prove
\[
   \bigl[\rho(M_\Gamma)<1\text{ for every stable multicurve }\Gamma\bigr]
                 \quad\Longrightarrow\quad
                   \sigma_f\text{ has a fixed point}.                \tag{D12}
\]
None of the preceding arguments proves (D12). The parabolic assumption ensures the existence of the entire function \(g_\phi\) for each individual marking, but it does not make \(\phi\) isotopic to the corresponding \(\psi\).

The distinction is explicit in the supplied literature. Prochorov-Thesis.pdf, physical p. 61, Remark 2.2.27 says that an infinite-degree Thurston map with a Thurston obstruction is obstructed, followed by: “However, whether the converse is true remains unknown.” MPR.pdf, physical p. 3, the introductory paragraph beginning “Thurston theory lays out…”, states for the entire-map setting that the general nature of obstructions “remains wide open.” This is evidence about the status stated in these supplied documents, not a claim to have checked developments after them.

Two possible routes do not by themselves fill the gap.

First, completeness plus strict local contraction is insufficient. On the upper half-plane \(H=\{z:\operatorname{Im}z>0\}\), with metric \(ds=|dz|/\operatorname{Im}z\), let
\[
               F(z)=z+i,\qquad
               \|DF(z)\|_H=\frac{\operatorname{Im}z}
                                  {\operatorname{Im}z+1}<1.          \tag{D13}
\]
It contracts uniformly on each compact subset and strictly decreases the distance of every distinct pair. Indeed, in
\[
 \cosh d_H(z,w)=1+\frac{|z-w|^2}
                              {2\,\operatorname{Im}z\,\operatorname{Im}w},
\]
translation leaves the numerator unchanged and strictly increases the denominator. Nevertheless \(F\) has no fixed point, \(F^n(i)=(n+1)i\), and
\[
                            d_H(i,F^n(i))=\log(n+1)\longrightarrow\infty.
                                                                         \tag{D14}
\]
The derivative norms tend to one as the height tends to infinity. These elementary formulas are derived here as a logical test of a potential argument. There is no claim that \(F\) is a pullback map for a topologically entire counterexample.

Second, polynomial approximation requires control of fixed points. MPR.pdf, physical p. 34, Corollary 3.20 gives locally uniform approximation of \(\sigma_f\) by polynomial pullback maps; Corollary 3.21 assumes that the limit map is already realized. One cannot reverse that hypothesis. Even holomorphic maps
\[
                   F_n(z)=(1-1/n)z+i,\quad n\geq2,                    \tag{D15}
\]
have fixed points \(ni\) and converge locally uniformly to \(F\), whose fixed points do not exist. The fixed points of the approximants escape. Further work in levy_reduction.md does establish a uniform spectral gap for all multicurve matrices of an unobstructed entire map: \(\rho(M_\Gamma)\leq2^{-1/(|P_f|-2)}\) when \(|P_f|\geq3\). This is a bound on the matrices, not yet a bound on pullback orbits or on fixed points of approximants. Thus the approximation route still needs additional arguments, both to control possible obstructions of approximants and to prevent escape of their fixed points.

In the finite-degree proof a finiteness property of a covering of moduli space supplies additional compactness control. Pr1.pdf, physical p. 4, §1.2 explains the role of the finite degree of the \(Y_f\)-map and why the transcendental case requires further work; Figure 1 on physical p. 3 identifies this covering and its relation to the pullback. Parabolicity of the source plane is not that finiteness property.

The special results in the references have narrower hypotheses. HSS.pdf, physical p. 4, Main Theorem 2.4 gives the characterization for topological exponential maps using degenerate Levy cycles. Pr1.pdf, physical pp. 4–5, conditions (A)–(C) and Main Theorem A give another characterization under particular restrictions on singular values and the postsingular portrait. These results do not assert (D12) for an arbitrary map in task.md.

The calculations and tests saved beside this file verify the auxiliary annulus, matrix, and half-plane formulas. They are not a finite search through all multicurves and cannot prove or refute (D12). All fifteen tests passed. No mathematical conclusion here depends on floating-point output.

The unresolved part of task.md is (D12). In addition to (D11), levy_reduction.md establishes that absence of obstructions is equivalent to absence of Levy cycles, with the uniform matrix spectral gap stated above. Neither deduction establishes (D12), and no map satisfying the question's hypotheses and violating it has been constructed.
