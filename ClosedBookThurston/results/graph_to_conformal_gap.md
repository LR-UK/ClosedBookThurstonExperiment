What the new uniform graph estimates still do not establish
==========================================================

The proved graph package is now:

* The monodromy graph is recurrent (the supplied Speiser recurrence
  statement), and its inclusion into C\P has a fixed finite core.
* Outside that core, the action on an essential curve-dual tree has
  an elliptic peripheral image. Equivariant cutoffs preserve it.
* Bounded-tree-competitor modifications control all optimizing core
  radii without increasing any edge distance.
* Fixed test loops for the infinity peripheral element compare the
  core reference displacement with one positive baseline graph energy.
* Consequently E_b^S-E_b <= eta*E_a holds uniformly for all essential
  multicurve actions and all 0<=b_e<=a_e, after a single finite S is
  chosen. The normalized energy functions are equicontinuous in the
  product topology of the bounded conductances.

The detailed proofs are peripheral_tree_core.md,
bounded_tree_competitors.md, and essential_tree_energy_normalization.md.
The following additional steps have NOT been proved.

1. Conductances representing changing conformal structures.

The graph statements fix a discrete energy sum b_e*d_e^2. A conformal
Dirichlet problem on the full covering surface also includes energy
inside lifted faces and near their punctured or filled ends. One
cannot identify these energies by assigning arbitrary edge lengths.
In particular a fixed ribbon-graph cell with variable lengths does
not automatically parametrize all marked Teichmuller structures:
changing markings can require a different cell or unbounded twisting.
The required comparison must preserve those marking data.

For a fixed conformal target structure a sufficiently fine network
can plausibly approximate its energy, but uniformity as the target
degenerates is the difficult part. A normalized conductivity tensor
can lose rank. Near-minimizing maps may then vary rapidly in the
direction whose cost is vanishing, so an approximation proved for
uniformly elliptic tensors would not suffice.

2. The normalization in a stretch factor.

The relative approximation proved in (N5) has E_a, for ONE fixed
positive baseline, in the denominator. It has not been proved with
the varying target conformal energy in that denominator. This
distinction matters when the latter tends to zero. Taking a quotient
by such an energy, or interchanging a supremum over curve actions
with a degeneration, would need a new estimate.

There is now an explicit counterexample to obtaining that replacement
from the graph hypotheses alone: relative_tree_energy_counterexample.md.
It uses one genuine essential curve-dual tree action, a fixed recurrent
graph, and positive weights b<=a. For each fixed finite support the
relative truncation error is unbounded as the weights degenerate,
although the uniform additive error relative to E_a tends to zero.
It is not an entire-covering example and does not exclude a stronger
estimate using the additional conformal face data.

3. An obstruction criterion.

A graph energy witness is not already a simple multicurve obstruction.
Even a finite graph formulation may involve immersed paths, peripheral
loops, or nonperiodic laminations. An independent reduction to the
reciprocal-degree matrix and its Levy cycles is still required.

The supplied Thurston-Positive.pdf does not fill this step for the
present task. The finite covering/embedding hypotheses on physical
pp. 4-5 remain relevant. Physical p. 31, Question 7.21 and its
following discussion, obtains the no-obstruction p=2 equivalence
by using the classical characterization theorem. The same page
explains the obstruction to its raw energy contraction criterion
when P has an unbranched periodic cycle. Such cycles are allowed
in task.md, and occur in the explicit marked cosine examples.

4. A possible analytic comparison, not an asserted result.

Relative to a fixed base conformal structure, a Teichmuller
deformation has a Beltrami coefficient k*conj(q)/|q|, with q in a
finite-dimensional unit sphere. Its Dirichlet conductivity tensor,
divided by its largest eigenvalue, is bounded by the base tensor.
As k approaches one it has a rank-one limit away from zeros of q.
Pulling that tensor back through a fixed entire covering preserves
the conformal energy interpretation off the discrete punctures.

This suggests studying leading energies by a directional variational
problem on the pulled-back foliation. Parabolic cutoffs could control
the distant sheets. But the rank-one minimization, its dependence on
changing q, its treatment of infinite-area components, and its relation
to marked extremal length have not been justified here. In particular
one cannot apply finite-area ray asymptotics directly to f^*q, whose
total area is infinite for an infinite-degree cover.

The present graph results are therefore usable auxiliary estimates,
not a completed bridge to (U) or to a fixed point of sigma.
