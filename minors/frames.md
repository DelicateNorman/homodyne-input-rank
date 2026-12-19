# 7. A product of leading singular values

At an interior point $z_0$ use a Schmidt expansion
$$
 U(z_0)=\sum_{l=1}^R s_l e_l\otimes f_l,\qquad
             s_1\ge\cdots\ge s_R>0,\quad s_{R+1}=0.
$$
Here $e_l$ and $f_l$ are orthonormal in the two factors. These vectors are in the spans of the translated band-limited factors. Let $P,Q$ project onto the respective first $k$ vectors. With $L_k(z)$ the product of the first $k$ singular values at $z$, put
$$
       \tau=s_{k+1}/s_k,\qquad
       u_i=(1-P)De_i,\quad v_i=(1-Q)Df_i\quad(i\le k),
$$
and $X=\sum_{i\le k}\|u_i\|^2$, $Y=\sum_{i\le k}\|v_i\|^2$.

**Local estimate.** If $\tau\le1/2$, there is a smooth lower support $h$ of $\log L_k$ at $z_0$ with
$$
                \bar\partial\partial h(z_0)\ge-\tau k\kappa. \tag{10}
$$
A lower support means $h\le\log L_k$ locally with equality at the point. This avoids differentiating singular frames even at coincidences within the first $k$.

For $t=z-z_0$ take the trial columns
$$
        E_i(t)=e_i+t u_i,\qquad F_j(t)=f_j+\bar t v_j.
$$
Put $C_{ij}(t)=\langle E_i(t)\otimes F_j(t),U(z_0+t)\rangle$. With $\Gamma_E,\Gamma_F$ their separate $k$-column Gram matrices take
$$
 h=\log|\det C|-\tfrac12\log\det\Gamma_E
                    -\tfrac12\log\det\Gamma_F .
$$
Orthonormalizing both families gives the modulus of the corresponding minor after exponentiation. This is at most $L_k$ by the singular value decomposition on the $k$th exterior power. At zero $C=S=\operatorname{diag}(s_1,\ldots,s_k)$.
