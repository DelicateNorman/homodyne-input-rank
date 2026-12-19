# 2. The contradiction setup

Let $c=\pi m^2$. Suppose along a sequence $m\to\infty$ we have unit inputs of rank $r=o(c)$ and
$$
              T_m(\Psi)\le e^{-2\lambda c},\qquad
                        \lambda>8G/\pi^2                     \tag{2}
$$
with $\lambda$ fixed. We derive a contradiction. Put $A(v,w)=m\Psi(mv,mw)$, and use the unitary transform
$$
             L(p,q)=\frac{c}{\pi}\iint A(v,w)
                                  e^{-2ic(pv+qw)}\,dv\,dw.
$$
Thus $L(p,q)=m\widehat\Psi(mp,mq)$ and both $A,L$ have the same rank and unit norm. The $L^2$ norms outside $|v-w|\le1$ and $|p-q|\le1$, respectively, are at most $e^{-\lambda c}$.

Fix an integer $N$ large enough and then $a>1$ close enough to one that
$$
          \frac{8G}{\pi^2}a b < \lambda,\qquad b=1+2/N .      \tag{3}
$$
All these choices are independent of $c$.

We will construct an entire kernel $B(v,w)$ with frequency support in $|p-q|\le b$, rank $R=o(c)$, and appreciable values in $|v-w|\le a$. For $\pm a$ the goal is to prove, uniformly in bounded real $y$ and in all real centers with $v-w=\pm a$,
$$
 \frac1c\log|B(v+i y/2,w-i y/2)|\le -\lambda+b|y|+o(1).
$$
The last step uses the ordinary holomorphic function of one variable $B(u+z/2,u-z/2)$ on a vertical strip. Its side bounds will come from a different, conjugate translation.
