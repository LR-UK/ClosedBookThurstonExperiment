A radial sequence with a stable Strebel profile forces a Levy cycle
=================================================================

This is a conditional obstruction theorem for the outward radial
points, with one unconditional special case. It does not prove
that the needed boundary condition always holds.

Take the outward sequence at a FIXED base O from
radial_resolution_ray.md:

 X_n=r_(q_n)(R_n),  F(X_n)=r_(q_n)(R_n+d_n),
 R_n->infinity, q_n->q, d_n->d_*>=0.

Here every q_n and q has area one. Suppose q is vertically Strebel,
with cylinder core multicurve Gamma={gamma_1,...,gamma_s}, widths
a_i, circumferences L_i, and moduli m_i=a_i/L_i>0. Thus

 V(q)=sum_i a_i gamma_i,    sum_i a_i L_i=1,
 E_q(lambda)^2=sum_i m_i*i(gamma_i,lambda)^2.          (R1)

Assume in addition that the normalized Walsh functions satisfy

                   E_(q_n)(lambda)->E_q(lambda)
                   for every measured foliation lambda.         (R2)

This is an explicit ADDITIONAL hypothesis, not a consequence of
q_n->q alone. The supplied criterion in Wal.pdf physical p. 30,
Theorem 7.12, describes it through limits of indecomposable vertical
components. Its proof handles components whose limiting weight is
zero separately. We use the functional condition (R2) directly.

Claim: F's underlying entire topological map has a Levy cycle;
also d_*=0. In particular an unobstructed no-fixed-point example
cannot have such a radial subsequence.

1. Squeezing the two moving-ray profiles.

Wal.pdf physical p. 6, Lemma 3.2, gives for every finite t

 exp(-2t) Ext_(r_(q_n)(t))(lambda)>=E_(q_n)(lambda)^2.

The upper-semicontinuity result (D5) in directional_energy_limit.md,
applied to the identity map, gives the reverse limiting upper bound
E_q(lambda)^2 when t_n->infinity. By (R2), these bounds match.
In particular, with t_n=R_n+d_n,

 exp(-2R_n) Ext_(F(X_n))(lambda)
                      ->exp(2d_*) E_q(lambda)^2.      (R3)

Apply (D5) instead to the fixed entire representative g:F(O)->O.
Its exact Strebel formula (S1) then implies, for ALL lambda,

 exp(2d_*) sum_i m_i*i(gamma_i,lambda)^2
   <= sum_{alpha in Delta} b_alpha*i(alpha,lambda)^2, (R4)

where Delta is the multicurve of ALL essential closed lifts of
Gamma, and b_alpha is the sum of m_j/degree over components over
gamma_j having core alpha. Each b_alpha is positive. All these
curves are disjoint because they lift disjoint target cylinders.

2. The target cores must occur among their closed lifts.

Put lambda=alpha for alpha in Delta. The right side of (R4)
vanishes. Every gamma_i is therefore disjoint from every alpha.
If some gamma_i were not a component of Delta, it would be an
essential, non-boundary-parallel curve in a component of the
surface cut along Delta. A curve lambda in that component can
intersect gamma_i while missing Delta, contradicting (R4).
Consequently

                              Gamma subset Delta.    (R5)

For each gamma_i choose a transverse dual curve eta_i which
intersects gamma_i and misses all other components of Delta.
Such a curve is made from arcs in the two components adjacent
to gamma_i; extend Delta to a pants decomposition if desired.
The sphere intersection may be two rather than one, but its
positive square cancels in (R4). The resulting inequalities are

                         exp(2d_*) m <= M_Gamma m,    (R6)

componentwise. Here M_Gamma is the usual reciprocal-degree matrix
RESTRICTED to Gamma. No stability of Gamma is assumed.

3. Perron growth and the entire-map combinatorics.

The vector m is strictly positive. Iterating (R6) shows
rho(M_Gamma)>=exp(2d_*)>=1. The independently proved restricted-
multicurve result in levy_reduction.md applies without stability:
every nontrivial strongly connected component is a simple weighted
cycle, its edge weights are 1/d, and rho<=1. Equality occurs only
when one of these cycles has all degrees one. Such a cycle is an
actual Levy cycle, and its finite stable hull is a Thurston
obstruction under the conventions of this project. Hence
rho=1, d_*=0, and the claim follows.

4. A single-cylinder limit needs no extra condition.

If q has one vertical cylinder, write V(q)=a gamma. Since a L=1,
m=a/L=a^2, so

                           E_q(lambda)^2=i(V(q),lambda)^2.

For every unit q_n, weighted Cauchy-Schwarz in the Walsh sum gives
E_(q_n)(lambda)^2>=i(V(q_n),lambda)^2. Its combination with the
finite-time lower bound and the identity-map upper bound (D5)
squeezes each moving-ray profile directly to E_q(lambda)^2.
Thus (R3), and the remainder of the proof, hold without assuming
(R2). An unobstructed no-fixed-point map cannot select a
single-cylinder radial limit at any fixed base.

5. A weaker conclusion without profile convergence.

Assume only that the limiting q is Strebel; drop (R2). Cauchy-Schwarz
still gives the lower bound

 liminf exp(-2R_n) Ext_(F(X_n))(lambda)
                          >=exp(2d_*)*i(V(q),lambda)^2.           (R7)

Together with the same upper bound (S1), this already implies
Gamma subset Delta by the zero-set argument of Section 2. Define
Delta_0=Gamma and Delta_(k+1) to be all essential closed lifts of
Delta_k. Essential pullback respects inclusion, so these are nested
multicurves. An inessential or peripheral target class cannot acquire
an essential closed lift: for a disk with zero or one finite marking,
a bounded finite-degree component has zero or one preimage of that
marking and hence at most one source marking; a disk with all finite
markings admits no bounded finite-degree component, by the earlier
all-singular-values argument. Thus forgetting peripheral components
does not create an extra essential term under iteration.

There are at most R=|P|-2 disjoint essential classes. The nested
families stabilize to a finite stable multicurve Gamma_hat after
at most R additions. Write A for its reciprocal-degree matrix, and
let m_hat equal m on Gamma and zero on the additional components.

For each fixed k>=1, nonexpansiveness gives

 d(F^k(X_n),F(X_n)) <= (k-1)*d_n.

Apply extremal-length distortion, (R7), and then the upper bound
(D5) to the pullback F^k. Take lambda=H(q), for which i(V(q),H(q))=1.
The Strebel formula for the iterate gives

 exp(-2*(k-2)*d_*)
   <=J_(g_k,q)(H(q))
   =sum_{alpha_i in Gamma_hat} (A^k*m_hat)_i
                                      *i(alpha_i,H(q))^2.         (R8)

Here g_k is the entire representative of the ITERATED pullback from
F^k(O) to O, not generally the analytic iterate of the first g.
The matrix multiplication is valid because every essential iterated
lift has essential intermediate classes, as checked above.

Taking k-th roots in (R8) yields

                          exp(-2d_*) <= rho(A).                   (R9)

If there is no Levy cycle, the previously proved uniform spectral
gap consequently implies

                         d_* >= log(2)/(2R).                     (R10)

This is another necessary condition, not a contradiction in general.
For example, if inf_X d(X,F(X))=0, choose a base with displacement
less than log(2)/(2R). No outward radial subsequence at that base can
then have ANY Strebel limit, including a grouped multicomponent one.
The possible remaining limits at that base must have a minimal
vertical component. Positive displacement infimum is not excluded.

6. Why this still does not complete the main theorem.

A general limiting q can contain minimal components. Even for a
Strebel q with several cylinders, the functions E_(q_n) need not
converge to E_q: several limiting cylinders can arise from one
indecomposable component before the limit. Wal.pdf physical p. 28,
Lemma 7.9, shows precisely the loss caused by grouping components.
Its displayed inequality and equality condition were inspected.
The lower bound is then a sum of grouped squares, not the diagonal
sum in (R1), and (R6) no longer follows.

This is a mathematical limitation, not an unreadable-source issue.
The new source pages contain no diagrams or tables. Formula (R1)
agrees with Wal.pdf physical p. 1, Theorem 1.1, and the local
width/circumference normalization in strebel_directional_energy.md.
