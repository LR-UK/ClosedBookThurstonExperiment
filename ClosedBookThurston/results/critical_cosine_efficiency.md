An explicit efficient sequence concentrating at a cosine critical point
======================================================================

This is a local calculation relevant to the remaining analytic problem.
It neither proves nor disproves the realization theorem. In particular,
no claim is made that the differentials below occur along one Thurston
pullback orbit or satisfy a specified postsingular portrait.

The supplied DS.pdf, physical pp. 12-13, Example 4.8 and Figure 5,
suggests that symmetric poles near the critical point 0 of cosine can
preserve almost all their mass. The page images were inspected. Figure
5 has six poles, two zeros, and total mass 4; its displayed schematic
coefficient is p(z)/[(z^2-a_n^2)(z^2-b_n^2)(z-1)], with p quadratic.
The paper presents this as a candidate rather than a completed estimate.
The explicit sequence here proves that phenomenon, without claiming to
identify the exact polygonally defined sequence in the figure.

1. The limiting degree-two calculation.

Write quadratic differentials by their coefficients when convenient.
Set

 Q(z)=1/[(z^2-1)(z^2-4)],
 P(w)=1/[2w(w-1)(w-4)],
 F(z)=z^2.                                            (C1)

Both differentials are integrable on the sphere. Q has four finite
simple poles and is regular at infinity. P has three finite simple
poles and one simple pole at infinity. For regular w, the two inverse
branches give

 F_*Q(w)=Q(sqrt(w))/(4w)+Q(-sqrt(w))/(4w)=P(w),
 F^*P=2Q.                                            (C2)

The two summands agree exactly, so there is no cancellation. The area
formula gives ||F^*P||_1=2||P||_1, hence ||P||_1=||Q||_1=:N>0.

2. Concentrating the source at 0.

For 0<epsilon<1/8, define

 q_epsilon(z)
    =epsilon^2/[(z^2-epsilon^2)(z^2-4epsilon^2)] dz^2.  (C3)

The substitution z=epsilon*zeta pulls q_epsilon back to Q, so its
norm is exactly N. For every fixed disk about 0, its complement has
q_epsilon mass tending to zero. The point 0 itself is not a pole.

Let A_epsilon(w)=2(1-w)/epsilon^2. In source coordinate z=epsilon*zeta,
the normalized cosine map is

 G_epsilon(zeta)
    =A_epsilon(cos(epsilon*zeta))
    =2(1-cos(epsilon*zeta))/epsilon^2 -> zeta^2,        (C4)

locally uniformly with derivatives. Affine coordinate changes preserve
the L1 norm of a quadratic differential. Therefore

 ||cos_* q_epsilon||_1=||(G_epsilon)_* Q||_1.          (C5)

3. Why the norm actually tends to N.

Fix eta>0. Choose a large disk D_R so that ||Q||_{C\D_R}<eta, and
choose a compact target set K avoiding 0,1,4 whose P-mass exceeds
N-eta and whose two F-preimages lie strictly inside D_R. Enlarge R
if necessary; these choices are possible by integrability. The compact
K may have piecewise smooth boundary and need not be connected.

On a finite cover of K by simply connected neighborhoods avoiding 0,
G_epsilon has two inverse branches converging to the two local branches
of sqrt(w). Their sum is single valued even if K surrounds 0, and the
sum of their Q contributions converges uniformly on K to P. Rouché's theorem on
|z|=R, choosing R^2>sup_K|w| with a strict margin, shows that there
are exactly two G_epsilon-preimages in D_R for every w in K, for all
small epsilon. Consequently the push-forward of Q restricted to D_R
has this two-branch value on K.

The remaining branches together have L1 norm at most
||Q||_{C\D_R}<eta, by the triangle inequality and the area formula.
They can therefore cancel at most eta of the mass on K. Thus

 liminf_{epsilon->0} ||(G_epsilon)_*Q||_1 >= N-2eta.

The general push-forward inequality gives the opposite upper bound N.
Letting eta->0 proves

      ||cos_* q_epsilon||_1/||q_epsilon||_1 -> 1.      (C6)

This argument controls ALL inverse branches, not just the two nearby
ones. Local Taylor approximation alone would not have supplied that.

4. An exact cosine push-forward formula.

For a notin pi*Z, summing the two arithmetic progressions of cosine
preimages gives

 sum_{cos z=w} 1/(z^2-a^2)=sin(a)/[a(cos(a)-w)].       (C7)

For example, use the partial-fraction identity for cotangent on each
progression z=2*pi*k+/-arccos(w). The series in (C7) converges normally
away from its poles. Partial fractions in (C3), together with
sin(z)^2=1-w^2 on a cosine fiber, now give

 cos_*q_epsilon(w)
   =-1/[3(1-w^2)] *
      [sin(epsilon)/(epsilon*(cos(epsilon)-w))
       -sin(2epsilon)/(2epsilon*(cos(2epsilon)-w))] dw^2.
                                                     (C8)

The minus sign comes from epsilon^2-4epsilon^2=-3epsilon^2.
Substituting w=1-epsilon^2*t/2, including dw^2=epsilon^4*dt^2/4,
recovers P(t) from (C1) in the limit. This is an additional check on
the inverse-branch proof and on both factors of 2.

5. Six poles and two zeros, as in the qualitative source example.

To keep poles at 1 and infinity as well, set

 qtilde_epsilon(z)
   =epsilon^2*(1+z^2)/
     [(1-z)(z^2-epsilon^2)(z^2-4epsilon^2)] dz^2.     (C9)

Its six simple poles are +/-epsilon, +/-2epsilon, 1, and infinity;
its two simple zeros are +/-i. In the source page's denominator
convention z-1, its numerator is -epsilon^2*(1+z^2).
It still has no pole at the critical point 0.

The difference from (C3) is q_epsilon times z(1+z)/(1-z). On |z|<1/2,
the absolute value of this factor is at most 3|z|. After z=epsilon*zeta,
its contribution to the L1 difference is at most

       3 epsilon integral |zeta| |Q(zeta)| dA(zeta)=O(epsilon),

and this integral is finite, including at the four simple poles and
at infinity. On |z|>=1/2, the factors z^2-epsilon^2 and z^2-4epsilon^2
are bounded below by fixed multiples of |z|^2. The remaining bound is
a constant times epsilon^2*|z|^{-3}|1+z|/|1-z|, integrable both at
z=1 and at infinity. Hence

       ||qtilde_epsilon-q_epsilon||_1=O(epsilon).      (C10)

Push-forward is an L1 contraction, so (C6) and (C10) imply

       ||cos_*qtilde_epsilon||_1/||qtilde_epsilon||_1 -> 1. (C11)

Dividing by the norm, or multiplying by 4/||qtilde_epsilon||_1, gives
unit mass or mass 4. Thus (C9) is a fully explicit six-pole, two-zero
efficient sequence with its mass concentrating near the critical point.

6. Consequences and limits.

Critical-point concentration does not by itself force a definite norm
loss. The correct limiting model here is the polynomial z^2, with
four finite source poles and three finite target poles. It is
consistent with the pole-count inequality in polynomial_equality_limits.md:
m(Q)-2=2=2*(m(P)-2). That inequality can bound chains of integrable
branched polynomial limits, but does not analyze arbitrary thin-to-thin
limits or supply an invariant multicurve.

7. The general local branching version.

The preceding proof is not specific to cosine. Suppose an entire map
g has local expansion g(c+z)=v+a*z^d+O(z^{d+1}), a!=0 and d>=1.
Choose any integrable meromorphic sphere differential P, and put

       F(z)=z^d,       Q=F^*P/d.

Then ||Q||_1=||P||_1 and F_*Q=P exactly. The scaled maps
[g(c+epsilon*z)-v]/(a*epsilon^d) converge to F on compact sets.
The same compact-target/inverse-branch and source-tail argument used
in section 3, now with d local branches, proves that the scaled copies
of Q concentrating at c have push-forward norm ratio tending to one.
Pulling back a simple pole at a point of local degree e gives order
e-2>=-1; thus Q is still integrable with at most simple poles.

This remains true if the rescaled source differentials converge in
L1 to Q, since push-forward is a contraction. In the explicit
four-pole construction, perturbing the rescaled pole positions
1,-1,2,-2 by quantities tending to zero gives this L1 convergence:
the poles stay separated, coefficients converge off the poles,
simple-pole mass in small disks is uniformly O(radius), and the
tail is uniformly O(R^{-2}). Consequently perturbations that are
o(epsilon) in the original source coordinate preserve (C6).
Merely tending to zero without that relative-scale condition is
not asserted to suffice. This specifies a rigorous stability
condition for the phenomenon suggested in DS.pdf physical p. 13,
Remark 4.9, without assuming its dynamical occurrence.

8. Symmetric pole locations alone do not imply efficiency.

There is an important converse warning. Let

 r_epsilon(z)
    =epsilon*z/[(z^2-epsilon^2)(z^2-4epsilon^2)] dz^2. (C12)

It is integrable, has finite poles at the same four symmetric points,
and has a simple pole at infinity. Scaling z=epsilon*zeta gives the
fixed integrable differential zeta d zeta^2/
[(zeta^2-1)(zeta^2-4)], so its mass also concentrates at 0. But its
coefficient is ODD. Since cosine is even and its squared derivative
is even, every pair z,-z of inverse branches cancels exactly:

                 cos_* r_epsilon = 0.                (C13)

Thus concentrating near the critical point with symmetric pole
LOCATIONS is not enough. The coefficient, including its numerator
and its zeros, must also be controlled. Neither (C12) nor (C9) is
claimed to be the exact sequence of Figure 5.

A simple sufficient condition can be stated without any scaling
limit. Suppose ||s_n||_1=1, their mass concentrates at 0, and
||s_n-iota^*s_n||_1->0 for iota(z)=-z. Choose a fixed sufficiently
small disk D centered at 0. Cosine is a proper degree-two map on D
onto its image, with its two inverse branches paired by iota. The
area formula therefore gives

 ||cos_*(s_n restricted to D)||_1
       =(1/2) integral_D |s_n(z)+s_n(-z)| dA(z)
       >= ||s_n||_D-(1/2)||s_n-iota^*s_n||_D.

The outside contribution has norm at most ||s_n||_{C\D}->0.
Consequently ||cos_*s_n||_1->1. This directly confirms the role of
approximate evenness in the examples above. The proper degree-two
claim follows by writing cos(z)=h(z^2), where h is univalent near 0
and h'(0)=-1/2; it is not asserted for an arbitrary large disk.

The displayed quadratic approximation in DS.pdf physical p. 13 is
g(z)=1-z^2/2. Its push-forward coefficient is the sum at
the two points +sqrt(2-2w) and -sqrt(2-2w), divided by 2-2w;
the page image confirms these signs and
the denominator. The normalization (C4) converts this approximation
to z^2. Figure 4 on physical p. 12 and both panels of Figure 5 on
physical p. 13 were inspected; neither is used as an exact metric
estimate for (C9). All relied-on content is readable.
