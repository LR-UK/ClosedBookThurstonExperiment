A global extremal-length inequality controls every step's covector
=================================================================

This is an independent quantitative refinement for the uniquely
ergodic radial case. It does not prove marked fat-component matching
or the full realization theorem.

1. A uniform second-order bound for one fixed measured foliation.

Fix a nonzero measured foliation Lambda and let
h(X)=(1/2)*log Ext_X(Lambda). At X let q_X be the unit differential
with V(q_X)=Lambda/sqrt(Ext_X(Lambda)). Deform X by Beltrami
coefficient tanh(t)*nu, where |nu|=1 almost everywhere, and denote
the resulting surface by X_t. Put A=Re integral q_X*nu, so |A|<=1.

Transport the two collapse maps for V(q_X), H(q_X) under this
quasiconformal deformation. Their candidate energies are
cosh(2t)-A*sinh(2t) and cosh(2t)+A*sinh(2t), respectively.
They bound the corresponding extremal lengths above. Their
intersection number is one, so the second upper bound also gives
the reciprocal lower bound for the first extremal length. Hence

 -1/2*log(cosh(2t)+A*sinh(2t))
       <=h(X_t)-h(X)
       <=1/2*log(cosh(2t)-A*sinh(2t)).                            (G1)

The formulas require no extremality of this deformation. The
collapse-map energy identity and the real-Jacobian normalization
are the ones already used in radial_base_energy_balance.md.

For either sign, f(t)=(1/2)*log(cosh(2t)+A*sinh(2t)) is half
the log moment-generating function of a random variable taking
values +/-1, with mean A, at parameter 2t. Direct differentiation
gives 0<=f''(t)<=2 and f'(0)=A. Thus

                     |h(X_t)-h(X)+t*A|<=t^2.                    (G2)

This is uniform over the surface, the foliation, and A. At A=1,
(G1) is exactly h(X_t)-h(X)=-t; at A=-1 it is +t. These endpoint
cases check the signs and the half-log normalization.

2. Apply the bound to the pullback and to the target.

Suppose a fixed Lambda satisfies the GLOBAL inequality

                            h(FX)<=h(X)-kappa                    (G3)

for all X. Let phi(X)=h(X)-h(FX)-kappa>=0. Let g:FX->X be the
entire representative at X, and put p=g_*q_(FX), where both unit
differentials are defined by the SAME vertical foliation Lambda.

The deformation of FX induced by X_t has Beltrami coefficient
tanh(t)*g^*nu. Its modulus is tanh(t), and it represents F(X_t),
including after forgetting unmarked preimages. Therefore (G2)
applies to h(F(X_t)) with linear coefficient
Re integral p*nu. Combining the two inequalities gives

 phi(X_t)<=phi(X)+t*Re integral (p-q_X)*nu+2*t^2.                 (G4)

If p!=q_X choose nu=-conj(p-q_X)/|p-q_X|. This is an admissible
Teichmuller direction determined by the nonzero integrable
holomorphic differential -(p-q_X). Writing B=||p-q_X||_1 and using
phi(X_t)>=0 yields

                         0<=phi(X)-t*B+2*t^2.

Take t=B/4. The result is the uniform estimate

                         ||g_*q_(FX)-q_X||_1<=sqrt(8*phi(X)).    (G5)

If p=q_X the conclusion is immediate. No Ekeland perturbation,
uniform convexity of cotangent spaces, or unproved control of the
derivative of the Hubbard-Masur map is needed. The GLOBAL lower
bound phi>=0 is essential; a small directional derivative or
phase pairing alone would not give (G5).

There is also a sharper, nonasymptotic version. For the same nu let
A=Re integral q_X*nu and C=Re integral p*nu; then A-C=B. Applying
(G1) at the two surfaces, with c=cosh(2t), s=sinh(2t), gives

 0<=phi(X_t)<=phi(X)+(1/2)*log[(c-A*s)*(c+C*s)].

Write A=B/2+m and C=-B/2+m. The product equals
(c-(B/2)*s)^2-m^2*s^2, and is at most (c-(B/2)*s)^2.
For B<2 choose tanh(2t)=B/2; the minimum of the latter square
is 1-B^2/4. Consequently

                 B<=2*sqrt(1-exp(-2*phi(X))).                  (G5a)

If B=2 the same upper bound tends to zero as t tends to infinity,
contradicting finite phi(X), so that case is impossible. Inequality
1-exp(-2*phi)<=2*phi recovers (G5). This argument checks the signs
directly against the two candidate-energy formulas, without using
a second derivative of extremal length.

3. Every fixed step of the uniquely ergodic radial ray.

Under the hypotheses of uniquely_ergodic_radial_profile.md, take
Lambda=V(q) and kappa=delta. Its global estimate (U6) is (G3),
and its companion rates (U8) imply, for every fixed j,

                h(F^j r(t))=-t-j*delta+o(1).

Consequently phi(F^j r(t))->0. Let q_(j,t) be the UNIT differential
at F^j r(t) with vertical foliation
Lambda/sqrt(Ext_(F^j r(t))(Lambda)). In particular q_(0,t)=q_t,
the defining unit differential of the original target ray. Formula
(G5) gives, for every fixed j,

              ||(g_(j+1,t))_*q_(j+1,t)-q_(j,t)||_1->0.          (G6)

Here g_(j+1,t) represents one pullback step from F^(j+1)r(t) to
F^j r(t). Starting with q_(m,t) and pushing it successively down,
the L1 contraction of each pushforward and a finite telescoping
sum show that every resulting exact intermediate covector is
L1-close to the corresponding q_(j,t). Thus the efficient iterate
window can be chosen with a single prescribed vertical foliation
at ALL levels, up to the displayed normalizations.

The horizontal-companion source differential at each level is
also L1-close to q_(j,t), by almost equality of the companion
product and the intersection calibration. The bounded-displacement
hypothesis needed to identify marked short curves in the previous
fat-window argument has not thereby been established. The partial
pole-configuration result retains marked points and a nonzero fat
coefficient, but not the full pole/mass/component matching. That
geometric gap remains, as do radial limits without unique ergodicity.

Subsequent advance: leaf_pair_area.md and marked_fat_embedding.md
supply the marked injection needed for this application without
a bound on the full displacement. The resulting exclusion of an
arational uniquely ergodic radial limit is recorded in
uniquely_ergodic_radial_exclusion.md. The general cases remain open.
