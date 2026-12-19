# 15. Back through the beam splitter

In the variables of p. 3 choose $F(t,u)=\phi(t)\phi(u)$. Thus the normalized input in physical coordinates is
$$
     \Psi(x,y)=\frac{\sqrt2}{m}
               \phi((x-y)/m)\phi((x+y)/m).
$$
By (1) and (15) we have $T_m(\Psi)\le e^{-2c+o(c)}$. This already proves the unrestricted rate using p. 5. The input is even in $x$ for each $y$ because $\phi$ is even and the two pulses agree.

The first input coordinate is $m(t+u)/2$ and the same conversion applies to its momentum under the full Fourier transform. In particular (16) gives
$$
   \|{\bf1}_{|x|\ge dm}\Psi\|_2+
   \|{\bf1}_{|p|\ge dm}\widehat\Psi\|_2\le e^{-c+o(c)}.         \tag{17}
$$
The right side absorbs fixed multiplicative factors. This estimate on **input** tails is needed to bound the Schmidt rank. The output estimate alone would not suffice.

Replace both $\phi$ factors by the normalized Gaussian $G$ of (13). The input is then a normalized product $\Psi_G$ proportional to $e^{-\pi(x^2+y^2)}$, since $c=\pi m^2$. Consequently
$$
                       \|\Psi-\Psi_G\|_2\le 2e^{-L/5}.         \tag{18}
$$
A small norm perturbation of this order would not by itself explain the sharp tail estimate, since $L=o(c)$. The transform estimate on p. 14 is essential.

We now approximate $\Psi$ to much higher accuracy by a finite-rank state while preserving (17) to exponential order.
