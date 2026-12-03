Exact directional energy for a fixed Strebel direction
====================================================

This evaluates the variational limit of directional_energy_limit.md
when the FIXED target differential is completely periodic in its
vertical direction. It does not show that a no-fixed-point pullback
must select such a direction.

Let q on O have unit area and vertical cylinders C_j, j=1,...,s,
whose complement has area zero. Write their flat coordinates as

 C_j=(0,a_j) x (R/L_j Z),     q=dw^2, w=x+iy,
 m_j=a_j/L_j,                area(C_j)=a_j*L_j.

The circumference is L_j in the VERTICAL direction and the height
is a_j in the horizontal direction. Thus sum_j a_j L_j=1.
All target markings, hence all singular values of the entire
representative g:Y->O, lie outside the cylinder interiors. Every
connected component of g^{-1}(C_j) is therefore either a degree-d
annular cover or the universal strip cover. In the pulled-back flat
coordinate the former has width a_j and circumference d L_j; the
latter is (0,a_j) x R. Branching and the preimages of the critical
graph occupy area zero and are not assigned an energy term.

For a measured foliation lambda on the FINITE marked source, let
alpha_U be the core class of an annular component U, and let
ell_U=i(lambda,alpha_U), with ell_U=0 for peripheral or null curves.
Then

 J_(g,q)(lambda)=
   sum_j sum_{annular U over C_j} (m_j/d_U)*ell_U^2.    (S1)

Only essential annular components can have a nonzero term. There
are finitely many such components: for a single target cylinder,
their bounded inner disks are disjoint and nonnested, each contains
at least two source markings, and the earlier marked-disk bound
applies. Duplicate source classes over different target cylinders
are counted with their separate coefficients. Formula (S1) has no
contribution from universal covers or inessential annuli.

1. Lower bound from the closed fibers.

Use the no-1/2 energy convention of directional_energy_limit.md.
On each circle x=constant of a degree-d cover, an equivariant map
to the lambda tree traverses from a point to its alpha_U translate.
Its length is at least that element's translation length ell_U.
Cauchy-Schwarz on the interval of length d L_j gives

 integral_0^(d L_j) |du/dy|^2 dy >= ell_U^2/(d L_j).

Integrate over x in (0,a_j) and sum disjoint components. This gives
V_Q(u)>=the right side of (S1) for EVERY admissible finite-base-
energy map. No assumption about a minimizer is needed.

2. Optimal maps on individual annular components.

If ell_U>0, map the vertical coordinate at constant speed to the
translation axis of alpha_U in the completed tree, with period
translation ell_U. Make the map independent of x. Its vertical
energy is exactly a_j ell_U^2/(d L_j). If ell_U=0, choose a fixed
point of the peripheral or trivial element and use the constant
map. Peripheral elements of a measured-foliation tree action are
elliptic; passing to the completed tree accommodates its vertices.

To match a preexisting admissible map u_0, interpolate along tree
geodesics using a cutoff depending ONLY on x. Take this cutoff to
be one on [epsilon,a_j-epsilon] and zero near the cylinder ends.
For such interpolation the vertical energy density is bounded by
the corresponding convex combination of the endpoint vertical
energy densities. The u_0 term is restricted to boundary collars,
whose energy tends to zero with epsilon. The horizontal energy of
the interpolation is finite for every fixed epsilon. The closed
subannulus supporting its derivative is compact in the source:
finite coverings are proper over compact subannuli. Ordinary local
Sobolev integrability controls the squared distance of the maps
there. Thus the replacement remains an admissible finite-base-
energy map, with vertical energy at most the asserted term+o(1).

3. Zero infimum on a universal strip, with the gluing justified.

Lift u_0 to a single-valued tree map on U=(0,a) x R. It has finite
ordinary conformal energy on U. For T>0 take its sliding barycenter

 u_T(x,y)=bar{u_0(x,y+s): -T<=s<=T},

where the measure on s is normalized Lebesgue measure. A compact
interval of a locally regular representative has finite second
moment, so the barycenter in the complete tree exists uniquely.
The construction extends to Sobolev representatives by local
approximation. It commutes with tree isometries and hence with
the equivariance needed when all lifts of U are treated together.

The barycenter is 1-Lipschitz for transport measured with average
distance. To see the needed estimate, apply the squared-distance
variance inequality to the two barycenters, add the results, and
use the CAT(0) quadrilateral inequality

 d(x,b')^2+d(x',b)^2-d(x,b)^2-d(x',b')^2
                         <=2*d(x,x')*d(b,b').

After division this gives d(b,b')<=integral d(x,x') for any coupling
of the two input measures. In a tree the same quadrilateral
inequality follows immediately by decomposing the four connecting
arcs at their branch points. In particular, with
A(x,y)=|partial_y u_0(x,y)|, differentiation under a shifted coupling
gives the weak upper-gradient bound

 |partial_y u_T| <= k_T *_y A,
 k_T(y)=(1/(2T))*1_[-T,T](y).                         (S2)

Here A is in L2((0,a) x R). Convolution by k_T in the R variable
is an L2 contraction and converges strongly to ZERO as T->infinity.
For example, prove this first for bounded functions supported in
a finite rectangle: the convolution has height O(1/T), support of
length O(T), and squared L2 norm O(1/T). Density and contraction
give the assertion for all L2 functions. Therefore

                         V_Q(u_T)->0.                (S3)

The same shifted-coupling estimate in the x direction shows that
the horizontal energy of u_T is finite (indeed at most that of
u_0). Moreover the length bound along vertical intervals gives

 || d(u_T,u_0) ||_L2(U) <= T*||partial_y u_0||_L2(U). (S4)

This nonsharp bound suffices. It follows by the barycenter estimate,
Minkowski's inequality, and
||d(u_0(.,.+s),u_0)||_2<=|s|*||partial_y u_0||_2.

Now use a smooth horizontal cutoff chi_epsilon(x), zero near x=0,a
and one off their epsilon collars, and interpolate u_0 to u_T.
Because partial_y chi_epsilon=0, the vertical energy of the result
is bounded by the u_0 energy in those collars plus V_Q(u_T).
First make the former small by taking epsilon small, then make the
latter small by taking T large. Its horizontal energy remains
finite: the additional term is bounded by a constant times
||chi_epsilon'||_infinity^2 * ||d(u_T,u_0)||_2^2, which is finite
by (S4). The interpolated map equals u_0 on neighborhoods of both
horizontal strip boundaries, so it glues to u_0 on the rest of Y.
No compact support at the two infinite strip ends is required;
the resulting map has finite BASE conformal energy on the entire
finite marked source, which is precisely the admissibility class.

4. Passing from finitely many replacements to the whole cover.

Start with any admissible finite-energy u_0, available from the
Hubbard-Masur collapse map on Y. Its vertical energy is summable
over the countably many preimage cylinder components; their
complement has area zero. Select a FINITE collection carrying all
but eta of that energy, and include every essential annular
component. Replace u_0 on these components as in Sections 2-3,
with total gluing error below eta. Leave all other components
unchanged. The resulting globally admissible map has vertical
energy at most the right side of (S1)+2eta. Send eta to zero.
Together with the lower bound this proves (S1).

Combining with (D4) of directional_energy_limit.md gives

 lim_(t->infinity) exp(-2t) Ext_(F(r_q(t)))(lambda)
       =sum_j sum_U (m_j/d_U)*i(lambda,alpha_U)^2.      (S5)

This is an exact fixed-Strebel-direction formula, using the actual
closed lifts and their degrees. The equations were derived locally;
their flat-coordinate scale and energy normalization agree with
Ant.pdf physical pp. 5-6, Theorem 5.1 and the diagonal-flow paragraph,
and Wal.pdf physical p. 1, Theorem 1.1 in the identity-cover case.
Those source formulas were already visually inspected.

The general radial argument remains incomplete. Its limiting q
may have minimal components. Upper semicontinuity of J in q is
insufficient to bound its value by nearby Strebel values. Nor does
a one-step value >=1 alone force a cycle in a nonnegative matrix.
Formula (S5) must not be presented as a proof that every escaping
pullback has a multicurve obstruction.
