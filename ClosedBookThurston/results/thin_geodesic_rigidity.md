A Teichmuller ray whose area is asymptotically cylindrical is Strebel
==================================================================

This is an independently derived auxiliary lemma about ONE FIXED
Teichmuller geodesic ray. The unresolved bridge from a pullback orbit
to such a ray is stated at the end. No assertion is made that every
escaping pullback orbit has this property.

1. Flat-surface statement.

Work first on a compact translation surface of area one. This includes
the orienting double cover of any nonzero integrable meromorphic
quadratic differential on a marked sphere, after rescaling area.
Simple poles become regular points on the double cover. All other
cone angles are at least 2*pi, so the flat metric has nonpositive
curvature away from the harmless cone singularities.

Let X_t be obtained by applying diag(exp(t),exp(-t)) to the flat charts.
Thus VERTICAL is the contracted direction. For M>1, let A_M(t) be
the area of the union of maximal flat cylinders on X_t whose modulus
(height divided by circumference) is at least M.

On a flat torus with no singularities, a rational direction is regarded
as one full-area cylinder, up to its choice of a measure-zero cutting
core. Its circumference, area, and modulus do not depend on that cut.

Claim. For any fixed M>1,

 A_M(t)->1 as t->infinity
       if and only if the vertical cylinders cover full area.   (G1)

The latter is the completely periodic, or Strebel, vertical foliation.

2. Two elementary facts about flat cylinders.

If two cylinder core classes have intersection number k>0, and the
cylinder heights and circumferences are h_1,l_1 and h_2,l_2, then

 l_1>=k*h_2,    l_2>=k*h_1,
 hence             mod(C_1)*mod(C_2)<=1/k^2.           (G2)

Indeed a core crossing the other cylinder must traverse its full
height on each crossing. Flat geodesic cores are in minimal position:
an empty geodesic bigon is impossible in a nonpositively curved flat
surface. Thus these are the topological intersection numbers.

Moreover, distinct maximal flat cylinders with disjoint core classes
have disjoint interiors. If two interiors overlap transversely, one
can translate their cores within their cylinders to pass through an
overlap point; these geodesics then intersect and are already in
minimal position. If they overlap in the same direction, maximality
merges them into the same cylinder. Distinct isotopic parallel cores
also bound a flat annulus: Gauss-Bonnet excludes any negative cone
curvature in the intervening annulus. They therefore belong to one
maximal cylinder.

It follows from (G2) that cylinders with modulus >=M>1 are pairwise
disjoint and have a topological bound J on their number. On a closed
surface of genus g>=2, J=3g-3 suffices; on a torus J=1 suffices.
The orienting double cover under consideration has genus at least one.

Every flat cylinder at any time is the affine image of a fixed
cylinder on X_0. Its area a>0 is independent of time. If its core
holonomy on X_0 is (x,y), its circumference squared and modulus are

 l_t^2=exp(2t)*x^2+exp(-2t)*y^2,
 mod_t=a/l_t^2.                                       (G3)

In genus at least two, maximality is preserved by the affine deformation
because the boundary saddle connections and their singular endpoints
are preserved. On a torus the same statement follows directly from
the flat lattice and the full-area-cylinder convention above.
In particular a nonvertical cylinder has modulus tending to zero;
a vertical cylinder has modulus tending to infinity.

3. Proof of the claim.

There are finitely many maximal vertical cylinders. Let their total
area be 1-beta. If beta=0, (G3) makes all of them have modulus >=M
for all sufficiently large t, and A_M(t)=1. This proves one direction.

Suppose instead that beta>0 and A_M(t)->1. For large t, all vertical
cylinders are among the long cylinders. By (G2), every additional long
cylinder is disjoint from them. For arbitrarily large t_n, the union
of these additional cylinders has area at least beta/2. There are at
most J such cylinders, so choose one C_n with area

                         a_n>=beta/(2J).

It is not vertical. By (G3), after time t_n its modulus eventually
drops below one. Choose a later T_n with mod(C_n at T_n)=1; then
T_n>=t_n->infinity. At time T_n, (G2) forbids any cylinder of modulus
>=M>1 from intersecting the core class of C_n. A cylinder of the same
class would be C_n itself and would have modulus one, so is also
excluded. By the disjoint-interior fact, none of the long cylinders
covers any positive-area part of C_n. Consequently

                  A_M(T_n)<=1-beta/(2J),

contradicting A_M(t)->1. Thus beta=0, proving (G1).

For a quadratic differential with simple poles, apply this argument on
its orienting double cover. Every flat cylinder lifts to isometric
cylinders; extending those to maximal cylinders upstairs can only
increase their area and modulus. Thus full-area long-cylinder mass
downstairs implies the same property upstairs. A full-area periodic
foliation upstairs descends to a full-area periodic foliation downstairs.
Thus the implication needed here also holds for integrable quadratic
differentials on a marked sphere.

4. A conditional connection to nonexpanding dynamics.

Here is a separate elementary metric observation, with an IMPORTANT
extra hypothesis. Let F be nonexpanding, r a unit-speed geodesic ray,
and h a 1-Lipschitz function satisfying

 h(r(t))=-t,            h(F(x))<=h(x)-delta FOR ALL x.   (G4)

For every fixed integer k>=1,

 length(F^k r|_[0,T])>=T+h(F^k(r(0)))+k*delta.

The upper bound on that length is T. If F and the ray are differentiable
in a Finsler setting, it follows that

 integral_0^infinity [1-||D(F^k)_{r(t)} r'(t)||] dt
     <=-h(F^k(r(0)))-k*delta < infinity.               (G5)

The lower length bound follows by applying the Lipschitz property of h
to the two image endpoints and then (G4) at r(T). No assertion that
(G4) automatically holds for the present pullback is being made.
The earlier audit of Kar2.pdf, physical pp. 8-9, already records that
one cannot import a strengthened pointwise horofunction inequality
without its stated hypotheses.

5. What remains missing.

The fat-component budget concerns efficient iterate windows at points
with BOUNDED DISPLACEMENT. It does not apply automatically at every
point on an arbitrary geodesic ray. Neither a bounded-distance shadow
of a pullback orbit by a ray nor the pointwise inequality (G4) has
been obtained in the general case here.

The technical upgrade from HSS's restricted L1 thin models to ACTUAL
flat cylinders has now been supplied in thin_models_to_cylinders.md.
It uses finite rational factorization, discards bad exponents and
coefficients with the L1 error, and constructs periodic natural
coordinates on the remaining whole annular bands. It does not assert
that every large conformal annulus is a flat cylinder for q.

There remains a separate duality issue. An efficiently transported
norming covector need not carry the same component masses as the
quadratic differential defining a geodesic ray. Near a product
degeneration it can concentrate on one thin component and ignore
fat area in the ray differential. Almost norm equality alone has
not been shown to give a uniform identification of the two.

Accordingly (G1) is a new fixed-geodesic rigidity lemma, not an
identification of the boundary of every pullback orbit with a
multicurve. The original no-obstruction realization problem remains
unresolved.
