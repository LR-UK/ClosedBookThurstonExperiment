Directional saturation calibrates an invariant probability measure
==================================================================

This strengthens radial_base_energy_balance.md using flow averaging.
It identifies the pushed covector with the radial one when the
TARGET VERTICAL FLOW IS ERGODIC. That extra condition has not been
proved for the radial directions selected by the construction.
The general realization problem remains unresolved.

1. Setup and normalization.

Let q be a unit integrable differential at O, g:Y=F(O)->O its entire
representative, Q=g^*q, and lambda=H(q). Let u be the Hubbard-Masur
collapse for lambda at Y, of energy E=Ext_Y(lambda), and let r be
the unit differential with H(r)=lambda/sqrt(E). Write

 H=H_Q(u),  V=V_Q(u),  E=H+V,
 J=J_(g,q)(lambda),  epsilon=(E-J)/E.

Thus 0<=H<=E-J and J<=V. On the orientation double cover of Q,
with flat area mu, let P denote orthogonal projection in L2(mu)
onto the invariant functions of its complete almost-everywhere
vertical flow. As in flow_averaging_reduction.md, the cover has
degree two even when a disconnected two-copy convention is needed.

2. The averaging inequality also applies to this collapse map.

The earlier averaging proof first used reference maps with compact
gradient, bounded flat derivatives, and constant values near the
finitely many Q-singularities in their compact core. The present
collapse map can be approximated by such maps u_k, with

          |partial_y u_k| -> |partial_y u| in L2(mu).              (I1)

Here is the required approximation. An integrable Hubbard-Masur
differential has at most simple poles at the marked punctures.
Its collapse map tends to a finite tree point there, fixed by the
peripheral action, and has finite energy in their neighborhoods.
Cut off to those fixed-point sections on shrinking puncture disks
(at infinity use its local coordinate, or a logarithmic plane
cutoff). The displacement is bounded and the point capacities
vanish, so the changed regions have energy tending to zero. This
is also valid when the differential is regular or zero at a
marking. The local square-root coordinates give the same finite
limit of the collapse map.

Inside the remaining compact core there are finitely many Q-zeros
and poles. Small capacity cutoffs make the map constant on smaller
disks about them, again with changed-region energy tending to zero.
Elsewhere the collapse map is locally Lipschitz; in Q-flat
coordinates its derivatives are bounded on this compact region.
The modified maps equal u outside the changed regions. The L2
norms of both their derivatives and the original derivatives on
those regions tend to zero, which proves (I1). In particular this
is stronger than merely asserting convergence of total energies.

Put A=|partial_y u|. Applying the earlier inequality to u_k and
using (I1) and continuity of the orthogonal projection gives

               J <= (1/2)*||P A||_2^2,
               ||A-P A||_2^2 <= 2*(V-J).                         (I2)

No compactness of the infinite-area Q surface is assumed here.
The finite-energy cutoffs and the already proved flow-cut gluing
are the reasons this use of averaging is admissible.

3. An invariant probability measure close to |r|.

In a Q-natural coordinate let theta=arg(r)-arg(Q), and set

 B=sqrt(E)*sqrt(|r|/|Q|),
 A=B*|cos(theta/2)|.

All quantities in these formulas are lifted to the orientation
cover. The factor two gives

 ||B||_2^2=2E,
 ||B-A||_2^2 <= 2H,

since (1-|cos(theta/2)|)^2<=sin^2(theta/2). Let
s=B/sqrt(2E), so s is nonnegative and ||s||_2=1. From (I2),

 eta:=||s-Ps||_2
   <=sqrt(H/E)+sqrt((V-J)/E)
   <=sqrt(2*epsilon).                                             (I3)

Suppose epsilon<1/2, as holds in the application sufficiently far
along the sequence. Then p=||Ps||_2^2=1-eta^2>0. Positivity of
the time averages and their L2 limit implies Ps>=0. Put t=Ps/sqrt(p).
This has unit L2 norm and is invariant. Moreover
<s,t>=sqrt(p), and Cauchy-Schwarz applied to
s^2-t^2=(s-t)(s+t) gives

                       ||s^2-t^2||_1<=2*eta.                      (I4)

The density s^2*mu is the degree-two lift of the probability |r|,
divided by two. Symmetric flow averaging commutes with the
orientation involution, which reverses time. Thus t^2*mu is also
invariant under that involution and descends to a probability
measure nu on Y, absolutely continuous with respect to |Q|.
It is invariant for the unoriented vertical flow, and

             ||nu-|r|||_TV <= 2*(sqrt(H/E)+sqrt((V-J)/E)).         (I5)

Here TV means the full L1 norm of the difference of measures,
not half that norm. In particular the bound is at most
2*sqrt(2*epsilon). This is approximate invariance of a probability
measure; it still does not assert that its support is an open
finite covering component.

4. Projection to the target and the ergodic case.

The map between orientation covers induced by g commutes with
vertical flow, away from the null set of exceptional trajectories.
Pushing forward nu gives an absolutely continuous invariant
probability on the target. Thus

                        g_*nu = rho*|q|,                         (I6)

where rho>=0, integral rho*|q|=1, and rho is invariant along the
target vertical foliation. If the target flow on its orientation
cover is ergodic for flat area, rho=1 almost everywhere. It is
enough more generally that every orientation-symmetric invariant
density be constant; this is area ergodicity of the unoriented
vertical foliation. Unique ergodicity is sufficient but is not
needed. Multiple ergodic components or cylinders do not satisfy
the required assumption in general.

The assertion rho=1 is exact: on the orientation cover its flat
area is 2, so the invariant probability density is exactly 1/2;
descending gives |q|. No approximation of ergodic rates is used.

5. A quantitative covector estimate.

Write p=g_*r for the holomorphic quadratic-differential pushforward.
In local coordinates define the complex measure

                  dm = r*conj(Q)/|Q| * dA.

The identity for change of variables under g, with real Jacobian
|g'|^2 and quadratic derivative (g')^2, gives exactly

                  g_*m = p*conj(q)/|q| * dA.                      (I7)

These are complex measures, not quadratic differentials being
compared across different conformal structures. The source phase
defect satisfies

 ||m-|r|||_TV
   <=sqrt(2*integral |r|*(1-cos theta))
   =2*sqrt(H/E).                                                 (I8)

Pushforward contracts total variation of complex measures. Combine
(I5)-(I8), then multiply the target density by the unit phase of q:

 ||p-rho*q||_1
   <=4*sqrt(H/E)+2*sqrt((V-J)/E)
   <=2*sqrt(5)*sqrt(epsilon).                                    (I9)

The last inequality is Cauchy-Schwarz for the coefficient vector
(4,2), using H+(V-J)=E-J. The function rho*q on the right is a
measurable differential; it is not in general holomorphic.

In the ergodic case rho=1, so this becomes the genuine uniform
estimate

                  ||g_*r-q||_1<=2*sqrt(5*epsilon).                (I10)

This estimate uses directional-energy saturation and flow
ergodicity. It does not assert that phase pairing alone uniformly
identifies differentials, and does not contradict the earlier
duality or polynomial-phase countermodels.

6. Consequence for the radial bases, and the remaining condition.

At the near-minimal bases of radial_base_energy_balance.md,
exp(2delta)<=J_n<=E_n<=exp(2D_n), D_n->delta. Consequently

        epsilon_n <= 1-exp(-2*(D_n-delta)) ->0.

For all these bases, (I5) gives invariant source probabilities close
to |r_n|, and (I9) identifies p_n with an invariant measurable
multiple of q_n up to a vanishing L1 error. If their target vertical
flows are ergodic, (I10) gives ||p_n-q_n||_1->0. Combined with the
already proved matching of the fat components of r_n and q_n,
the same finite-capacity permutation argument used for actual
displacement covectors then excludes fat mass in an unobstructed
case. Its hypotheses are the matched source/target fat capacities
and ||p_n-q_n||_1->0, which are now present in this conditional case.

No argument currently guarantees ergodicity of the radial directions
selected at these bases. It cannot be imposed merely because
ergodic directions are dense: the directional-energy lower bound
was obtained by an upper-semicontinuous limiting procedure. Nor
does the conditional all-thin conclusion itself prove closed
annular transfer or realization. These remaining points are not
silently assumed.

uniquely_ergodic_radial_profile.md gives a further application
along a fixed ray. Shifting its base leaves the directional
infimum for the normalized horizontal companion unchanged, while
the companion base energy decreases to that infimum. If it is
positive and the target vertical flow is ergodic, (I10) therefore
identifies the pushed covector with the ray differential as time
tends to infinity. No bound on the displacement along that ray
is inferred from this alone.
