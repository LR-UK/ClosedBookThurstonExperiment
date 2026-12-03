Two finite models delimiting the directional-energy argument
==========================================================

Neither model is a counterexample to the requested entire-map theorem.
They verify why two tempting inferences in the new route are invalid.

1. A varying direction can lower the limiting infimum.

Take the flat annulus (0,a) x (R/L Z), with maps to a line having
prescribed translation ell around its circle. Write k=ell/L. Give
the energy the constant tensor

 A_(epsilon,theta)=R_theta diag(epsilon,1) R_theta^T,

where R_theta=[[cos theta,-sin theta],[sin theta,cos theta]]. The
ends x=0,a are FREE: their natural boundary condition is
(A grad u)_x=0, not a prescribed Dirichlet value. The circle has
u(x,y+L)=u(x,y)+ell. Completing the square gives

 E(u)=integral [A_xx*(u_x+A_xy/A_xx*u_y)^2
                    +(det A/A_xx)*u_y^2] dx dy.

Cauchy-Schwarz on every periodic fiber gives the minimum

 E_min=(a*ell^2/L)*epsilon/(epsilon*cos(theta)^2+sin(theta)^2),

attained by u=k*y-(A_xy/A_xx)*k*x. This also satisfies the stated
free-end conormal condition. At theta=0 the rank-one infimum is
a*ell^2/L. But if theta=epsilon^p as epsilon->0, the ratio to that
positive value tends to 0, 1/2, or 1 according as p<1/2, p=1/2,
or p>1/2. The optimizing horizontal slopes are unbounded in the
first two regimes. This illustrates why fixed-test-map dominated
convergence proves a limsup bound, not a liminf bound. It is a
free-boundary annulus model, not a finite marked sphere assertion.

test_directional_energy.py independently assembles triangular P1
finite elements with the periodic translation, pins one irrelevant
additive constant, and leaves the x boundaries free. Its nine
solutions agree with the formula to relative error below 1.75e-14.
For epsilon=10^-6 the three normalized energies are approximately
0.000999334731, 0.500000333333, and 0.999001000000.

2. Grouped cylinder profiles do not imply Perron growth.

Consider the purely algebraic data

 m=(100,1), M=[[0,1],[1/2,0]], a=(10,30)/sqrt(901),
 L_i=a_i/m_i.

They obey sum a_i*L_i=sum a_i^2/m_i=1, while rho(M)=1/sqrt(2)<1.
The split and grouped profile squares on intersection coordinates
x are x^T diag(m) x and (a dot x)^2, respectively. The reciprocal-
degree expression is x^T diag(M*m) x, with diag(M*m)=diag(1,50).
Nevertheless

                  2*(a dot x)^2 <= x^T diag(M*m) x

for every real x. Indeed diag(1,50)-2*a*a^T has first principal
minor 701/901 and determinant 33250/901, both positive. These
minors were checked with exact Fraction arithmetic. Thus even an
outward factor TWO is compatible with this grouped inequality
and a spectral radius strictly below one.

The split inequality would instead give 2*m<=M*m componentwise,
which fails already in its first coordinate. The grouped example
therefore does not refute radial_strebel_obstruction.md; it explains
why its profile-convergence hypothesis is necessary for its proof.
No claim is made that these formal data arise from an outward
sequence of an entire pullback. Wal.pdf physical p. 28, Lemma 7.9,
is the visually checked source for the component-grouping inequality.
