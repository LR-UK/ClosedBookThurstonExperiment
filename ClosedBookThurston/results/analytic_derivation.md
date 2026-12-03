This file develops a further analytic route. It is an independently derived
argument, not a theorem quoted from a supplied paper. Its scope is compact
marked configurations; it does not settle the degenerating configurations
needed for the full sufficiency assertion in task.md. The inverse-branch
compactness argument proves the auxiliary uniform contraction lemma
below. Its extension to arbitrary source configurations is proved in
uniform_target_contraction.md. The analytic steps have been rechecked;
the unresolved step is escape of the TARGET configurations.

All page numbers below are physical, one-based PDF pages. HSS.pdf, physical
p. 8, section 3.2, identifies the cotangent norm with the integral of |q|.
On physical p. 9, equation (3), the pushforward coefficient is the sum of
q(z)/(g'(z))^2 over preimages. The same page explicitly notes that the
covering-based construction applies beyond exponentials. These formulas,
including the squared derivative in the denominator and the direction of
the cotangent map, were checked against the PNGs. The arguments below use
this general covering formula, not an exponential-family hypothesis.

The univalent-function estimates used below are also in the supplied
Beliaev-Conformal.pdf: physical p. 39, Theorem 3.2.5 (Koebe quarter
theorem); physical p. 41, Theorem 3.2.9 (derivative distortion); physical
p. 42, Theorem 3.2.11 (growth). Those statements were checked visually.
For a normalized univalent map on the unit disk they give, for 0<=r<1,

    (1-r)/(1+r)^3 <= |h'(z)| <= (1+r)/(1-r)^3,
    |h(z)| <= r/(1-r)^2,       r=|z|.

Translation and scaling give the estimates on other disks. Only these
statements are used, not the equality-case prose in the neighboring proof.

Local boundedness implies normality by Beliaev-Conformal.pdf, physical
p. 9, Theorem 2.2.5. The covering inputs are Hat.pdf, physical p. 70,
Propositions 1.32-1.33 (sheet count and lifting), and physical p. 76,
Theorem 1.38 (classification by subgroups). These statements were also
inspected visually. For a punctured disk its fundamental group is Z,
so the connected covers are its finite-degree covers and its universal
cover. The monodromy action of a connected covering is transitive, as
seen directly by projecting a path between two points in a fiber.

Let A_n,B_n be finite sets of finite points, each of fixed cardinality, with
distinct labeled limits A,B in the plane. Infinity is an additional marking
in each sphere. Assume each set has at least two finite points. Let g_n be
transcendental entire functions satisfying

    S(g_n) subset B_n,       g_n(A_n) subset B_n.                 (A1)

Put Q(A_n)=Q(S^2,A_n union {infinity}). Its members have at most simple
poles at the markings and no other poles. Normalize q_n in Q(A_n) by
||q_n||_1=1 and put p_n=(g_n)_*q_n. Then p_n belongs to Q(B_n) and
||p_n||_1<=1. This follows by the covering formula and the area formula
outside the singular values; finite mass extends the differential across
each omitted target marking with at most a simple pole.

The compact-configuration lemma is that the norms ||p_n||_1
cannot tend to 1 under these hypotheses. Equivalently, for compact sets of
source and target configurations, there is a uniform contraction
factor below 1, even when the entire functions vary. Here is the argument.

1. Compactness of the differentials and the cancellation defect.

Pass to a subsequence. Compactness of the configurations gives

    q_n -> q,       p_n -> p in L1,
    ||q||_1=||p||_1=1,                                      (A2)

if ||p_n||_1 tends to 1. To justify this finite-dimensional compactness
without allowing mass to escape: coefficients of the rational
differentials are bounded by their L1 norm on small circles separated from
the limiting poles. Their simple-pole residues are then bounded. Mass in
a radius-epsilon disk about such a pole is O(epsilon), uniformly, and the
mass outside a radius-R disk is O(1/R), uniformly, because the coefficient
is O(z^-3) at infinity. Coefficient convergence therefore implies L1
convergence. The limiting poles may disappear, but cannot gain order.

Away from the discrete sets where a denominator vanishes, set

    delta_n(z) = 1 - Re( q_n(z) conjugate[p_n(g_n(z)) g_n'(z)^2]
                       /(|q_n(z)| |p_n(g_n(z))| |g_n'(z)|^2)). (A3)

This is a real number in [0,2]. Give it any value in that interval on
the exceptional discrete sets. If

    s_n(w)=sum_{g_n(z)=w} |q_n(z)|/|g_n'(z)|^2,

then change of variables and the definition of p_n give exactly

    integral |q_n| delta_n = 1-||p_n||_1 -> 0,
    s_n >= |p_n|,
    ||s_n-|p_n|||_1 = 1-||p_n||_1 -> 0.                    (A4)

In particular the pushforward probability measures (g_n)_*|q_n| converge
in total variation to |p|. The defect is expressed on the source in (A3)
so that it can also be examined on small source disks; mere weak
convergence of target measures would not suffice for that step.

Choose compact sets K contained in the interior of K', away from the
poles and zeros of q, and V away from B and the zeros of p, such that
|q|(K)>9/10 and |p|(V)>9/10. On K', the coefficients |q_n| are uniformly
bounded above and away from zero, so integral_{K'} delta_n -> 0.

There are sets E_n of area tending to zero such that, for z outside E_n,
the average of delta_n on EVERY disk centered at z and contained in K'
is at most epsilon_n, where epsilon_n -> 0. One elementary justification
is the weak (1,1) disk-maximal estimate applied to delta_n times the
indicator of K': select disjoint disks with average exceeding epsilon_n
and cover their centers by fivefold enlarged disks. The enlarged total
area is at most 25 integral_{K'}delta_n / epsilon_n. Take epsilon_n to be
the square root of that integral (and handle an identically zero integral
by taking E_n empty).

By (A4), K intersect g_n^{-1}(V) has q_n-mass bounded away from zero.
Removing E_n still leaves positive mass. Choose

    z_n in K intersect g_n^{-1}(V) minus E_n,
    w_n=g_n(z_n),     a_n=1/g_n'(z_n).                     (A5)

After a subsequence, z_n->z_0 in K and w_n->w_0 in V. The derivative is
nonzero because V avoids all singular values for large n. There is a
fixed target disk about w_0, containing w_n, on which the inverse branch
through z_n exists and is injective. It omits A_n. Koebe's quarter theorem
therefore bounds |a_n| above: otherwise its image would contain one of
the bounded omitted points. Pass to a further subsequence with either
a_n->a!=0 or a_n->0. All disks of any fixed multiple of |a_n| about z_n
lie in K' eventually in the latter case, and their average defects are
at most epsilon_n.

2. Continuation and limits of inverse branches.

Let pi:D->Y=C minus B be a universal cover with pi(0)=w_0. For any closed
disk D_r compactly contained in D, pi(D_r) avoids B_n for large n. Lifting
pi to the covering

    g_n:C minus g_n^{-1}(B_n) -> C minus B_n

therefore gives a holomorphic lift h_n on D_r. Specify its value by first
continuing the chosen branch from w_n to w_0 inside the fixed target disk.
The lifts for nested D_r agree. Thus h_n is defined on disks exhausting D.

If a_n->a!=0, the Koebe continuation argument in the next paragraph,
applied without shrinking the source coordinates, gives local boundedness
of h_n and hence normality. Its initial derivative has a nonzero limit.
Thus h_n->h locally, with h nonconstant and locally univalent. The limit
omits A by Hurwitz, and is finite because the convergence is in ordinary
complex coordinates. No omitted-values normal-family theorem is needed.

If a_n->0, instead consider

    H_n=(h_n-z_n)/a_n.                                    (A6)

These are locally normal on the whole disk D as well. Here is the point
that needs particular care: normality is not inferred just from local
univalence. On a target disk disjoint from B_n the continued inverse
branch is injective on that whole disk. Koebe distortion bounds its values
and derivatives on a smaller concentric disk relative to its value and
derivative at a point in that disk. Starting with the chosen branch,
whose normalized value and derivative are bounded and nondegenerate,
continue along a fixed path in Y using finitely many overlapping such
disks. The distortion bounds propagate finite bounds, and a nonzero
derivative bound, to the end of the path. A finite collection of these
chains covers any fixed compact subset of D. This proves normality of
H_n on compact subsets. Its limit H is nonconstant and locally univalent;
in the normalization using target coordinates, the initial inverse
derivative is 1. This uses avoidance of ALL singular values along each
fixed compact path, which follows from the convergence of B_n.

In either case write H for the nonconstant limiting lift, F_n for g_n
in the first case and for z -> g_n(z_n+a_n z) in the second case. Put
U=H(D). The limiting relation defines a holomorphic map G:U->Y by

    G composed with H = pi.                               (A7)

Here is why this is well-defined. If H(u)=H(v), local univalence permits
choosing v_n->v with H_n(v_n)=H_n(u), where H_n denotes the corresponding
unscaled or scaled lifts. Therefore pi(v_n)=pi(u) and pi(v)=pi(u).
The same inverse-function argument shows F_n->G locally uniformly on U.
Also G is a covering of Y: every target path lifts first by pi and then
by H; local injectivity of G gives uniqueness and continuation. It is
surjective because pi is surjective. Thus a limit partial function is not
being assumed, without proof, to cover the whole punctured target.

3. A nonshrinking inverse branch gives a finite-degree polynomial limit.

Suppose a_n->a!=0. On U, local convergence and (A4) show that the
nonnegative phase defect for q and G^*p is zero. The meromorphic ratio
q/G^*p takes positive real values wherever defined, and hence is a
positive real constant c. Thus

    q=c G^*p on U.                                       (A8)

The covering degree d of G:U->Y must be finite, since

    integral_U |q| = c d integral_Y |p| <= 1.              (A9)

A finite covering of the finitely punctured sphere compactifies by
filling finitely many punctures. The inclusion U->C is univalent and
extends meromorphically over each added puncture: an isolated essential
singularity would contradict univalence by Casorati-Weierstrass and
openness. The extended inclusion has degree one, since a generic value
in U has exactly one preimage. Consequently U is the plane minus a finite
set. G extends to a rational function there.

No finite puncture can be a pole of G. On a sufficiently small circle
around such a pole, G has negative winding about zero. Local convergence
F_n=g_n->G on that circle would give the same negative winding for an
entire function, contradicting the argument principle. Thus G is a
nonconstant polynomial, and convergence extends across the finitely many
removable holes by the maximum principle.

This polynomial limit contradicts (A1). The following elementary
monodromy observation gives the contradiction without assuming any
compactness theorem for families of entire functions. Choose a target
disk D_T containing every B_n for large n. Choose a large source circle
|z|=R on which |G|>T+1 and containing all zeros of G-b for b in D_T.
For large n, |g_n|>T on this circle and there are d=deg(G) preimages of
a regular b in D_T inside it. Every lift of a loop in D_T minus B_n
starting at one of those preimages stays inside the circle. Hence these
d sheets form a finite invariant subset under all monodromy generators
of C minus B_n. The covering C minus g_n^{-1}(B_n) is connected, so its
monodromy is transitive. It follows that all sheets belong to that finite
subset, contrary to g_n having infinite degree.

4. Shrinking inverse branches give a forbidden finite-distance end.

Suppose a_n->0. For every fixed radius L, the average of delta_n over
the source disk of radius L|a_n| centered at z_n is at most epsilon_n.
In the rescaled coordinate of (A6), these defects tend to zero in L1 on
each fixed disk. The coefficient of q_n, after division by
|q_n(z_n)a_n^2|, tends on each such disk to a constant of modulus one,
after taking a subsequence of its phase. Local convergence F_n->G on U
therefore gives

    G^*p = C dz^2 on U,     C a nonzero complex constant.  (A10)

This is the phase-rigidity consequence of the source defect estimate;
it is stronger than weak convergence of pushed measures.

Consider a sufficiently small punctured neighborhood of infinity in Y.
Writing zeta=1/w, integrability of p gives

    p = zeta^k u(zeta) d zeta^2,  k>=-1,  u(0)!=0.        (A11)

A primitive of sqrt(p) on its local double cover has a finite limit at
zeta=0 and finite monodromy of order at most two. There is no logarithmic
term: its leading exponent is (k+2)/2>0. Take a component W of its
preimage under G. Since G is a covering over this punctured disk, W is
either a finite-degree punctured-disk cover or a universal cover.

If W is a universal cover, parametrize it by a half-plane with
zeta=exp(t). Equation (A10) says that its inclusion into the source plane
is an affine function of the primitive of sqrt(p). That primitive is
unchanged when t is replaced by t+4*pi*i. The inclusion would not be
injective, a contradiction.

If W has degree e, take its punctured-disk coordinate u with zeta=u^e.
Equation (A10) gives an inclusion into the source plane of the form

    z(u)=z_*+b u^(e(k+2)/2)(1+O(u^e)),  b!=0.             (A12)

Single-valuedness and univalence force the exponent to be 1. In
particular z_* is finite, the inclusion extends conformally there, and
G has a pole of order e at z_*. This again contradicts local convergence
of the entire functions F_n on a small circle about that pole. Thus
the shrinking case is impossible too.

The two cases exhaust (A5), completing the compact-configuration
argument. Its core uses elementary covering theory, Koebe distortion,
Montel compactness, the area formula, and the argument principle. These
are standard complex-analysis inputs from prior knowledge, not material
retrieved from an external source. The maximal-estimate selection and
the inverse-branch continuation have been spelled out because omitting
either would leave a serious gap.

5. Consequence and limitation for the task.

Applied to a pullback orbit whose images in moduli space stay in a compact
set, the lemma supplies a uniform cotangent contraction on bounded
Teichmuller neighborhoods of the orbit: both endpoints of each pullback
step remain in compact moduli sets. Apply it to iterates of an initial
path joining tau_0 to sigma(tau_0). Nonexpansion keeps these paths in
bounded neighborhoods of the orbit, so their lengths decrease
geometrically. Completeness then supplies a fixed point. This is the
intended way to rule out escape consisting only of changing markings
over compact moduli configurations.

This DOES NOT yet show that an unobstructed orbit stays in compact
moduli. HSS.pdf, physical p. 6, section 3, explicitly explains the failure
of the classical finite-puncture argument in infinite degree: removing
infinitely many unmarked preimages can create very large annuli without
a uniform estimate from the old annuli. That passage was inspected
visually. The spectral gap in levy_reduction.md does not repair this
analytic estimate by itself.

The next problem is degeneration of the marked configurations. In a thin
annulus the limiting differential can be dz^2/z^2. At infinity it has
order -2, excluded by (A11). Its square-root primitive is log(z), which
has nonzero additive monodromy. Consequently the end contradiction in
step 4 does not apply to that thin model. Power maps can preserve its
mass exactly while changing annulus modulus by an integer factor. A
proof of the full theorem must control these thin cases, the associated
curve classes, and the direction in which moduli change along a forward
pullback orbit. No claim that this last step has been established is
made here.

6. A recurrent compact moduli set implies a fixed point.

The compact-configuration lemma has a stronger consequence than the
bounded-orbit statement in step 5. The following deduction uses that
lemma, with no additional analytic estimate.

Let tau_n=sigma^n(tau_0), and let c_0 be a geodesic from tau_0 to tau_1,
of length L_0. Set c_n=sigma^n(c_0), with length L_n<=L_0. If the moduli
images of tau_n meet a compact set K infinitely often, the corresponding
c_n lie within Teichmuller distance L_0 of lifts of K. Their images under
sigma lie within distance 2L_0 of those lifts. Fixed-radius neighborhoods
of K in the quotient Teichmuller metric are compact: lift a finite cover
of K to finitely many compact subsets of Teichmuller space and use the
properness of its closed bounded balls. The compact-configuration lemma
therefore gives a common q<1 contracting the lengths of c_n at every
such return. Since other steps are nonexpanding, L_n tends to zero.

Take a returning tau_n and the closed ball B(tau_n,1). Any geodesic
between two points of this ball stays within distance 3 of its center.
At these points the input moduli lie in the fixed 3-neighborhood of K,
and the output moduli lie in its (3+L_0)-neighborhood. The lemma supplies
a uniform q_0<1 for their derivatives, independent of the return time.
For a sufficiently late return, L_n<1-q_0. Then for x in the ball,

    d(sigma(x),tau_n) <= q_0 d(x,tau_n)+L_n < 1.

The same derivative estimate along the geodesic between any two points
of the ball makes sigma a contraction there with factor q_0. The ball
is complete and forward invariant, so Banach's theorem gives a fixed
point. Thus absence of a fixed point forces the moduli projection of
every orbit eventually
outside EVERY compact set, not just outside some fixed compact set.

This strengthens the reduction to degenerating configurations. It still
does not identify the degenerating curves as a Thurston obstruction.
