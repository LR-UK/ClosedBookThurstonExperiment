Thin mass at a critical point can survive arbitrarily many entire iterates
=======================================================================

This is an independently derived diagnostic example, not a counterexample
to task.md. It uses an actual postsingularly finite entire map, but the
four poles of the test differentials are NOT in its postsingular set.
That distinction is essential.

1. An entire map and its local coordinate.

Let

 g(z)=pi*cos(z),                  c=-pi.

Its singular values are pi and -pi, both mapping to -pi, and c is a
superattracting fixed point. In the local coordinate u=z-c,

 F(u)=g(c+u)-c=pi*(1-cos(u))
     =(pi/2)*u^2*(1-u^2/12+O(u^4)).                    (C1)

For the singular-value assertion one can use
cos z=(exp(i*z)+exp(-i*z))/2: solving the quadratic for exp(i*z)
and then taking logarithms gives locally continuable inverses off
{1,-1}. The two branch values are attained at the critical points.
After multiplication by pi, the singular set is therefore {pi,-pi}.

Thus the quadratic coefficient is POSITIVE pi/2 and the next relative
coefficient is NEGATIVE 1/12. Put a=pi/2 and nu(u)=F(u)/(a*u^2), with
nu(0)=1. On a sufficiently small invariant disk, choose log nu near 0
and define

 h(u)=a*u*exp(sum_{k>=0} 2^(-k-1)*log nu(F^k(u))).      (C2)

The series converges locally uniformly: |F(u)|<=C|u|^2 on that disk
and log nu(u)=O(u^2). Shifting the index in (C2) gives

 h(F(u))=h(u)^2,       h'(0)=a,       h(u)=a*u*(1+O(u^2)). (C3)

The last expansion also follows from evenness of nu and F, which makes
h odd. Shrink to U=h^{-1}({|v|<rho}) with rho<1, so h is one-to-one
there and F(U) is contained in U. This proves the needed local
conjugacy directly, rather than invoking an unverified source theorem.

2. Four poles and a uniform annular comparison.

For 0<r<R/4 and R sufficiently small, set

 Q_{r,R}(u)=-R^2*du^2/[(u^2-r^2)*(u^2-R^2)],
 L=log(R/r).                                           (C4)

It has four simple finite poles, at +/-r and +/-R, and is regular at
infinity. In particular it is an integrable rational differential.
Compare it with the measurable annular differential

 M_0=(du^2/u^2)*1_{r<|u|<R}.

There is an absolute constant C_0, independent of r and R, such that

 ||Q_{r,R}-M_0||_1<=C_0,        ||M_0||_1=2*pi*L.       (C5)

Here is a direct justification. On 2r<|u|<R/2,

 Q_{r,R}=(du^2/u^2)/[(1-r^2/u^2)*(1-u^2/R^2)],

so the coefficient error is at most
C*(r^2/|u|^4+1/R^2), whose area integral is bounded. On |u|<=2r,
scale by r; the only singularities are the integrable simple poles
at +/-1, while the factor involving R stays uniformly bounded.
The M_0 mass in this inner part is at most 2*pi*log 2. On |u|>=R/2,
scale by R. Since r/R<=1/4, the Q density is bounded by a constant
times 1/(|u|^2*|u^2-1|) in the scaled coordinate. This is integrable
there, including infinity and the two simple poles. The remaining
M_0 mass is again at most 2*pi*log 2. These three regions prove (C5).

Define instead

 A_{r,R}={u in U:a*r<|h(u)|<a*R},
 M_h=h^*(dv^2/v^2)*1_{A_{r,R}}.

The boundary radii are multiplied by a, so their ratio remains R/r.
Consequently ||M_h||_1=2*pi*L. By (C3),

 (h'/h)^2=1/u^2+O(1).

The coefficient error on the common annular region has integral O(R^2).
The inner and outer boundary displacements have logarithmic sizes
O(r^2) and O(R^2), respectively, so the symmetric-difference mass is
also O(R^2). Thus, for one constant C independent of r,R,

 ||Q_{r,R}-M_h||_1<=C,
 | ||Q_{r,R}||_1-2*pi*L |<=C.                          (C6)

3. Uniform efficiency for EVERY iterate.

In the h coordinate, F^m on A_{r,R} is v->v^{2^m}, a proper annular
cover of degree 2^m. Its image annulus has radii (a*r)^{2^m} and
(a*R)^{2^m}. Directly summing the 2^m inverse-branch contributions gives

 (F^m)_* M_h
   =h^*[ 2^(-m)*dw^2/w^2
          *1_{(a*r)^{2^m}<|w|<(a*R)^{2^m}} ],
 ||(F^m)_*M_h||_1=2*pi*L.                              (C7)

The notation (F^m)_* here can be read as the global pushforward under
g^m after translating by c. M_h vanishes outside A_{r,R}; all other
global inverse branches therefore contribute zero. Pushforward is
L1-nonincreasing for an arbitrary integrable measurable quadratic
differential, by the triangle inequality and the area formula.
Applying that fact to Q_{r,R}-M_h in (C6) yields, simultaneously for
every integer m>=0,

 (2*pi*L-C)/(2*pi*L+C)
   <= ||(g^m)_* Q_{r,R}||_1/||Q_{r,R}||_1 <=1.          (C8)

The lower bound is useful once 2*pi*L>C. Thus choose R_n->0 and
r_n=R_n*exp(-L_n), with L_n->infinity, and normalize Q_{r_n,R_n}
to norm 1. Its mass concentrates at the critical point c, and

 inf_{m>=0} ||(g^m)_* q_n||_1 ->1.                     (C9)

This concentration is THIN. Its coefficient on the long annulus is
of size 1/(2*pi*L_n). Unlike the integrable four-pole limit in
critical_cosine_efficiency.md, no rescaling here has a nonzero
integrable fat limit. In particular, the finite-pole capacity argument
for fat components does not apply to (C9).

4. Why this is not a dynamical counterexample.

The postsingular set of g is exactly {-pi,pi}. All four test poles lie
near -pi and differ from it; they are not postsingular markings.
They cannot be made into a finite forward invariant marking set by
adding finitely many orbit points. Indeed their h coordinates lie
strictly between 0 and 1 in modulus, and v->v^2 has no nonzero finite
orbit in that disk: equality of two iterates would force |v|=1.

Accordingly (C9) does not supply cotangent vectors for the fixed
finite marked Teichmuller space in task.md. It does not contradict
fat_component_budget.md, which also only excludes FAT mass.

The annular direction also matters. The source annulus in (C7) has
modulus L/(2*pi), and its target image has modulus 2^m*L/(2*pi).
Hence pullback divides the target modulus by the closed-lift degree
2^m. The model preserves norm while DECREASING annular height in the
pullback direction. It produces no positive annular surplus of the
kind required in annular_surplus_certificate.md.

It does rule out a nondynamical shortcut that would deduce a definite
loss after finitely many iterates merely from bounded pole count and
concentration at critical points. DS.pdf, physical p. 8, Remark 3.6,
suggests a critical-mass-loss route in its cosine discussion; that
page was inspected visually, including the hypotheses of Proposition
3.7. The example here has a periodic critical point and therefore does
NOT refute the strictly preperiodic dynamical statement in that
proposition. No removal of its mass condition is claimed here.

The proof of (C9) is geometric and exact. The accompanying local
calculations check the power-map formulas, the annular comparison,
and the product conjugacy. They do not prove the realization theorem.

For reproducibility, the formulas used in those checks are as follows.
Put A=R^2/(R^2-r^2) and T_d(u)=u^d. If d is even, then

 (T_d)_*Q_{r,R}
   =A*(r^d-R^d)*dw^2/[d*w*(w-r^d)*(w-R^d)].            (C10)

If d is odd, the result is

 (T_d)_*Q_{r,R}
   =A*(r^(2d)-R^(2d))*dw^2/
       [d*(w^2-r^(2d))*(w^2-R^(2d))].                  (C11)

For example d=2 gives -R^2/[2*w*(w-r^2)*(w-R^2)], with
the negative numerator. The formulas follow by partial fractions
and summing over all d roots of w; the even case pairs opposite roots.
For R=1 and Z(L)=||Q_{exp(-L),1}||, (C10) gives the exact norm identity

 ||(T_d)_*Q_{exp(-L),1}||
   = [2*(1-exp(-d*L))/(d*(1-exp(-2*L)))]*Z(d*L/2),
             d even.                                  (C12)

Midpoint quadrature gives efficiency about 0.9750 for d=8,L=40;
it is not already within 2 percent of one at that scale. The proof
only claims convergence with an O(1/L) error. The quadrature is not
interval-certified and is not used to prove (C5)-(C9).

5. An exact norm calculation, independently checking the quadrature.

Write K(s)=integral_0^(pi/2) (1-s*sin(theta)^2)^(-1/2) dtheta;
its argument s is the PARAMETER, not the elliptic modulus. For t=r/R,
scaling u by R removes R from the differential. The double cover

 y^2=(u^2-t^2)*(u^2-1)

is a torus, and omega=i*du/y is a holomorphic one-form with
omega^2 equal to the pulled-back Q_{t,1}. Twice the integral between
-t and t gives a period 4*i*K(t^2). Twice the integral between t and
1 gives the adjacent period 2*K(1-t^2), with signs chosen so that the
absolute parallelogram area is positive. To check the integrals,
use u=t*sin(theta) for the inner segment and
u=sqrt(t^2+(1-t^2)*sin(theta)^2) for the outer segment. These adjacent
branch-point cycles give a primitive homology basis. The flat torus
area is therefore 8*K(t^2)*K(1-t^2). The branched cover has degree two,
so its area is twice the plane Q-area. Consequently

 Z(L)=4*K(exp(-2L))*K(1-exp(-2L)).                       (C13)

The factor four in this norm formula includes BOTH the doubled
period integrals and division by the covering degree. The usual
torus C/Lambda description used here was already inspected in
FMarg.pdf, physical p. 330, section 11.3.2; the periods and the norm
formula above are independently derived.

The endpoint integral defining K gives

 Z(L)=2*pi*(L+log 4)+O(L*exp(-2L)).                     (C14)

For the constant in (C14), put tan(theta)=exp(s) in the complementary
elliptic integral. Its integrand becomes f(s)*f(L-s), where
f(s)=(1+exp(-2s))^(-1/2). The two ends each contribute log 2 beyond
the central interval of length L: an antiderivative of f is
asinh(exp(s)), and asinh(exp(s))-s tends to log 2 as s->infinity.
The overlap of the two exponentially decaying end errors is
O(L*exp(-2L)). Also K(exp(-2L))=pi/2+O(exp(-2L)) by expanding its
bounded integral. This proves the stated constant and error.

Alternatively, only the exact integral (C13) is needed for numerical
evaluation. Combining (C12) and (C14), uniformly over even d>=2,

 ||(T_d)_*Q||/||Q||
   =1-(1-2/d)*log(4)/(L+log(4))+O(exp(-2L)).            (C15)

For odd d>=1, replace 1-2/d by 1-1/d. Formula (C13) evaluates the
degree-eight,L=40 efficiency as approximately 0.974878, explaining
the small quadrature discrepancy. The tests use K(1-s) via an
implementation taking s directly, avoiding rounding 1-exp(-2L) to 1.
The exact period calculation checks numerical normalization, while
the comparison proof (C5)-(C9) establishes the entire-map statement.
