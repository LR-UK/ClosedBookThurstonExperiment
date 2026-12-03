Base-energy saturation for radial directions at near-minimal bases
=================================================================

This derives extra information on the radial test covectors. It
does not show that their pushforwards are L1-close to the radial
differentials, and does not resolve the thin-transfer problem.

Assume F has no fixed point. Write delta=inf_X d(X,F(X)), and choose
bases O_n with D_n=d(O_n,F(O_n))->delta. At EACH fixed base first
take the outward-radius limit of directional_energy_limit.md,
obtaining a unit differential q_n with

                      J_(g_n,q_n)(H(q_n))>=exp(2delta).

Here g_n:F(O_n)->O_n is its entire representative. The base n and
the radius limit are separate operations. Put Y_n=F(O_n),
lambda_n=H(q_n), and

 E_n=Ext_(Y_n)(lambda_n),  K_n=exp(2D_n).

The exact directional-energy formula, its lower bound, and
extremal-length distortion give

                 exp(2delta)<=J_n<=E_n<=K_n.          (B1)

Let s_n be the Hubbard-Masur differential on Y_n with
V(s_n)=lambda_n, and set r_n=-s_n/E_n. Then ||r_n||_1=1 and

                         H(r_n)=lambda_n/sqrt(E_n).  (B2)

The sign minus is necessary: lambda_n is H(q_n), not V(q_n).

1. Almost efficient pushforward with a specified source covector.

The collapse map for lambda_n has base energy E_n and represents
an admissible test in the definition of J_n. Its horizontal energy
relative to Q_n=g_n^*q_n therefore satisfies

             0<=H_(Q_n)(u_n)<=E_n-J_n<=K_n-exp(2delta)->0.

In a Q_n-natural coordinate the pointwise horizontal energy density
of the collapse map is

 |s_n|*cos^2((arg s_n-arg Q_n)/2)
   =E_n*|r_n|*sin^2((arg r_n-arg Q_n)/2).

Hence, using the pullback/cotangent adjoint identity,

 Re integral ((g_n)_*r_n)*conj(q_n)/|q_n|
        =1-2*H_(Q_n)(u_n)/E_n ->1.                    (B3)

In particular ||(g_n)_*r_n||_1->1. This is stronger than an
unspecified almost norming source covector: its horizontal
foliation is the explicitly fixed foliation in (B2). But (B3)
alone does not imply ||(g_n)_*r_n-q_n||_1->0.

2. A uniform intersection calibration on one surface.

For unit holomorphic differentials p,q on the SAME surface put
I=i(V(p),H(q)). Geometric intersection is at most intersection
of the displayed foliation representatives, so

 I<=integral sqrt(|p*q|)*|cos((arg p-arg q)/2)|<=1.

Pointwise choose the signs of sqrt(p),sqrt(q) to make their real
inner product nonnegative. The integral of the squared difference
of these roots is at most 2(1-I); that of their squared sum is at
most 4. Since p-q=(sqrt(p)-sqrt(q))*(sqrt(p)+sqrt(q)),
Cauchy-Schwarz gives the uniform estimate

                           ||p-q||_1<=2*sqrt(2*(1-I)). (B4)

The sign choices need only be measurable; no global square root
is asserted. This estimate concerns foliation INTERSECTION. It
does not assert uniform strict convexity for the different pairing
Re integral p*conj(q)/|q| used in the earlier duality counterexample.

3. The source and target area measures are close under the base map.

Let h_n:O_n->Y_n be an extremal marking map of dilatation K_n.
Transport the collapse map for lambda_n=H(q_n) through h_n and
call its local differential beta_n. It is a real one-form up to
sign and has candidate energy

                  C_n=integral |beta_n|^2,
                  E_n<=C_n<=K_n.

The first inequality is the energy minimum for lambda_n and the
second is quasiconformal distortion. By (B2),
i(V(r_n),lambda_n)=sqrt(E_n). Comparing representatives on Y_n,

 sqrt(E_n)<=integral |Re sqrt(r_n) wedge beta_n|
             <=integral sqrt(|r_n|)*|beta_n|<=sqrt(C_n).

Set a=sqrt(|r_n|) and b=|beta_n|/sqrt(C_n). Both have L2 norm
one, and integral a*b>=sqrt(E_n/C_n). The elementary identity
(a^2-b^2)=(a-b)(a+b) therefore gives

 || |r_n| - |beta_n|^2/C_n ||_L1
                         <=2*sqrt(1-E_n/C_n).         (B5)

As measures, |beta_n|^2<=K_n*(h_n)_*|q_n| pointwise. Normalize
the left measure by C_n, and compare its mass C_n/K_n with the
unit measure (h_n)_*|q_n|. The triangle inequality yields

 || |beta_n|^2/C_n -(h_n)_*|q_n| ||_L1
                         <=2*(1-C_n/K_n).

Combining with (B5),

 || |r_n|-(h_n)_*|q_n| ||_L1
       <=2*sqrt(1-E_n/K_n)+2*(1-E_n/K_n) ->0.          (B6)

Here the L1 comparison is of area MEASURES on Y_n; it does not
subtract quadratic differentials on different complex surfaces.
By (B1), 1-E_n/K_n<=1-exp(-2(D_n-delta)), so the bound is uniform
over the chosen radial directions at these bases.

4. Correspondence of nonzero fat limits.

If delta=0, the dilatations of h_n tend to one; normalized limits
in fat charts are conformal. If delta>0, let t_n be the unit
initial differential of h_n. In t_n-natural coordinates the
candidate energy in Section 3 is

 C_n=cosh(2D_n)+sinh(2D_n)*
                      Re integral q_n*conj(t_n)/|t_n|.

Thus (B1) and E_n<=C_n imply that q_n and t_n have asymptotically
the same phase, weighted by |q_n|. On a nonzero fat chart of q_n
with limit Q, the Beltrami coefficients of normalized h_n converge
in measure, off the finite special points, to

                    tanh(delta)*conj(Q)/|Q|.

Bounded quasiconformal compactness identifies the limit as the
Teichmuller deformation of Q. Its normalized terminal differential
R has the same zero/pole orders and fat mass. Formula (B6) gives
the same area limit for r_n. In the corresponding source chart,
holomorphic normality and equality of the limiting area densities
therefore identify its nonzero fat coefficient up to a unit
complex factor. The intersection saturation in Section 3 fixes
that factor: beta_n/sqrt(C_n) is asymptotically parallel to
Im sqrt(r_n), while its fat limit is Im sqrt(R). Hence the factor
is positive one. Applying the inverse chart correspondence and
(B6) gives all source fat pieces as well.

Consequently q_n and r_n have corresponding fat components with
equal masses and pole capacities, even though the base maps were
not assumed to be the Teichmuller deformations defined by q_n.

5. Exact remaining limitation.

Let p_n=(g_n)_*r_n. On any fat chart of q_n where p_n has a nonzero
fat limit, (B3) makes that limit a positive scalar multiple of the
q_n limit, by holomorphicity. It may have a different scalar on
each component, and may vanish on some q_n components. Nor does
the phase pairing exclude a p_n fat limit in a chart where the
q_n mass tends to zero: a vanishing q_n coefficient can still have
the required phase there. Therefore neither equality nor even
containment of the two fat-support sets has been established. The
balanced-fat permutation proof for actual displacement covectors
in variational_displacement_reduction.md used the stronger fact
||p_n-q_n||_1->0; that fact has NOT been obtained here.

Nor has it been proved that a norm-efficient source fat piece
cannot feed target thin mass. The previously proved fat-transfer
lemma explicitly allows such loss of fat support. Claiming a
permutation of the present radial fat components would ignore
that possibility. This file supplies a calibrated radial pair and
balanced area measures, not a completed Levy-cycle argument.

Subsequent refinement: invariant_density_calibration.md uses the
flow-averaging inequality to show that the source area measure is
close to an invariant probability measure of the lifted vertical
flow. Its pushforward is rho*|q_n| for a target invariant density
rho. If the target vertical flow is area-ergodic, rho=1 and the
new estimate gives ||p_n-q_n||_1->0. Ergodicity of these selected
radial directions has not been proved. The limitations above
therefore still apply in general; the new identification is an
explicit conditional improvement.

The energy and foliation normalizations are those already visually
checked in Ant.pdf physical pp. 5-6, Theorem 5.1, and Wal.pdf physical
p. 6, Lemma 2.1. The quantitative inequalities and deductions here
are independent calculations; no new source theorem is attributed
to those pages.
