A realized map with arbitrarily long efficient marked thin windows
=================================================================

This is an independently derived example WITH postsingular cotangent
poles and WITH bounded displacement, for one fixed entire map. It
disproves a stronger uniform-derivative estimate that might otherwise
be mistaken for the missing sufficiency argument. It is not a
counterexample to the characterization in task.md: the map is already
entire, and its pullback moves away from the pinching boundary.

1. An explicit postsingularly finite entire map.

Fix an integer m>=1, and put t=2*pi*m. There is a unique p in (0,pi/2)
satisfying

             p*(2/sin(p/2)^2-1)=t.                    (C1)

Indeed the left side tends to infinity at zero, is 3*pi/2 at pi/2,
and is strictly decreasing on that interval. Its derivative is

       2*csc(p/2)^2*(1-p*cot(p/2))-1 < 0,

because p*cot(p/2)>=pi/2 there. Define

       g_m(z)=(t-p)/2-(t+p)*cos(z)/2.                 (C2)

Its critical points are k*pi, all of local degree two, and its
critical values are -p and t. There are no finite asymptotic values.
For the latter assertion, if cos(z) tends to a finite value along a
curve, u=exp(i*z) satisfies u+1/u=2*cos(z), so u stays bounded away
from zero and infinity and tends to one of the two roots of the
limiting quadratic. If the roots are distinct, continuity selects
one on a tail; if they coincide, convergence to that root is direct.
A local logarithm near this nonzero root then confines z to a bounded
set modulo one FIXED integer multiple of 2*pi. Such a curve cannot
tend to infinity. Affine changes of the value do not affect this
argument.

Equation (C1) gives

       g_m(-p)=g_m(p)=p,        g_m(t)=-p.            (C3)

Thus P={-p,p,t}. Every critical point is strictly preperiodic, since
its orbit enters -p or t and then the regular fixed point p. In fact
g_m'(p)=2*p*cot(p/2)>1. The entire map has infinite degree and supplies
its own realization and parabolic source. By the necessary direction
already proved in derivation.md, it has no Thurston obstruction.

Normalize the plane by z=t*w and put x_*=p/t. The same realized map
in the normalized coordinates is

 G_*(w)=(1-x_*)/2-(1+x_*)*cos(t*w)/2,
       P_*={-x_*,x_*,1}.                             (C4)

2. One real branch of its actual Thurston pullback.

For 0<x<1 use target markings {-x,x,1,infinity}, continued from the
base marking x_*. Put

 G_x(w)=(1-x)/2-(1+x)*cos(t*w)/2,

 F_m(x)=(1/(pi*m))*arcsin(sqrt(2*x/(1+x))),
 y=F_m(x).                                           (C5)

The square root and arcsine are their positive real branches here.
Direct substitution gives

        G_x(-y)=G_x(y)=x,       G_x(1)=-x.           (C6)

These are the correct marked inverse branches for the FIXED map
G_*, rather than merely equations for unrelated entire functions.
To check this, let A_x be the positive real affine map sending
(-x_*,1) to (-x,1). Then G_x=A_x o G_*. Choose a continuous family
of orientation-preserving target marking homeomorphisms Phi_x
preserving the real axis, increasing on it, and sending
(-x_*,x_*,1) to (-x,x,1). At x_* take the identity. The homeomorphism
A_x^(-1) o Phi_x fixes both singular values of G_*. Its isotopy from
the identity lifts through G_* to a source homeomorphism Psi_x,
with

                Phi_x o G_* = G_x o Psi_x.

The lift preserves the real axis and fixes the critical lattice
k/(2*m). This follows on every interval between consecutive critical
points by lifting the increasing real homeomorphism of the interval
between the two critical values. Starting at x_* selects
Psi_x(-x_*)=-y, Psi_x(x_*)=y, and Psi_x(1)=1.

Real-axis-preserving marking homeomorphisms with the same increasing
marked values are isotopic relative to those values and infinity:
first straighten their restriction to the real axis, then isotope
their restrictions to the two half-planes, which have no interior
markings. Consequently, if tau(x) denotes this real Teichmuller
branch, the actual pullback sigma for G_* satisfies

                  sigma(tau(x))=tau(F_m(x)).          (C7)

In particular F_m(x_*)=x_*. The path x->0 pinches the curve alpha
surrounding the pair {-x,x}. Its central preimage under G_x surrounds
{-y,y} and has degree two. All other closed preimages enclose at most
one marking. Thus alpha is stable with matrix [1/2]. To see the disk
claim directly, take a disk containing [-x,x] and excluding 1. The
central component of its preimage under cosine is the degree-two
component about 0; the path [-y,y] lies in that component. The marked
critical point 1 is in a different component.

3. Period and norm formulas, including normalization constants.

Set

 lambda(x)=2*x/(1+x),
 K(a)=integral_0^(pi/2) (1-a*sin(theta)^2)^(-1/2) dtheta,
 V(x)=K(1-lambda(x))/K(lambda(x)).                      (C8)

The argument of K is its PARAMETER, not its square root. Under
z=(1+x)*w-x the four branch points (-x,x,1,infinity) become
(0,lambda,1,infinity). The one-form
dw/sqrt(w*(w-lambda)*(w-1)) has periods 4*K(lambda) and
4*i*K(1-lambda), up to consistent orientations. For example, the
integral from 0 to lambda is 2*K(lambda), by w=lambda*sin(theta)^2;
doubling that segment gives the first period. The analogous
substitution between lambda and 1 gives the second.

Hence the marked torus coordinate is i*V(x). The torus/four-marked
sphere correspondence and its Teichmuller isometry are the statements
inspected in BMW.pdf, physical p. 24, final three paragraphs under
"Teichmuller maps in the exceptional cases". The C/Lambda description
is in FMarg.pdf, physical p. 330 (printed p. 313), section 11.3.2.
Both PNGs were inspected again for this calculation. The periods
and constants here are independently evaluated, not quoted formulas.

For q_x=dz^2/[(z^2-x^2)*(z-1)], the pullback to that torus is the
square of the above one-form divided by 1+x. Its area is the period
parallelogram area 16*K(lambda)*K(1-lambda)/(1+x). Dividing by the
two-sheeted covering degree gives the exact sphere norm

       Z(x):=||q_x||_1
          =8*K(lambda(x))*K(1-lambda(x))/(1+x).       (C9)

All four poles of q_x are exactly allowed marked poles, including
the simple pole at infinity. The sign of its coefficient on the
intermediate annulus is negative: q_x is asymptotic to -dz^2/z^2.
It has norm 2*pi*log(1/x)+O(1), and its normalized mass is purely
thin as x->0.

For clarity about the norm asymptotic, on 2*x<|z|<1/2 compare with
-dz^2/z^2. Their difference has bounded L1 norm uniformly in x,
using the bounds O(x^2/|z|^2+|z|) for the relative coefficient error.
The inner disk after z=x*u and the outer region have bounded norms,
including their integrable simple poles. This also proves pure thin
concentration without relying on an elliptic-integral asymptotic.

4. Exact pushforward coefficient.

Since the target cotangent space has complex dimension one,
(G_x)_*q_y=c_m(x)*q_x. At the regular target value x, only the
source poles +/-y contribute residues. Their residues are
1/[2*y*(y-1)] and 1/[2*y*(y+1)], while G_x'(-y)=-G_x'(y).
Their combined pushforward residue is

                 1/[y*(y^2-1)*G_x'(y)].

The target q_x residue is 1/[2*x*(x-1)]. Differentiating (C6),
including the x dependence of G_x, gives
G_x'(y)*F_m'(x)=2/(1+x). Therefore

 c_m(x)=x*(x^2-1)*F_m'(x)/(y*(y^2-1)) > 0,

 F_m'(x)=1/[pi*m*(1+x)*sqrt(2*x*(1-x))].              (C10)

The coderivative norm, and hence the derivative norm in this
one-dimensional Teichmuller space, is exactly

        L_m(x)=c_m(x)*Z(x)/Z(F_m(x)).                 (C11)

No sum over omitted inverse branches is being discarded in (C10):
the full pushforward is an integrable quadratic differential with
the specified four target poles, and its one scalar coefficient is
determined by this residue. The poles at the two critical values
are included by this dimension-one identification.

5. Bounded displacement, but no uniform derivative loss.

As x->0,

 F_m(x)=C_m*sqrt(x)*(1+O(x)),  C_m=sqrt(2)/(pi*m),
 c_m(x)->1/2,
 log(1/F_m(x))=(1/2)*log(1/x)-log C_m+o(1).

Equation (C9), or the annular comparison above, now gives

                         L_m(x)->1.                 (C12)

The elementary endpoint asymptotic for K yields
V(x)=(1/pi)*log(8/x)+o(1). In particular,

 V(F_m(x))=(1/2)*V(x)+log(2*pi*m)/pi+o(1).             (C13)

One derivation of the constant is the endpoint-integral calculation
in critical_thin_efficiency.md: K(1-a)=log(4/sqrt(a))+o(1), while
K(a)->pi/2. Substituting lambda(x) gives (C13).

Use the conventional Teichmuller metric d_T=(1/2)*log K_qc.
The affine extremal map between the two rectangular tori has
dilatation max(V(x)/V(y),V(y)/V(x)), so

 d_T(tau(x),sigma(tau(x)))
   =(1/2)*abs(log(V(F_m(x))/V(x)))
      ->(1/2)*log 2.                                 (C14)

With the alternative convention d_T=log K_qc, the displayed
distances double; (C11)-(C12) are unchanged. Thus for every
D>(1/2)*log 2, sufficiently small x have displacement below D
and derivative norm arbitrarily close to one.

More strongly, for every FIXED positive integer k,

              ||D sigma^k(tau(x))|| -> 1             (C15)

as x->0, because each of the finitely many factors
L_m(F_m^j(x)), 0<=j<k, tends to one. All the one-step displacements
in that window tend to (1/2)*log 2. Thus there is no choice of k
and r<1 giving a uniform k-step derivative bound on this bounded-
displacement set, even for this realized, unobstructed map with
all critical points strictly preperiodic. The same construction
gives arbitrarily long efficient windows by choosing their starting
points successively closer to the boundary.

The limits in (C15) use different starting points. They are not
one forward orbit escaping to the boundary: F_m(x)>x near zero,
so the large pinching height DECREASES, with leading ratio 1/2.
The annular contribution is exactly the permitted degree-two term;
there is no positive annular surplus of the kind still required
for a counterexample in annular_surplus_certificate.md.

This strengthens the caution from critical_thin_efficiency.md:
long thin efficiency can occur using the actual postsingular
cotangent spaces of one fixed pullback. Its exclusion cannot be
the general missing argument. A successful proof must also use
the direction of motion of the degenerating geometry.

6. The same phenomenon in the one-parameter family lambda*cos(z).

It also occurs in the narrower family used in DS.pdf; the additive
constant in (C2) is not essential. Here is a separate exact example,
with a new parameter called d to avoid confusing it with p in (C1).

Put B=2*pi*m. The function d*cot(d/2)^2 decreases strictly from
infinity to pi/2 on (0,pi/2). Its derivative has the sign of
1-2*d/sin(d), which is negative. Thus there is a unique d there with

             d*cot(d/2)^2=B.
 Set lambda=B+d,   p_0=B-d,   h(z)=lambda*cos(z).      (C16)

The defining equation is equivalent to
(B+d)*cos(d)=B-d. Hence

             h(lambda)=h(-lambda)=h(p_0)=p_0.         (C17)

The singular set is {lambda,-lambda}, and the finite postsingular
set is {lambda,-lambda,p_0}. None of these points is critical:
0<d<pi/2 and B is an even multiple of pi. Thus every critical
point has preperiod 2 and enters the regular fixed point p_0.
This is precisely the finite portrait illustrated in DS.pdf,
physical p. 4, Example 2.7. The definitions and monodromy diagram
on physical p. 3, Definitions 2.1-2.2 and Figure 1, were also
inspected. The function h is already a realization.

Normalize the critical values to +/-1. The third point is
s_*=p_0/lambda=cos(d). For a target third point 0<s<1 put

 theta=arccos(s),  b=B+theta,
 H_s(z)=cos(b*z),
 J_m(s)=(B-theta)/(B+theta)=:u.                       (C18)

Then H_s(+/-1)=H_s(u)=s. These are again the actual branches of
the pullback of the fixed realized map. A target isotopy fixing
+/-1 and moving s_* to s lifts through cos(lambda*z), fixing its
critical lattice. Its marked inverse images are
+/-b/lambda and (B-theta)/lambda. Scaling the source by lambda/b
gives +/-1 and u. All maps preserve the increasing real order,
so the same real-marking argument as in section 2 identifies the
Teichmuller lift. In particular sigma(tau(s))=tau(J_m(s)).

Write epsilon=1-s. In a numerically stable form the new epsilon is

 theta=2*arcsin(sqrt(epsilon/2)),
 E_m(epsilon)=1-J_m(s)=2*theta/(B+theta)
       =(sqrt(2)/(pi*m))*sqrt(epsilon)*(1+O(sqrt(epsilon))). (C19)

The curve surrounding {s,1} has its degree-two essential lift
surrounding {u,1}, centered at the critical point B/b. Its matrix
is [1/2]. The other marked point -1 lies outside this component.

The differential q_s=dz^2/[(z^2-1)*(z-s)] has precisely the four
allowed marked poles. The change w=(1-z)/2 gives the Legendre
parameter epsilon/2 and coefficient -1/2 times the Legendre
differential. Consequently

 Z_0(epsilon):=||q_s||_1
       =4*K(epsilon/2)*K(1-epsilon/2),
 V_0(epsilon)=K(1-epsilon/2)/K(epsilon/2).             (C20)

The full pushforward has the particularly simple coefficient

             (H_s)_*q_u=(sin(theta)/(2*theta))*q_s.    (C21)

For a check using all three merging marked poles, their source
residues at 1,-1,u are respectively
1/[2*(1-u)], 1/[2*(1+u)], and 1/(u^2-1). The derivatives of H_s
there are -b*sin(theta), +b*sin(theta), and +b*sin(theta).
The sum of the three pushforward residues at s is therefore
-1/[b*sin(theta)*(1-u)]. Divide by the target residue
1/(s^2-1), and use 1-u=2*theta/b, to obtain (C21).

It follows that the derivative norm is exactly

 L_0(epsilon)=sin(theta)/(2*theta)
                   *Z_0(epsilon)/Z_0(E_m(epsilon)) ->1. (C22)

The torus heights satisfy

 V_0(epsilon)=(1/pi)*log(32/epsilon)+o(1),
 V_0(E_m(epsilon))=(1/2)*V_0(epsilon)
                         +log(4*pi*m)/pi+o(1).        (C23)

Thus the one-step Teichmuller displacement again tends to
(1/2)*log 2, and every fixed iterate has derivative norm tending
to one. As before, the orbit moves AWAY from the pinching boundary.

In cosine's original input coordinate zeta=b*z, the two poles in
the thin cluster are B+theta and B-theta, centered on the actual
critical point B=2*pi*m. Their normalized differential mass
concentrates in every fixed neighborhood of B. Along any fixed
pullback window the same statement holds at every level. One
can use representatives whose covering maps are C_a(z)=a*cos(z):
at source level j take scale b(s_{j-1}). The source cluster is
then again B+theta_{j-1}, B-theta_{j-1}. This describes the
critical concentration in the normalization used in DS.pdf.

The precise source comparison is limited. DS.pdf, physical p. 8,
Proposition 3.7 explicitly ASSUMES its mass condition, excluding
these critical clusters. It is not contradicted. However, the
same proposition with that assumption simply deleted is false:
this example has critical preperiod 2 and period 1, has no Levy
cycle, and has ||D sigma^3|| arbitrarily close to one at points
whose displacement tends to log 2 in the paper's d=log K_qc
convention. Choose, for example, any displacement bound d_0>log 2.
No r<1 as in the modified assertion can then work. This also
rules out removing the condition by a UNIFORM fixed number of
critical-mass-loss iterates, the possible approach discussed in
Remark 3.6 on that page. It does not rule out an estimate whose
number of iterates increases with the degenerating configuration.

The metric formula d=inf log K_qc was visually checked in DS.pdf,
physical p. 6, the unnumbered equation above Remark 2.8. The factor
of two relative to (C14) is therefore explicit, not an uncertainty.

There is also a simple reason a marked-cardinality argument alone
cannot eliminate this thin degree-two cycle. The source cluster
{lambda,p_0} maps to the singleton {p_0}. The target cluster again
contains {lambda,p_0}, because the unmarked critical point B maps
to lambda. The missing marked value is reintroduced through this
critical branch; the two cluster cardinalities stay equal even
though the map on their marked points is not a bijection.

There is no contradiction to the characterization conjecture or
to an orbit-dependent height estimate (U). Both examples have
explicit realizations and degree-two height decrease. The new
point is that actual postsingular markings and strict critical
preperiodicity do not by themselves eliminate efficient thin
critical concentration.

Local checks. test_marked_cosine_thin_windows.py has five passing
checks, including the first realized portrait, all inverse branches
with an explicit tail bound, direct log-polar area integration,
period-derivative comparison, and the limiting displacement and
iterate norms. The direct area errors are between approximately
0.026% and 0.160% and are diagnostic quadrature errors, not rigorous
error bounds. The inverse-branch tail bound is rigorous: for large
|k|, |z|>=|k|/(2*m) and |q_y(z)|<=4/|z|^3. Four tails and
sum_{k>K} k^(-3)<=1/(2*K^2) bound the omitted pushforward by
64*m^3/(|G_x'|^2*K^2), with the derivative magnitude expressed in
the fixed target inverse coordinate. The largest observed error
was about 1.25e-10, below the derived bounds.

test_one_parameter_cosine_windows.py adds three passing checks of
(C16)-(C23), including all three merging residues and the full
inverse-branch sum. Its analogous tail estimate replaces m by m+1,
since b/(2*pi)<m+1. The epsilon variable prevents cancellation in
forming 1-s near the pinching limit. Both JSON result files are
saved alongside the tests. These are auxiliary checks of the
explicit examples, not tests of the general characterization.
