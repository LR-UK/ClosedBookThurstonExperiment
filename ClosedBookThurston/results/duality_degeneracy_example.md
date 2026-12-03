Almost norming covectors can ignore a fat component
=================================================

This is an explicit finite-pole example of the duality gap in the
fixed-ray approach. It is not a sequence of derivatives of a constructed
Thurston pullback, and is not a counterexample to task.md.

Let F be the unit-L1 normalization of

                   dz^2/[(z-1)*(z-2)*(z-3)].

It has simple poles at 1,2,3,infinity and is regular at zero. Let T_n be
the unit-L1 normalization of the four-pole differential (C4) in
critical_thin_efficiency.md, centered at zero, with

             R_n=exp(-n),          r_n=exp(-2n).

Then ||F||=||T_n||=1, T_n has all mass tending to zero in position,
and that concentration is thin. Its poles are +/-r_n,+/-R_n.
Both differentials belong to the SAME cotangent space Q(A_n), where

       A_n={1,2,3,infinity,+/-r_n,+/-R_n}.

Define

 Z_n=||F+T_n||_1,      U_n=(F+T_n)/Z_n,
 mu_n=overline{U_n}/|U_n|.                             (D1)

The coefficient expression for mu_n denotes the usual Beltrami
differential; its values at the finite set of zeros are immaterial.
It is a unit Teichmuller tangent vector: its L-infinity norm is one
and its pairing with the unit cotangent U_n is exactly one.

Since F has arbitrarily small mass in a sufficiently small disk about
zero, and T_n has arbitrarily small mass outside that disk, the triangle
inequality and reverse triangle inequality on the two regions give

                         Z_n->2.                     (D2)

Thus U_n has an integrable FAT limit F/2 away from the collapsed
cluster, with fat mass 1/2, and a thin component of mass 1/2 at zero.

Nevertheless T_n, which has no fat mass, is almost a norming covector
for the direction mu_n:

                     Re integral mu_n*T_n ->1.        (D3)

For a direct proof, put s=F(z), t=T_n(z), and mu=overline{s+t}/|s+t|.
Pointwise, apart from zeros of s+t,

 0<=|t|-Re(mu*t)<=2*|s|,
 0<=|t|-Re(mu*t)<=2*|t|.                               (D4)

For the first upper bound, write Re(mu*t)=|s+t|-Re(mu*s)
and use |s+t|>=|t|-|s|. The second follows from |mu|=1.
Integrate the first bound on a small disk about zero and the second
on its complement. First choose the disk so its F mass is small,
and then let n grow so the complementary T_n mass is small. This
proves (D3).

All eight possible poles in A_n are simple, and both covectors are
integrable rational differentials. Thus the example lies within the
finite-dimensional cotangent spaces used for marked spheres; the
problem is their DEGENERATION, not an infinite number of poles.

It follows that almost equality in the tangent-cotangent norm pairing
does not uniformly identify the component masses of the norming
covector with those of the quadratic differential defining the
Teichmuller direction. In particular, applying fat_component_budget.md
to efficient derivative covectors does not by itself imply that a
geodesic-defining differential has only thin mass. This example does
not assert that the U_n arise on a single fixed Teichmuller ray.
