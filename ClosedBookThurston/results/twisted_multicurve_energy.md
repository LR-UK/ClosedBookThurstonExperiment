The energy estimate with arbitrary twists
========================================

This extends fixed_multicurve_energy.md. It controls a torus period
quantity that includes twisting, rather than just the annular height.
It still concerns one FIXED stable multicurve and complementary
marked structures in a compact set. No estimate uniform over changing
curve classes is claimed.

Use the notation of that file. The target cylinders have circumference
1 and heights H_j>=H0. Allow an integer Dehn twist k_j along each
gamma_j; bounded fractional twists may be absorbed into the compact
family of boundary parametrizations. Write

    T_j=H_j+k_j^2/H_j,   T=max_j T_j,   h=min_j H_j.      (T1)

For each gamma_i use the four branch markings B_i selected by the
dual-tree construction. Fix a symplectic basis (a_i,b_i) on their
branched double cover, with a_i a lift of gamma_i. For any marked
structure X let tau_i(X)=u_i(X)+i*v_i(X), v_i>0, be the normalized
torus period, and define

    B_i(X)=|tau_i(X)|^2/Im tau_i(X)
          =v_i(X)+u_i(X)^2/v_i(X).                      (T2)

The symbol B_i(X) in (T2) is a real number, whereas B_i without an
argument denotes the four-element branch marking set. This distinction
is kept explicit below.

For a real closed one-form having periods 1 on a_i and 0 on b_i,
the computation (E3) of four_marked_energy_proof.md gives

    B_i(X) <= energy(alpha).                           (T3)

1. The sheared-cylinder calculation.

Use the old horizontal coordinate x and the stretched vertical
coordinate y, 0<y<H_j. A flat complex coordinate after the twist is

    w=x+(k_j/H_j)*y+i*y.

The top boundary has shifted by k_j circumferences in the target.
On a finite lifted cylinder of circumference L and core period p,
the comparison form that keeps the OLD periods is

    (p/L) dx
       =(p/L)*(d Re w-(k_j/H_j)*d Im w).

Its energy is exactly

    (p^2/L)*(H_j+k_j^2/H_j)=(p^2/L)*T_j.               (T4)

The minus sign in the vertical coefficient is necessary to preserve
the original periods. Replacing this form by (p/L)*d Re w would
silently change transverse periods and would incur unaccounted
boundary costs.

The difference from the transported original closed form still has
a primitive whose boundary values, in the OLD cap coordinates, are
independent of H_j and k_j. Extend that primitive into the fixed
cap collars. At the top seam the new annular coordinate differs from
the old cap coordinate by the translation k_j; this does not change
the cap energy of the boundary primitive. Thus the finite-cylinder
collar cost remains bounded independently of the twist.

On a universal strip use m*rho_M(x) dx, again in the old coordinate.
In the new complex coordinate this form has the same negative shear
term as in (T4). Its strip energy is

    m^2 ||rho||_2^2 * T_j/M.                            (T5)

The compact primitive and its two collar extensions are exactly the
ones constructed in four_marked_energy_proof.md, in old coordinates.
They have energy O(M), independent of k_j. In particular one must
translate the upper support along with the upper cap coordinate;
holding it fixed in the new coordinate would give the wrong periods.
Choosing M=max(M0,sqrt(T)) on each active strip yields total strip
and collar error O(sqrt(T))+O(1).

2. The source period bound.

Choose the compactly supported initial form on the source double
cover with a_i-period 1 AND b_i-period 0. Exact changes preserve both.
Stability and the choice of four markings again make every finite
cylinder period zero except on closed lifts isotopic to gamma_i.
A degree-d such lift gives two cylinders, each of circumference d,
so (T4) makes their combined contribution 2T_j/d. Therefore

    B_i(X_{H,k}) <= 2 sum_j M_ij T_j + C_i sqrt(T)+C_i. (T6)

The constants are uniform when the marked complementary structures
and their boundary parametrizations vary in a compact set. To see
this, choose a compact set of base structures at H_j=H0, k_j=0.
Their pullbacks form a compact Teichmuller set. Fixed topological
closed forms with common compact support have uniformly bounded
energies under these bounded quasiconformal deformations. The
active covering components, collars, and boundary primitives can
then be chosen uniformly. No such compactness is asserted when the
complementary MARKINGS themselves diverge.

3. The target quantity and its error terms.

For zero twists, the target comparison form with periods (1,0) gives

    2H_i <= v_i(Y_{H,0}),
    v_i(Y_{H,0})+u_i(Y_{H,0})^2/v_i(Y_{H,0}) <= 2H_i+C.

Thus v_i(Y_{H,0})=2H_i+O(1) and u_i(Y_{H,0})=O(sqrt(H_i)), uniformly
in all the other cylinder heights. After forgetting the other
markings, twists about gamma_j, j!=i, are peripheral and act trivially
on this torus's periods. With a consistent twist orientation, a
twist about gamma_i gives

    tau_i(Y_{H,k})=tau_i(Y_{H,0})+2k_i.                 (T7)

The factor 2 comes from the two annular lifts of gamma_i. Reversing
the convention for k_i changes its sign and none of the estimates.

Substitution into (T2) gives the useful UNIFORM error bound

    |B_i(Y_{H,k})-2T_i|
             <= C*(1+sqrt(T_i)+T_i/H_i).               (T8)

Indeed the cross term is O(|k_i|/sqrt(H_i))=O(sqrt(T_i)); changing
the denominator from 2H_i to 2H_i+O(1) costs O(k_i^2/H_i^2), which
is O(T_i/H_i). All remaining terms are O(1). This last error term
must be retained; O(sqrt(T_i)) alone is not valid for arbitrary twists.

For H_i>=H0 the positive quantities max_i B_i(Y_{H,k}) and T are
comparable with fixed constants. Combining (T6) and (T8) therefore
yields, with B(X) the vector of the real quantities (T2),

 B(X_{H,k}) <= M B(Y_{H,k})
        + C*(1+sqrt(||B(Y_{H,k})||_infinity)
                +||B(Y_{H,k})||_infinity/h) * 1.       (T9)

In particular the error is o(||B(Y_{H,k})||_infinity) whenever h->infinity,
uniformly over arbitrary twists. This does not assert the height-only
estimate (U) along an unrestricted orbit.

4. A consequence for an orbit with fixed pinching curves.

Suppose an orbit can, for all late n, be represented in ONE family
of this kind: the stable multicurve Gamma is fixed, all its heights
H_{i,n} tend to infinity, and the complementary marked structures
remain in a compact set. No bound on the twists is assumed.
Then Gamma must contain an obstruction.

For if rho(M)<1, let w=(I-M)^{-1}*1. It has all entries at least 1,
and M*w=w-1<=q*w for some q<1. Use the weighted norm
b_n=max_i B_i(tau_n)/w_i. Inequality (T9), h_n->infinity, and b_n->infinity
(since B_i>=v_i>=2H_{i,n}) imply

    b_{n+1} <= (q+epsilon_n)*b_n,  epsilon_n->0.

For all sufficiently large n this strictly contracts b_n by one
fixed factor less than 1. It contradicts b_n->infinity. Thus rho(M)>=1,
which is the desired obstruction on this fixed multicurve.

This eliminates unbounded twisting as a separate problem in a fixed
pinching family. The general task still requires control when the
short curve classes change or the marked complementary structures
escape. Neither is supplied by (T9).

5. Stability need not be assumed for that orbit consequence.

Suppose a late orbit has a representation with a fixed multicurve
Gamma, H_{i,n}->infinity for every i, compact complementary marked
structures, and arbitrary twists. Then Gamma is automatically stable.

Indeed, fix an essential degree-d closed lift delta of gamma_j.
The covering and inclusion inequalities give

    length_{tau_{n+1}}(delta)
       <= d*length_{tau_n}(gamma_j) -> 0.              (T10)

If delta intersects a member of Gamma, the collar inequality
contradicts (T10), because all members of Gamma also have lengths
tending to zero. If delta is disjoint from Gamma but is not isotopic
to a member, it lies as an essential curve in a complementary
component and is not parallel to its boundary. Choose a fixed curve
eta in that component with i(delta,eta)>0, and a compact annular
neighborhood of eta. Compactness of the complementary marked
structures gives a uniform positive lower bound m0 for that annulus's
modulus; arbitrary twists at external cuffs do not affect it. Put a
flat circumference-one metric on this annulus and zero metric outside.
Every delta representative crosses the annulus at least i(delta,eta)
times, so the length-squared/area definition of extremal length gives

    Ext_{tau_{n+1}}(delta) >= i(delta,eta)^2 * m0 > 0.

But (T10) and the short-geodesic collar estimate give an annulus about
delta whose modulus tends to infinity, hence Ext(delta)->0. This is a
contradiction. Thus delta belongs to Gamma. This argument uses neither
an extension of the entire map to a noded surface nor an unproved
uniform convergence statement about the infinitely many preimages.

Thus the conclusion of section 4 applies whenever a fixed multicurve
pinches and the complementary marked structures stay compact; its
stability follows from the orbit itself. This does not prove that an
arbitrary escaping orbit admits such a representation.
