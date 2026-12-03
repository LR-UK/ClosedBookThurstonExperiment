General radial profiles give a Busemann sandwich
===============================================

This argument does NOT require unique ergodicity. It gives a global
comparison between two different functions; replacing them by the
same function would be unjustified in the remaining cases.

Keep the radial notation O,q,r(t),D=d(O,FO),d_* with
delta<=d_*<=D. Put Lambda=V(q), H=H(q), both of extremal length
one at O. Let J_m be the fixed-ray directional profile of F^m,
including J_0 for the identity map. The general lower bound from
the outward construction is

 J_m(lambda)>=exp(-2(m-2)*d_*)*i(Lambda,lambda)^2,  m>=1.        (S1)

Its derivation in uniquely_ergodic_radial_profile.md precedes the
unique-ergodicity step and uses no such assumption.

Define

 B_m(Z)=(1/2)*log sup_(lambda!=0) J_m(lambda)/Ext_Z(lambda).

Uniform convergence of the normalized extremal-length profiles
on a compact MF section and Kerckhoff's formula give

                B_m(Z)=lim_(t->infinity)[d(Z,F^m r(t))-t].       (S2)

The limits are finite: nonexpansion bounds d(O,F^m r(t)) above
by t+d(O,F^m O), and (S1) gives a positive lower profile.
For m=0 this is the ordinary Busemann function of the fixed ray;
in particular B_0(r(s))=-s and B_0(O)=0. Nonexpansion gives

 B_(m+1)(FZ)<=B_m(Z),
 B_m(F^m Z)<=B_0(Z).                                            (S3)

Let h(Z)=(1/2)*log Ext_Z(Lambda). By extremal-length duality,
(S1) implies B_m(Z)>=h(Z)-(m-2)*d_*. Consequently

 h(F^m Z)<=B_0(Z)+(m-2)*d_*,  m>=1.                             (S4)

In particular the GLOBAL one-step inequality is

                         h(FZ)<=B_0(Z)-d_*.                     (S5)

On the fixed ray, h(r(t))=B_0(r(t))=-t, so

                 Ext_(F r(t))(Lambda)<=exp(-2t-2d_*).          (S6)

This is an actual reciprocal-rate bound, stronger than merely
vanishing of the expanding normalized profile on Lambda.

Companion bounds uniform along this fixed ray
--------------------------------------------

Set a_t=Ext_(F r(t))(H(q_t)) and
b_t=Ext_(F r(t))(V(q_t)). The directional-energy formula gives
a_t=exp(-2t)*Ext_(F r(t))(H), decreasing to J_1(H), and
a_t<=a_0<=exp(2D). Equations (S1) and (S6), together with
a_t*b_t>=1, therefore give for every t>=0

 exp(2d_*)<=a_t<=exp(2D),
 exp(-2D)<=b_t<=exp(-2d_*),
                    1<=a_t*b_t<=exp(2(D-d_*)).                 (S7)

At bases whose displacement approaches delta, this companion
product approaches one uniformly along the selected rays, even
if their vertical foliations are not uniquely ergodic. The
horizontal and vertical source unit differentials are consequently
uniformly close by the already proved intersection calibration.

Why the global covector lemma cannot simply be reused
----------------------------------------------------

In general B_0 is not h. Although B_0>=h and equality holds on
r(t), an upper second-order bound for B_0-h that is uniform over
degenerating surfaces has not been established. The global
nonnegative function B_0-hF-d_* in (S5) therefore does not have
the two-sided energy Taylor estimate used in
global_extremal_gradient.md. Equation (S5) must not be iterated
as though it said hF<=h-d_*.

A disconnected product illustrates the problem. With two equally
weighted components and opposite stretches s,-s, the ray Busemann
function and the logarithmic extremal length of the combined
vertical foliation, at the balanced point, are

                 B_0(s)=|s|,
                 h(s)=(1/2)*log cosh(2s).

Both vanish at zero, but B_0(s)-h(s)=|s|-s^2+O(s^4). Thus a
uniform quadratic upper bound is false in this product model.
It is a diagnostic for the degenerating maximum, not an asserted
entire-map example or a connected-surface counterexample.

All profile and duality normalizations here are the previously
audited ones: Kar2.pdf physical p. 7, Section 3, has the half-log
Kerckhoff formula; Wal.pdf physical p. 6, Lemma 2.1, gives the
extremal-length duality. The new inequalities are independently
derived. No additional source theorem or unreadable equation is
used. This file does not resolve the remaining non-UE cases.

A support-set description of the maximum
----------------------------------------

The appearance of a maximum is not merely suggested by the product
example. Put X_t=F^m r(t) and let
K_t={kappa in MF union {0}: Ext_(X_t)(kappa)<=exp(-2t)}.
Since d(O,X_t)<=t+d(O,F^m O), these sets lie in a common compact
Ext_O ball. Take a Hausdorff limit K_m along a subsequence. Duality
and continuity of intersection give

 sqrt(J_m(lambda))=max_(kappa in K_m) i(kappa,lambda),
 B_m(Z)=(1/2)*log max_(kappa in K_m) Ext_Z(kappa).                (S8)

The first identity is the limit of the exact duality formula for
K_t. For the second, interchange the two suprema and apply duality
again. No linear structure on the whole MF space is assumed.
If J_m(nu)=0, every kappa in K_m has i(kappa,nu)=0. Additional
classification of these support sets in the non-UE null cone
would be needed for a closed finite-dimensional argument.
