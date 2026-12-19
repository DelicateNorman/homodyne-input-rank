# 22. Checks on the curvature and constant

**A negative example.** With $\kappa=1$ take $U(0)=1-t\,\xi\eta$, $0<t<1$, and translate as in (8). At $z$ its coefficient matrix on the first two monomials is
$$
              \begin{pmatrix}1-t|z|^2&-tz\\-t\bar z&-t\end{pmatrix}.
$$
Its determinant is $-t$. The sum of the squared singular values is $1+t^2+2(t^2-t)|z|^2+t^2|z|^4$. Differentiating the quadratic for the larger squared singular value gives
$$
             \bar\partial\partial\log L_1(0)=-t/(1+t).
$$
The trial-frame lower support gives $-t$ here. Thus a dimension-free log-subharmonicity claim would already fail for two products. Thus the linear dependence on the small ratio in (10) is needed.

**Independent checks on (11).** For polynomial frames we compared the formula with central differences of the normalized trial determinant, forming translations directly by the binomial theorem. Thirty complex cases include repeated leading values and the last nonzero singular value. Either cross term, if omitted, changes the answer in 24 cases. We also interchanged the two monomials in the example above to test the sign of the moving-frame contribution alone.

**Center value.** Integrating the defining Fourier integral on p. 13 by parts gives $V(0,0)/a$ as
$$
        \frac2\pi\int_0^\infty
                     \frac{\operatorname{sech}t\,\tanh t}{t}\,dt .
$$
Numerical integration agrees with the first moment on p. 14 and $8G/\pi^2=0.7424537454\ldots$. It is the **norm** exponent per $c$. For the probability exponent per $m^2$ multiply by $2\pi$.

See the guide for the block and ratio checks. The estimates in the proof are analytic.
