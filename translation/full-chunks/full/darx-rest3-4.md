#### 13.7 倒数系数均值的素数项（The prime terms of the reciprocal-coefficient mean）

记 $V$ 为 Fermat 三次四重体、$D=F^\vee$，并令 $\mu_{\mathbf{c}}(n)$ 为 $1/L(s,V_{\mathbf{c}})$ 的系数，其中中间上同调已归一化为权零。Wang 光滑均方中的素数项满足如下无条件界。

> **命题 13.8（Proposition 13.8）.** 对 $2\le M\le Z$ 与任意系数 $|b_p|\le1$，
> $$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\sum_{M\le p<2M}b_p\mu_{\mathbf{c}}(p)\right|^2\ll Z^6M.$$

对 [34, Conjectures 6.4, 6.7] 中 $\Phi_{\mathbf{c},1}$ 的素数系数，同样的估计成立。

**证明.** 略去 $V$ 的有限多个坏约化素数。在 $\mathbb{F}_p^6$ 上置
$$f_p(\mathbf{c})=p^{-3/2}\sum_{\mathbf{x}\in V(\mathbb{F}_p)}(\mathbf{1}_{\mathbf{c}\cdot\mathbf{x}=0}-1/p).$$
对 $p\nmid D(\mathbf{c})$，光滑三维簇的迹公式给出 $\mu_{\mathbf{c}}(p)=f_p(\mathbf{c})+O(p^{-1/2})$：射影空间部分的贡献为 $\#\mathbb{P}^3(\mathbb{F}_p)$，且 $\#V(\mathbb{F}_p)=\#\mathbb{P}^4(\mathbb{F}_p)+O(p^2)$。$\Phi_{\mathbf{c},1}$ 的归一化素数系数与 $\mu_{\mathbf{c}}(p)$ 也相差 $O(p^{-1/2})$。这些误差对每个 $\mathbf{c}$ 之和为 $O(\sqrt M)$。

先以 $f_p$ 在整个盒上界定均方。置 $W_0(\mathbf{x})=e^{6\pi}e^{-\pi\|\mathbf{x}\|_2^2}$，它在 $[-1,1]^6$ 上至少为 1。把整个非负量 $|\sum_pb_pf_p(\mathbf{c})|^2$ 乘以 $W_0(\mathbf{c}/Z)$，对 $\mathbf{c}\in\mathbb{Z}^6$ 求和，再展开，使用精确的 Fourier 恒等式
$$f_p(\mathbf{c})=p^{-5/2}\sum_{\substack{\mathbf{h}\bmod p,\ \mathbf{h}\ne0\\F(\mathbf{h})=0}}e_p(\mathbf{c}\cdot\mathbf{h}).$$
共有 $O(p^5)$ 个频率，故 Parseval 给出 $\sum_{\mathbf{c}\bmod p}|f_p(\mathbf{c})|^2\ll p^6$。模 $p$ 的任一剩余类上的高斯质量为 $O((1+Z/p)^6)$；由于 $p\le2Z$，每个带权对角元给出 $O(Z^6)$。对不同的 $p,q$，Fourier 项由整数向量 $\mathbf{t}\equiv q\mathbf{h}-p\mathbf{k}\pmod{pq}$ 参数化。这样的向量至多指定一对频率，且必须满足 $pq\mid F(\mathbf{t})$。零向量不可能出现。由 Poisson 求和，非对角贡献的绝对值为至多
$$\ll Z^6M^{-5}\sum_{p\ne q}\sum_{\substack{\mathbf{t}\ne0\\pq\mid F(\mathbf{t})}}\exp(-c\|\mathbf{t}\|^2/T^2),\qquad T=M^2/Z.$$
对 $F(\mathbf{t})\ne0$ 与 $\|\mathbf{t}\|\le2^jT$，由于 $T\le M$，整除 $F(\mathbf{t})$ 的有序素数对至多有 $O((1+j)^2)$ 个。所得和连同前面的因子为 $O(Z^6M^{-5}T^6)$，其中在 $T<1$ 时也用高斯衰减。这是 $O(M^7)$。在 $F(\mathbf{t})=0$ 处，Hua 八阶矩与四阶矩给出，只要该球半径至少为一，其中非零整数向量至多有 $O_\varepsilon((2^jT)^{7/2+\varepsilon})$ 个。对 $T\ge1$ 总贡献为 $O_\varepsilon(Z^6M^{-3}T^{7/2+\varepsilon})$，而对 $T<1$ 可取 $T$ 的任意高次幂。于是这些项也贡献 $O(Z^6M)$。

剩下的要在截面的坏素数处作比较。对 $\mathbf{c}\not\equiv0\pmod p$，每个超平面截面至多有孤立奇点，因为 Gauss 映射 $[x_i]\mapsto[x_i^2]$ 的纤维有限。奇异完全交的点计数界 [20] 在那里给出 $f_p(\mathbf{c})\ll\sqrt p$。在 $\mathbf{c}\equiv0\pmod p$ 处有 $f_p(0)\ll p^{5/2}$。实际的归一化局部系数在所有情形下都由 [34, (3.2)–(3.3)] 所界。因此坏素数处的修正被
$$C(\sqrt M\,\mathbf{1}_{p\mid D(\mathbf{c})}+M^{5/2}\mathbf{1}_{p\mid\mathbf{c}})$$
所界。若 $2M\le\sqrt Z$，对 $p$ 以及对不同素数的 $pq$ 作完全剩余计数，给出 $\#\{\mathbf{c}:p\mid D(\mathbf{c})\}\ll Z^6/p$ 与双素数界 $\ll Z^6/(pq)$。这里 $D$ 模 $p$ 有 $O(p^5)$ 个零点。对坐标可除性指示函数，在同样的界中使用 $p^6$ 与 $(pq)^6$。展开平方后，它们的总和为 $O(Z^6M)$。在互补范围内，每个满足 $0<|D(\mathbf{c})|\ll Z^{\deg D}$ 的 $\mathbf{c}$ 在 $[M,2M)$ 中只有 $O(1)$ 个素因子。Cauchy 不等式于是把修正归结为同样的单素数计数，而后者对 $p\le2Z$ 仍成立。 □

Wang 猜测的 $\Phi_{\mathbf{c},1}$ 光滑均值可到 $N=Z^3$，且包含合数指标。在非对角计算中，无限制的几何迹在原点处等于 $f_p(0)\asymp p^{5/2}$。带正的素数权重时，这一单个被排除的向量已对扩展均值贡献 $M^7/(\log M)^2$ 阶的量。超出盒尺度的估计必须在取 Fourier 绝对值之前去掉这种集中。

#### 13.8 倒数均值中的粗糙模数（Rough moduli in the reciprocal mean）

素数均值可推广到所有具有大素因子的模数，包括素数幂。写 $P^-(1)=\infty$，并令 $P^-(n)$ 为 $n>1$ 的最小素因子。令 $a_{\mathbf{c}}(n)$ 表示 $\mu_{\mathbf{c}}(n)$ 或 [34, (1.6)] 中 $\Phi_{\mathbf{c},1}$ 的系数。

> **定理 13.9（Theorem 13.9）.** 对每个固定的 $0<\eta<1$、$2\le M\le Z$ 与 $|b_n|\le1$，
> $$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\sum_{\substack{M\le n<2M\\P^-(n)\ge Z^\eta}}b_na_{\mathbf{c}}(n)\right|^2\ll_\eta Z^6M.$$

**证明.** 可取 $Z$ 相对 $\eta$ 充分大，使这些粗糙素数对 $V$ 都是好约化。对无平方因子 $n$ 置 $f_n=\prod_{p\mid n}f_p$，其中 $f_p$ 如命题 13.8 的证明中所定义。先考虑整数仿射算术级数 $\mathbf{c}=\mathbf{a}+d\mathbf{z}$。对 $\mathbf{a},d$、$1\le B\le X\le2Z$ 与 $|u_n|\le1$ 一致地，我们断言
$$\sum_{\|\mathbf{z}\|_\infty\le X}\left|\sum_{\substack{B\le n<2B,\ n\ \text{无平方因子}\\(n,d)=1,\ P^-(n)\ge Z^\eta}}u_nf_n(\mathbf{a}+d\mathbf{z})\right|^2\ll_\eta X^6B. \tag{53}$$
该断言允许边与 $X$ 相当的盒，以及下端点介于 $1/2$ 与 $1$ 之间的区间。对每个 $p$，$|f_p|^2$ 的均值为 $p^{-5}\#\{\mathbf{h}\ne0:F(\mathbf{h})=0\}=1+O(p^{-2})$（由光滑射影计数可得）。它界定了 $|f_p|^2$ 的所有归一化 Fourier 系数的绝对值。于是这些界在任意素数集上的乘积有界。在展开之前用 $W_0(\mathbf{z}/X)$ 优控 (53) 中完整的非负平方。由于 $(n,d)=1$，该算术级数置换模 $n$ 的类，完全平方和为 $O(n^6)$。每个类上的高斯质量为 $O((1+X/n)^6)$。因 $n\le2X$，完成后的对角为 $O(X^6B)$。平移盒的中心不改变以上任一个界。

对不同 $n,m$，写 $g=(n,m)$、$n=gu$、$m=gv$、$Q=B/g$，故 $u,v\asymp Q$。在 $g$ 的素因子处取前面关于 $|f_p|^2$ 的 Fourier 系数的界。在 $uv$ 的每个素因子处，归一化 Fourier 系数在 $F$ 的非零零点上为 $p^{-5/2}$，在其余处为零。算术级数中的平移引入绝对值为 1 的相位，其伸缩以纯量置换这些频率。对带权项应用 Poisson 求和，把非对角协方差的绝对总和界为
$$X^6\sum_gQ^{-5}\sum_{u,v}\sum_{\substack{\mathbf{t}\in\mathbb{Z}^6\setminus\{0\}\\uv\mid F(\mathbf{t})}}\exp(-c\|\mathbf{t}\|^2/T^2),\qquad T=B^2/(gX).$$
事实上周期为 $guv$，且每个 $\mathbf{t}$ 唯一确定所有局部频率。至少有一个素数只属于 $n,m$ 中的一个，故 $\mathbf{t}=0$ 不贡献。这里 $u,v$ 互素，所示的所有除子都是 $Z^\eta$-粗糙的。当 $0<|F(\mathbf{t})|\ll(2^jT)^3$ 时，合格的有序对 $(u,v)$ 至多 $\exp(O_\eta(1+j))$ 个：把整除 $F(\mathbf{t})$ 的每个粗糙素数分配给 $u$、$v$ 或两者皆不。高斯因子吸收此界。非零值的贡献至多为
$$\ll_\eta X^6\sum_gQ^{-5}T^6\ll_\eta B^7\sum_{\substack{g\le2B\\P^-(g)\ge Z^\eta}}1/g\ll_\eta B^7.$$
对最后这个和，Euler 乘积由 Mertens 定理在 $[Z^\eta,4Z]$ 上界定。当 $T<1$ 时，同一格点高斯界由远离原点的指数衰减同样有效。

当 $F(\mathbf{t})=0$ 时，六阶矩把高斯计数界为 $O(T^{7/2+1/4})$（$T\ge1$），而在 $T<1$ 时可由 $T$ 的任意高次幂界定。对每个 $g$ 有 $O(Q^2)$ 对 $u,v$。由于 $T\le Q$ 且 $Q\ge1/2$，贡献为 $\ll X^6\sum_{g\le2B}(B/g)^{3/4}\ll X^6B$。这证明了 (53)。

在截面的好素数处，迹公式给出 $a_{\mathbf{c}}(p)=f_p(\mathbf{c})+h_p$，其中 $h_p$ 与 $\mathbf{c}$ 无关，且 $h_p=O(p^{-1/2})$。对两种系数选择都成立，因为它们在 $p$ 处的差与 $\mathbf{c}$ 无关。[34, (3.2)–(3.3)] 中的局部权界与上面所用的奇异点计数界给出
$$a_{\mathbf{c}}(p)=f_p(\mathbf{c})+h_p+e_p(\mathbf{c}),\qquad|e_p(\mathbf{c})|\ll\sqrt p\,\mathbf{1}_{p\mid D(\mathbf{c})}+p^{5/2}\mathbf{1}_{p\mid\mathbf{c}}.$$
置 $e_1=1$，并对无平方因子 $s$ 置 $e_s=\prod_{p\mid s}e_p$。在 $D(\mathbf{c})\ne0$ 处满足 $e_s(\mathbf{c})\ne0$ 的粗糙无平方因子 $s$ 只有 $O_\eta(1)$ 个，因为 $|D(\mathbf{c})|\ll Z^{\deg D}$。先用 $f_p+e_p$ 展开无平方因子乘积。在这个有界的 $s$ 集合上用 Cauchy 不等式，把所求的平方均值归结为
$$\ll_\eta\sum_s\sum_{D(\mathbf{c})\ne0}|e_s(\mathbf{c})|^2\left|\sum_{r\asymp M/s}u_{sr}f_r(\mathbf{c})\right|^2,$$
其中 $r$ 无平方因子、粗糙且与 $s$ 互素，$s$ 无平方因子且粗糙。在每个模 $s$ 的剩余类上，用前面指示函数优控的平方之积来界定 $|e_s|^2$。由中国剩余定理，它们在各类上的和至多为 $C^{\omega(s)}s^6$：对素数 $p$，判别式有 $O(p^5)$ 个零点，而全零类的权为 $O(p^5)$。于是对每个类以 $X\asymp Z/s$ 应用 (53)，每个 $s$ 花费 $\ll_\eta Z^6(M/s)C^{\omega(s)}$。这些粗糙的 $s\le2M$ 上 $C^{\omega(s)}/s$ 之和只依赖于 $\eta$ 而有界。阶为一的端点尺度由 (53) 中的单项界覆盖。

现在可以恢复常数 $h_p$：对它们的无平方因子乘积 $h_t$ 作展开。由同一有界 Euler 乘积，Minkowski 不等式在均值的平方根中花费因子 $\sum_t|h_t|/\sqrt t\ll_\eta1$。这建立了无平方因子模数的结论，且对系数可加任意进一步的支撑限制。最后把每个 $n=br$ 唯一地分解，其中 $b$ 平方满、$r$ 无平方因子且 $(b,r)=1$。对粗糙的 $n\le2Z$，由一致局部权界与 Euler 因子的有界次数有 $|a_{\mathbf{c}}(b)|\ll_\eta1$。最后应用一次 Minkowski 不等式花费
$$\sum_{\substack{b\le2M\ \text{平方满}\\P^-(b)\ge Z^\eta}}b^{-1/2}\le\prod_{Z^\eta\le p\le2M}\left(1+\frac{p-1}{1-p^{-1/2}}\right)\ll_\eta1.$$
这完成了证明。 □

> **定理 13.10（Theorem 13.10）.** 存在绝对常数 $C$，使得对 $2\le M\le Z$ 与 $|b_n|\le1$，完整无限制的短均值满足
> $$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\sum_{M\le n<2M}b_na_{\mathbf{c}}(n)\right|^2\ll Z^6M(\log(2Z))^C.$$

**证明.** 我们给出替代前述证明中“粗糙性”的两个估计。首先，对每个固定的 $A$ 存在 $C_A$，使
$$\sum_{\substack{\|\mathbf{t}\|_\infty\le T\\F(\mathbf{t})\ne0}}\tau(|F(\mathbf{t})|)^A\ll_A T^6(\log(2T))^{C_A}\qquad(T\ge1). \tag{54}$$
对 $1\le k\le6T^3$ 有 $\tau(k)^A\ll_A\sum_{d\mid k,\ d\le T}\tau(d)^{B_A}$，其中常数 $B_A$。事实上，超过 $T$ 的素因子在 $T\ge2$ 时贡献有界因子。把其余素因子连同重数依次分成乘积至多 $T$ 的极大块。两个相邻块的乘积超过 $T$，故块的个数有界。$\tau$ 的次可乘性便证明了该断言。$F$ 模 $d$ 的零点个数为 $O(d^5)$。在 $p>3$ 处非零零点光滑地提升，在第一层有 $p^5+O(p^3)$ 个本原解。若所有坐标都被 $p$ 整除，提出 $p$ 会把层数降三。在零点数与 $p^{5j}$ 的比值中，这一项对 $j\ge3$ 有乘子 $p^{-3}$，从而在每一层给出局部界 $1+O(p^{-2})$。在 $p=3$ 处，固定模三的一个单位坐标。它在 $x=r+3z$ 上的立方为 $r^3+9(r^2z+3rz^2+3z^3)$，其中括号内的表达式在每一层都是置换。这便一致地界定了本原局部比值；同样的伸缩也界定完整比值。在 $p=2$ 处，每个模二的非零解都有一个单位偏导数。其光滑提升连同零剩余的同一深度三递推，在所有深度给出有界比值（前两层是有限的）。把模 $d\le T$ 的盒补全，并按其 Euler 乘积对 $\tau(d)^{B_A}/d$ 求和，便证明了 (54)。

在 (53) 中，$F(\mathbf{t})\ne0$ 时可能的数对 $u,v$ 的个数由 $\tau(|F(\mathbf{t})|)^2$ 界定。用 (54) 与 $\sum_{g\le2B}1/g\ll\log(2B)$，便得到同样的估计，只是右端多一个 $\log(2Z)$ 的固定幂，且不再要求素因子的下界。$F(\mathbf{t})=0$ 处的论证已经对所有 $g$ 求和。

其次，前述证明的局部误差满足
$$\sum_{a\bmod p}\ \sup_{\substack{\mathbf{c}\equiv a\ (p)\\D(\mathbf{c})\ne0}}|e_p(\mathbf{c})|^2\ll p^5. \tag{55}$$
在 $\mathbb{A}^6$ 中一个余维至少二的闭子集之外，对偶簇的一个点给出只有一个通常二重点、没有其他奇点的截面。为看清这一点，去掉对偶簇的奇异轨迹及其与坐标超平面的交。Gauss 对偶在那里给出唯一的接触点。若其坐标全非零，则 $F$ 的对角 Hessian 非退化，且在其切超平面上的根空间正是接触直线，从而证明了通常性。这些陈述在所有充分大的特征下成立。由唯一性，接触点在 $\mathbb{F}_p$ 上有理。从该点作投影，把截面写成 $x_0Q_2(\mathbf{x})+Q_3(\mathbf{x})=0$，其中 $Q_2$ 是 $\mathbb{P}^3$ 中的光滑二次曲面。曲线 $C=(Q_2=Q_3=0)$ 是光滑的：其两个梯度之间的一个线性依赖会给出原截面的第二个奇点。作为完全交它几何连通，因而几何不可约，且亏格为四。对投影直线上的点计数恰好给出
$$1+\#\mathbb{P}^3(\mathbb{F}_p)-\#Q_2(\mathbb{F}_p)+p\#C(\mathbb{F}_p)=\#\mathbb{P}^3(\mathbb{F}_p)+O(p^{3/2}).$$
因此 $e_p=O(1)$ 在通常单节点轨迹上成立，而该轨迹有 $O(p^5)$ 个点。在对偶的其余 $O(p^4)$ 个非零剩余向量上有 $e_p=O(\sqrt p)$，由孤立奇点处的界得到。原点到平方的贡献为 $O(p^5)$。这证明了 (55)。

对一个固定的非奇异截面，对前述证明中的除子和应用带权 Cauchy，权取 $1/s$：$\sum_{s\mid D(\mathbf{c})}1/s\ll\log(2Z)$。互补的权 $s$ 由 (55) 偿付：模 $s$ 的各剩余类上的平方优控之和现在至多为 $C^{\omega(s)}s^5$ 而非 $C^{\omega(s)}s^6$。剩下的和 $\sum_{s\le2M}C^{\omega(s)}/s$ 贡献对数的一个幂。恢复确定性素数项与平方满部分会经由同样的 Euler 乘积再花费固定的对数幂，因为 $a_{\mathbf{c}}$ 的所有素数幂系数都一致有界：倒数局部因子是次数固定、倒数根有界的多项式。有限多个被排除的素数也可以用有界代价分离出来。这证明了该定理。 □

#### 13.9 盒尺度以下的一个无对数均值（A log-free mean below the box scale）

Wang 的 $\Phi_{\mathbf{c},1}$ 中的两个修正控制来自素数平方与素数处均值的贡献。记其系数为 $A_{\mathbf{c}}(n)$。

> **定理 13.11（Theorem 13.11）.** 固定 $0<\sigma<1$。对任意 $|b_n|\le1$ 与 $2\le M\le Z\exp(-(\log(2Z))^\sigma)$ 有
> $$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\sum_{M\le n<2M}b_nA_{\mathbf{c}}(n)\right|^2\ll_\sigma Z^6M.$$

**证明.** 对所有充分大的素数置 $G_{p,0}=1$、$G_{p,1}=f_p$；对 $e\ge2$，令 $G_{p,e}$ 在好约化剩余类上等于 $A_{\mathbf{c}}(p^e)$，在其余处为零。这些函数只依赖于 $\mathbf{c}\bmod p$。存在固定的 $R$，使 $G_{p,e}$ 与 $A_{\mathbf{c}}(p^e)$ 在 $e>R$ 时为零；$e\ge2$ 的那些一致有界。写 $G_n=\prod_{p^e\|n}G_{p,e}$。对剩余向量取期望，有
$$\mathbb{E}G_{p,1}=0,\qquad\mathbb{E}|G_{p,1}|^2=1+O(p^{-2}),\qquad\mathbb{E}G_{p,2}=O(p^{-1}). \tag{56}$$
只有最后一个断言需要额外输入。[34] 的 (6.5)–(6.10) 是无条件有限域估计。无限制倒数在 $p^2$ 处的均值为 $1+O(p^{-1})$，通过零延拓限制到好约化时也是如此。因子 $1/\zeta(2s)$ 减去好约化概率 $1+O(p^{-1})$。$1/L(s,V)$ 的平移贡献 $O(p^{-1})$，因为其素数系数为 $O(p^{-1/2})$，而无限制倒数的受限素数均值为 $O(p^{-1/2})$。

我们断言：$G_n$ 在算术级数 $\mathbf{c}=\mathbf{a}+d\mathbf{z}$（$\|\mathbf{z}\|_\infty\le X$）上满足一个无对数几何均值，其中 $n\asymp B$ 与 $d$ 互素、$B\ge1/2$，只要 $1\le X\ll Z$ 且 $X/B\gg\exp(\frac13(\log(2Z))^\sigma)$。其界为 $O_\sigma(X^6B)$，对算术级数与有界系数一致。展开前，先用在整个格点上插入 $W_0(\mathbf{z}/X)$ 的办法优控整个平方多项式。平移给出单位相位，与 $d$ 互素的伸缩置换剩余。我们估计所得带权 Fourier 贡献的绝对值。

对零 Fourier 模，置 $m_p(e,f)=|\mathbb{E}G_{p,e}\overline{G_{p,f}}|$。令 $h_p(e,f)=m_p(e,f)$，但 $h_p(1,1)=\max(0,m_p(1,1)-1)$。则
$$m_p(e,f)\le\sum_{j=0}^{\min(e,f)}h_p(e-j,f-j),\qquad\prod_p\sum_{e,f\ge0}\frac{h_p(e,f)}{p^{(e+f)/2}}<\infty.$$
事实上 (56) 处理了 $e+f\le2$，而更高项有界且总次数至少为三。以 $h(u,v)=\prod_ph_p(v_p(u),v_p(v))$，$n,m\asymp B$ 上完全绝对均值的二重和至多为
$$\sum_{u,v}h(u,v)\#\{j:ju,jv\asymp B\}\ll B\sum_{u,v}\frac{h(u,v)}{\sqrt{uv}}\ll B.$$
经高斯 Poisson 求和后这给出 $O(X^6B)$。

对非零 Fourier 模，令 $U$ 为 $nm$ 中总重数为一的素数之积，$V$ 为整除它的其余素数之积。则 $UV^2\le4B^2$，周期为 $UV$，且在 $\mathbf{t}$ 所指定的频率处归一化 Fourier 系数的模至多为 $U^{-5/2}C^{\omega(V)}$。事实上由 $f_p$ 的 Fourier 公式，$U$ 的素数要求 $U\mid F(\mathbf{t})$；$V$ 的每个素数由 Cauchy 不等式与有界二阶矩界定。算术级数中的平移与单位伸缩保持这些事实。对固定的 $V$，其指数对的选法至多 $C^{\omega(V)}$ 种。取 $U\asymp U_0$ 按二进方式，$U_0\ll B^2/V^2$，并置 $T=U_0V/X$。当 $F(\mathbf{t})\ne0$ 时，$U$ 的选择及其在 $n,m$ 之间的分配方式数 $\ll\tau(|F(\mathbf{t})|)^2$。由 (54)，所得和为
$$\ll X^6(\log(2Z))^C\sum_{V\le2B}C^{\omega(V)}\sum_{U_0}U_0^{-5/2}T^6\ll B^7(\log(2Z))^{C'}.$$
高斯衰减处理所有二进伸缩，$T<1$ 时亦然。在 $F(\mathbf{t})=0$、$\mathbf{t}\ne0$ 处，对 $T\ge1$ 用立方六阶矩 $O(T^{7/2+1/4})$，对 $T<1$ 用高斯衰减。$U\asymp U_0$ 的分配方式的无限制计数为 $O(U_0\log(2U_0))$。写 $\alpha=1/4$，所得界为
$$\ll X^6(\log(2Z))^C X^{-7/2-\alpha}B^{4+2\alpha}\sum_{V\le2B}C^{\omega(V)}V^{-1/2-\alpha}\ll X^6B(B/X)^{7/2+\alpha}(\log(2Z))^{C'}.$$
$B$ 与 $X$ 之间的间隙在两个估计中吸收了所有对数，从而证明了该几何均值。

在好约化素数处，精确差 $A_{\mathbf{c}}(p)-f_p(\mathbf{c})$ 为 $p^{-5/2}$：固定的四重体项被平移后的倒数抵消，且 $\#\mathbb{P}^4/p-\#\mathbb{P}^3=1/p$。对每个 $e\ge1$ 写
$$A_{\mathbf{c}}(p^e)=G_{p,e}+\mathbf{1}_{e=1}p^{-5/2}+E_{p,e}(\mathbf{c}).$$
最后一项支撑在 $p\mid D(\mathbf{c})$ 上。其平方在升链上的上确界的剩余均值为 $O(1/p)$，$e=1$ 时由 (55)，$e\ge2$ 时由有界性。对每个 $e$，$\mathbb{E}(\mathbf{1}_{p\mid D}|G_{p,e}|^2)$ 也有同样的界，由 (55) 证明中的三个分层得到。确定性常数可以放到一边：对它们的素数之积 $t$ 展开，并在最终估计中使用 Minkowski 不等式，至多花费 $\sum_tt^{-3}<\infty$。

把余下的多项式按使用 $E_{p,e}$ 的那部分 $d$ 展开。其互补因子 $r$ 与 $d$ 互素。置 $\theta=1-\sigma/4$ 与 $Y=\exp(\frac12(\log(2Z))^\sigma)$。在 $D(\mathbf{c})\ne0$ 上，按 $d$ 的带权 Cauchy 不等式花费
$$\sum_{d\mid|D(\mathbf{c})|^R}d^{-\theta}\ll_\sigma1+\sum_{d'\le Y}(d')^{-\theta}\mathbf{1}_{\operatorname{rad}(d')\mid D(\mathbf{c})}.$$
事实上 $Y$ 以上的尾部至多为 $Y^{-\sigma/4}\prod_{p\mid D}(1-p^{-1+\sigma/2})^{-1}$。由于 $|D|\ll Z^{\deg D}$，在 $p=\log(2Z)$ 处拆分可把该乘积的对数界为 $O_\sigma((\log(2Z))^{\sigma/2})$。平方上互补的 Cauchy 权为 $d^\theta$。

对最后这个和中的每个 $d'$，从 $r$ 中分离出支撑在 $d'$ 的素数上的因子 $k$。其指数至多为 $R$，故对 $k$ 作 Cauchy 至多花费 $(R+1)^{\omega(d')}$。在模 $l=\operatorname{rad}([d,d'])$ 的每个类中，余下的 $G$-多项式具有互素指标与长度 $B\asymp M/(dk)$。其盒尺度为 $X\asymp Z/l$，且对大 $Z$ 有 $l\le2MY<Z$，因此 $X/B\gg Z/(MY)$ 如所需。没有可能指标的剩余可以略去。由 $E_d$、$G_k$ 与所指判别式可除性给出的平方局部优控，在这些类中的联合均值至多为 $C^{\omega(l)}/l$：在 $d$ 的每个素数处用误差界，在 $d'$ 的每个其他素数处用受限 $G$ 界。在所得估计中去掉 $1/k$，便留下总和至多
$$\ll_\sigma Z^6M\sum_{d,d'\ge1}\frac{C^{\omega(d)+\omega(d')}}{d^{1-\theta}(d')^\theta\operatorname{rad}([d,d'])}.$$
该 Euler 乘积收敛：$p$ 处最低的非恒定项为 $O(p^{-2+\theta}+p^{-1-\theta}+p^{-2})$。被略去的固定素数及其幂贡献有界因子。定理随之成立。 □

对 [34, Conjecture 6.4] 的 Mellin 表述，令 $f$ 在闭带 $0\le\Re s\le2$ 上整且速降，并置
$$H_f^2=\sup_{0\le u\le2}\int_{\mathbb{R}}(1+|t|)^2|f(u+it)|^2\,\mathrm{d}t.$$
对 $1<\sigma_0<2$ 与 $1\le N\le Z^{5/6-\varepsilon}$ 我们得到
$$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\frac1{2\pi i}\int_{(\sigma_0)}\Phi_{\mathbf{c},1}(s)f(s)N^s\,\mathrm{d}s\right|^2\ll_\varepsilon Z^6NH_f^2.$$
常数对 $f,N,Z,\sigma_0$ 一致。每个倒数 Euler 多项式次数有界、归一化根有界（如 [34, (1.6), (3.2)–(3.3)]），故绝对 Dirichlet 级数在初始直线上收敛。在那里展开，并把单个核 $W_f(x)=(2\pi i)^{-1}\int_{(\sigma_0)}f(s)x^{-s}\,\mathrm{d}s$ 的围道移到直线 0 与 2。带上的速降去掉水平积分。Cauchy 不等式给出 $|W_f(n/N)|\ll H_f\min(1,(N/n)^2)$。在 $Z\exp(-(\log(2Z))^{1/2})$ 以下按二进方式对定理 13.11 求和，在均值的平方根中得到 $O(Z^3N)$，其中范数因子被压掉。在该尺度以上，$B$ 处的二进块其平方根均值为
$$\ll_\delta\min(Z^{1/2}B^{3+\delta},Z^3B^{1+\delta}).$$
对第一个界，把族盒放大到 $Y=B^{1+\delta/4}$。系数只依赖于射影超平面。在每条高度 $h\le Z$ 的本原整数射线上，两个重数之比为 $\lfloor Z/h\rfloor/\lfloor Y/h\rfloor\ll Z/Y$，故定理 13.11 在平方均值中获得这个因子。另一个界由 $A_{\mathbf{c}}(n)$ 上的一致除数估计得到。在 $B=Z^{5/4}$ 之前用第一个界、其后用第二个界，花费 $O_\delta(N^2Z^{7/4+2\delta})$。取 $\delta$ 相对 $\varepsilon$ 足够小，便证明了所述范围。

在超平面截面 $L$-函数的自守性与 GRH 下，这最后一个“所有检验函数”的结论对 $N\le Z^{1-\varepsilon}$ 成立。为界定尾部，插入固定的光滑二进分解 $\psi(n/B)$。把逆 Mellin 权写在直线 $\Re s=2$ 上，而把二进截断写在第二条积分线 $z$ 上。把后者移到 $\Re(s+z)=1/2+\delta$。[34, Proposition 3.2] 中倒数的标准右半平面界，连同在那里绝对收敛的固定平移因子，给出每个截面 $O_\delta(Z^{O(\delta)}RB^{1/2+\delta}(N/B)^2)$ 的界，再乘以 $H_f$。事实上 $\psi$ 的 Mellin 变换速降，且 $\int|f(2+it)|(1+|t|)^\delta\,\mathrm{d}t$ 由该范数控制。对直到 $Z^{1-\varepsilon/2}$ 的二进块使用无条件估计；超过此点后 $B/N\ge Z^{\varepsilon/2}$ 吸收损失。
