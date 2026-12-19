# 8. Variation of the minor

Use indices $1\le i,j\le k$ and $1\le l\le R$. Set
$$
 A_{il}=\langle e_i,De_l\rangle,\quad
 B_{jl}=\langle f_j,Df_l\rangle,\quad
 J_{il}=\langle u_i,e_l\rangle,\quad
 H_{jl}=\langle v_j,f_l\rangle .
$$
In this local calculation $B$ denotes a matrix. Use subscripts $0,1$ for the leading and remaining columns, and write $S_1=\operatorname{diag}(s_{k+1},\ldots,s_R)$. Thus $J_0=H_0=0$. Denote the Gram matrices of the $u_i$ and $v_i$ by $G_u,G_v$.

Equation (8) and the conjugate linearity in the test vector give at $t=0$
$$
      \partial C=A_0 S,\qquad \bar\partial C=S B_0^{\mathsf T}.
$$
For clarity, for each singular term the first test pairing has constant entry $\delta_{il}$, $\partial$ entry $A_{il}$, $\bar\partial$ entry $J_{il}$ and mixed entry $\langle u_i,De_l\rangle$. In the second pairing the roles of $\partial,\bar\partial$ are interchanged. Hence
$$
 \begin{aligned}
 \bar\partial\partial C={}&A_0 S B_0^{\mathsf T}
                       +G_u S+S G_v^{\mathsf T}\\
                       &+ A_1 S_1 B_1^{\mathsf T}
                            +J_1 S_1 H_1^{\mathsf T}.
 \end{aligned}
$$
The log determinant derivative subtracts $A_0 S B_0^{\mathsf T}$ before tracing against $S^{-1}$. Take the real part for the log modulus. Since $\Gamma_E=1+|t|^2G_u$ and likewise for $F$, this gives
$$
 \bar\partial\partial h
   =\tfrac12(X+Y)+\operatorname{Re}\operatorname{tr}
       S^{-1}\big(A_1 S_1 B_1^{\mathsf T}+J_1 S_1 H_1^{\mathsf T}\big).
                                                               \tag{11}
$$
The last term inside the parentheses comes from moving **both** test families. The transposes here are ordinary transposes.
