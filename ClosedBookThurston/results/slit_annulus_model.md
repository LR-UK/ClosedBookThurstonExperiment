An exact local model that the global argument must exclude
========================================================

This is NOT an entire function, a topological entire self-map, or a
counterexample to task.md. It identifies a genuine limitation of local
mass and phase arguments. It is independently calculated, with no
external source.

Choose kappa>0 and an integer m>=1, and set

    L=2*pi*m/kappa.

On the slit annulus D={1<|z|<exp(L), 0<arg(z)<2*pi}, choose its indicated
logarithm and define

    G(z)=exp(i*kappa*Log(z)).                            (S1)

Writing Log(z)=t+i*theta gives

    log|G(z)|=-kappa*theta,    arg G(z)=kappa*t mod 2*pi.

Thus the target is the annulus B={exp(-2*pi*kappa)<|w|<1}.
For w off the positive-real radial cut, write Log(w)=s+i*phi with
-2*pi*kappa<s<0 and 0<phi<2*pi. Its m preimages in D have logarithms

    u_j=(phi+2*pi*j)/kappa - i*s/kappa,
                 j=0,...,m-1.                          (S2)

All have 0<Re(u_j)<L and 0<Im(u_j)<2*pi. On the target radial cut one
branch is missing at the boundary of D. Consequently G:D->B is not a
covering of the WHOLE annulus; the m-preimage assertion is an
almost-everywhere assertion. This distinction must not be suppressed.

Put

    q=dz^2/(2*pi*L*z^2) on D,
    p=-dw^2/(4*pi^2*kappa*w^2) on B.                    (S3)

Both have L1 norm 1. Since G'=i*kappa*G/z, each inverse branch contributes
-1/(2*pi*L*kappa^2*w^2), and hence

    G_*q=p almost everywhere,   G^*p=m*q.              (S4)

There is exactly zero phase defect and no loss of L1 mass. The source
and target annular moduli (before the source radial cut) are

    H_source=L/(2*pi)=m/kappa,
    H_target=kappa,
    H_source*H_target=m.                               (S5)

Taking m=kappa^2 through integer squares makes both heights equal to
kappa and tend to infinity. For an inverse branch, differentiation
with respect to log(w) gives

    (1/z)*dz/d(log w)=1/(i*kappa),                      (S6)

which tends to zero. This supplies the shrinking inverse-branch
alternative in an exact local model despite comparable moduli and
perfect norm preservation.

The failure of global extension is explicit. Continuing Log(z) once
around the source core changes G by the nontrivial multiplicative
factor

    exp(-2*pi*kappa) != 1.                             (S7)

Therefore (S1) is not single-valued on the full source annulus and
cannot extend to an entire function. Likewise, its pushforward is not
the pushforward of a globally meromorphic source differential under
an entire covering representative. Equations (S1)-(S7) do not disprove
the still-unproved annular-efficiency claim for actual entire maps.
They show that a proof cannot rely only on its local phase identity,
comparable annulus heights, and almost-everywhere mass accounting.

For FIXED m, increasing the target height decreases the source height:
H_source=m/H_target. The coefficient of p in (S3) is negative relative
to that of q; this sign records the exchange of radial and angular
directions. It differs from the positive residue ratio of a genuine
finite annular power covering. Distinguishing these alternatives along
a forward pullback orbit may be useful, but no argument doing so for
all numbers of markings has been established here.

There is a stronger variant: the phase reversal is not a universal
way to exclude this kind of local model. Replace the radial slit by
a logarithmic spiral. Write c=a+i*b with b>0 and put

    z=exp(t+i*(theta+(a/b)*t)),
    0<t<L, 0<theta<2*pi,
    G(z)=exp(c*Log(z)),
    L=2*pi*m*b/|c|^2.                                  (S8)

Here Log is the branch on this spiral-slit domain. Its log image is a
parallelogram. Direct multiplication gives

 log G = -b*theta + i*(a*theta+(|c|^2/b)*t).

The target annulus has height b. Away from its corresponding spiral
cut, there are exactly m preimages. The source height is m*b/|c|^2,
and the unit source differential pushes forward to

    p=(|c|^2/c^2)*dw^2/(4*pi^2*b*w^2).                (S9)

Again both norms equal 1 and G^*p=m*q. Choose

    a=n^2, b=n, m=n^4+n^2, n positive integer.          (S10)

Both annular heights then equal n, the inverse scale is 1/|c|->0,
and the coefficient phase |c|^2/c^2 tends to POSITIVE 1. The source
slit winds n^2 times through the annulus. Its monodromy remains
exp(2*pi*i*c)=exp(-2*pi*n), so it still cannot extend across the slit.
This variant shows why adding only an asymptotically positive phase
condition to the local argument would not close the global gap.

For an explicit branch check, take a target logarithm
v=-b*theta+i*(a*theta+chi), with 0<theta,chi<2*pi. Then
u_j=(v+2*pi*i*j)/c, j=0,...,m-1, has
Re u_j=b*(chi+2*pi*j)/|c|^2 and
Im u_j-(a/b)*Re u_j=theta. These lie precisely in the source
parallelogram. No assumption about an entire extension enters this
calculation.

test_slit_annulus_model.py checks the inverse branches, coefficients,
norms, negative sign, and monodromy in logarithmic coordinates. It
avoids large or underflowing exponentials; its output is saved in
slit_annulus_model_results.json.
It also checks the spiral variant and its phase tending to positive 1.
