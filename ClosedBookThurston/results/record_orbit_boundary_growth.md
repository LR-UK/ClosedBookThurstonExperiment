Record orbits force a noncontracting boundary-face eigenvalue
============================================================

Final status: this argument has been audited and incorporated as
Lemma 5 of transcendental_thurston_proof.md. It closes the remaining
eigenvalue gap. It uses the previously derived exact
directional profiles, Busemann face operator, and its extension
to proper faces. It does not require displacement infimum zero.

1. A forward-invariant function from record predecessors.

Let F be the pullback on finite-dimensional Teichmuller space,
assume it has no fixed point, choose O, and write x_n=F^n(O),
a_n=d(O,x_n). The orbit is unbounded: a bounded orbit has a
convergent subsequence by properness; strict distance decrease
then forces its limiting step size to be zero and gives a
fixed point. Choose record indices n_i with

              a_(n_i)>=a_j for all 0<=j<=n_i,
                            a_(n_i)->infinity.

For each fixed k>=0, nonexpansion gives

 d(x_(n_i-k),x_(n_i))<=a_k,
       -a_k<=a_(n_i-k)-a_(n_i)<=0.                            (R1)

Pass to one diagonal subsequence so that, for every fixed k,
the initial unit differentials from O to x_(n_i-k), the
normalized horofunctions, and the displayed offsets converge.
Define

 h_k(Z)=lim_i [d(Z,x_(n_i-k))-a_(n_i)]
       =eta_k(Z)+c_k,
 eta_k(O)=0,  -a_k<=c_k<=0,  c_0=0.                           (R2)

All eta_k are horofunctions. For fixed k and all sufficiently
large i,
d(FZ,x_(n_i-k))<=d(Z,x_(n_i-k-1)). Therefore

                         h_k(FZ)<=h_(k+1)(Z).                 (R3)

Set h(Z)=sup_(k>=0) h_k(Z). It is finite and 1-Lipschitz:
h_0(Z)>=-d(O,Z), while every h_k(Z)<=d(O,Z) because c_k<=0.
Also h(O)=0. Taking the SUPREMUM, not the infimum, in (R3)
gives

                              h(FZ)<=h(Z).                    (R4)

No assertion that an individual eta_k is F-invariant is made.
The nonpositive offsets supplied by record times are essential.

2. One finite compatible family controls h.

Let q_k be the limit initial differential in (R2), and put
Lambda_k=V(q_k), normalized by Ext_O(Lambda_k)=1. For two
points Y,Z at distances R,S from O, with their corresponding
unit initial vertical foliations Lambda_Y,Lambda_Z, duality
and extremal-length distortion give

 i(Lambda_Y,Lambda_Z)
                   <=exp(d(Y,Z)-R-S).                        (R5)

For the two fixed shifts k,l, the point distance is bounded by
a_(|k-l|), while R,S tend to infinity. Hence

                         i(Lambda_k,Lambda_l)=0               (R6)

for all k,l. Their indecomposable components belong to one
FINITE compatible family G_1,...,G_s. One way to see finiteness
without assuming an infinite union is already a foliation is
to form a rapidly convergent positive sum of the compatible
measured laminations Lambda_k. Compactness of a normalized
MF section gives a nonzero measured-lamination limit containing
each summand as an absolutely continuous submeasure. Its finite
indecomposable decomposition then contains the components of
every Lambda_k. The finite decomposition is the convention in
Wal.pdf physical p. 1; MF/ML identification was audited in
DLR.pdf physical p. 9.

The geodesic segments to x_(n_i-k) converge on compact intervals
to r_(q_k). Since eta_k(r_(q_k)(t))=-t, 1-Lipschitzness gives

                         eta_k(Z)<=b_(q_k)(Z),                (R7)

where b_(q_k) is the ray Busemann function normalized at O.
There is also the lower bound

                    eta_k(Z)>=(1/2)log Ext_Z(Lambda_k).        (R8)

For (R8), normalize the extremal-length profiles of the points
by exp(-2R). Their uniform subsequential limit E_k^2 has norm
sup E_k^2/Ext_O=1. Since Ext_Y(Lambda_Y)=exp(-2R), the
intersection inequality gives E_k(lambda)^2>=i(Lambda_k,lambda)^2.
Kerckhoff's formula and duality give (R8).

Choose any strictly positive coefficient profile
L=sum_j w_j i(G_j,.)^2 and its normalized Busemann function b.
There exist finite constants C_+,C_- such that, globally,

                           b-C_-<=h<=b+C_+.                   (R9)

For the upper bound, all b_(q_k) have coefficients on this same
finite family. Those coefficients are uniformly bounded: their
profiles are <=Ext_O, and one fixed test foliation with positive
intersection with G_j bounds its coefficient. Thus their
profiles are uniformly dominated by a constant times L; (R7)
and c_k<=0 give h<=b+C_+.

For the lower bound, choose, for each G_j, one Lambda_k in which
it appears with positive coefficient alpha. Intersection duality
gives Ext_Z(Lambda_k)>=alpha^2 Ext_Z(G_j). Hence (R8) and (R2)
give h(Z)>=(1/2)log Ext_Z(G_j)+d_j, with finite d_j. Finally

 b(Z)<= (1/2)log(sum_j w_j Ext_Z(G_j))-(1/2)log C_O(w)
      <= max_j (1/2)log Ext_Z(G_j)+constant,

which proves the other side of (R9).

3. The metric infimum operator.

For a real 1-Lipschitz function u define

                (A u)(Z)=inf_X [u(X)+d(Z,F X)],               (R10)

allowing the value -infinity. A is order preserving and commutes
with addition of constants. Equation (R4) implies A h>=h:
indeed h(Z)<=h(FX)+d(Z,FX)<=h(X)+d(Z,FX).

For a Busemann function b based at O, let r be its geodesic ray.
If the directional profile of F r is nonzero, then

                     A b(Z)=lim_t[d(Z,F r(t))-t].              (R11)

The inequality <= follows by testing X=r(t). For the reverse,
call the limit B(Z). Nonexpansion gives B(FX)<=b(X), and the
1-Lipschitz bound gives B(Z)<=B(FX)+d(Z,FX). Take the infimum.
If that directional profile is identically zero, uniform profile
convergence instead gives d(Z,F r(t))-t->-infinity, so A b is
identically -infinity.

By (R9), monotonicity, and A h>=h,

                    A^m b >= h-C_+ >= b-C_+-C_-              (R12)

for every m>=1. Thus every one of these Busemann images exists
and is finite. Formula (R11) and the nonzero-profile lemma say
that A^m b is a Busemann function plus its scalar offset.

4. Increasing supports and spectral growth.

In particular A b>=b-K for finite K. If A b=b'+ell, this means
b<=b'+K+ell. Evaluate along the optimal ray for b' and use
Wal.pdf physical p. 21, Proposition 5.1: H(b',b)<infinity.
Theorem 8.3, physical p. 32, therefore says that every component
of b occurs in b'. Applying A repeatedly, or using preservation
of the component order, gives an increasing chain of compatible
component sets. It stabilizes in a finite invariant face.

On that face, boundary_face_operator.md supplies a nonnegative
matrix M. Let a>=0 be the coefficient vector representing the
original b in the stabilized family. The extension to proper
faces and the scalar composition formula give

 A^m b(O)=(1/2)log[C_O(M^m a)/C_O(a)].                         (R13)

If rho(M)<1, then M^m a->0. Since C_O is continuous and
homogeneous, the right side tends to -infinity. But (R12) gives
A^m b(O)>=-C_+, because h(O)=0. This contradiction proves

                              rho(M)>=1.                      (R14)

5. Proposed combination with the entire-map geometry.

busemann_component_areas.md proves for an unobstructed entire
pullback that every invariant face obtained here has
rho(M)=rho(D), where D is its stable cylinder multicurve block,
and rho(D)<=2^(-1/(|P|-2))<1. This contradicts (R14).

The final assembly and audit are now in transcendental_thurston_proof.md
and proof_audit.md. Lemma 5 gives the lower bound and Lemma 11 the
contradictory upper bound for an unobstructed map. Thus the pullback
has a fixed point, and the realization equivalence completes the
characterization. This file preserves the original closing derivation.
