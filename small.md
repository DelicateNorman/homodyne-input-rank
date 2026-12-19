# 9. Two bounds on the translated determinant

**On a real segment.** Replacing $B$ by $F_0$ in (9) gives the zero determinant almost everywhere for each real $z$: its entries come from $A_0(v_i+z/2,w_j-z/2)/\sqrt2$, a kernel of rank at most $r$. Null sets pull back to null sets on the full box. Before the exponential normalization, the difference has norm at most
$$
              k!\,k\,2^{k-1}\|B-F_0\|_2
$$
for large $c$, by telescoping each product and using the volume-preserving changes on p. 8. Real shifts preserve full norms. Choose $a>0$ small enough that $2a<1$ and $k I(2a)<\sigma_0/4$. For all $d<a$, (6) gives
$$
            \sup_{z\in[-a,a]}\|M(z)\|\le e^{-\sigma_0 c/2}       \tag{10}
$$
eventually. This propagation segment is independent of $d$.

**On a complex neighborhood.** Fix a connected compact neighborhood $K$ of the straight segment from zero to $z_*=1+i/4$ in $\Omega$, with room for a disk at each end. Take $a$ smaller if needed. All sufficiently small shifts stay in a larger compact subset of $\Omega$. The norm of each normalized term in (9) is bounded by $e^{o(c)}$ times the supremum of
$$
 \exp\!\left(c\operatorname{Re}\sum_i
           [I(z+t_i)-I(z+t_{i\pi(i)})]\right).                \tag{11}
$$
Indeed use (4) on the lifted factors and p. 8. The constant and linear Taylor terms cancel since $\sum_i t_{i\pi(i)}=\sum_i t_i$. Uniformly on $K$,
$$
                 \|M(z)\|\le\exp(C_K k d^2 c+o(c)),             \tag{12}
$$
with $C_K$ independent of $d,w_0$ and $c$ for fixed small shifts.
