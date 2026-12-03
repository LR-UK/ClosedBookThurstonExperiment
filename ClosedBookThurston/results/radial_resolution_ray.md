Outward radial resolutions and a ray with finite length defect
=============================================================

These are metric/variational reductions for a hypothetical
fixed-point-free pullback F. They do not settle the thin transfer
problem. In particular the fixed ray constructed below is not shown
to have an all-thin defining quadratic differential.

Use d=(1/2)*log K and Delta(X)=d(X,F(X)), delta=inf Delta. Fix O and
D=Delta(O). Let P_R be the continuous radial retraction to the closed
ball B(O,R): a point farther than R from O is moved back along its
unique Teichmuller geodesic, and closer points are fixed.

The ball is homeomorphic to a finite-dimensional closed ball. This
follows from Teichmuller's initial-differential coordinates: radius R
corresponds to ||q||=tanh R in the open unit ball of integrable
quadratic differentials. The same coordinates prove compactness.
The formulas and compact-ball argument are stated in FMarg.pdf,
physical pp. 354-355, Proposition 11.17 and its proof (printed
pp. 337-338). That text states the argument for closed surfaces;
for the present finite marked sphere one uses the integrable
finite-dimensional quadratic-differential space and the marked
Teichmuller existence/uniqueness theorem, as on BMW.pdf physical
p. 12. The coordinate argument itself is unchanged.

1. Outward points at every radius.

The continuous map P_R o F maps B(O,R) into itself. Brouwer's theorem
therefore gives a fixed point X_R. The supplied reference for this
topological input is Hat.pdf physical pp. 123-124, Corollary 2.15.
If F has no fixed point, X_R must lie on the boundary. Moreover,
writing r_R for the unit-speed ray from O through X_R, there is
d_R>0 such that

              X_R=r_R(R),    F(X_R)=r_R(R+d_R).        (B1)

Here d_R=Delta(X_R). Nonexpansion and the triangle inequality give

           delta<=d_R<=D,
 d(O,F(X_R))<=d(O,F(O))+d(F(O),F(X_R))<=D+R.           (B2)

There is no claim that P_R is nonexpansive. Only its continuity and
the closed-ball topology are used in applying Brouwer.

2. A single fixed ray with integrable derivative defect.

The image under F of r_R restricted to [0,R] has length at most R.
Its endpoints are at distance at least R+d_R-D. For a differentiable
pullback F, with v_R(t)=r_R'(t), it follows that

 integral_0^R [1-||DF_(r_R(t)) v_R(t)||] dt
                                      <=D-d_R<=D-delta. (B3)

The integrand is nonnegative by nonexpansion. Initial unit
differentials at the FIXED base O lie in a compact sphere. Choose
R_j->infinity so those differentials converge to a unit q. The rays
converge on compact time intervals, with their tangent vectors, to
the Teichmuller ray r defined by q. Continuous dependence here also
follows by viewing the corresponding Teichmuller disks as a locally
uniformly converging family of holomorphic disks and differentiating
on compact subdisks. Passing to the limit in (B3), first on [0,T]
and then increasing T, gives

 integral_0^infinity [1-||DF_(r(t)) r'(t)||] dt
                                                 <=D-delta. (B4)

Thus a fixed-point-free map supplies at least one fixed ray with
finite total length defect. Choosing O with D arbitrarily close to
delta makes this total defect arbitrarily small, though the base
point and resulting ray then vary. The assertion does not require
or give a pointwise invariant horofunction for F.

The SAME ray also has finite length defect for every fixed iterate.
Indeed d(X_R,F^m(X_R))<=m*D by (B2) and nonexpansion, and
d(O,F^m(O))<=m*D. Hence

 d(F^m(O),F^m(X_R))>=R-2*m*D.

Repeating the length argument and using the same convergent initial
differentials gives, for every integer m>=1,

 integral_0^infinity [1-||D(F^m)_(r(t)) r'(t)||] dt
                                                    <=2*m*D. (B4a)

For m=1 the earlier bound (B4) is sharper. No new subsequence of
rays is required for any m, since the same local convergence works
for each fixed holomorphic iterate.

There is also a metric version, not just the integrated length
bound. For 0<=s<t<=R, the two omitted endpoint pieces of the image
path have total length at most s+(R-t). Subtracting these from its
endpoint distance gives

 d(F(r_R(s)),F(r_R(t))) >= (t-s)-(D-d_R).

If d_R->d_* on the chosen subsequence, passage to the fixed ray gives

 (t-s)-(D-d_*) <= d(F(r(s)),F(r(t))) <= t-s.          (B4b)

For every fixed m the same argument gives lower bound
(t-s)-2*m*D for d(F^m(r(s)),F^m(r(t))). Thus each image is a
quasi-geodesic with a constant additive error. This does NOT bound
d(r(t),F(r(t))) or identify their differentials. No general
fellow-traveling property of these divergent Teichmuller rays is
being assumed.

The fixed ray r must escape every compact subset of MODULI space.
Otherwise it returns to a compact K at arbitrarily large times.
A fixed small time window about each return remains in a compact
thick part: unit Teichmuller speed gives a fixed lower bound on all
hyperbolic curve lengths throughout that window. One may select
infinitely many disjoint windows. The proved uniform compact-target
contraction bounds ||DF|| by some eta<1 on all these windows, which
would make the integral in (B4) infinite. This is a contradiction.
This conclusion still permits divergent non-Strebel rays.

3. Near-stationary outward points when delta>0.

Choose O_epsilon with Delta(O_epsilon)<delta+epsilon^2, and choose
any radius R (it may be arbitrarily large). Its outward point X_R
from (B1) has Delta(X_R)<delta+epsilon^2. Apply the penalty selection
of variational_displacement_reduction.md with this X_R as its
reference point. The result Y satisfies

 d(Y,X_R)<epsilon,
 Delta(Y)<delta+epsilon^2,
 ||D Delta_Y||<=epsilon.                              (B5)

Nonexpansion gives d(FY,FX_R)<epsilon, so

 d(O_epsilon,FY)-d(O_epsilon,Y)>=delta-2*epsilon.

Consequently the triangle excess is bounded by

 0<=d(O_epsilon,Y)+Delta(Y)-d(O_epsilon,FY)
                                      <=epsilon^2+2*epsilon. (B6)

If delta>0, the ratio of this excess to the displacement tends to
zero. These are almost stationary, globally near-minimal points
whose displacement is almost a continuation away from O_epsilon.
Their ACTUAL displacement differentials have the all-thin property
proved in variational_displacement_reduction.md for an unobstructed
map. The radial distance can simultaneously be made arbitrarily
large. Both the points and base O_epsilon still vary.

If delta=0, the absolute estimate (B6) remains true, but it gives no
small relative excess: Delta(Y) can be much smaller than epsilon.
In particular this perturbation does not preserve a controlled
outward direction in the zero-infimum case.

4. Why these statements do not yet finish the proof.

Equation (B4) concerns the derivative in one ray direction. Almost
norm efficiency in that direction does not identify a norming
cotangent vector with the ray's defining differential uniformly at
degeneration; duality_degeneracy_example.md exhibits that failure.
There is also no uniform bound here on d(r(t),F(r(t))). Hence the
existing bounded-displacement fat-window lemma cannot simply be
applied along the entire ray.

The near-stationary points of (B5) do have actual all-thin displacement
differentials, but (B6) alone does not identify them with the fixed
ray in (B4). Teichmuller space is not being assumed uniformly convex,
and small triangle excess has not been promoted to uniform closeness
of the corresponding quadratic differentials. Finally, neither
construction establishes that efficient thin transfer comes from
closed annular lifts. These are explicit remaining gaps, not
consequences being taken for granted.
