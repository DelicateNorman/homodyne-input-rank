# 5. Two weighted spaces of entire functions

For $\kappa=Kc$ with a large constant $K$, let $\mathcal H$ be the Hilbert space of entire functions with squared norm
$$
       \|f\|^2=\int_{\mathbb C} |f(\xi)|^2
                    e^{-\kappa|\xi|^2}\,\frac{\kappa\,d^2\xi}{\pi}.
$$
Use inner products linear in the second entry. The monomials $\sqrt{\kappa^j/j!}\,\xi^j$ are an orthonormal basis by angular integration. Thus evaluation at zero has norm one and, writing $D=\partial_\xi$,
$$
         D^*=\kappa\xi,\qquad
         \|D^* f\|^2=\|Df\|^2+\kappa\|f\|^2 .                 \tag{7}
$$
These identities follow by shifting indices and hold on the common domain. All vectors differentiated below lie in it by compact frequency support.

For any real centers $v,w$ with $|v-w|=a$, consider
$$
      U(z)(\xi,\eta)=B(v+z+\xi,w+\bar z+\eta),
                       \qquad z=x+iy .
$$
As a vector in $\mathcal H\otimes\mathcal H$, $U$ is smooth in $z$ with rank exactly $R$. Indeed the two finite families of entire factors remain separately linearly independent under translation and restriction to this space. It has derivatives
$$
  \partial U=(D\otimes1)U,\quad
  \bar\partial U=(1\otimes D)U,\quad
  \bar\partial\partial U=(D\otimes D)U,                        \tag{8}
$$
where $\partial=(\partial_x-i\partial_y)/2$. Compact frequency support at each fixed $c$ permits differentiation in norm. Uniform estimates on $U$ will not require any bound on the diameters of the original spectra.
