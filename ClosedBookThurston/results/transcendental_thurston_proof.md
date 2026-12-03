# A characterization for postsingularly finite topologically entire maps

This document assembles the argument developed in this workspace. All PDF
page numbers are physical, one-based pages. The only reference material
used is in `references/`; the calculations and auxiliary derivations are
in `results/`. Statements proved below are independent deductions, not
results attributed to the supplied papers. The supplied literature itself
describes the general converse as open: Prochorov-Thesis.pdf, p. 61,
Remark 2.2.27, and MPR.pdf, p. 3, introduction.

The metric convention throughout is $d_T=\tfrac12\log K$. Thus a unit
Teichmüller ray acts in natural coordinates by
$(x,y)\mapsto(e^t x,e^{-t}y)$. Extremal length has degree two in a
measured foliation. All energies and moduli below are dimensionless.

## 1. Statement, conventions, and the pullback

Let $f:\mathbb R^2\to\mathbb R^2$ be topologically holomorphic, of
infinite degree, with finite

\[
 P=\bigcup_{n\geq0}f^n(S_f),\qquad A=P\cup\{\infty\}.
 \tag{1}
\]

Here $S_f$ is the complement of the values having an evenly covered
neighborhood. In particular the singular values themselves are marked.
Assume that pulling back the standard complex structure makes the source
conformally a plane. These are the conventions in MPR.pdf, pp. 9–12,
Definitions 2.2, 2.7, 2.9, 2.14 and the displayed definition in §2.4.
The map need not extend continuously to infinity.

Markings are orientation preserving and fix the label infinity. An
isotopy relative to $A$ keeps the image of every marked point constant.
A curve is essential if both complementary disks on the sphere contain
at least two marks. A multicurve consists of disjoint, nonisotopic
essential curves. It is stable if all essential closed lifts of its
members belong to it up to isotopy relative to $A$. Its matrix is

\[
 (D_\Gamma)_{ij}=
 \sum_{\substack{\delta\subset f^{-1}(\gamma_j)\text{ closed}\\
                  \delta\simeq_A\gamma_i}}
 \frac1{\deg(f:\delta\to\gamma_j)}.
 \tag{2}
\]

Rows are source classes and columns are target classes. An obstruction
is a nonempty stable multicurve with 
$\rho(D_\Gamma)\geq1$, including equality. See HSS.pdf, p. 4,
Definitions 2.2–2.3 and diagram (1), and Prochorov-Thesis.pdf, p. 61,
§2.2.5, unnumbered matrix and spectral-radius formulas.

Write $N=|P|$. There are no maps in question with $N<2$: a map with
no singular values covers the simply connected plane and has degree one;
the remaining one-point case is excluded by MPR.pdf, p. 13,
Proposition 2.17. When $N=2$, Teichmüller space is a point, so the
assertion follows immediately from the pullback construction below
(MPR.pdf, p. 16, Remark 2.25). Hence assume $N\geq3$, and put $R=N-2$.

Let $\mathcal T=\operatorname{Teich}(S^2,A)$. Pullback and
uniformization define $F:\mathcal T\to\mathcal T$: if $X=[\phi]$,
there is a marking $\psi$ with

\[
 g_X=\phi f\psi^{-1}:\mathbb C\longrightarrow\mathbb C
 \quad\hbox{entire},\qquad F(X)=[\psi].
 \tag{3}
\]

Parabolicity persists under the finite-type changes of target structure
used here; see MPR.pdf, p. 11, Remark 2.10. Equivalently, one can take a
quasiconformal representative of each finite marking change and pull it
back, preserving the conformal type of the plane. Well-definedness and
isotopy lifting are MPR.pdf, p. 12, Proposition 2.13, and p. 15,
Proposition 2.21 and its diagram.

The map $F$ is nonexpanding and strictly decreases the distance of
distinct points. It contracts uniformly on compact subsets. This is
MPR.pdf, p. 16, Proposition 2.22; its different constant normalization of
distance does not change these properties. One can also see strictness
from the cotangent formula

\[
 g_*q(w)=\sum_{g(z)=w}\frac{q(z)}{g'(z)^2},\qquad
 \|g_*q\|_1\leq\|q\|_1.
 \tag{4}
\]

Equality for nonzero $q$ would make $q/g^*(g_*q)$ a positive real
constant on the connected regular covering, by the equality case of the
triangle inequality and the open mapping theorem. Its area would then
be infinite, since the covering has infinitely many sheets. The finite
dimensional unit sphere of cotangents gives a strict operator norm at
each point. Formula (4), including the squared derivative, is HSS.pdf,
p. 9, equation (3); the norm is described on p. 8, §3.2.

The finite dimensional space $\mathcal T$ is proper and complete. For
the compact-ball assertion see MPR.pdf, p. 34, proof of Corollary 3.21.
A bounded orbit of $F$ yields a fixed point: its step lengths decrease
to $s\geq0$; at a convergent subsequence $x_{n_j}\to x$, continuity
gives $d(x,Fx)=d(Fx,F^2x)=s$. Strict distance decrease implies $x=Fx$.
If a fixed point exists, all orbits converge to it, using uniform
contraction on the forward invariant compact ball centered there.

Finally $f$ is realized exactly when $F$ has a fixed point. At such
a point an affine correction $L$ makes $L\psi$ isotopic to $\phi$
relative to $A$, and
$\phi f=(g_XL^{-1})(L\psi)$. The entire function is transcendental
because its degree is infinite. Conversely a realization supplies the
fixed point. This is also MPR.pdf, p. 16, Proposition 2.24.

## 2. The curve matrices

**Lemma 1.** A closed lift of a Jordan curve bounds a disk mapping
properly onto the bounded target disk, with the boundary covering
degree. Distinct closed lifts of the same curve have disjoint bounded
disks. For every multicurve its matrix has spectral radius at most one;
equality holds exactly when it contains a cycle of degree-one lifts.
If there is no obstruction, every multicurve matrix satisfies

\[
 \rho(D_\Gamma)\leq2^{-1/R}<1.
 \tag{5}
\]

*Proof.* Use a parabolic factorization to work with an entire function.
The argument principle on a closed lift gives zero preimages of a point
outside the bounded target disk and $d>0$ preimages inside. Thus its
interior maps properly into that disk. A second lift cannot lie inside
it, because it maps to the boundary. Essential lifts enclose at least
two finite marks, so only finitely many occur, and at most one can be
in any fixed essential class.

For a multicurve write $S_i=P\cap D(\gamma_i)$. These nonempty subsets
are distinct and laminar. Put an arrow $i\to j$ for a lift of
$\gamma_j$ in class $i$, reversing the matrix's usual graph
orientation for this paragraph. Actual lifted disks show:

* if $S_i\subsetneq S_k$ and $i\to j,k\to l$, then
  $S_j\subsetneq S_l$;
* if $i\to j,i\to l$ with $j\ne l$, then $S_j,S_l$ are nested.

In a strongly connected component, consider its innermost disks. Any
arrow ending at one must start at an innermost disk, by the first
property. Strong connectivity therefore makes every member innermost.
The second property then allows at most one outgoing arrow at each
vertex. A nontrivial strong component is consequently a single cycle.
Its weights are $1/d_1,\ldots,1/d_\ell$, and its spectral radius is

\[
 (d_1\cdots d_\ell)^{-1/\ell}.
 \tag{6}
\]

The full matrix is block triangular in these components. Its radius
equals one precisely when a cycle has all degrees one, a Levy cycle.
Such a cycle belongs to a stable multicurve: iterating the collection
of essential lifts gives an increasing sequence of multicurves,
starting with the cycle. Each has at most $R$ members, so it
stabilizes. Isotopy lifting makes this operation well defined. Hence
no obstruction is equivalent to no Levy cycle. In that case every
cycle has degree product at least two and length at most $R$, giving
(5). This proof includes matrices of nonstable multicurves. ∎

The nesting diagram and the reciprocal-degree calculation agree with
Hub.pdf, pp. 79–81, Theorem 10.3.7, Figure 10.3.4, and equations
(10.3.7)–(10.3.8). The proof above uses the plane disk property and
therefore applies to the present infinite-degree maps.

Realization already implies absence of obstructions. Indeed, if there
were a Levy cycle, prescribe disjoint annuli of modulus at least $T$
in its classes. These structures exist by stretching disjoint collars.
Selected degree-one annular lifts show that this set of structures is
forward invariant under $F$. Every member has extremal length at most
$1/T$ for each cycle curve. A fixed point has strictly positive
extremal length for that curve; choosing $T$ large contradicts
convergence of every orbit to the fixed point. In general a degree-$d$
annular lift has modulus divided by $d$, as is immediate from
$z\mapsto z^d$ and $\operatorname{Mod}A(r,R)=\log(R/r)/(2\pi)$.
The annulus/extremal-length convention is MinskyExt.pdf, p. 6,
equation (2.1) and its following paragraph; the collar construction and
lift diagram appear in Hub.pdf, pp. 139–141, proof of Theorem 10.8.2
and Figure 10.8.1. It remains to prove sufficiency.

## 3. Profiles of rays and the operator on a foliation face

For a unit integrable quadratic differential $q$, let $V(q),H(q)$
have transverse measures $|\Re\sqrt q|,|\Im\sqrt q|$. If
$V(q)=\sum G_i$ is its indecomposable decomposition, put

\[
 L_q(\lambda)=\sum_i\frac{i(G_i,\lambda)^2}{i(G_i,H(q))}.
 \tag{7}
\]

An indecomposable component is either a cylinder or an ergodic measure
on a minimal component; see Wal.pdf, p. 1, introductory definition.
The following finite-type results will be used, with their stated
normalizations:

* $\operatorname{Ext}_X(V(q))=\|q\|_1$, and each nonzero measured
  foliation has its unique Hubbard–Masur differential at $X$:
  Ant.pdf, pp. 5–6, Theorem 5.1. This source explicitly includes punctures
  and integrable simple poles.
* $\operatorname{Ext}_X(\lambda)=\sup_\mu
  i(\lambda,\mu)^2/\operatorname{Ext}_X(\mu)$, and
  $d(X,Y)=\tfrac12\log\sup_\lambda
  \operatorname{Ext}_Y(\lambda)/\operatorname{Ext}_X(\lambda)$:
  Wal.pdf, p. 6, Lemma 2.1, and MiyInt.pdf, p. 12, equation (2.8).
  The reversed ratio in the distance formula is equivalent by symmetry.
* $e^{-2t}\operatorname{Ext}_{r_q(t)}\to L_q$, locally uniformly on
  measured foliations, and
  $\operatorname{Ext}_{r_q(t)}\geq e^{2t}L_q$: Wal.pdf, p. 1,
  Theorem 1.1; pp. 6–7, Lemma 3.2. Uniformity also follows from the
  duality equicontinuity estimate given below.
* The horofunction and Gardiner–Masur boundaries agree. Their Busemann
  points are precisely the profiles $[\sqrt{L_q}]$. Every such point
  has a unique unit representative at every base. See Wal.pdf, pp. 2–3,
  Theorems 1.3–1.4 and 1.6–1.8, and p. 26, equation (11) and Lemma 7.6
  for continuity on a fixed closed compatible cone.

For compatible projectively distinct indecomposables $G_1,\ldots,G_s$
and coefficients $w\geq0,w\ne0$, write

\[
 L_w(\lambda)=\sum_iw_i i(G_i,\lambda)^2,\qquad
 C_X(w)=\sup_{\lambda\ne0}\frac{L_w(\lambda)}{\operatorname{Ext}_X(\lambda)},
 \qquad b_w(X)=\tfrac12\log\frac{C_X(w)}{C_O(w)}.
 \tag{8}
\]

These are Busemann functions normalized at a chosen $O$. Their
one-sided detour costs satisfy

\[
 H(b_w,b_v)=\tfrac12\log\left(
 \frac{C_O(w)}{C_O(v)}\max_i\frac{v_i}{w_i}\right)
 \tag{9}
\]

when the components of $v$ are among those of $w$, and otherwise
the cost is infinite. Zero-over-zero coordinates are omitted.
This is Wal.pdf, pp. 31–33, Lemmas 8.1–8.2 and Theorem 8.3.
Lemma 8.1 supplies test curves whose intersection with one component
dominates the others by an arbitrary factor; it proves both the maximum
in (9) and linear independence of the functions $i(G_i,\cdot)^2$.
Proposition 5.1 on p. 21 computes the cost as
$\lim[d(O,x(t))+b_v(x(t))]$ along an almost-geodesic to $b_w$.

**Lemma 2 (directional energy).** Fix $q$ at $X$, and the entire
representative $g:Y=F(X)\to X$. For each measured foliation $\lambda$,

\[
 e^{-2t}\operatorname{Ext}_{F r_q(t)}(\lambda)
   =\inf_u\{e^{-4t}H_Q(u)+V_Q(u)\}
   \downarrow J_q(\lambda):=\inf_u V_Q(u),\qquad Q=g^*q.
 \tag{10}
\]

Here $u$ ranges over equivariant maps from the punctured source's
universal cover to the dual tree of $\lambda$, with finite conformal
energy. In a $Q$-natural coordinate $x+iy$, $H_Q,V_Q$ are the
integrals of $|u_x|^2,|u_y|^2$, without a factor $1/2$.
The coefficient $Q$ may have infinite total area. The infima use
finite-energy maps on the finite marked source.

*Proof.* The infimum of total conformal energy of these tree maps is
$\operatorname{Ext}(\lambda)$. For the lower bound, the square root
of the energy density is an upper-gradient conformal metric, and the
length of every essential curve is at least its tree translation
length $i(\lambda,\gamma)$. Extremal-length duality gives the bound.
For the reverse bound, the Hubbard–Masur collapse map has local
coordinate $\Re\int\sqrt p$, energy density $|p|$, and energy
$\operatorname{Ext}(\lambda)$. A tree metric differential has rank at
most one, so its trace and squared operator norm agree. The same
argument applies to finite-energy maps by local approximation; a
curve family of zero conformal modulus can be covered by metrics of
arbitrarily small squared area, without changing the lower bound.

Pull the source structures along the marking diagram back to $Y$.
Their energy tensor is exactly
$e^{-2t}|u_x|^2+e^{2t}|u_y|^2$, proving the equality in (10).
The decreasing infimum converges to $\inf V_Q$: test any fixed
finite-energy competitor and let $t\to\infty$. At a simple marked
pole the collapse energy is integrable; there is no boundary term.
The detailed finite-type energy argument is also recorded in
`foliation_tree_energy.md`.

The convergence is uniform on compact normalized foliation sections.
Indeed duality gives, if $d(B,Z)\leq t+c$,

\[
 e^{-t}|\sqrt{\operatorname{Ext}_Z(\lambda)}-
             \sqrt{\operatorname{Ext}_Z(\mu)}|
 \leq e^c\sup_{\operatorname{Ext}_B(\nu)=1}
       |i(\lambda,\nu)-i(\mu,\nu)|.
 \tag{11}
\]

This is a common modulus of continuity on a compact section. For a
varying initial differential at the same base, testing fixed maps in
(10) and dominated convergence also gives upper semicontinuity:
$J_q(\lambda)\geq\limsup J_{q_n}(\lambda)$. ∎

**Lemma 3 (nonzero images and offsets).** A nonzero profile $J_q$ in
(10) is a positive multiple of a Busemann profile. A Busemann endpoint
$b$ therefore has either zero image profile for all its representing
rays, or a well-defined image $T b$ and real number $\ell(b)$ with

\[
 b_{T b}(FZ)+\ell(b)\leq b(Z).
 \tag{12}
\]

The domain is upward closed under inclusion of compatible component
sets. The map $T$ preserves that inclusion and sends each open
compatible face into one open compatible face.

*Proof.* Nonexpansion and (10) give, for $x(t)=F r_q(t)$,

\[
 d(x(0),x(t))-t\longrightarrow
 \beta=\tfrac12\log\sup_\lambda J_q(\lambda)/
                              \operatorname{Ext}_{x(0)}(\lambda)>-\infty.
 \tag{13}
\]

This limit makes $x$, after shifting time, an almost-geodesic. In
detail write the left side $\beta+e(t)$, where $e(t)\downarrow0$.
For large $u\leq v$, set $\gamma(u)=x(u-\beta)$, with
$\gamma(0)=x(0)$. Then

\[
 v+e(v-\beta)\leq d(\gamma(0),\gamma(u))+
 d(\gamma(u),\gamma(v))\leq v+e(u-\beta).
 \tag{14}
\]

Join any omitted finite initial interval continuously. This is exactly
the almost-geodesic definition in Wal.pdf, p. 21, §5. Its endpoint is
Busemann by the boundary results above; its squared profile is $J_q$
up to scale.

For rays $r,s$ write their raw limit functions as
$b+\alpha_r,b'+\alpha_s$, and their image limits as
$c+\beta_r,c'+\beta_s$, all normalized at the common $O$.
Nonexpansion gives
$c(FZ)+\beta_r\leq b(Z)+\alpha_r$. Evaluating the corresponding
inequality for $s$ on $r(t)$, then using Proposition 5.1, gives

\[
 H(c,c')\leq H(b,b')+\beta_r-\beta_s+\alpha_s-\alpha_r.
 \tag{15}
\]

If the image of $s$ exists and $H(b,b')<\infty$, the same inequality
before taking the limit gives $d(O,F r(t))\geq t-C$; hence the image
of $r$ is nonzero too. If $b=b'$, use (15) both ways. The
nonnegative detour costs force $c=c'$ and
$\beta_r-\alpha_r=\beta_s-\alpha_s$. This defines $T,\ell$ and
proves (12). Formula (9) gives the asserted support directions.
Adding (15) in both directions proves finite detour distance for images
of points on the same open face, hence equality of their component
sets. ∎

**Lemma 4 (linear face operator, including its boundary).** On an open
compatible face in the domain of $T$, there is a nonnegative matrix
$M$, from its component basis to the image basis, such that the ray
from $O$ with target profile $L_w/C_O(w)$ has image profile

\[
 J_w=L'_{Mw}/C_O(w),\qquad w\geq0,quad w\ne0.
 \tag{16}
\]

Zero images are allowed on proper faces. On an invariant open face,
$M$ is square with no zero row, in the same basis on both sides.

*Proof.* Partition the area of a representative $q$ into its
vertical cylinders and the measurable, orientation-symmetric ergodic
pieces on its minimal domains. For positive $k_i$, change a natural
coordinate to
$\int^x k(s)\,ds+iy$, where $k=k_i$ on the $i$-th invariant
piece. The indicators are constant in the flow direction. These
coordinates have transition maps $\pm z+c$; bounded positive
weights give a quasiconformal finite-type flat structure, with the same
prong structure at each marked point and zero. Its vertical
measure on piece $i$ is multiplied by $k_i$; the horizontal
foliation stays unchanged. Finite area extends its differential over
the finitely many singularities. Consequently its Walsh coefficient
on piece $i$ is multiplied by $k_i$, independently of subsequent
unit-area normalization.

The source vertical energy splits exactly over this invariant
partition. If $U_i=g^{-1}(E_i)$ and $V_i$ is the restricted energy,
then

\[
 \inf_u\sum_i k_iV_i(u)=\sum_i k_i\inf_u V_i(u).
 \tag{17}
\]

Here is the patching argument, including the admissibility issue.
Choose almost minimizers $u_i$. They can be made equal to a reference
map outside a common compact set and near its finitely many relevant
singularities, with arbitrarily small energy change. First truncate
their distance from the reference along tree segments; the changed
regions tend to zero energy. Then use logarithmic puncture and plane
cutoffs of vanishing Dirichlet energy. On the remaining compact set
the maps can be taken continuous, locally Lipschitz, and of bounded
pairwise distance.

The invariant indicators $\chi_i$ have zero vertical weak
derivative. Mollify them transversely in flow boxes and use a smooth
partition of unity. The extra vertical derivatives are
$\sum (\partial_y\zeta)(\chi_{i,\epsilon}-\chi_i)$, which tend to
zero in $L^2$. The resulting nonnegative weights sum to one. Their
tree barycenter has vertical speed bounded by the weighted sum of the
individual speeds plus the bounded pairwise diameter times the
absolute weight derivatives. Its limiting vertical energy is at most
$\sum_i k_iV_i(u_i)$. Horizontal energy may increase but is finite
at every stage. All maps remain equivariant. The reverse inequality
in (17) is immediate. This proves (17).

Thus the image profile is linear in the $k_i$. Lemma 3 puts all
positive images in one fixed component span. The separating curves
of Wal.pdf, p. 31, Lemma 8.1 give linear independence and, by limits
$k\to e_i$, nonnegative coefficients. This produces $M$.
For rays starting at the reweighted bases the raw target and image
offsets at $O$ are
$\tfrac12\log C_O(w)$ and $\tfrac12\log C'_O(Mw)$.
Their difference is base-independent by Lemma 3. This gives the exact
normalizing denominator in (16) for rays based at $O$.

To include zero weights, let $w_n>0\to v\geq0,v\ne0$. Continuity of
modular representatives at $O$ (Wal.pdf, p. 26, equation (11) and
Lemma 7.6) and the upper semicontinuity in Lemma 2 give
$J_v\geq L'_{Mv}/C_O(v)$. If $J_v\ne0$, Lemma 3 and finite
$H(b_{w_n},b_v)$ put its components in the same image family; write
$J_v=L'_a$. Substitute (9) into (15), retaining both offsets. The
normalization factors cancel to give

\[
 \max_j\frac{a_j}{(Mw_n)_j/C_O(w_n)}
 \leq\max_i\frac{v_i/C_O(v)}{(w_n)_i/C_O(w_n)}.
 \tag{18}
\]

Therefore $a\leq Mv/C_O(v)$. The opposite inequality follows from
the previous profile bound and separating curves. If $Mv=0$, the
same argument rules out $J_v\ne0$. This proves (16) on every proper
face without using any zero-weight quasiconformal deformation. ∎

## 4. An escaping orbit forces an eigenvalue at least one

**Lemma 5.** If $F$ has no fixed point, some invariant compatible
face from Lemma 4 has $\rho(M)\geq1$.

*Proof.* Put $x_n=F^nO$, $a_n=d(O,x_n)$. The orbit is unbounded by
§1. Choose record indices $n_i$ with $a_{n_i}\to\infty$ and
$a_{n_i}\geq a_j$ for $j\leq n_i$. For each fixed $k\geq0$,

\[
 d(x_{n_i-k},x_{n_i})\leq a_k,\qquad
 -a_k\leq a_{n_i-k}-a_{n_i}\leq0.
 \tag{19}
\]

On a common diagonal subsequence let the initial unit differentials
of all these segments, their normalized horofunctions, and their
offsets converge. Set

\[
 h_k(Z)=\lim_i[d(Z,x_{n_i-k})-a_{n_i}]=\eta_k(Z)+c_k,
 \quad\eta_k(O)=0,\quad c_k\leq0,\quad c_0=0.
 \tag{20}
\]

Nonexpansion gives $h_k(FZ)\leq h_{k+1}(Z)$. Consequently

\[
 h(Z):=\sup_{k\geq0}h_k(Z)
 \quad\hbox{is real, 1-Lipschitz, }h(O)=0,\quad h(FZ)\leq h(Z).
 \tag{21}
\]

Indeed $-d(O,Z)\leq h(Z)\leq d(O,Z)$. The use of a supremum and
the nonpositive record offsets are essential.

Let $q_k$ be the limiting initial differential and
$\Lambda_k=V(q_k)$, with $\operatorname{Ext}_O\Lambda_k=1$.
For far points $Y,Z$, at distances $U,V$ from $O$, their
initial vertical foliations obey

\[
 i(\Lambda_Y,\Lambda_Z)\leq \exp(d(Y,Z)-U-V).
 \tag{22}
\]

This follows by applying intersection duality at $Y$, using
$\operatorname{Ext}_Y\Lambda_Y=e^{-2U}$ and extremal-length
distortion from $Z$ for the other foliation. The shifts in (19)
remain mutually a bounded distance apart, so
$i(\Lambda_k,\Lambda_l)=0$ for all $k,l$.

These foliations use one finite compatible set of indecomposables
$G_1,\ldots,G_s$. To justify finiteness even for this countable
collection, identify foliations with measured geodesic laminations
(DLR.pdf, p. 9, §2.2). Their supports have no transverse crossings.
Choose positive summable coefficients, decreasing fast enough for
convergence of the transverse measures on each compact transversal.
The sum is a measured lamination and dominates every summand after
scaling. Its finite indecomposable decomposition (Wal.pdf, p. 1)
contains that of every summand: the Radon–Nikodym density of an
invariant dominated measure is constant on each ergodic piece.
Every component in the sum occurs in at least one summand.

The horofunction $\eta_k$ calibrates the limiting ray $r_{q_k}$,
so $\eta_k\leq b_{q_k}$ by its Lipschitz inequality. On the other
side, normalize the extremal-length profiles of $x_{n_i-k}$ by
$e^{-2a_{n_i-k}}$. Equation (11) gives a uniform limit $E_k^2$
on a compact section, normalized by
$\sup E_k^2/\operatorname{Ext}_O=1$. Intersection duality gives
$E_k^2\geq i(\Lambda_k,\cdot)^2$, hence

\[
 \tfrac12\log\operatorname{Ext}_Z(\Lambda_k)
 \leq\eta_k(Z)\leq b_{q_k}(Z).
 \tag{23}
\]

Choose any positive profile on all the $G_j$, with Busemann function
$b$. There are constants $C_-,C_+<\infty$ such that, globally,

\[
 b-C_-\leq h\leq b+C_+.
 \tag{24}
\]

For the upper bound, the coefficients of all $L_{q_k}$ on this
finite family are uniformly bounded: $L_{q_k}\leq\operatorname{Ext}_O$,
and testing any foliation intersecting a specified $G_j$ bounds its
coefficient. Thus $b_{q_k}\leq b+C_+$, uniformly in $k$, and
$c_k\leq0$. For the lower bound, each $G_j$ occurs with some
coefficient $\alpha>0$ in one $\Lambda_k$. Duality gives
$\operatorname{Ext}_Z\Lambda_k\geq\alpha^2\operatorname{Ext}_ZG_j$.
Thus $h\geq\tfrac12\log\operatorname{Ext}_ZG_j+d_j$ for every $j$.
Finally (8) bounds $b$ above by
$\tfrac12\log\sum_j w_j\operatorname{Ext}_ZG_j$ plus a constant,
which is at most the maximum of these finitely many half-logarithms
plus a constant. This proves (24).

Define the order-preserving operator

\[
 (\mathcal A u)(Z)=\inf_X\{u(X)+d(Z,FX)\}.
 \tag{25}
\]

It commutes with constants. Equation (21) implies
$\mathcal A h\geq h$. If $b$ is Busemann and $r$ is its ray
from $O$, then

\[
 \mathcal A b(Z)=\lim_{t\to\infty}[d(Z,Fr(t))-t].
 \tag{26}
\]

If the profile is zero, both sides are $-\infty$, by (10)–(11).
Otherwise call the limit $B$. Testing $X=r(t)$ gives the upper
inequality. Nonexpansion gives $B(FX)\leq b(X)$; since $B$ is
1-Lipschitz, $B(Z)\leq b(X)+d(Z,FX)$, proving the reverse inequality.
By Lemma 3 a finite value is a Busemann function plus its offset.

From (24), monotonicity and $\mathcal A h\geq h$,

\[
 \mathcal A^m b\geq h-C_+\geq b-C_+-C_-,\qquad m\geq1.
 \tag{27}
\]

Every iterate is therefore finite. Write
$\mathcal A b=b'+\ell$. The inequality $b\leq b'+C$, evaluated
on the ray to $b'$, gives $H(b',b)<\infty$. By (9), the component
set of $b$ is contained in that of $b'$. Reapplying the
order-preserving operator gives an increasing chain of component
sets. Their union is finite by the same compatible-sum argument as
above; hence the chain stabilizes in an invariant open face.

Let $M$ be its matrix. The original $b$ is represented by a
nonzero coefficient vector $a\geq0$ on that face. Lemma 4, including
proper faces and its scalar normalization, gives by telescoping

\[
 (\mathcal A^m b)(O)=\tfrac12\log\frac{C_O(M^m a)}{C_O(a)}.
 \tag{28}
\]

If $\rho(M)<1$, then $M^m a\to0$, so (28) tends to
$-\infty$. But (27) bounds it below by $-C_+$. Therefore
$\rho(M)\geq1$. ∎

The remaining sections show that for an unobstructed entire map every
invariant face instead has spectral radius strictly less than one.

## 5. The invariant density of a fixed ray

**Lemma 6 (speed and density).** In Lemma 2, fix a foliation
$\lambda$ with $J_q(\lambda)>0$. On the orienting double cover of
$Q=g^*q$, write $\mu=|\sqrt Q|^2$, taking two copies if $Q$ is
already a square. The vertical speeds of minimizing sequences for
$V_Q$ converge in $L^2(\mu)$ to one nonnegative invariant function
$A_*$, with $\|A_*\|_2^2=2J_q(\lambda)$.

For $\lambda=H(q)$, let $R_t$ be the unit differential at
$F r_q(t)$ whose horizontal foliation is proportional to $\lambda$.
There is a fixed nonnegative vertical-flow-invariant density
$\rho_q$ on $X$, of integral one against $|q|$, such that

\[
 \int_X\left|\left(\frac{(g_t)_*R_t}{q_t}\right)(h_tz)
                        -\rho_q(z)\right|\,|q(z)|\longrightarrow0.
 \tag{29}
\]

Here $h_t:X\to r_q(t)$ is the affine marking, and $g_t$ is the
entire map in its pullback diagram. On a minimal ergodic piece $E_i$
of area $a_i$, the density is constant and equals
$J_i/(J a_i)$, where $J_i=\inf V_i$. On a cylinder this formula
asserts its total pushed mass, not pointwise constancy.

*Proof.* The lifted vertical flow is complete almost everywhere and
preserves $\mu$. Indeed the corresponding target flow is complete
apart from its finitely many singular separatrices; every finite
trajectory avoiding the target marks lifts through the covering.
The symmetric time averages $B_T$ on $L^2(\mu)$ converge to the
orthogonal projection $P$ onto invariant functions. This needs no
finite total area: it holds on the span of differences
$v-v\circ\Phi_s$, by the two end intervals of an average, and hence
on their closed span, the orthogonal complement of the invariant
functions. Density and the contraction norm extend convergence.

For an admissible map $u$ write $A_u=|u_y|$, so
$\|A_u\|_2^2=2V_Q(u)$. Averaging the tree-valued maps along the
same flow gives

\[
 J\leq\tfrac12\|P A_u\|_2^2.
 \tag{30}
\]

Here are the regularity details for this use of averaging. First take
$u$ with compactly supported gradient, bounded derivatives in flat
coordinates, and constant fixed-point sections near the finitely many
marked punctures. Such sections exist because the peripheral tree
actions fix points; extend over a finite cell decomposition by tree
segments. Finite-energy maps are approximated in directional energy
by these maps, by distance truncation and the capacity-zero cutoffs
used in Lemma 4. The displacement of the symmetric time barycenter
from $u$ is at most $CT$; its vertical speed is at most $B_TA_u$.
The latter follows from the estimate
$d(\operatorname{bar}\nu,\operatorname{bar}\nu')\leq\int d(x,x')\,d\pi$
for any coupling. For a tree this estimate follows by adding the two
squared-distance variance inequalities and decomposing the connecting
arcs at their branch points.

The averaged map is initially defined off the flow cuts. For fixed
$T$, use a logarithmic cutoff at infinity, whose Dirichlet energy on
$r<|z|<r^2$ is $2\pi/\log r$, and analogous small puncture cutoffs.
The bound $CT$ controls the added energy. After these operations only
a compact region remains. It meets finitely many cuts, the inverse
images of the finite target separatrix segments of lengths at most
$T$; local finiteness follows from analyticity of $g$ away from its
finitely many critical points in that compact set. Excise the cut
endpoints by capacity-zero cutoffs, and interpolate the two traces in
narrow horizontal collars of the vertical cuts. These collars add
arbitrarily small vertical energy, since their weights have zero
vertical derivative. Their horizontal energy is finite for each fixed
width. Symmetric averaging respects the orienting involution, so the
maps descend and stay equivariant. Thus the off-cut speed estimate
produces admissible maps. Letting first the gluing error and then
$T^{-1}$ tend to zero proves (30). The finite-energy approximation
extends it to the collapse maps used below.

For two competitors the pointwise tree midpoint has speed at most
$(A_u+A_v)/2$. Consequently

\[
 \|A_u-A_v\|_2^2\leq4(V_Q(u)+V_Q(v)-2J).
 \tag{31}
\]

Every minimizing sequence therefore has the same $L^2$ limit $A_*$,
and $\|A_u-A_*\|_2^2\leq4(V_Q(u)-J)$. Equation (30) gives
$\|A_u-PA_u\|_2^2\leq2(V_Q(u)-J)$, so $A_*$ is invariant.
By (17) an unweighted minimizing sequence minimizes every restricted
energy simultaneously, and
$J_i=\tfrac12\int_{g^{-1}E_i} A_*^2\,d\mu$.

Take the harmonic collapse $u_t$ for $\lambda$ at $F r_q(t)$,
expressed on the fixed source. Put $\epsilon_t=e^{-4t}$ and
$e_t=e^{-2t}\operatorname{Ext}_{F r_q(t)}\lambda$. Then

\[
 e_t=V_Q(u_t)+\epsilon_tH_Q(u_t)\downarrow J,
 \quad V_Q(u_t)\to J,\quad\epsilon_tH_Q(u_t)\to0.
 \tag{32}
\]

Its unit differential's area, pulled to the orienting cover and divided
by its degree, is

\[
 d\nu_t=\frac{A_{u_t}^2+\epsilon_t|(u_t)_x|^2}{2e_t}\,d\mu
 \longrightarrow d\nu_*:=\frac{A_*^2}{2J}\,d\mu
 \quad\hbox{in full total variation}.
 \tag{33}
\]

For example its $L^1$ error is at most
$2\sqrt{2\eta_t}+2\eta_t$, where $\eta_t=(e_t-J)/e_t$.
This follows from (31), Cauchy–Schwarz on the difference of squares,
and the two remaining terms in (33).

For $\lambda=H(q)$, the phase error between the complex pushforward
and the area pushforward is at most
$2\sqrt{\epsilon_tH_Q(u_t)/e_t}$. To verify the sign, if
$\theta=\arg R_t-\arg(g_t^*q_t)$, the normalized horizontal energy
fraction equals $\int |R_t|\sin^2(\theta/2)$. Thus
$\int|R_t||e^{i\theta}-1|\leq2\sqrt{\epsilon_tH_Q(u_t)/e_t}$.
The identity of complex measures is
$g_*[r\,\overline{g^*q}/|g^*q|\,dA]
 =(g_*r)\bar q/|q|\,dA$; it accounts for the real Jacobian and the
squared complex derivative in (4).

The probability $g_*\nu_*=\rho_q|q|$ is invariant under the target
flow. On its minimal ergodic pieces the density is constant, with the
mass specified by (17). Transporting the marking diagram back to the
fixed source and target now gives (29). No assertion that the finite
invariant measure occupies an open covering component is used. ∎

**Lemma 7 (cylinder columns).** If $q$ is vertically Strebel, with
cylinders of moduli $m_j$, then

\[
 J_q(\lambda)=\sum_j\sum_{U\text{ essential annular lift}}
               \frac{m_j}{d_U}\,i(\alpha_U,\lambda)^2.
 \tag{34}
\]

Here $\alpha_U$ is the lifted core and $d_U$ its covering degree.
Universal strips and inessential annuli have zero contribution.

*Proof.* A cylinder of width $a$, vertical circumference $L$, and
modulus $a/L$ lifts either to a strip or to an annulus of width $a$
and circumference $dL$. On every closed vertical fiber, the tree map
has translation length at least $i(\alpha_U,\lambda)$.
Cauchy–Schwarz along that fiber, followed by integration across its
width, gives the lower bound $a\,i(\alpha_U,\lambda)^2/(dL)$.

For the upper bound use the constant-speed map to the translation axis
on an essential annulus and a fixed-point map on an inessential one.
Interpolate with a finite-energy reference using a cutoff depending
only on the horizontal coordinate. Its derivative is supported on a
compact subannulus, and the old vertical energy of the boundary
collars tends to zero. On a universal strip, symmetric time averages
have vertical speed bounded by convolution of $|u_y|$ with
$(2T)^{-1}1_{[-T,T]}$, which tends to zero in $L^2$. Their distance
from the reference has $L^2$ norm at most $T\|u_y\|_2$, so the
same horizontal cutoff has finite horizontal energy. Select finitely
many components carrying all but an arbitrarily small amount of the
reference energy, include all essential annuli, and perform these
replacements there. Leave the others unchanged. This gives the upper
bound; the complement of the lifted critical graph has full area.
Finiteness of the essential lifts is Lemma 1. ∎

In an invariant face, Lemma 4 and (34) show that a cylinder column has
only cylinder rows. In the order (minimal components, cylinders),

\[
 M=\begin{pmatrix}B&0\\ E&D\end{pmatrix},
 \tag{35}
\]

where $D$ is diagonally conjugate to the reciprocal-degree matrix of
the cylinder multicurve. That multicurve is stable: (34) includes
every essential closed lift, and the face is invariant. In particular
an unobstructed map has $\rho(D)\leq2^{-1/R}$.

## 6. Almost equality and the finite-area components

We need a geometric consequence of simultaneous companion equality
and efficient entire pushforward. This section proves it without
assuming that the marked structures are a bounded distance apart.

**Lemma 8 (no finite-area component).** Let $X_n,Y_n$ be marked
spheres, $g_n:Y_n\to X_n$ the entire representatives of the fixed
map $f$, and $q_n$ unit integrable differentials at $X_n$. Put

\[
 a_n=\operatorname{Ext}_{Y_n}H(q_n),\quad
 b_n=\operatorname{Ext}_{Y_n}V(q_n),\quad
 0<c\leq a_n,b_n\leq C,\quad a_nb_n\to1.
 \tag{36}
\]

Let $r_n$ be unit with $H(r_n)=H(q_n)/\sqrt{a_n}$. Suppose

\[
 \|(g_n)_*r_n-q_n\|_1\longrightarrow0.
 \tag{37}
\]

If $f$ is unobstructed, no affine rescaling of $q_n$ has a nonzero
integrable rational limit. All its limiting mass is in thin annular
models. For each fixed $M_0>1$, actual flat cylinders of $q_n$ of
modulus at least $M_0$ consequently cover area tending to one, after
subsequence extraction.

*Proof.* We give the geometric, analytic, and thin-model steps in turn.

### 6.1. Finite components and their capacity

Normalize a finite marked configuration affinely and extract all its
successive clusters. Rescale each collapsed cluster by its diameter,
and repeat until no cluster splits. This is a finite rooted tree of
stable marked spheres. The root includes the original infinity; a
nonroot component has its parent node at infinity. Keep all special
points, including those where the differential is regular.

The $L^1$ bound and the holomorphic submean estimate give normal
coefficient limits away from these points. A nonzero limit $Q_v$
is integrable on its sphere and has only simple poles. Call it a
finite-area component. If it has $m_v$ finite poles, define its
capacity $c_v=m_v-2\geq1$. A nonzero integrable sphere differential
has at least four poles altogether. If a tree vertex has $n_v$
special points, then $c_v\leq n_v-3$, and

\[
 \sum_v(n_v-3)=N-|\{v\}|-1\leq N-2=R.
 \tag{38}
\]

Thus total positive capacity is at most $R$. Every nonzero affine
integrable limit belongs to one of these charts: its at least three
distinct finite surviving poles locate a marked cluster and fix its
scale up to a bounded affine change. Two pieces in the same chart
cannot have disjoint positive limiting mass, because their full
holomorphic coefficient limits agree and would overlap.

HSS.pdf, p. 24, Theorem 5.2, with p. 22, Definition 5.1, gives a finite
disjoint mass decomposition into integrable affine models and thin
models $c_n dz^2/z^2$ on increasingly long annuli. Its integrable
models are precisely the components just described. To check that a
restricted model determines the full coefficient, extract full
coefficient limits away from limiting poles. On a disk where a
restricted nonzero model $Q$ exists, the indicators would converge
to the holomorphic quotient $Q/Q_0$. A limit of indicators takes
only the values zero and one, so this nonzero quotient is one.
Analytic continuation gives the full limit $Q_0=Q$. Thin mass cannot
supply a nonzero full limit on a compact set away from special points:
its coefficient tends to zero at that scale, unless it concentrates
at a smaller marked cluster. Removing small neighborhoods of these
finitely many points removes arbitrarily little of the integrable
limit's mass.

### 6.2. The geometric injection from source to target

Let $s_n$ be unit with $V(s_n)=V(q_n)/\sqrt{b_n}$. Affinely deform
$q_n$ in its natural coordinates by factors
$1/\sqrt{b_n},1/\sqrt{a_n}$, obtaining $Q_n$ on $X'_n$, of area
$I_n=1/\sqrt{a_nb_n}$. It has exactly the pair
$(V(s_n),H(r_n))$. This explicitly bounded quasiconformal deformation
preserves the marked cluster components, pole orders and outer curve
classes; it multiplies their areas by $I_n\to1$.

For completeness, the leaf-space geometry needed to compare $Y_n$
with $X'_n$ is as follows. For any integrable finite-type
differential $Q$, the completion $U$ of its punctured universal
cover is a complete geodesic CAT(0) space, with infinitely branched
completion at punctures (DLR.pdf, p. 8, §2.1; pp. 9–10, Remark 8).
Completed vertical and horizontal leaves are convex geodesic trees:
their prong angles are at least $\pi$; regular leaves are complete
geodesic lines. Their transverse-distance quotients are the actual
leaf trees $T_V,T_H$. A flat geodesic meets each regular leaf at most
once, and such a separating line must be crossed by every joining
path. Hence for $P=(P_V,P_H)$,

\[
 d_V(P_Vx,P_Vy)=\int_{[x,y]}|\Re\sqrt Q|,\quad
 d_H(P_Hx,P_Hy)=\int_{[x,y]}|\Im\sqrt Q|,
 \quad d_Q\leq d_V+d_H\leq\sqrt2\,d_Q.
 \tag{39}
\]

Critical leaves have zero transverse measure. A path through a completed
puncture is approximated by a detour whose added transverse length
tends to zero. The image $C_Q=P(U)$ is therefore closed, has complete
convex fibers, projects onto both actual trees, and admits paths
monotone in both coordinates. No extra unrealized tree-completion
points are appended.

Such a subset has the following elementary property: every point
outside it lies in a product of two tree directions disjoint from it.
Indeed, for $(a,b)\notin C$, project $b$ to the complete fiber
$C_a$, and cut strictly between it and $b$. The first-coordinate
projection of $C$ over the direction containing $b$ is convex and
stays a positive distance from $a$. Otherwise a monotone path from
the projected point in $C_a$ would, by closedness, put the cut point
in that fiber. Cutting the first tree between $a$ and this projection
gives the missing product. It follows that if a product rectangle has
less than $\eta^2$ area outside $C_Q$, its inner rectangle at margin
$\eta$ is entirely in $C_Q$. An embedded product rectangle in $C_Q$
has regular flat interior: a zero has more than four quadrant sectors
in its link and a completed puncture has an infinite chain; neither
admits the four-sector closed link of a rectangle's interior.

The marking and finite Whitehead equivalences identify the actual
leaf trees for $V(s_n),H(r_n)$ with those for $Q_n$. The finite
Whitehead convention is explicit in Ant.pdf, p. 5, footnote 3. The
product of the two source collapse maps has unsigned Jacobian integral

\[
 D_n=\int_{Y_n}\sqrt{|r_ns_n|}
       \left|\cos\frac{\arg s_n-\arg r_n}{2}\right|\leq1.
 \tag{40}
\]

Its area over the canonical core $C_{Q_n}$, counted with multiplicity
and then modulo the deck action, is at least $I_n$. Moreover all
outside area and all duplicate core coverage are bounded by $D_n-I_n$,
and negative core coverage has area at most $(D_n-I_n)/2$.

Here is an explicit justification of that counting assertion. Generic
regular leaves of $Q$ lift to proper lines with distinct endpoints
in the boundary of a compact truncated-surface model. To see this for
punctures, truncate small flat cone disks and replace each straight
chord in a lifted disk by its boundary arc. If the angular separation
is $\theta\leq\pi$, the length factor is
$\theta/(2\sin(\theta/2))\leq\pi/2$. Convexity prevents reentry into
the same lifted disk. These replacements give uniform quasigeodesic
lines in the universal cover of a compact surface with boundary.
The convex-cocompact model in DLR.pdf, pp. 14–15, §2.6, identifies its
boundary. Foliation equivalence preserves the generic leaf endpoints;
critical leaves are a transverse-null collection. Intersecting
vertical and horizontal $Q$-leaves cross once and have alternating
endpoints. Representatives of the same two leaves on the other marked
surface therefore have signed crossing count one. Almost everywhere
the unsigned count is finite, by the area formula. Thus
$N_+-N_-=1$ and $N=N_++N_-\geq1$.

Over $C_Q$ the quotient is just the ordinary target surface. Apply
the usual local area formula there to the partial map $P^{-1}(P_s,P_r)$:

\[
 D_{\rm core}=\int_{X'}N\,|Q|\geq\|Q\|_1,
 \qquad D_{\rm core}-\|Q\|_1=2\int_{X'}N_-\,|Q|.
 \tag{41}
\]

Countably many transverse charts suffice; critical and zero-Jacobian
loci do not affect this integral. At a noncritical tree point the
transverse arcs share an interval, even when other branch points are
dense. No quotient measure on the space of nonintersecting leaf pairs
is used. Subtracting (41) from (40) proves the assertions about outside
and duplicate area. The linked-endpoint curve count appears in
DLR.pdf, p. 11, after Lemma 9; the preceding argument gives the
generic-leaf extension used here.

Since $I_n\to1$, (40)–(41) also imply
$\|r_n-s_n\|_1\leq2\sqrt{1-D_n^2}\to0$: pointwise square the
coefficient difference and use Cauchy–Schwarz with the factors
$|r|+|s|\pm2\sqrt{|rs|}|\cos((\arg s-\arg r)/2)|$.

Now take any source finite-area limit $r_n\to R_0\ne0$ in an affine
chart. Away from its finitely many special points and zeros, both
collapse coordinates converge smoothly to the $R_0$ coordinates.
Their images contain product rectangles of a fixed positive size.
The missing-direction assertion and the vanishing outside area put
each inner rectangle wholly in $C_{Q_n}$. Thus they define local
maps $h_n$ into $X'_n$, agreeing on overlaps, with

\[
 h_n^*Q_n\longrightarrow R_0,
 \qquad K(h_n)\longrightarrow1
 \tag{42}
\]

on compact regular subsets. Negative orientation would consume a fixed
amount of negative crossing area, so the orientation is positive.
They are equivariant for the original marking action, preserving every
oriented marked loop class. They are eventually injective on each
fixed compact subset: two coincident images from distinct limiting
points would have overlapping image flat disks of a fixed positive
area, contradicting the duplicate-area bound. Coinciding limiting
points are excluded by local injectivity.

Normalize the target affinely on one such disk. Remove the small
Beltrami coefficient locally, use the univalent value/derivative
normalization and Koebe's theorem, and obtain a nonzero integrable
rational target limit $Q_0$. The normalization contains a fixed
Euclidean image disk without marked points; (42) keeps its coefficient
nonzero. Continue the normal-family argument along overlapping disks
and exhaust the source component. The limit is a univalent map
$H:\widehat{\mathbb C}\setminus S\to\widehat{\mathbb C}$, where
$S$ is the finite special set, satisfying $R_0=H^*Q_0$.
Local Beltrami corrections tend to the identity, so these limits agree.
A univalent map at an isolated puncture has no essential singularity
(its image there would meet the open image of a disjoint regular disk),
and extends meromorphically. Thus $H$ extends to a Möbius map.

It is in fact affine. If $H(\infty)=b\ne\infty$, a sufficiently
large positively oriented source circle maps to a small clockwise
circle about $b$. Its source homology is $+1$ on the nonempty
finite marked cluster it surrounds; the target homology is $-1$
on labels tending to $b$, and zero elsewhere. These vectors cannot
agree. Uniform convergence on the circle and the original equivariance
of $h_n$ contradict this. The argument also applies to the root,
whose circle surrounds all finite labels. Thus finite pole counts,
component masses, and the full marked outer curve class are preserved.
Regular special nodes are retained: otherwise their surrounding loop
would become contractible. Conversely no target special point can
lie in the regular limiting image, since nearby marked points would
lie in the puncture-free images for large $n$.

Two distinct source components cannot have the same target component:
their Möbius images each exhaust it apart from finitely many points,
giving duplicate area on a fixed common disk. We have proved an
injection from source finite-area components to target finite-area
components, preserving capacity and outer marked curve classes.

### 6.3. Analytic transfer in the opposite direction

Set $p_n=(g_n)_*r_n$. By (37), $\|p_n\|_1\to1$, and its target
component limits are those of $q_n$. Define the phase defect

\[
 \delta_n(z)=1-\Re\frac{r_n(z)\overline{p_n(g_n(z))g_n'(z)^2}}
 {|r_n(z)|,|p_n(g_n(z))|,|g_n'(z)|^2}.
 \tag{43}
\]

Give it any value in $[0,2]$ at the discrete exceptional points.
Change of variables gives exactly

\[
 \int|r_n|\delta_n=1-\|p_n\|_1\to0,
 \qquad (g_n)_*|r_n|\geq|p_n|,
 \quad\|(g_n)_*|r_n|-|p_n|\|_1\to0.
 \tag{44}
\]

Every positive target finite-area component therefore receives positive
mass from some source piece in the finite decomposition. A source thin
piece cannot provide it. A source finite-area piece that provides it
has a polynomial limit $G$ of degree $d\geq1$ with

\[
 R_0=cG^*P_0,\qquad c>0,
 \tag{45}
\]

and all of that source component's mass goes to this one target
component. We supply the analytic details, since no bound on the
positions of other target singular values is assumed in a nonroot
chart.

Choose a compact target set of positive $P_0$-mass avoiding all
finite limiting marked positions and zeros. In a source finite-area
piece, restrict to a compact set away from all special points and
zeros. A centered maximal-function selection applied to (43) gives
good preimages there with phase defect averages tending to zero on
every centered disk, including shrinking disks. The elementary weak
$(1,1)$ estimate follows by disjoint-disk selection and a fivefold
cover. Koebe's quarter theorem bounds the inverse derivative scale by
the distance to an actual source marking, which the inverse branch
omits.

Continue these inverse branches over compact disks exhausting the
universal cover of the target plane minus its finite limiting special
set. Each projected compact avoids all actual target singular values
for sufficiently large $n$. Koebe distortion propagated through
finitely many overlapping target disks gives normality of the lifts,
after the chosen source normalization. Their nonconstant limit $H$
defines a covering $G:H(\mathbb D)\to\mathbb C\setminus B$.
Indeed, if $H(u)=H(v)$, local inverse convergence gives nearby
coincidences for the approximating lifts, forcing equality of the
projected target values. Thus the limiting $G$ is well defined.
Every target path lifts through the universal cover and then through
$H$, proving covering, rather than merely local univalence.

A nonshrinking source scale and (44) make $R_0/G^*P_0$ positive
real, hence constant. Its finite area forces finite covering degree.
Compactify this finite covering at its finitely many ends. The
univalent inclusion of its domain into the plane extends
meromorphically over them, and has degree one; the compactification
is a sphere. Hence $G$ is rational. A finite pole would have negative
winding on a small surrounding circle, which uniform limits of the
entire approximants cannot have. So $G$ is polynomial. Convergence
extends across all finite holes by the maximum principle. Except over
finitely many target nodes, the whole integrable source component
therefore maps into this one target chart. Its pushed mass is
$cd\,|P_0|$, proving the assertion about all of its mass.

A shrinking inverse scale instead yields $G^*P_0=C\,dz^2$. For a
thin source piece, write its model $c_n dz^2/z^2$ on
$r_n<|z|<R_n$, with $2\pi|c_n|\log(R_n/r_n)\to\alpha>0$.
Select good centers using the centered maximal estimate in the
logarithmic cylinder, for both the phase defect and restricted-model
error. Delete logarithmic distances $H_n\to\infty$,
$H_n=o(\log(R_n/r_n))$, from all zero and pole radii and both ends.
The deleted model mass tends to zero, since there are only boundedly
many rational factors. At a remaining center $z_n$, finite
factorization gives on compact subsets of $\mathbb C^*$

\[
 \frac{z_n^2r_n(z_n\zeta)}{c_n}
       =K_n\zeta^j(1+o(1))\longrightarrow\zeta^{-2}.
 \tag{46}
\]

Here the coefficient $r_n(z)$ in (46) denotes the source differential,
not the annulus inner radius. To check the last limit, the restricted
model error on a fixed logarithmic disk says
$K_ne^{(j+2)u}1_{V_n}\to1$ in $L^1$. The indicators tend to one
in measure, so $K_n$ is bounded above and away from zero; the limit
forces $j=-2,K=1$. This recovers the full rational coefficient.
There is an inner actual pole, since inner poles outnumber inner
zeros by two. Koebe therefore bounds the inverse scale relative to
$|z_n|$. Nonshrinking relative scale gives
$G^*P_0=C\,dz^2/z^2$; shrinking relative scale gives
$G^*P_0=C\,dz^2$. The every-centered-disk defect bound still applies
at the smaller scale.

Both flat-source alternatives are impossible. At target infinity put
$s=1/w$ and $P_0=s^k u(s)ds^2$, where $k\geq-1$ and $u(0)\ne0$.
A square-root primitive has a finite limit and zero additive period
after at most two turns. Over a punctured neighborhood of infinity a
connected covering end is either finite or universal. In a universal
end, the source inclusion, affine in that primitive in the constant
case and exponential in it in the $dz^2/z^2$ case, is periodic and
cannot be injective. In a finite end the inclusion tends to a finite
source point (nonzero in the exponential case). Its univalence forces
a simple local coordinate there, making $G$ have a finite pole,
again contradicting winding for entire approximants. This proves the
thin exclusion and (45).

The univalent estimates used here are Beliaev-Conformal.pdf, pp. 39,
41–42, Theorems 3.2.5, 3.2.9 and 3.2.11; normality is p. 9,
Theorem 2.2.5. Covering lifts, sheet counts and subgroup classification
are Hat.pdf, p. 70, Propositions 1.32–1.33, and p. 76, Theorem 1.38.
The foregoing limits use these on fixed disks; local univalence alone
is not taken as a normal-family criterion.

If $m(R_0),m(P_0)$ count finite simple poles in (45), polynomial
ramification gives

\[
 m(R_0)-2\geq d\,[m(P_0)-2].
 \tag{47}
\]

Indeed above a simple pole, local degree $e$ gives order $e-2$, so
only unramified preimages remain poles. If $R_b$ is the total
ramification over that pole, their number is at least $d-2R_b$.
Sum and use total finite polynomial ramification $d-1$. Every target
finite-area component is fed, and each source component feeds at most
one. Thus total source capacity is at least total target capacity.

### 6.4. Equality of capacities gives a Levy cycle

The geometric injection gives the opposite capacity inequality, so
they are equal. In (47) every capacity is a positive integer. Equality
forces every source component to be used, exactly one source for each
target, and all polynomial degrees to be one. The geometric injection
is a bijection preserving the full outer marked curve classes; the
analytic affine maps consequently permute that finite family.

A root target cannot receive a polynomial limit. All its target
singular values remain bounded. A sufficiently large source circle
for the polynomial limit encloses a finite nonempty set of sheets
over a disk containing all these singular values. For the entire
approximants that set is invariant under all monodromy generators:
their lifts cannot cross the source circle, whose image is outside
the disk. The regular covering is connected, so its monodromy is
transitive; a finite invariant set of sheets contradicts infinite
degree. Nor can an affine source be the root while its target is a
proper cluster: uniform convergence to the affine map makes the
approximants injective on a fixed disk containing all $N$ source
marks. Their distinct images would be $N$ marks in a target cluster
containing fewer than $N$, contrary to $f(P)\subset P$.

All components in the permutation are therefore nonroot. Their outer
cluster curves are essential. Rouché's theorem on large fixed circles
in their charts gives actual degree-one inverse disks for large
finite $n$, containing precisely the corresponding marked clusters.
The geometric identifications preserve the marked curve classes, not
only the subsets of labels. A nonempty permutation supplies a Levy
cycle. Lemma 1 excludes it for an unobstructed map. Thus there are no
finite-area components.

### 6.5. Thin models give actual flat cylinders

In a thin model let $L_n=\log(R_n/r_n)\to\infty$. Delete
logarithmic neighborhoods of width $\sqrt{L_n}$ of every zero and
pole radius and both annulus ends, and discard the finitely many
remaining bands of length at most $\sqrt{L_n}$. This loses (o(1))
model mass. On every other band finite factorization gives, uniformly,

\[
 z^2q_n(z)/c_n=B_n e^{ku}(1+O(e^{-\sqrt{L_n}})),\qquad u=\log z,
 \tag{48}
\]

where $k$ is an integer in a fixed finite range. If $k\ne0$, on at
least a third of each angular circle the real part of the leading
term is at most minus half its modulus. The normalized restricted
model error is at least one there. Such bands therefore carry (o(1))
model mass. On $k=0$ bands, the same error shows that all but (o(1))
mass has $B_n=1+o(1)$. Thus the full differential on the retained
bands is $c_n(1+o(1))dz^2/z^2$.

Its square root in $u$ is periodic and uniformly close to one after
division by $\sqrt{c_n}$. Let $a_n=1+o(1)$ be its circle mean.
The primitive after division by $a_n$ is

\[
 F_n(u)=u+J_n(u),\quad F_n(u+2\pi i)=F_n(u)+2\pi i,
 \quad J_n=o(1)
 \tag{49}
\]

on the band trimmed by one at each end. The bound for $J_n$ is
independent of band length: integrate its nonconstant Fourier
coefficients and use $\sum_{k\geq1}e^{-k}/k<\infty$. Also
$|F'_n-1|<1/2$ eventually, so $F_n$ is injective on the convex
logarithmic band, and its exponential is injective on the annulus.
Its image contains a full annulus of logarithmic width
$L_{\rm band}-2-o(1)$, with exact differential
$c_na_n^2dF_n^2$. This is an actual flat cylinder of modulus
$(L_{\rm band}-2-o(1))/(2\pi)$ and area
$2\pi|c_n||a_n|^2(L_{\rm band}-2-o(1))$.

These cylinders recover the model mass. Distinct model annuli might
overlap, but each recovered collection has only (o(1)) area outside
its own disjoint original mass piece, by the restricted-model error.
Their union therefore recovers all the unit area. This proves the
last assertion of Lemma 8. ∎

## 7. Prescribing component areas and excluding a minimal eigenmeasure

**Lemma 9 (component areas at a fixed endpoint).** Fix a positive
compatible coefficient vector $v$. For any $u\geq0$ with
$\sum_i v_i u_i=1$, there are bases $B_n$ such that the unit
representatives of the *same* Busemann point $[\sqrt{L_v}]$ have
component areas tending to $v_i u_i$.

*Proof.* For $w>0$, let $q_{X,w}$ be the unit representative of the
profile $L_w$ at $X$, and put $H_{X,w}=H(q_{X,w})$. In (8),
$C_X$ is convex and homogeneous of degree one. The vector
$l_i=i(G_i,H_{X,w})^2$ is a subgradient: the foliation $H_{X,w}$
attains its defining supremum and has extremal length one. This
subgradient varies continuously with $w$, by the modular
representative theorem. The two subgradient inequalities at $w,w+h$
then sandwich the increment between $l(w)\cdot h$ and
$l(w+h)\cdot h$. Therefore

\[
 \partial_i C_X(w)=i(G_i,H_{X,w})^2,
 \qquad a_i(q_{X,w})=\frac{w_i\partial_iC_X(w)}{C_X(w)}.
 \tag{50}
\]

The second formula follows also directly: the coefficient of $G_i$
in $V(q_{X,w})$ is $w_i i(G_i,H_{X,w})/C_X(w)$. Its intersection
with the horizontal foliation is its area. Euler's identity makes the
areas sum to one.

Replace $(v,u)$ by $(v/C_{X_0}(v),C_{X_0}(v)u)$, preserving both
the endpoint and all desired areas. Thus $C_{X_0}(v)=1$.
Take its ray $X_t$, and set
$K_t(w)=e^{2t}C_{X_t}(w)$. The lower bound for extremal length in
Walsh's Lemma 3.2 gives $K_t(w)\leq\max_i w_i/v_i$. The ray limit
and the separating curves give the reverse limiting inequality.
Consequently

\[
 K_t(w)\longrightarrow\max_i w_i/v_i
 \quad\hbox{locally uniformly for }w>0,
 \qquad K_t(v)=1.
 \tag{51}
\]

Local uniformity follows from convexity and the displayed uniform
bounds on slightly larger compact subsets of the positive cone.

Minimize, on a fixed small closed ball about $v$ in that cone,

\[
 K_t(w)-u\cdot w+\tfrac12\|w-v\|^2.
 \tag{52}
\]

Its limit has unique minimum at $v$, since
$\max_i w_i/v_i\geq u\cdot w$ and equality holds at $v$.
Thus the minimizers $w_t\to v$, are eventually interior, and satisfy
$\nabla K_t(w_t)=u-(w_t-v)\to u$. Formula (50) makes their unit
differentials' component areas tend to $v_i u_i$.

Finally stretch horizontal coordinates on their invariant pieces by
$k_{t,i}=v_i/(w_t)_i\to1$, as in Lemma 4. The new conformal base is
at distance tending to zero from $X_t$. Its profile coefficients
are exactly proportional to $v$. Its component areas are the former
areas multiplied by $k_{t,i}$ and divided by their weighted sum;
they still tend to $v_i u_i$. All weights used are positive,
including when some desired limiting area is zero. This proves the
claim without prescribing an unproved filling pair. ∎

**Lemma 10 (a fixed ray cannot remain entirely in long cylinders).**
For a unit finite-type differential with positive vertical minimal
area $\beta$, there are arbitrarily late times on its Teichmüller
ray with at least $\beta/(2J_N)$ area outside flat cylinders of a
fixed sufficiently large modulus, where $J_N<\infty$ depends only
on the marked surface type.

*Proof.* Work on its compact orienting translation double cover,
normalizing area to one. It has uniformly bounded genus in terms of
$N$. On a compact translation surface, cylinder cores of positive
intersection number $k$ obey

\[
 \operatorname{Mod}(C_1)\operatorname{Mod}(C_2)\leq1/k^2.
 \tag{53}
\]

Each core must traverse the other's full height at least $k$ times.
Geodesic cores are in minimal position because a flat geodesic bigon
is impossible in nonpositive curvature. Distinct maximal cylinders
with disjoint core classes have disjoint interiors: a transverse
overlap would let translated cores intersect; a parallel overlap
merges them. Isotopic parallel cores bound a flat annulus, since
Gauss–Bonnet excludes negative cone curvature between them, and so
belong to the same maximal cylinder. Thus cylinders of modulus
greater than one are disjoint, with a topological number bound
$J_N$. On a torus use its one full-area cylinder in a rational
direction.

Each cylinder is the affine image of a fixed cylinder at time zero,
has constant area $a$, and, for initial core holonomy $(x,y)$,

\[
 \operatorname{Mod}(C_t)=\frac{a}{e^{2t}x^2+e^{-2t}y^2}.
 \tag{54}
\]

Vertical cylinders eventually have arbitrarily large modulus;
nonvertical cylinders eventually have modulus less than one. Suppose
the area in modulus-at-least-two cylinders is close to one at all
sufficiently late times. All vertical cylinders are then included.
At a late time the remaining cylinders cover at least $\beta/2$,
so one nonvertical cylinder has area at least $\beta/(2J_N)$.
At a later time its modulus equals one by (54). At that time no
modulus-at-least-two cylinder intersects its core, by (53), or shares
its class. Their interiors therefore miss its entire area. This
produces the asserted deficit at arbitrarily late times. If the
assumed closeness fails, a deficit at least $\beta/2$ already occurs
arbitrarily late.

Project to the original quadratic surface. Its vertical periodic area
is the same fraction as upstairs; the exceptional branch trajectories
have area zero. A cylinder lifts with degree at most two, and hence
with modulus at least half the original modulus. Thus an upstairs
deficit for threshold two implies the downstairs deficit for threshold
four. Marked regular points can only reduce the allowed downstairs
cylinders. This gives the claimed fixed threshold and bound. ∎

**Lemma 11.** If $f$ is unobstructed, no invariant compatible face
has spectral radius at least one.

*Proof.* Suppose $Mv=\rho v$, $v\geq0,v\ne0$, with
$\rho=\rho(M)\geq1$. Restrict to the positive support of $v$.
It is forward invariant, since nonnegativity and $Mv=\rho v$
force all entries from it to outside it to be zero. On this face
$v>0$. Choose a nonnegative left Perron vector $u$, normalized
by $v\cdot u=1$. By (35) and (5), its cylinder part satisfies
$D^Tu_C=\rho u_C$ with $\rho(D)<1\leq\rho$, so

\[
 u_C=0.
 \tag{55}
\]

Lemma 4 supplies a fixed Busemann point $b_v$ with offset
$\tfrac12\log\rho$. At *any* base $B$, let $q$ be its unit
representative, $\Lambda=V(q)$, $H=H(q)$. The weighted
Cauchy–Schwarz inequality in (7), using
$\sum_i i(G_i^{q},H)=1$, gives
$L_q(\lambda)\geq i(\Lambda,\lambda)^2$. Hence
$b_v(Z)\geq\tfrac12\log\operatorname{Ext}_Z\Lambda$, with
normalization at $B$. Combining this with (12) on its ray, and
with the image profile in (16), gives

\[
 e^{-2t}\operatorname{Ext}_{F r_q(t)}H\longrightarrow\rho,
 \qquad
 e^{2t}\operatorname{Ext}_{F r_q(t)}\Lambda\longrightarrow1/\rho.
 \tag{56}
\]

For the second limit the global Busemann inequality gives the upper
bound $e^{2t}\operatorname{Ext}\Lambda\leq1/\rho$, while
$i(\Lambda,H)=1$ and intersection duality give the matching lower
limit. Thus the companion product tends to one with both scales
bounded above and away from zero. No distance bound between the
two marked structures is asserted or required.

Choose the bases $B_n$ from Lemma 9 for the above left vector $u$,
and let $q_n^0$ denote their unit representatives of this same
endpoint. Set

\[
 h_{n,i}=i(G_i,H(q_n^0)),\quad
 u_{n,i}=h_{n,i}^2/C_{B_n}(v).
 \tag{57}
\]

Their component areas are $v_i u_{n,i}\to v_i u_i$, so $u_n\to u$.
To compute the fixed densities of Lemma 6, horizontally reweight the
pieces by $k_i$. Lemma 4 makes the directional energy for
$H(q_n^0)$ equal
$\sum_i k_i v_i(M^T u_n)_i$. By (17), the contribution on piece
$i$ is exactly $v_i(M^T u_n)_i$. The total is $\rho$. On each
minimal ergodic piece, Lemma 6 therefore gives

\[
 \rho_{n,i}=\frac{(M^Tu_n)_i}{\rho u_{n,i}},\qquad
 \sum_{i\,\mathrm{minimal}}v_i u_{n,i}|\rho_{n,i}-1|
 =\frac1\rho\sum_{i\,\mathrm{minimal}}v_i
                |(M^Tu_n-\rho u_n)_i|\longrightarrow0.
 \tag{58}
\]

On cylinders the total target area is $\sum_Cv_i u_{n,i}\to0$
by (55); their total pushed invariant mass is
$\rho^{-1}\sum_Cv_i(M^Tu_n)_i\to0$ as well. The density's full
$L^1$ error there is at most the sum of these masses. Consequently
the full fixed densities of the rays satisfy

\[
 \|\rho_{q_n^0}-1\|_{L^1(|q_n^0|)}\longrightarrow0,
 \quad\hbox{and their vertical minimal areas tend to one.}
 \tag{59}
\]

For each fixed $n$, (56) and (29) hold at all sufficiently late
times of that fixed ray. Lemma 10 supplies arbitrarily late times
with a uniform positive area outside modulus-at-least-four cylinders,
since its minimal area is eventually at least $1/2$. Choose such
a time $t_n$ *after* the companion and pushforward errors are below
$1/n$. Put $X_n=r_{q_n^0}(t_n)$, $Y_n=F(X_n)$, and let $q_n$
be the unit ray differential at $X_n$. Its horizontal and vertical
foliations are $e^{-t_n}H(q_n^0)$ and $e^{t_n}V(q_n^0)$.
Equations (56), (59) and (29) give exactly (36) and (37), with the
companion scales tending to $\rho,1/\rho$.

Lemma 8 makes every subsequential mass decomposition all thin and
therefore puts area tending to one in actual modulus-at-least-four
cylinders. This contradicts their fixed area deficit, at least
$1/(4J_N)$. The assumed eigenvalue cannot exist. ∎

## 8. Conclusion and verification scope

Assume that $f$ has no Thurston obstruction. If its pullback had no
fixed point, Lemma 5 would give an invariant compatible face with
spectral radius at least one. Lemma 11 excludes that possibility.
Thus $F$ has a fixed point, and (3) gives the required transcendental
entire realization. Section 2 proved the converse. This establishes
the equivalence, including the equality case in the obstruction
definition and the small marked-set case.

The supplied results used here concern finite marked Teichmüller
spaces and bounded-pole integrable differentials. The pulled-back
infinite-area differential is used only in the explicitly proved
directional-energy and flow arguments. No finite-degree compactness
theorem is applied to the full infinite covering, and no measurable
invariant sheet selection is assumed to be an open cover. All
zero-component limits in the boundary argument use (18), rather than
zero-weight coordinate changes.

The local diagnostic programs are independent checks of the stated
normalizations and model inequalities; they are not a computer proof
of the theorem. In particular `test_record_orbit_boundary.py` checks
the record-predecessor and infimum-operator signs against the exact
half-plane maps $z\mapsto az+ic$, including $a=1$. Both tests pass;
maximum errors are $4.0000001311213396\cdot10^{-8}$ for the finite
record approximation and $2.7755575615628914\cdot10^{-15}$ for the
operator offset. Their report is `record_orbit_boundary_results.json`.
The area selection diagnostics are in `test_busemann_area_selection.py`,
and the earlier geometric and energy diagnostics are indexed in
`additional_test_report.txt`.

The relevant source equations were searched in extracted text and
checked against the PNG pages. In particular Wal.pdf, p. 31,
Lemma 8.2 correctly displays the *squared* profile ratio; an earlier
note in this workspace misread its superscripts and has been corrected.
In the first proof display of Theorem 8.3, p. 32, the printed
$\Psi_{E_{q'}}$ is inconsistent with its next line and Proposition
5.1; formula (9) follows from the theorem statement and the explicit
squared-ratio calculation. No conclusion depends on that subscript.
No unreadable source detail is used. The inspected diagrams and their
scope, and the chronological evidence record, are in `evidence.md`.
