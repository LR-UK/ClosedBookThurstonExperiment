An unobstructed fixed-point-free pullback cannot select an
arational uniquely ergodic radial limit
========================================================

This closes the arational uniquely ergodic branch of the radial
argument, using the new leaf-pair area and marked-fat embedding
lemmas. It does NOT settle the general characterization: the
radial construction has not been shown to select such a limit,
and the remaining non-uniquely-ergodic cases are still unresolved.

Assume that F is the pullback of the map in task.md, that it has
no fixed point and no obstruction, and that a radial outward
sequence at a fixed base O has limiting unit differential q with
arational uniquely ergodic vertical foliation Lambda=V(q).
Let r(t) be its fixed Teichmuller ray and q_t its unit differential.
Write delta=inf_X d_T(X,FX).

1. The exact companion scales and global inequality.

uniquely_ergodic_radial_profile.md proves

 h(FX)<=h(X)-delta,  h(X)=(1/2)*log Ext_X(Lambda),

 h(r(t))=-t,  h(F r(t))=-t-delta+o(1).

It also proves the horizontal companion rate. Equivalently,

 a_t=Ext_(F r(t))(H(q_t))->exp(2*delta),
 b_t=Ext_(F r(t))(V(q_t))->exp(-2*delta),
 a_t*b_t->1.                                                    (U1)

Thus the companion scales have positive upper and lower bounds.
The proof of those profile statements used the supplied boundary
null-space result and its uniquely ergodic identification, with
the sources and square-root normalization audited in that file.

2. The source covector is identified in L1.

Let s_t be the unit differential at F r(t) with
V(s_t)=Lambda/sqrt(Ext_(F r(t))(Lambda)). Since
V(q_t)=exp(t)*Lambda, this is also

                         V(s_t)=V(q_t)/sqrt(b_t).

Put phi(X)=h(X)-h(FX)-delta>=0. The global energy-gradient
estimate of global_extremal_gradient.md gives

 ||(g_t)_*s_t-q_t||_1
          <=2*sqrt(1-exp(-2*phi(r(t)))) ->0,                     (U2)

where g_t:F r(t)->r(t) is the entire representative.

Let r_t^H be the unit source differential with
H(r_t^H)=H(q_t)/sqrt(a_t). The intersection calibration and (U1)
give ||r_t^H-s_t||_1->0. Pushforward is an L1 contraction, so

                       ||(g_t)_*r_t^H-q_t||_1->0.               (U3)

These are actual covector identities in the limit, not only
almost equality in a norming pairing.

3. A target fat piece would give a Levy cycle in one step.

Suppose some sequence t_n->infinity had a nonzero fat limit of
q_(t_n). Apply marked_fat_embedding.md to q_(t_n), Y_n=F r(t_n),
and the source pair r_(t_n)^H,s_(t_n). Its hypotheses are exactly
(U1) and (U3). Its geometric injection of source fat pieces into
target fat pieces preserves finite-pole capacities and the FULL
marked outer curve classes.

The analytic efficient-pushforward lemma gives the opposite
capacity inequality. Equality forces the affine transfer
permutation described in Section 6 of marked_fat_embedding.md.
Root components are excluded, and a nonempty permutation gives
actual degree-one inverse disks in the marked outer curve classes.
That is a Levy cycle, contradicting unobstructedness.

Consequently no sequence t_n->infinity can have a nonzero target
fat coefficient limit. There is no assumed bound on
d_T(r(t),F r(t)) in this step.

4. The fixed ray must then be Strebel, a contradiction.

Every sequence of unit finite-pole differentials q_(t_n) admits
the finite fat/thin decomposition already used in
fat_component_budget.md. Section 3 excludes every fat term.
thin_models_to_cylinders.md upgrades the remaining thin models
to actual flat cylinders with diverging moduli that carry area
tending to one.

For every fixed M>1, the area A_M(t) in maximal q_t cylinders
of modulus at least M therefore tends to one along the whole
tail: otherwise a sequence with a fixed area deficit would
contradict that decomposition and upgrade.

The independently proved fixed-ray lemma in
thin_geodesic_rigidity.md now makes the vertical foliation of
q Strebel. Its proof uses the exact modulus product bound for
intersecting cylinders and the later time at which each selected
nonvertical cylinder has modulus one. This conclusion contradicts
the assumed arational unique ergodicity of Lambda.

The stated branch is therefore impossible for an unobstructed
fixed-point-free pullback. This is NOT a proof that every remaining
radial limit is Strebel: a minimal foliation can fail unique
ergodicity, and mixed decompositions also remain. Neither case
is removed by density of uniquely ergodic foliations or by a
changing-direction limit argument. The general goal is still active.
