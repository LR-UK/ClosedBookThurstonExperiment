Finite invariant area and a constant sheet count do not imply openness
===================================================================

This is an explicit MEASURABLE model, not a Riemann-surface covering
and not a counterexample to task.md. It isolates why the conclusion
in Section 6 of flow_averaging_reduction.md needs more geometric
information even when the target flow is ergodic.

Let T(x)=x+alpha mod 1 on [0,1), where alpha is irrational. Let C
be the scaled Smith-Volterra Cantor set in [1/2,1]: at stage n remove
the middle open interval of length 2^(-2n-1) from each of the 2^(n-1)
remaining intervals. The sum of the removed lengths is

 sum_(n>=1) 2^(n-1)*2^(-2n-1)=sum_(n>=1)2^(-n-2)=1/4.

Thus C is closed, nowhere dense, and has Lebesgue measure 1/4.
Define the measurable integer-valued function

 h(x)=floor(log_2(1/x))     for 0<x<1/2,
 h(x)=1_C(x)               for 1/2<=x<1,

with an arbitrary value at zero. It is unbounded and is not
essentially locally constant on the positive-measure set C.
On Z=[0,1) x Z with Lebesgue measure times counting measure set

 c(x)=h(Tx)-h(x),
 S(x,k)=(Tx,k+c(x)).

The map S is invertible and measure preserving: T preserves
Lebesgue measure, and on each fiber S translates the counting
measure by an integer. The set

                         E={(x,h(x)):0<=x<1}

is invariant because h(Tx)=h(x)+c(x). Its measure is exactly one,
and its sheet-count pushforward to the ergodic base is exactly
one at every point where h is defined. It is unbounded in the
sheet coordinate.

Nevertheless E is not equal modulo null sets to an open subset
of the product of the circle with the discrete integers. In the
fiber k=1 over (1/2,1), it equals C. Any nonempty open interval
meeting that region contains a nonempty open gap of C, hence a
positive-measure part of the complement. An open set equal to C
modulo null sets would therefore have to be empty there, which
contradicts measure(C)=1/4.

Suspending S with constant roof one gives the same phenomenon for
a measurable continuous-time flow. The base suspension is the
irrational linear flow on a torus, and E times the roof interval
is a finite invariant set of measure one. The cocycle c used here
is only measurable. No claim is made that it is the monodromy
cocycle of a holomorphic entire covering or a finite interval
exchange. Those additional geometric restrictions could matter;
they have not been converted into a theorem in this work.

All assertions here follow from the displayed elementary
construction. This is a warning about the exact level of the
measurable conclusion, not evidence of nonrealizability for an
entire topological map.
