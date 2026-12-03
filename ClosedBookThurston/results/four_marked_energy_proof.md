An independent energy argument for four sphere markings
=====================================================

Scope and status. This argument closes the four-marked-point reduction
in four_marked_points_reduction.md, using the compact-configuration
contraction lemma proved in analytic_derivation.md. It does not prove
the assertion of task.md for an arbitrary number of markings. In this
file there are exactly three finite postsingular points; infinity is
the fourth marking. The annular-efficiency conjecture (F4) is not used.

The new input is a directional estimate for ONE fixed topological map
and ONE fixed target curve, obtained by constructing closed real
one-forms. Its constants need not be uniform as the curve varies.

1. Torus coordinates and an elementary boundary inequality.

The connected double cover of a sphere branched over its four marked
points is a torus E. Fix a symplectic homology basis (a,b). With a
compatible complex orientation, its marked uniformization is

    E = C/(Z + tau Z),   tau=u+iv,   v>0,                 (E1)

where a is represented by the segment [0,1]. These periods identify the
Teichmuller space of the four-marked sphere with the upper half-plane.
For the correspondence and its Teichmuller isometry see BMW.pdf,
physical p. 24, the final three paragraphs of section 6's introductory
discussion. Torus uniformization and its translation charts are stated
in FMarg.pdf, physical p. 330 (printed p. 313), section 11.3.2. Both page
images were inspected. The correspondence is holomorphic: the branched
cover varies holomorphically with the four markings, and so do the
normalized periods. Equivalently, the complex orientation of this
one-dimensional Teichmuller isometry can be chosen consistently.

If alpha is any real closed one-form with period 1 on a, its conformally
invariant Dirichlet energy satisfies

    energy(alpha) >= v.                                (E2)

Here energy means integral |alpha|^2 dA, with no factor 1/2. To prove
(E2), write z=s+t*tau on the unit square. If the b-period is c, the
mean coefficients of alpha are (1,c): closedness makes the integrals
along all parallel cycles equal. The flat metric matrix is

    [[1,u],[u,u*u+v*v]],  area density v.

The integral of this positive quadratic form in the coefficients is
at least its value on their mean. Hence

    energy(alpha) >= ((c-u)^2+v^2)/v >= v.              (E3)

The globally defined form dx on C/(Z+tau Z) has a-period 1 and energy
exactly v. These statements hold also for weakly closed L2 forms, by
the same calculation or by approximation.

Let F:H->H be holomorphic, and let z_n=F^n(z_0) tend to infinity in the
Riemann sphere. Suppose also that

    B_n=|z_n|^2/Im(z_n) -> infinity.                    (E4)

Then

    Im F(z) >= Im z   for every z in H.                (E5)

For completeness, this special boundary inequality needs neither a
Julia-Caratheodory derivative theorem nor a quoted boundary extension.
Schwarz's lemma after half-plane automorphisms gives Schwarz-Pick in
the form

 |F(z)-conj(z_{n+1})|^2/(Im F(z)*Im z_{n+1})
       <= |z-conj(z_n)|^2/(Im z*Im z_n).

Since B_n tends to infinity, B_{n+1}>=B_n for infinitely many n. Along
those indices, rearranging the inequality and using z_n,z_{n+1}->infinity
gives

 Im F(z)/Im z >= (B_{n+1}/B_n)*(1+o(1)) >= 1+o(1).

This proves (E5). In particular (E4) holds if Im z_n->infinity, since
B_n>=Im z_n. The direction of this inequality is essential below.

2. A fixed cylinder-stretching family.

Fix an essential target curve gamma. Cut a smooth annular neighborhood
of it out of one marked conformal sphere, and regard the remaining
two components as fixed bordered caps, each containing two markings.
Their analytic boundary parametrizations are fixed. Insert between
them a flat cylinder

    A_H=(R/Z) x (0,H),   modulus(A_H)=H,                (E6)

with the fixed boundary parametrizations and fixed twist, for H>=H0>0.
Fixed collars on the cap sides give conformal charts across the seams.
This defines a family Y_H of marked spheres, all with the same
topological marking. Equivalently it is a cylinder-stretching family
with the cap complex structures held fixed.

Pull this complex structure back by the fixed topologically entire map
f. For each finite H it is a bounded quasiconformal deformation of the
base source structure. The assumed parabolic conformal type is
therefore preserved: the source compactifies by its single point at
infinity to a conformal sphere X_H. Its marked structure represents
sigma_f(Y_H).

There are no marked values or singular values in A_H or in its narrow
boundary collars. Every component of f^{-1}(A_H) is an unbranched
connected cover of A_H. It is either a finite cylinder

    (R/dZ) x (0,H),   degree d, modulus H/d,

or an infinite strip R x (0,H). This follows directly from the
subgroups of pi_1(A_H)=Z. The lifted cap structures and lifted boundary
collars do not change with H.

Let E_H be the double cover of X_H branched over its four markings.
The cylinders and strips contain no branch points. On E_H a cylinder
may lift to two cylinders of the same circumference or one cylinder
of twice that circumference; a strip lifts to two strips. All these
components are locally finite away from the point over source infinity.
Indeed a compact subset of the source plane meets only finitely many
components of the preimage of a fixed closed annulus avoiding singular
values: the holomorphic map is locally a homeomorphism there, and
finitely many such coordinate neighborhoods cover that compact set.
The same assertion holds after the finite branched cover.

3. The energy construction, including the infinite strips.

Fix a real cohomology class on E_{H0}. It has a smooth closed
representative alpha_0 that vanishes near the point over infinity.
To see this, start with any smooth closed representative. In a disk
around that point it is d phi. Subtract d(chi phi), where chi equals 1
on a smaller disk and has support in the first disk. Its periods are
unchanged and its support is now a compact subset away from infinity.

Transfer alpha_0 to E_H by stretching the vertical coordinate of each
lifted cylinder or strip by H/H0 and fixing the caps. Only finitely many
lifted cylinders and strips meet its support. The cap energy and all
boundary tangential data are independent of H. Piecewise smooth forms
and potentials suffice; continuity of a potential across a seam makes
its differential weakly exact and introduces no boundary delta term.

On a finite cylinder of circumference L let p be alpha_0's core
period. Replace the transferred form on the cylinder by

    (p/L) dx.

The difference is closed with period zero, hence equals d Phi there.
Its boundary primitives can be chosen independent of H, since the
vertical stretching commutes with pulling back the difference form.
Extend those boundary values into the fixed adjacent cap collars and
cut them off to zero at the other side of each collar. Subtract this
globally defined exact form. The cylinder contribution is exactly

    p^2 H/L.                                          (E7)

The energy introduced in the two fixed collars is bounded independently
of H. Cylinders with zero period contribute only this bounded cost.

Here is the corresponding construction on an infinite strip, with its
end behavior made explicit. The original form has compact support in
the x direction, uniformly over 0<=y<=H0. Write

    m = integral_{R x {y}} alpha_0.

This is independent of y: differentiate under the integral, use
closedness, and use the vanishing of the normal coefficient at both
horizontal ends. Choose a fixed compactly supported smooth function
rho with integral 1, and put rho_M(x)=rho(x/M)/M. Replace the form on
the stretched strip by

    m rho_M(x) dx.

The difference has a compactly supported primitive

    Phi_M(x,y)=integral_{-infinity}^x
                  (alpha_x(s,y)-m rho_M(s)) ds.        (E8)

Closedness gives partial_y Phi_M=alpha_y. Its limit at +infinity is
zero because both horizontal integrals equal m; its limit at -infinity
is zero by definition. Thus this operation is an exact change with a
primitive supported in a finite x interval, not an unverified change
of a period at infinity.

Extend Phi_M from the two boundaries into their fixed cap collars and
cut it off there, just as for a finite cylinder. For M greater than the
original support width, the boundary primitives are bounded uniformly
in M and H; their support has length O(M). Their tangential derivative
has bounded L2 norm. A fixed collar cutoff consequently costs O(M) in
energy. The energy on the strip itself is exactly

    m^2 H ||rho||_2^2/M.                              (E9)

The finitely many collar extensions have disjoint interiors: they lie
over disjoint target boundary collars, in separate covering sheets.
They need not be connected through new paths in the caps. Exact
extensions preserve every period even if the strip separates marked
points. For every finite M and H all modified supports stay away from
infinity, so the forms extend by zero near that point on the compact
torus. This justifies using them in (E2).

Choose M=max(M0,sqrt(H)) in each of the finitely many active strips.
Adding the cap, cylinder, and strip contributions gives a closed form
alpha_H in the original cohomology class with

 energy(alpha_H)
    <= H * sum_{finite lifted cylinders} p_C^2/L_C
          + C sqrt(H) + C.                           (E10)

The constant may depend on f, gamma, the fixed caps, and alpha_0, but
not on H. Terms from finite cylinders with zero period are zero in
the sum. No assertion about an infinite-area quadratic differential
has entered this construction.

4. Apply the construction to a stable curve on a four-marked sphere.

Suppose gamma is stable under essential closed pullback. By the
no-poles disk argument in levy_reduction.md there is at most one
essential closed lift; if it exists it is isotopic to gamma. Denote
its degree by d.

Choose a in (E1) to be either oriented lift of gamma, and take alpha_0
with a-period 1. A closed cylinder whose core is peripheral on the
four-marked sphere has null-homologous core on the double cover. This
can be checked by counting enclosed branch points: zero or four give
two separating boundaries, while one or three give a connected cover
with one separating boundary. Such cylinders have p_C=0. For an
essential core there are two enclosed branch points on each side;
the cylinder lifts to two cylinders with primitive homology classes
a and -a. Their periods have absolute value 1.

Consequently, if the essential lift exists, the sum in (E10) is 2/d.
If no essential lift exists, it is zero. With v_source(H) the imaginary
part of the normalized torus period of X_H, (E2) gives

 v_source(H) <= 2H/d + C sqrt(H)+C,                    (E11)

or v_source(H)<=C sqrt(H)+C if there is no essential lift. The coefficient
2 is required: the target essential annulus and its essential closed
source lift each have TWO annular lifts on the double cover.

On the target torus, the form dx in its normalized flat coordinate has
energy v_target(H) and a-period 1. Its restriction to either lift of
A_H has energy at least H: integrate the squared tangential coefficient
over a circle of circumference 1, apply Cauchy-Schwarz using period 1,
and integrate over the height H. The two cylinders are disjoint. Hence

    v_target(H) >= 2H.                                (E12)

5. Finish the four-marked case.

Suppose sigma_f has no fixed point. The compact-configuration lemma and
the recurrence argument in analytic_derivation.md, section 6, imply
that its orbit eventually leaves every compact moduli set.
four_marked_points_reduction.md then gives a single stable curve gamma
with hyperbolic length tending to zero along that orbit.

Choose the homology basis (a,b) with a a lift of gamma. A collar of
gamma has modulus tending to infinity; by the same argument as (E12),
the torus periods z_n of the orbit satisfy Im z_n->infinity. The
holomorphic pullback is represented by F:H->H in these coordinates.
The elementary argument (E4)-(E5) therefore gives

    v_source(H)=Im F(tau(Y_H)) >= Im tau(Y_H)
                  =v_target(H) >= 2H.                 (E13)

If gamma has no essential closed lift, (E13) contradicts the
O(sqrt(H)) upper bound. If its lift has degree d>=2, (E11) and (E13)
contradict one another after dividing by H and letting H tend to
infinity. It follows that d=1. Thus gamma is a Levy fixed curve and a
one-curve Thurston obstruction, with matrix [1].

By contraposition, when there are exactly three finite postsingular
points, absence of obstructions implies that sigma_f has a fixed
point. The fixed-point/realization equivalence in derivation.md gives
the required entire realization. Its degree is infinite because it
is topologically equivalent to f. The necessary direction was already
proved for any finite marked set. Cases with at most three total
sphere markings have zero-dimensional Teichmuller space and were
handled there as well.

The proof above is a new independently derived special case, not a
statement quoted from BMW.pdf, FMarg.pdf, or any finite-degree theorem.
It depends on the already written analytic compact-configuration lemma.
The only boundary-dynamics inequality needed here was proved explicitly.

6. Remaining limitation.

For more than four sphere markings, escape from compact moduli does
not by the short-curve argument alone supply a single curve whose
length tends to zero for all late iterates. Nor is there one torus
period identifying the full Teichmuller space with H. The constant in
(E10) is allowed to change with the fixed curve and fixed caps; it
therefore does not prove the uniform orbit estimate (U) in
sublinear_modulus_reduction.md. Those are actual missing steps, not
assumptions discharged by this four-marked proof.
