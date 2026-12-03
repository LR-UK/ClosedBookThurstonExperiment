The vertical speed of directional-energy minimizers has a fixed limit
===================================================================

This strengthens the invariant-density reduction: along a FIXED
target ray, the limiting pushed density can be chosen independent
of time. It does not make that density constant in a nonergodic
target flow, and does not prove closed annular transfer.

Fix g:Y->O, unit q at O, Q=g^*q, and a fixed tree action T_lambda
as in directional_energy_limit.md. Use the orienting double cover
of Q with measure mu=|sqrt(Q)|^2, including two copies if necessary.
For an admissible equivariant finite-base-energy map u put

                  A_u=|partial_y u|,  ||A_u||_2^2=2*V_Q(u).

Let J=inf V_Q(u). The orientation-cover factor two is retained
throughout this file.

1. A Cauchy estimate for the speed, with no compactness assumption.

For two admissible maps u,v, their pointwise tree midpoint w is
admissible. The tree midpoint inequality gives

                    A_w <= (A_u+A_v)/2

almost everywhere. Squaring, integrating, and using V_Q(w)>=J
gives

 ||A_u-A_v||_2^2 <=4*(V_Q(u)+V_Q(v)-2*J).                       (P1)

Indeed V_Q(w)<=(V_Q(u)+V_Q(v))/2-||A_u-A_v||_2^2/8.
The same midpoint inequality bounds the full conformal energy,
so no admissibility or horizontal-energy issue is hidden here.

It follows that EVERY minimizing sequence of vertical speeds is
Cauchy in L2(mu), and all such sequences have the same limit A_*.
It is nonnegative and deck-symmetric, and

 ||A_*||_2^2=2*J,
                  ||A_u-A_*||_2^2<=4*(V_Q(u)-J).                (P2)

This establishes a limit for the SPEED MAGNITUDES. It does not
assert convergence of the tree-valued maps or of their horizontal
derivatives, which can remain unbounded.

The flow-averaging inequality, extended to finite-energy collapse
maps by the cutoffs in invariant_density_calibration.md, gives
J<=(1/2)*||P_inv A_u||_2^2. Along a minimizing sequence,

 ||A_u-P_inv A_u||_2^2<=2*(V_Q(u)-J)->0.

Therefore A_* is invariant under the fixed lifted vertical flow.
When J>0 it defines the fixed probability

                         dnu_*=A_*^2/(2*J) dmu.                (P3)

2. Area of the harmonic minimizer along a fixed ray.

Let Y_t=F(r_q(t)), and let u_t be the Hubbard-Masur collapse map
for the FIXED foliation lambda on Y_t, expressed on the fixed
base source Y. Put epsilon_t=exp(-4t) and

 e_t=exp(-2t)*Ext_(Y_t)(lambda)
    =V_Q(u_t)+epsilon_t*H_Q(u_t) ->J.

Since V_Q(u_t)>=J, we have V_Q(u_t)->J and
epsilon_t*H_Q(u_t)->0. Let R_t be the unit differential on Y_t
with horizontal foliation lambda/sqrt(Ext_(Y_t)(lambda)). Its
area probability, pulled back to the fixed orienting cover and
divided by the cover degree, is

 dnu_t=[A_(u_t)^2+epsilon_t*|partial_x u_t|^2]/(2*e_t) dmu.       (P4)

This follows directly from the anisotropic energy tensor; no
finite-total-area assumption on Q is used. Equations (P2)-(P4)
give total-variation convergence nu_t->nu_* when J>0. For example,
with eta_t=(e_t-J)/e_t, Cauchy-Schwarz yields the explicit bound

                   ||nu_t-nu_*||_TV<=2*sqrt(2*eta_t)+2*eta_t.   (P5)

To check constants: the horizontal term has mass at most eta_t;
the denominator change contributes at most eta_t; and
||A_t^2-A_*^2||_1<= (sqrt(2V_t)+sqrt(2J))*2*sqrt(e_t-J).
Here total variation means the full L1 norm, not half that norm.

3. The limiting target density is fixed as well.

Now take lambda=H(q). Let g_t:Y_t->r_q(t) be the representative
and p_t=(g_t)_*R_t. Along the fixed ray the candidate energy tends
to its directional infimum, so the horizontal energy fraction is

                         epsilon_t*H_Q(u_t)/e_t ->0.

The complex-measure phase estimate already proved in
invariant_density_calibration.md bounds its difference from the
area pushforward by twice the square root of this fraction.
Transporting the marking diagram back to the fixed bases makes
the area pushforward simply g_*nu_t. It converges in total
variation to g_*nu_*.

The latter is absolutely continuous with respect to |q|. Write

                            g_*nu_*=rho_* |q|.

The density rho_* is nonnegative, has integral one, and is
invariant under the target vertical flow. If h_t:O->r_q(t) is
the target affine Teichmuller marking, the precise convergence is

 integral_O |(p_t/q_t)(h_t(z))-rho_*(z)| |q(z)| ->0.              (P6)

The complex ratio p_t/q_t is coordinate invariant. Pullback of
the area |q_t| by h_t is |q|, and the real-area pushforward
commutes with the marking diagram. These facts account for the
Jacobian and avoid treating a quadratic tensor as an area form.

In an ergodic target flow rho_*=1. In a nonergodic flow it need
not be one; the earlier finite two-component warning still
applies. The improvement in (P6) is that rho_* is FIXED for this
g,q,lambda, rather than selected separately at each time.

Combining the phase error with (P5) gives a useful quantitative
version of (P6): its left side is at most

                    (2+2*sqrt(2))*sqrt(eta_t)+2*eta_t.          (P7)

For a radial direction at a base of displacement D and limiting
outward displacement d_*, one has e_0<=exp(2D) and J>=exp(2d_*).
Since e_t decreases to J,

 eta_t<=eta_0<=1-exp(-2*(D-d_*))  for EVERY t>=0.

Thus the same fixed invariant density gives a uniform-in-time
approximation at bases approaching the displacement infimum.
This still does not bound rho_* away from zero on every invariant
component, or make it uniformly bounded over a changing family
of bases. Those properties are not inferred from (P7).

4. A weighted version of the fixed-ray cylinder observation.

Let nu be any fixed finite probability absolutely continuous with
respect to |q|, and transport it by h_t. For a fixed M>1, if the
nu-mass in q_t cylinders of modulus at least M tends to one,
then nu is supported on the vertical cylinders of q.

The proof of thin_geodesic_rigidity.md applies with cylinder area
replaced by nu-mass. Each fixed cylinder has the same nu-mass at
every time. If the mass beta outside the finitely many vertical
cylinders is positive, at arbitrarily late times one selected
nonvertical long cylinder has mass at least beta/(2J_cyl), where
J_cyl is the topological bound on disjoint cylinders. At its later
modulus-one time, every modulus-at-least-M cylinder is disjoint
from it, forcing that fixed mass deficit. This contradicts
convergence to one.

In particular, when the vertical foliation has no cylinders,
the fixed density rho_* in (P6) cannot be carried asymptotically
by long cylinders at ALL late times. Converting this observation
to a marked affine cycle in the non-UE case still requires more:
the pushed covector is rho_* q_t in the limit, not q_t itself,
and rho_* can vanish on whole invariant components. That gap is
not removed by the speed convergence proved here.

The proof uses only the previously derived midpoint, energy,
flow-averaging, and phase estimates. No new PDF theorem or new
numerical test is invoked; the auxiliary count stays 82.
