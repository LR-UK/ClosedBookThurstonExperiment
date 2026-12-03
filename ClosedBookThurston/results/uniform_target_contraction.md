This extends the analytic argument in analytic_derivation.md. It is
an independently derived auxiliary proposition, not a complete
proof of task.md. The conclusion concerns a compact target configuration;
it does not keep an unobstructed pullback orbit in such configurations.

Auxiliary proposition. Fix N and a compact set of configurations of finitely
many labeled finite target points, with infinity as an additional mark.
There is eta<1 such that, for every transcendental entire g whose singular
values lie in a configuration B from that compact set, and every nonzero
integrable meromorphic q on the sphere with at most N poles and with
g(pole(q) minus {infinity}) contained in B,

    ||g_*q||_1 <= eta ||q||_1.                           (T1)

No compactness of the source pole configuration is assumed. Constants
may depend on N and on the target compact set. The cardinality of B is
fixed. If the relevant space of differentials is zero-dimensional there
is no nonzero q to consider.

Suppose to the contrary that ||q_n||=1, p_n=(g_n)_*q_n, and ||p_n||->1.
Normalize the target affinely and pass to B_n->B, with all finite limits
distinct. As in analytic_derivation.md, p_n->p in L1, ||p||=1, and the
source phase defects delta_n satisfy

    integral |q_n| delta_n -> 0,
    (g_n)_*|q_n| -> |p| in total variation.               (T2)

The formulas and their proof are (A3)-(A4) of that file. Choose a target
compact V avoiding B and the zeros of p. Its complement can be made to
have arbitrarily small |p|-mass. Consequently, by (T2), source points
mapping outside V carry arbitrarily small q_n-mass for large n.

Apply HSS.pdf, physical p. 24, Theorem 5.2, with Definition 5.1 on physical
p. 22. These were checked against their PNGs. The theorem provides a
finite collection of disjoint source pieces recovering all mass, each
with a positive limiting mass alpha, and either an integrable or a thin
annular limit. It suffices to rule out each possible positive-mass piece.
Use V with complementary target mass less than alpha/10 for that piece.

1. Integrable source pieces.

After the affine rescaling supplied by the theorem, the restricted
piece q_n 1_{V_n} converges in L1 to a nonzero integrable meromorphic
quadratic differential Q. This also gives convergence of the FULL
rational differentials locally away from a finite limiting pole set,
after passing to a subsequence. Here is a justification that avoids
confusing measurable restrictions with meromorphic differentials.

The full differentials have L1 norm one and at most N poles. Pass to a
subsequence on which their poles converge on the sphere. Off that finite
limiting set, holomorphic mean-value estimates bound their coefficients
and derivatives on compact sets. Their limits define a meromorphic Q_0
with at most simple poles, by the local L1 bound and Fatou's lemma; its
total mass is at most one. On a small disk where Q is nonzero and the
pole limits are absent, the full coefficients converge uniformly to Q_0,
whereas the restricted coefficients converge in L1 to Q. The case
Q_0=0 is impossible. The indicators 1_{V_n} must then converge in L1
on a smaller disk to Q/Q_0. A limit in measure of indicators takes only
the values 0 and 1 almost everywhere. The quotient Q/Q_0 is holomorphic,
so it must be constantly 1 there. Analytic continuation gives Q_0=Q.

Take compact K inside K', both avoiding the limiting poles and zeros,
with Q-mass on K greater than, say, alpha/2. Removing the preimage of the
small target complement still leaves positive source mass. Apply the
maximal-defect selection of analytic_derivation.md on K'. It gives
z_n in K, w_n=g_n(z_n) in V, and small defect averages on every disk
centered at z_n and contained in K'. At least one actual source pole
stays in a bounded part of these coordinates: Theorem 5.2(b1) realizes
each finite pole of Q by actual poles, and a nonzero integrable rational
quadratic differential has finite poles. Koebe's quarter theorem thus
bounds the initial inverse derivative a_n=1/g_n'(z_n).

The inverse-branch continuation from analytic_derivation.md now applies
without change. A nonshrinking inverse scale gives a covering G:U->C
minus B with Q=c G^*p. Since Q has finite total mass, G has finite degree;
its domain is the plane minus finitely many points. Entire approximants
exclude finite poles, so G is a nonconstant polynomial. The singular
values of the approximants are all in the bounded sets B_n, contradicting
the finite invariant sheet set obtained by monodromy around B_n. A
shrinking inverse scale instead gives G^*p=C dz^2, excluded by the
finite-distance end at target infinity. Thus no integrable source piece
can have positive mass in this efficient sequence.

2. Selecting a point in an annular source piece.

Translate its center to zero. Write the annulus and model as

    A_n={r_n<|z|<R_n},       L_n=log(R_n/r_n)->infinity,
    m_n=c_n dz^2/z^2 on A_n,       c_n!=0,
    ||q_n 1_{V_n}-m_n||_1 -> 0,
    2*pi*|c_n| L_n -> alpha>0.                           (T3)

In the logarithmic cylinder t=log|z|, theta=arg(z) modulo 2*pi, the
model mass density is |c_n| dt dtheta. On A_n define

    E_n(z)=| z^2 q_n(z) 1_{V_n}(z)/c_n - 1 |.           (T4)

The integral of E_n against model mass tends to zero by (T3). Since
0<=delta_n<=2, the difference between model mass and restricted actual
mass also gives

    integral_{A_n} delta_n |m_n|
       <= integral_{V_n} delta_n |q_n|
             +2 ||q_n 1_{V_n}-m_n||_1 -> 0.             (T5)

Apply a centered maximal estimate on the flat logarithmic cylinder to
E_n+delta_n, extended by zero outside its finite strip. Its weak (1,1)
constant is uniform: small metric disks are Euclidean disks, and large
ones have area comparable to their radius, so the usual disjoint-disk
and fivefold-cover argument gives a fixed doubling constant. Choose a
threshold epsilon_n->0 so slowly that the model mass of the bad centers
also tends to zero. At a good center, the average of E_n+delta_n on
every centered cylinder disk is at most epsilon_n.

Choose H_n->infinity with H_n/L_n->0. Exclude logarithmic distances at
most H_n from both annulus boundaries and from every modulus of a finite
zero or pole of q_n relative to the center. There are uniformly finitely
many such moduli, counted with multiplicity: rational differentials with
at most N simple poles have at most N-4 zeros on the sphere. The deleted
model mass is O(N |c_n| H_n)=o(1). Poles or zeros at the annulus center
have logarithmic modulus minus infinity and need no finite deletion.

The actual source piece has limiting mass alpha, and its points mapping
outside V have mass less than alpha/5 for large n. By (T3), replacing
actual restricted mass with model mass changes any such estimate by
o(1). Thus there is a point z_n satisfying all of the following:

  - z_n lies in the source piece and g_n(z_n) lies in V;
  - z_n is a good maximal-estimate center;
  - its logarithmic radius is farther than H_n from all deleted scales.

The use of every centered disk, not just a disk of radius one, is
necessary when a later inverse-branch rescaling is much smaller than
|z_n|. A fixed disk in the logarithmic universal cover projects onto a
cylinder disk with bounded multiplicity, so the same estimates control
each fixed compact subset after translating its logarithmic center.

3. Recovering the actual annular differential locally.

Factor the rational coefficient of q_n into its zeros and poles. At the
scale z=z_n*zeta, each zero or pole has modulus relative to |z_n| tending
either to zero or to infinity, because of the exclusions above. Hence,
on compact subsets of C*,

    z_n^2 q_n(z_n*zeta)/c_n
        = K_n zeta^{j_n}(1+o(1)),                       (T6)

where j_n is an integer in a fixed finite range. This multiplicative
estimate follows term by term from the finite factorization, uniformly
on each such compact set. Pass to a subsequence with j_n=j constant.

The maximal bound for E_n on a fixed small logarithmic disk says that

    K_n exp((j+2)t) 1_{V_n}(z_n exp(t)) -> 1 in L1

on that disk. The portion outside V_n has area tending to zero, because
E_n equals 1 there. The factors exp((j+2)t) are bounded above and away
from zero on the disk. Therefore K_n can neither tend to zero nor become
unbounded. A subsequential limit K must satisfy
K exp((j+2)t)=1 almost everywhere, and thus identically. Hence j=-2 and
K=1. This proves convergence of the FULL rational differentials,

    z_n^2 q_n(z_n*zeta)/c_n -> 1/zeta^2
          locally uniformly on C*.                     (T7)

This is the missing upgrade from the L1 approximation of restricted
pieces. It uses both the bounded number of zeros and poles and the
choice of a good logarithmic scale. Also j=-2 means that there are at
least two more inner poles than inner zeros. In particular an actual
source pole has distance o(|z_n|) from the annulus center.

4. Inverse scales and the end contradiction.

Set w_n=g_n(z_n), and let a_n=1/g_n'(z_n). A fixed-radius target disk
around w_n avoids B_n. The inverse branch through z_n omits the inner
source pole just identified. Koebe's quarter theorem yields

    |a_n/z_n| <= C.                                     (T8)

Suppose first that a_n/z_n tends to a nonzero limit. Normalize inverse
branches by division by z_n, and continue them over compact subsets of
the universal cover of Y=C minus B. Koebe distortion along finitely many
overlapping target disks gives a nonconstant locally univalent limit H.
The omitted inner source pole tends to zero, so Hurwitz gives H(D)
contained in C*. The argument (A7) produces a covering G:U=H(D)->Y and
local convergence to it of the entire functions zeta->g_n(z_n*zeta).

The maximal defect bounds, (T7), and a subsequence of the phase of c_n
give

    G^*p=C d zeta^2/zeta^2,    C!=0.                    (T9)

Near target infinity write p=s^k u(s) ds^2, s=1/w, k>=-1,
u(0)!=0. A square-root primitive F(s) has finite limit and monodromy
of order at most two. Equation (T9) says that the source inclusion on
a lifted end is exp(a F+b). For a universal end it is periodic on the
half-plane universal cover and so fails to be injective. For a finite
end it tends to a nonzero finite source point and extends there;
univalence forces a simple local source coordinate, and G has a pole.
Either case is impossible, the latter by the argument principle on a
small circle and the entire approximants. This is the same end argument
as (A11)-(A12), with log(zeta) as the source flat coordinate.

If a_n/z_n tends to zero instead, normalize the source by z_n+a_n*zeta.
Formula (T7) gives a locally constant source differential after division
by c_n(a_n/z_n)^2. The maximal estimate controls disks of this smaller
radius as well: the logarithm is uniformly close to its affine
linearization on each such disk, and Jacobians are uniformly comparable.
Thus the rescaled phase defects tend to zero in local L1, and the
limiting covering obeys G^*p=C d zeta^2. This is excluded by the constant
source end argument already given in analytic_derivation.md.

The two cases exhaust (T8), ruling out a positive-mass annular piece.
Since Theorem 5.2 recovers total mass in finitely many positive pieces,
the supposed sequence cannot exist. This proves (T1).

5. Scope and remaining task.

For a Thurston pullback, the target B is the configuration at the INPUT
Teichmuller point, and the poles of q belong to its OUTPUT configuration.
Thus (T1) bounds the derivative
uniformly over points whose projections to moduli lie in a fixed compact
set. This also recovers convergence for an orbit with relatively compact
moduli projection, by contracting iterates of an initial connecting path.

It still does not prove that absence of obstructions bounds the moduli
projection of an orbit. When the TARGET differential degenerates into
the annular model dw^2/w^2, its primitive is logarithmic and the end
argument changes. In particular power maps preserve annular mass while
changing modulus by their degree. The unresolved implication remains:
an escaping pullback orbit must yield a finite invariant multicurve with
spectral radius at least one. The matrix estimates proved in
levy_reduction.md are available for that next step, but cannot replace
the missing control of degenerating configurations and changing curves.

6. Audit of the analytic steps.

The proof has been rechecked at the points where a compactness argument
could otherwise conceal an assumption. Its normal families come from
inverse branches that are injective on whole fixed target disks, with
Koebe estimates propagated along finitely many overlapping disks. Local
univalence by itself is not used as a normal-family criterion. The
limiting map covers the entire punctured target, because paths lift
through its universal cover and then through the limiting inverse map.

The selection estimate controls every disk centered at the chosen point,
including disks whose radii shrink with the inverse derivative. In a
thin piece the estimate is made in the logarithmic cylinder before
choosing that scale. The full rational differential is recovered from
the restricted L1 model by its finite factorization, not by an assumed
upgrade of L1 convergence. An actual omitted source pole supplies the
Koebe bound in both scale cases.

At a puncture a univalent inclusion extends meromorphically. The finite
covering case therefore compactifies to the sphere, giving a polynomial
limit. Boundedness of ALL singular values then contradicts the infinite
sheet count, by the invariant finite set of sheets inside a large
source circle. The flat-source cases instead use the integrable target
order k>=-1 at infinity. Its finite-monodromy primitive forces either
noninjectivity of a universal end or a finite source pole, the latter
excluded by the argument principle for entire approximants.

These checks support the auxiliary proposition under its stated
hypotheses. They do not allow k=-2 at target infinity, which is exactly
the annular target model still missing from the realization argument.
