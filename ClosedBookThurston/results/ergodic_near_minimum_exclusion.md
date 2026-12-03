Near-minimal bases cannot select area-ergodic radial directions
=============================================================

Assume a fixed unobstructed map has a fixed-point-free pullback F.
Then there is no sequence of bases O_n with
d(O_n,F O_n)->delta=inf d(X,FX) whose outward radial construction
selects area-ergodic non-Strebel vertical directions q_n.

Area-ergodic here means that every orientation-symmetric invariant
density for the vertical flow is constant. This allows an ergodic
transverse measure on a minimal foliation that is not uniquely
ergodic. It is the condition used in invariant_density_calibration.md,
not an identification of ergodicity with unique ergodicity.

Proof. Write D_n=d(O_n,F O_n) and d_n^* for the radial limiting
outward displacement. Then delta<=d_n^*<=D_n, so
D_n-d_n^*->0. Let r_n(t) be the fixed ray of q_n and q_(n,t)
its unit differential.

The general Busemann sandwich, independent of unique ergodicity,
gives the uniform-in-time companion bounds

 1<=a_(n,t)*b_(n,t)<=exp(2(D_n-d_n^*)),
 exp(2d_n^*)<=a_(n,t)<=exp(2D_n),
 exp(-2D_n)<=b_(n,t)<=exp(-2d_n^*).

For each fixed n, the directional infimum for H(q_n) is positive
by the radial lower bound. Along that fixed ray the limiting
target density in directional_minimizer_speed.md is invariant
and has integral one. Area ergodicity makes it equal to one.
Consequently, if R_(n,t) is the unit horizontal-companion source
differential at F r_n(t), then

             ||(g_(n,t))_*R_(n,t)-q_(n,t)||_1->0
                         as t->infinity, for fixed n.           (E1)

Since the vertical flow is area-ergodic and not Strebel, it has
no vertical cylinder of positive area. There is a topological
constant J, independent of n, bounding the number of disjoint
maximal cylinders on the orienting double covers. For any fixed
M>1 and every n there are arbitrarily late times with

           area outside q_(n,t) cylinders of modulus >=M
                              >=1/(2J).                         (E2)

Here is the quantitative form of the fixed-ray cylinder proof.
Either the long cylinders have area at most 1/2 at arbitrarily
late times, or one of them has area at least 1/(2J). The latter
cylinder is nonvertical, so at a later time its modulus is one.
At that time it is disjoint from every modulus-at-least-M cylinder
by the modulus product bound. This gives (E2). Apply this argument
upstairs if there are simple poles; an upstairs deficit also gives
a downstairs deficit. A crude uniform J depending only on |A|
suffices, so changes of zero stratum cause no problem.

Choose t_n->infinity satisfying (E2) and making the error in (E1)
less than 1/n. The source companion product tends to one and its
two scales have positive finite bounds. Thus marked_fat_embedding.md
and the efficient entire pushforward rule out every nonzero target
fat limit along this sequence: any such limit would give a Levy
cycle. On the other hand, the all-thin decomposition and its
actual-cylinder upgrade would make the area in modulus-at-least-M
cylinders tend to one, contradicting (E2).

This proves the assertion. Equivalently, for this hypothetical
fixed-point-free unobstructed map there is a neighborhood of the
displacement infimum in which no base can select an area-ergodic
non-Strebel radial limit. A one-cylinder radial limit is already
excluded by radial_strebel_obstruction.md. The new conclusion does
not show that some near-minimal base MUST select an ergodic limit.
Nonergodic directions can be selected from a measure-zero subset;
density or full measure of ergodic directions is not a substitute
for that missing selection theorem.

This is another conditional exclusion, not a solution of task.md.
It uses no new PDF theorem or numerical test; the current local
test total remains 82.
