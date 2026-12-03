Upgrading finite-pole thin models to actual flat cylinders
=======================================================

This is an independent auxiliary lemma. It upgrades the restricted
L1 annular model from HSS.pdf to actual cylinders for the ORIGINAL
meromorphic differential. It does not identify a pullback orbit with
a geodesic ray.

Assume q_n are integrable rational quadratic differentials with a
uniformly bounded number N of simple poles. For one thin piece,
translate its center to zero and write

 A_n={r_n<|z|<R_n},   L_n=log(R_n/r_n)->infinity,
 m_n=c_n*dz^2/z^2 on A_n,
 ||q_n*1_{V_n}-m_n||_1=E_n->0,
 2*pi*|c_n|*L_n->alpha>0.                              (F1)

These are the thin-model hypotheses of the previously inspected
HSS.pdf, physical p. 22, Definition 5.1, and p. 24, Theorem 5.2.

Claim. A bounded number of disjoint flat cylinders for q_n have moduli
tending to infinity and total q_n-area tending to alpha. It is enough
for the applications below to read the area conclusion as a lower
bound alpha-o(1), since maximal extensions can add area.

1. Delete finitely many radial scales.

Set H_n=sqrt(L_n). Delete logarithmic neighborhoods of width H_n of
the two annulus ends and of every finite zero or pole radius. There
are uniformly finitely many such radii: the rational coefficient has
a bounded number of zero and pole factors. Zeros or poles exactly at
zero contribute powers of z and require no finite-radius deletion.
The deleted model mass is O(N*|c_n|*H_n)=o(1).

The remaining set is a bounded union of circular bands. Discard bands
of logarithmic length at most H_n as well; this again costs o(1)
model mass. On each other band, finite factorization gives uniformly

 z^2*q_n(z)/c_n = B_{j,n}*exp(k_j*u)*(1+xi_n(u)),
 u=log z,    |xi_n|<=C_N*exp(-H_n),                    (F2)

where k_j is an integer in a bounded range. The constant B_{j,n}
depends on the band; the exponent counts inner zeros minus inner poles
plus two. The expression is periodic with period 2*pi*i.

2. Only exponent zero and coefficient one can carry model mass.

If k_j is nonzero, then for each logarithmic radius at least one third
of the angles satisfy
Re(B_{j,n}*exp(k_j*u))<=-|B_{j,n}*exp(k_j*u)|/2.
For large n the small relative error in (F2) leaves that real part
nonpositive. On those angles the normalized restricted-model error

 | z^2*q_n(z)*1_{V_n}/c_n -1 |

is at least one, whether the indicator is zero or one. Thus the total
model mass in all nonzero-exponent bands is at most 3*E_n, and tends
to zero. This argument controls the FULL coefficient despite the
measurable restriction in (F1).

For exponent zero choose delta_n->0 sufficiently slowly that
E_n/delta_n->0 and exp(-H_n)/delta_n->0. Discard bands with
|B_{j,n}-1|>delta_n. Their normalized error is at least delta_n/2
everywhere for large n. To check this, use the triangle inequality
when |B_{j,n}|<2; when |B_{j,n}|>=2 the error is at least 1/2.
The discarded model mass is therefore at most 2*E_n/delta_n=o(1).

On every remaining band we now have the uniform, unrestricted identity

                  q_n=c_n*(1+o(1))*dz^2/z^2.           (F3)

The o(1) is common to all the remaining bands. Their total model mass
is alpha-o(1), and each has logarithmic length greater than H_n.

3. Natural coordinates on a whole band.

Let a<Re u<b be one of these logarithmic bands. Choose the square root

 v_n(u)=sqrt(z^2*q_n(z)/c_n),          ||v_n-1||_infinity=o(1).

It is holomorphic and 2*pi*i-periodic on the whole band. Let a_n be
its mean around a circle, so a_n=1+o(1) and its period integral is
2*pi*i*a_n. After dividing by a_n its primitive has the form

 F_n(u)=u+J_n(u),     F_n(u+2*pi*i)=F_n(u)+2*pi*i,
 F_n'=v_n/a_n.                                         (F4)

Here J_n is periodic and can be chosen with zero constant Fourier
coefficient. On a+1<=Re u<=b-1 it satisfies ||J_n||=o(1).
Indeed the nonconstant Fourier coefficients of F_n'-1 are bounded
by the uniform error times exp(-|k|*distance to the relevant edge).
Integrating divides the kth coefficient by k. Summing on the trimmed
band is bounded by a constant times sum_{k>=1}exp(-k)/k, times o(1).
This bound is independent of the band's length.

For large n, |F_n'-1|<1/2. On the convex logarithmic band this implies
injectivity: for u!=w, (F_n(u)-F_n(w))/(u-w) is the integral of F_n'
along the straight segment and has positive real part. Periodicity
then makes exp(F_n(u)) injective on the annular quotient.

The two trimmed boundary circles have image log radii within o(1)
of a+1 and b-1. The image annulus consequently contains the round
annulus with log radii a+1+o(1) and b-1-o(1); this follows from the
boundary separation and degree one of the injective annular map.
In the coordinate F_n, the original differential is exactly

                         c_n*a_n^2*dF_n^2.

Hence the inverse image of the enclosed round annulus is an ACTUAL
flat cylinder of q_n. Its modulus is at least

                    [b-a-2-o(1)]/(2*pi),              (F5)

and its flat area is at least

                 2*pi*|c_n|*|a_n|^2*[b-a-2-o(1)].      (F6)

The circumference in the natural coordinate is 2*pi*|sqrt(c_n)*a_n|;
the transverse height is |sqrt(c_n)*a_n| times the bracket in (F5).
This checks both the modulus and the area factors.

Because b-a>H_n->infinity and there are uniformly finitely many bands,
the shaved area is o(1). Combining (F3)-(F6), their disjoint cylinders
recover alpha-o(1) area, and the full coefficient is uniformly close
to the model on them. They can be chosen with total area tending to
alpha, proving the claim before any maximal extensions.

4. Consequence and remaining limitation.

If a finite-pole decomposition recovers all unit mass using thin pieces
only, apply the construction to every piece. The resulting long flat
cylinders recover all area. Passing to maximal cylinders cannot reduce
that union's area. The original measurable pieces are disjoint, even
if their model annuli overlap. On the selected cylinders the full q_n
is uniformly close to its model, and the model mass outside its own
piece is at most E_n by (F1). Thus each selected collection has only
o(1) q_n-area outside its own disjoint piece. Their UNION, not a sum
that counts overlaps twice, therefore recovers all area.
For a sequence on one fixed Teichmuller ray, if every
sequence of times tending to infinity has a subsequence with such an
all-thin decomposition, then A_M(t)->1 for every fixed M>1. Otherwise a
sequence with a fixed area deficit would contradict this construction.
The fixed-ray lemma in thin_geodesic_rigidity.md would then make that
ray's contracted-direction foliation Strebel.

What has NOT been proved is that the quadratic differential defining
a ray is the one forced to be all-thin by an efficient pushforward.
Norming covectors for a derivative can concentrate on one thin component
while the ray differential retains area elsewhere. Degeneration destroys
the uniform strict-convexity inference that would identify them from
almost equality alone. Thus the present upgrade removes the restricted-
model-to-cylinder gap, but does not supply the dynamical bridge or a
proof of no-obstruction sufficiency.
