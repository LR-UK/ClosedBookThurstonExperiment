Nonzero directional profiles are Busemann profiles
=================================================

This is a new consequence of the exact directional-energy limit.
It narrows the remaining boundary analysis, but does not prove the
realization theorem. In particular, a boundary eigenvalue obtained
below has not been proved to be at least one.

1. A metric lemma with the time normalization included.

Let x:[0,infinity)->X be 1-Lipschitz and suppose

       d(x(0),x(t))-t -> beta > -infinity.                    (B1)

The expression on the left decreases, so write it beta+e(t),
where e(t)>=0 decreases to zero. Choose a large T with T+beta>0.
For large u set gamma(u)=x(u-beta), and set gamma(0)=x(0);
join the initial finite interval by any continuous path. For
u<=v large, the triangle inequality and the 1-Lipschitz bound give

 v+e(v-beta)
 <= d(gamma(0),gamma(u))+d(gamma(u),gamma(v))
 <= v+e(u-beta).                                             (B2)

Thus gamma is an almost-geodesic in exactly the convention of
Wal.pdf physical p. 21, Section 5: the absolute difference of the
middle expression and v tends uniformly to zero for v>=u->infinity.
This requires no fellow-travelling assertion.

2. Apply the lemma to a pullback image of a fixed ray.

Fix a unit differential q at O, r(t)=r_q(t), Y=F(O), and
J(lambda)=lim exp(-2t) Ext_(F r(t))(lambda). The previously proved
directional-energy formula and equicontinuity make this convergence
uniform on compact sections of measured-foliation space. Suppose
J is not identically zero. Kerckhoff's formula gives

 d(Y,F r(t))-t -> (1/2) log sup_(lambda!=0) J(lambda)/Ext_Y(lambda).

This limit is finite; nonexpansion bounds it above by zero, and a
single lambda with J(lambda)>0 bounds it below. Hence F r(t),
after the time change in (B2), is an almost-geodesic.

Wal.pdf physical p. 2, Theorems 1.3 and 1.4, identifies its endpoint
with the square-root profile E_p of a finite-type quadratic
differential. Theorems 1.7 and 1.8, physical p. 3, let p be the
unique unit representative at Y. Thus, for a constant c>0,

 J(lambda)=c E_p(lambda)^2
          =c sum_j i(G_j,lambda)^2/i(G_j,H(p)),               (B3)

where G_j are the indecomposable components of V(p). With p based
at Y, c=exp(2 beta)<=1. The last formula is Theorem 1.1, physical
p. 1. The G_j are actual indecomposable measured foliations, not
arbitrary grouped combinations of distinct ergodic components.

The same conclusion applies to every iterate and every fixed ray
whose directional profile is nonzero. In particular all the
profiles J_m in the radial construction have this form. The
earlier unrestricted support-set description is valid but weaker.
The grouped algebraic warning remains a valid warning about its
stated weaker hypotheses; it is not an example of (B3) with a
decomposable term declared indecomposable.

3. A partial boundary map and its exact additive constants.

Use one common base B to normalize all horofunctions to zero.
For any ray r with nonzero image profile write

 lim[d(Z,r(t))-t]   = h_b(Z)+alpha_r,
 lim[d(Z,F r(t))-t] = h_c(Z)+beta_r.

Nonexpansion gives, globally in Z,

             h_c(FZ)+beta_r <= h_b(Z)+alpha_r.                (B4)

If s is another ray, with endpoints b',c' and constants alpha_s,
beta_s, Proposition 5.1 of Wal.pdf physical p. 21 gives

 H(c,c') <= H(b,b')+beta_r-beta_s+alpha_s-alpha_r.             (B5)

Indeed evaluate (B4) for s at Z=r(t), add d(B,F r(t)), and take
the limit along the almost-geodesic F r(t). All constants are
retained; omitting beta terms would give the wrong inequality.

There is also an existence implication. If the image of s has a
nonzero profile and H(b,b') is finite, (B4) implies
d(B,F r(t))>=t-C for large t. Uniform profile convergence then
forces the image profile of r to be nonzero as well.

When b=b', apply (B5) in both directions. Nonnegativity of the
detour costs gives c=c' and

                    beta_r-alpha_r=beta_s-alpha_s.            (B6)

Consequently the image endpoint depends only on the Busemann point
b, wherever it is defined; denote it T(b). The image exists for
every geodesic ray representing that b. Define its scalar offset
ell(b)=beta_r-alpha_r. Equation (B4) becomes

                        h_(T b)(FZ)+ell(b)<=h_b(Z).            (B7)

For rays based at B, alpha=0. Adding (B5) and its reverse yields

                         delta(Tb,Tb')<=delta(b,b')            (B8)

whenever the source detour distance is finite. No extension to
all Gardiner-Masur boundary points is asserted here.

4. The direction of the component inclusions.

For Busemann points b,b', H(b,b') is finite precisely when every
indecomposable component of b' occurs in b. This is the direction
in Theorem 8.3, Wal.pdf physical p. 32. Thus the domain of T is
closed UPWARDS under inclusion of finite compatible component
sets, and T preserves that order. Each open face (fixed set of
positive component coefficients) in its domain maps to one open
face, by (B8) and Corollary 8.4, physical p. 33.

Let b_0 be the endpoint of the radial limit q, and put Lambda=V(q).
The general lower bound gives J_1>=exp(2d_*) i(Lambda,.)^2.
Writing Lambda=sum_i G_i and A_i=i(G_i,H(q))>0,

 E_q(lambda)^2=sum_i i(G_i,lambda)^2/A_i
              <=(1/min A_i)*i(Lambda,lambda)^2.                (B9)

Hence E_q^2/J_1 is bounded. The squared-profile ratio calculation
in Lemma 8.2, physical pp. 31-32, implies that every component of
b_0 occurs in T(b_0). Both the statement and the proof use the
squared-profile ratio, as confirmed in the final image audit.

Iterating the order property gives nested component sets

                       G_0 subset G_1 subset G_2 subset ... . (B10)

They are mutually compatible. A finite-type surface has a finite
bound on the number of projectively distinct compatible
indecomposable measured foliations (cylinders and the finitely many
ergodic measures on the complementary minimal components).
Therefore the sets stabilize. The resulting open Busemann face
is mapped into itself by T. This is a finite compatible FOLIATION
family, not yet a multicurve or a Thurston obstruction.

5. Exact limitations.

Neither (B3) nor (B10) says that a minimal component is an open
finite-sheeted cover under the entire representative. It also
does not identify the matrix on a foliation face with a
multicurve pullback matrix. Establishing those extra conclusions
would require an additional argument. No assertion that all
radial limits are uniquely ergodic or Strebel is made.

6. Source audit.

Extracted text was searched before the PNGs. Wal.pdf physical
pp. 1-3, 21, 26, and 31-33 were visually inspected; the relevant
statements and formulas are readable, with no figures or tables.
The half-log metric, the square on the intersection numerator in
Theorem 1.1, and the denominator i(G_j,H(p)) were checked.
The time parameter in the almost-geodesic definition is the later
parameter, not the distance to an arbitrarily chosen base.

Correction from the final image audit: on physical p. 31 the
statement of Lemma 8.2 DOES display E_q^2/E_q'^2. The earlier
claim that its numerator and denominator were unsquared was a
reading error in these notes, not an error in Walsh's statement.
The proof on physical p. 32 also computes that squared ratio.
The first display in
the proof of Theorem 8.3 on p. 32 also writes Psi_(E_q') where
the following line and Proposition 5.1 require Psi_(E_q).
That Psi subscript discrepancy is readable; it is not an
unreadable scan. No error is attributed to Lemma 8.2.
The coefficient indices in Corollary 8.4 are read consistently
with its maximum over j. No external references listed by Walsh
were accessed.
