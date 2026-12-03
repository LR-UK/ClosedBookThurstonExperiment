Subharmonic phase rigidity and the unresolved logarithmic limit
=============================================================

This is an independent elementary lemma. It rules out a specific
kind of global logarithmic limit in a proposed fat-to-thin transfer.
It does NOT prove that such a limit can be extracted from an
efficient pushforward sequence, and does not settle task.md.

1. The rigidity assertion.

Let Q be a nonzero meromorphic quadratic differential on the
sphere, integrable at infinity. Its behavior at its finite poles
is immaterial for this lemma. Let B contain its finite zeros and
poles. Suppose that u is a subharmonic function on C, not identically
minus infinity, and u belongs to W^(1,1)_loc(C minus B). Assume
that in every Q-natural coordinate zeta=x+i*y off B,

                         partial_y u=0              (S1)

in distributions. Equivalently, du is a real multiple of
Re sqrt(Q) almost everywhere; no choice of a global square root
is needed. Then u is constant.

The same assertion holds after multiplying Q by any fixed unit
complex number. Thus it is the specified line direction, not an
arbitrary choice of the word horizontal, that matters.

2. Proof near infinity, with the pole threshold checked.

Write w=1/z and Q=A(w)dw^2. Integrability at infinity means
ord_0 A=m>=-1. On at most a double cover w=t^2, the pullback of Q
has a holomorphic square root at t=0. In the double-cover case its
coefficient has order 2m+2>=0, and its square root has order m+1.
Its primitive therefore has a zero of order m+2>=1. If a double
cover is unnecessary, the primitive instead has order m/2+1.

In either case, after an analytic change of coordinate, a natural
primitive near the lifted puncture has the form

                           zeta=v^k,  k>=1.          (S2)

Restrict to the inverse image of |zeta|<rho. It is a finite branched
cover of a disk, with the branching point omitted. Pulling u back
through these holomorphic maps preserves subharmonicity away from
the omitted point and preserves (S1).

For almost every fixed x, (S1) makes u constant along each lifted
vertical interval. If 0<|zeta|<rho/4 and x is nonzero, extend the
vertical interval to x+i*rho/2. This path stays in |zeta|<rho and
avoids zero. Every endpoint lies in the inverse image of a compact
segment away from zero. There are finitely many sheets, so u has
one finite upper bound M on a neighborhood of all these endpoints.
The absolute-continuity-on-lines property of W^(1,1) functions
then bounds u by M almost everywhere near the omitted point.
The exceptional line x=0 has two-dimensional measure zero.
The submean inequality upgrades the essential bound to a pointwise
upper bound for the subharmonic representative.

Thus u is bounded above near infinity. It is also bounded above
on every compact subset of C, by subharmonicity. A subharmonic
function on C bounded above is constant. For completeness, Jensen's
formula shows that any positive Riesz mass in a fixed disk would
force its circular means to grow by at least a positive constant
times log R. Its Riesz measure is therefore zero. The function is
harmonic and bounded above, and the harmonic Liouville theorem
finishes the argument. This proves the assertion.

In particular, the omitted point cannot support an unbounded
positive end in (S1): a finite-order zero or a simple pole of Q at
infinity has nearby vertical arcs reaching the finite boundary
transversals used above. No boundary value at infinity was assumed.

3. Why integrability at infinity is essential.

For Q=dz^2/z^2, which has a DOUBLE pole at infinity, take

                         u(z)=max(0,log|z|).

This is a nonconstant subharmonic function on C, with u=0 on the
unit disk. In the natural coordinate zeta=log z it depends only on
x=Re zeta, so it satisfies (S1) off the finite pole. Its Dirichlet
energy on 1<|z|<R is 2*pi*log R, and is infinite on the plane.
The coefficient order m=-2 fails precisely the inequality m>=-1
used in Section 2. This is a sharp boundary-of-scope example, not
an entire-map counterexample to task.md.

4. A conditional consequence for logarithmic potentials.

Let g_n be entire, a_n complex, c_n positive, and b_n real. The
functions

                u_n=c_n*log|g_n-a_n|-b_n             (S3)

are subharmonic (with the usual minus-infinity values at zeros).
Suppose they converge in L1_loc(C) to a subharmonic u, not
identically minus infinity, and suppose that in every Q-natural
flow box off B their vertical distributional derivatives tend to
zero. Distributional differentiation of the L1 limit gives (S1),
so the preceding lemma forces u to be constant.

Consequently a proposed proof cannot simultaneously extract a
NONCONSTANT global logarithmic limit (S3), preserve its vertical
direction everywhere off the finite singular set, and have Q
integrable at infinity. At least one of these properties must fail.
For the limit assertion one can dispense with the W^(1,1) hypothesis:
in a natural flow box, partial_y u=0 distributionally implies that
u is a function of x alone. Subharmonicity makes that one-variable
function convex, hence locally absolutely continuous wherever it
is finite. This supplies the regularity used in Section 2.

5. What is missing in the current realization argument.

Norm efficiency gives a weighted phase comparison between a source
differential and g_n^*p_n. It does NOT by itself supply L1 compactness
of (S3), a nonconstant limit, or control of derivatives on the whole
source plane. Target thin pieces can have different coefficient
phases, and a logarithm relative to one target center need not have
the required direction on the preimages of all other pieces.
Merely normalizing the value or derivative at one point does not
establish any of these missing global assertions. Nor does a lower
bound on an oscillation at moving points establish a nonconstant
L1 limit. No such extraction is asserted here.

This leaves the fat-to-thin question open in this work. The lemma
identifies a concrete global compactness statement which would
exclude that mechanism if it could be proved, rather than using
phase alignment as an unproved substitute for compactness.

polynomial_phase_warning.md now gives an explicit existence
construction showing why the phase estimate alone cannot supply
the extraction. Polynomial logarithmic derivatives approximate a
measurable square root of Q in measure on the entire plane, yet
every globally convergent positive normalization of their harmonic
logarithmic potentials has constant limit. The additional fixed
postsingular and pushforward hypotheses are not satisfied by that
construction, so they remain available for a stronger argument.

6. Relation to the supplied exponential argument.

HSS.pdf, physical pp. 30-31, Section 6, Proposition 6.1, proves
preservation of an integrable limit model for exp-efficient
sequences. Its large-scale case on p. 31 explicitly uses
exp(2z)=(exp z)^2, with Q(z)=z^2, to compare pushforward norms.
Proposition 6.2 on p. 31 treats annular models, with their own
shrinking-radius conclusion. The authors state on p. 30 that these
are the places requiring the precise exponential function and
requiring generalization for a more general theorem. The current
subharmonic lemma is independently proved and is not attributed
to those propositions or claimed to extend them.
