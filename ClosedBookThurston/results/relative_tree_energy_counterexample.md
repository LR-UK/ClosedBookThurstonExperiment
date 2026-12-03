Relative truncation can fail for an essential curve-dual action
=============================================================

This is an independent counterexample to an extension of the graph
lemmas. It is NOT a topologically entire map or a counterexample to
task.md. It shows that the fixed-baseline denominator in (N5) of
essential_tree_energy_normalization.md cannot be replaced by the
varying energy merely from those graph hypotheses, even for one
fixed essential curve-dual action and positive varying weights.

1. A genuine essential curve-dual tree.

Let S be the sphere marked at a,b,c,infinity, and let alpha separate
{a,b} from {c,infinity}. Put pi_1(S)=<a,b,c> and gamma=ab. Its annular
splitting has vertex groups

       A=<a,b>,       B=<gamma,c>,       edge group <gamma>.

Use the tree dual to the lifts of alpha, with edge length one. Let v
and o be its adjacent vertices stabilized respectively by A and B.
Thus d(o,v)=1. Define

       h_0=(abc)^(-1),     h_1=a,     h_2=gamma.

These three elements generate pi_1(S): b=a^(-1)*gamma and
c=gamma^(-1)*h_0^(-1). The first is the infinity peripheral element.
It fixes o, and h_1 fixes v. Neither fixes an edge: in abelianization
their vectors are (-1,-1,-1) and (1,0,0), whereas every conjugate of
a power of an edge generator has vector (k,k,0). An isometry of this
tree fixing two points would fix the segment between them. Thus
their fixed sets are {o} and {v}, and they move every direction at
their respective fixed vertices. Consequently

       d(x,h_0*x)=2*d(x,o),   d(x,h_1*x)=2*d(x,v).       (R1)

The element h_2 fixes the edge [o,v] pointwise. This uses the actual
essential-curve action, rather than a quotient action by reflections
on a line. The covering/edge-stabilizer justification is the same
elementary annular-lift argument as in the earlier normalization
lemma; no additional theorem about realization is invoked.

2. A fixed recurrent graph and its weights.

Let G have the ray vertices j=0,1,2,..., a unit-conductance edge
between j and j+1, and three loops at vertex 0. Their tree transports
are h_0,h_1,h_2; ray transports are identities. The finite core is
vertex 0 and its loops. All outside transports fix o. The reference
section is o at every vertex. The graph is locally finite and
recurrent: a scalar cutoff linear on a ray interval of length L has
energy 1/L; loop energies of a scalar cutoff are zero. It has a planar
embedding, for example three nested loops based at the initial ray
vertex. No assertion is made that it is the monodromy graph of an
entire covering with its conformal face data.

The baseline a is one on every edge, including the loops. For
0<t<=1 change just the three loop conductances to

                   b_0=t^2,   b_1=t,   b_2=1.         (R2)

All ray conductances remain one, so 0<b<=a. A section w has energy

 E_t(w)=4*t^2*d(w_0,o)^2+4*t*d(w_0,v)^2
                  +d(w_0,h_2*w_0)^2
                  +sum_{j>=0}d(w_j,w_{j+1})^2.       (R3)

Every unoriented edge, including each loop, is counted once. The
factor four comes from squaring (R1), not from counting loop edges
twice.

Project every w_j to [o,v]. Nearest-point projection decreases every
ray distance and both distances in (R1). The third loop displacement
then vanishes. Thus this projection cannot increase (R3), and the
infimum reduces exactly to scalar coordinates x_j in [0,1].

With no support restriction the minimizing constant section is
x_j=x_*=1/(1+t). Its tail energy is zero and

                   E_t=4*t^2/(1+t)>0.                 (R4)

The same infimum is approached by sections that equal the reference
outside a finite set: spread the descent from x_* to zero over a
long ray interval. Therefore (R4) does not depend on allowing a
different limiting value at the end when taking an infimum.

3. Exact cost of fixing the tail.

Require x_j=0 for j>=R+1, where R is a nonnegative integer. For fixed
x_0=x, Cauchy-Schwarz gives the minimum tail energy x^2/(R+1),
attained by x_j=(1-j/(R+1))*x. Write c_R=1/(R+1). Minimizing the
remaining quadratic in x gives

 E_t^R=4*t*(4*t^2+c_R)/(4*t+4*t^2+c_R),                (R5)
 x_0^R=4*t/(4*t+4*t^2+c_R).

For each fixed R, as t tends to zero,

              E_t^R~4*t,      E_t~4*t^2,
              E_t^R/E_t~1/t -> infinity.              (R6)

More explicitly, if t<=min(1,c_R/8), the ratio is at least 1/(2*t).
Every finite support S is contained in some {0,...,R}; imposing
reference values outside S is at least as restrictive as this
interval condition. Hence no single finite S gives a uniform
relative approximation to E_t over 0<t<=1, for this ONE tree action.

In contrast, putting A=4*t and B=4*t^2 yields the exact difference

 E_t^R-E_t=A^2*c_R/[(A+B)*(A+B+c_R)]<=c_R.             (R7)

At the fixed baseline t=1, E_a=2. Thus (R7) gives
E_t^R-E_t<=E_a/[2*(R+1)], uniformly in t, precisely consistent with
the proved fixed-baseline approximation. There is no contradiction
with any of the earlier tree-cutoff or bounded-competitor lemmas.

4. Implication and limits.

Even a genuine essential-curve action, surjective core holonomy,
unique peripheral fixed point, recurrence, bounded competitors, and
strictly positive conductances do not supply the missing relative
normalization. The conformal application needs extra information
about covering faces or the specific way conductances arise. This
example does not show that such information is unavailable. It
also does not identify the graph energies with extremal length or
produce any Thurston map without a realization.

test_relative_tree_energy.py checks the energy formulas against an
independent finite-path linear system and tests the exact rational
bounds. The proof above, not the finite calculations, establishes
the limit and the universal failure of relative approximation.
