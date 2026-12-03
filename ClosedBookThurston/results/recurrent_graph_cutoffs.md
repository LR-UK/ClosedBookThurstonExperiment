Recurrence gives a uniform scalar cutoff on a fixed covering graph
===============================================================

This is a proved auxiliary statement. It does not establish the missing
annular estimate or a realization criterion.

The supplied Reinke-Thesis.pdf, physical p. 61, Lemma 4.2.14, states
that the monodromy action of a Speiser-class entire function is
recurrent. Its proof compares the Schreier graph with a line complex
and the extended line complex. Physical p. 45, section 3.3.1, gives
the Dirichlet-energy characterization of recurrence: the constant
function 1 is in the energy-and-pointwise closure of finitely supported
functions. Both pages were searched locally and inspected as PNGs.
The cited underlying papers were not consulted externally.

The parabolic topological map in task.md has an entire representative
as a covering map, before one asks for a dynamical realization. Its
finite singular set places that representative in the Speiser class.
Consequently the cited recurrence statement applies to its fixed
monodromy graph. Adding the other finitely many marked punctures adds
trivial monodromy generators, or changes the chosen finite generators;
it does not create a new monodromy action.

Lemma. Let G=(V,E) be a fixed connected, locally finite recurrent
network with conductances a_e>0. Count each unoriented edge once in

 D_a(u)=sum_e a_e*(u(e+)-u(e-))^2.

For every finite vertex set K and epsilon>0 there is a finitely
supported function u:V->[0,1] such that

 u=1 on K,              D_a(u)<epsilon.                (R1)

If b_e are ANY nonnegative conductances with b_e<=A*a_e, the SAME u
satisfies

                       D_b(u)<A*epsilon.              (R2)

Thus the support in (R1) can be chosen independently of every such
conductance assignment after normalization by A. In particular the
statement applies when finitely many edge types have different weights,
including limits in which some normalized weights vanish.

Proof. By recurrence choose finitely supported v_n with D_a(v_n)->0
and v_n(x)->1 for each vertex x. Truncate each v_n to [0,1]; the
truncation is 1-Lipschitz and fixes 1, so neither conclusion changes.
For large n, t_n=min_{x in K}v_n(x)>0 and t_n->1. Set

                  u_n=min(1,v_n/t_n).

This is finitely supported, equals 1 on K, and has energy at most
t_n^(-2)*D_a(v_n), which tends to zero. Choose n large enough for
(R1). Comparing the summands in the two energies immediately gives
(R2). No uniform rate in K or epsilon is asserted.

For a normalization check, on the unit-conductance line graph Z take
u=1 on [-k,k], decrease linearly to zero through R edges on each side,
and set it to zero farther out. Exactly 2R edges have difference 1/R,
so the energy is 2/R. This checks the squared difference and the
unoriented-edge convention. Counting oriented edges twice would give
4/R and would not change the recurrence or cutoff assertions.

Uniform approximation of finite-boundary scalar energies.

There is a stronger, still scalar consequence. Fix a finite nonempty
boundary set B. For prescribed values v:B->[-1,1] and weights
0<=b_e<=a_e, define

 E_b(v)=inf {D_b(w):w|_B=v}.

Let E_b^S(v) be the same infimum with w supported in a finite vertex
set S containing B. Then for every eta>0 there is ONE finite S such
that, simultaneously for every allowed b and every such v,

                0<=E_b^S(v)-E_b(v)<eta.               (R3)

To prove this, first clip competing functions to [-1,1], which cannot
increase energy. The function equal to v on B and zero elsewhere gives
a uniform upper bound E_b(v)<=C_B, where one may take
C_B=4*sum_{e incident to B}a_e. This is finite by local finiteness.
Choose a cutoff chi from (R1), equal to 1 on B, with D_a(chi)<epsilon,
and let S be its finite support. For any clipped competitor w and any
delta>0, the identity

 (chi*w)(x)-(chi*w)(y)
   =chi(x)*(w(x)-w(y))+w(y)*(chi(x)-chi(y))

and the inequality |s+t|^2<=(1+delta)|s|^2+(1+1/delta)|t|^2 give

 D_b(chi*w)<=(1+delta)*D_b(w)+(1+1/delta)*epsilon.

Taking competitors whose energies decrease to E_b(v) gives

 0<=E_b^S(v)-E_b(v)
   <=delta*C_B+(1+1/delta)*epsilon.

Choosing delta=sqrt(epsilon/(C_B+1)) bounds this by
2*sqrt((C_B+1)*epsilon)+epsilon, which can be made less than eta.
This proves (R3) without assuming that an energy minimizer exists.
The normalized assertion scales by A if b_e<=A*a_e.

As an exact check on the boundary condition, take the unit line graph,
B={-1,1}, and v(-1)=-1,v(1)=1. The unrestricted energy is 2: the two
central edges each have difference 1, and the tails can stay constant.
If support is required in [-R,R], the value is zero at +/- (R+1).
There are R edges in each tail, giving an additional 1/R per side.
Thus E^[-R,R](v)=2+2/R. If both boundary values are 1, the unrestricted
energy is zero and the finite-support energy is 2/R. The latter case
is exactly where recurrence removes a spurious boundary cost at infinity.

One must distinguish (R3) from deleting excursions in a curve graph.
It approximates an unconstrained SCALAR Dirichlet problem, not the
energy of maps in a prescribed nonabelian homotopy class. A proof that
the relevant geometric comparison problem reduces to this scalar
problem has not been supplied.

In particular E_b(v) is continuous jointly in the product topology of
the edge weights 0<=b_e<=a_e and the finite boundary values. For fixed
S, the clipped minimization is over a finite compact cube and uses
only finitely many incident edges, so E_b^S(v) is continuous. The
uniform approximation (R3) proves the assertion for E_b(v), including
limits where some weights vanish. This continuity is another scalar
consequence, not a continuity theorem for the Thurston pullback at its
boundary.

Limitations for the present task.

The graph is FIXED in (R1)-(R2). A moving pinching curve changes the
adapted annular graph and its markings; there is no demonstrated
identification that turns all resulting geometric errors into scalar
energies bounded by A times this one fixed network. Recurrence alone
supplies neither such an identification nor a rate for it.

Similarly, a scalar cutoff does not preserve the homotopy of a map to
a surface or the closing conditions of lifted curves. Infinite graph
excursions may connect different boundary vertices of a finite core.
The compact-core energy route must still account for those connections,
the branch-cover compatibility, and the reduction of energy witnesses
to actual simple multicurves. Those issues are recorded in
compact_core_energy_route.md. They are not solved by (R2).

This lemma identifies a usable consequence of parabolicity: cheap
cutoffs can be uniform over bounded normalized edge weights on a fixed
graph. It does not justify replacing the unproved orbit estimate (U)
by an asserted network bound.
