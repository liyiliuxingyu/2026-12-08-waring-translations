### 5. 纤维上的大值（Large values on a fibre）

下述命题是 [12, Proposition 3.2]，其中把关于完全指数和的假设单独分离出来，并给出显式常数。我们给出其证明。

该论证属于 Halász 与 Montgomery 在 Dirichlet 多项式理论 [18, 29] 中引入的类型；见 [30, Chapter 8]。在他们的方法中，Dirichlet 多项式 $\sum_{n\leqslant N}a_nn^{-it}$ 取大值的点数是借助对偶性来估计的：用双线性形式，其系数为各差 $t_r-t_{r'}$ 处的和 $\sum_{n\leqslant N}n^{-i(t_r-t_{r'})}$，而对 $r\neq r'$ 的系数逐个估计。这里，所讨论的点落在映射 $\alpha\mapsto m^k\alpha$ 的一个纤维上，系数是下文 (5.3) 中 Gram 矩阵 $K$ 的元素，而它们是这些点之差处的完全指数和，这些差是有理数，分母整除 $m^k$。分母 $q>X$ 的那些元素按假设很小，并像经典情形那样逐个估计。分母 $q\leqslant X$ 的那些元素并不小，但它们构成一个循环矩阵的主子矩阵，而该循环矩阵的范数可以算出来。如同经典情形，结果是关于大值个数的一个具有大筛法品质的界，此处为 $O(W^2)$，其适用的 $W$ 范围受逐项估计的限制。

**命题 5.1.** 设 $k,J,X,m$ 如 §4，并设 $W\geqslant 1$。假设存在数 $\delta_F>0$ 与 $C_F\geqslant 1$，使得只要 $q\mid m^k$、$q>X$ 且 $(a,q)=1$，就有
$$\Big|\sum_{\substack{n\leqslant X\\ (n,m)=1}}e\Big(\frac{an^k}{q}\Big)\Big|\leqslant C_FX^{1-\delta_F},\tag{5.1}$$
并且
$$8C_FW^2\leqslant X^{\delta_F}.\tag{5.2}$$
设 $(c_n)_{n\leqslant X}$ 为复数，满足 $\sum_n|c_n|^2\leqslant X$。则对每个 $\beta\in\mathbb{T}$，满足 $m^k\alpha=\beta$ 且
$$\Big|\sum_{\substack{n\leqslant X\\ (n,m)=1}}c_ne(\alpha n^k)\Big|\geqslant\frac{X}{2W}$$
的 $\alpha\in\mathbb{T}$ 的个数至多为 $C_1W^2$，其中 $C_1=C_1(J):=16k^J(2k+1)^J$。

**证明.** 设 $\beta_0\in[0,1)$ 代表 $\beta$。方程 $m^k\alpha=\beta$ 的解为 $\alpha_j:=(\beta_0+j)/m^k$，$j\in\mathbb{Z}/m^k\mathbb{Z}$。设 $H$ 为那些使所讨论的和的模至少为 $X/(2W)$ 的 $j$ 的集合。令 $U:=\{n\leqslant X:(n,m)=1\}$，并考虑矩阵 $V:=\big(e(\alpha_jn^k)\big)_{j\in H,\,n\in U}$ 与向量 $c:=(c_n)_{n\in U}$。则
$$\frac{\#H\cdot X^2}{4W^2}\leqslant\|Vc\|_2^2\leqslant\|V\|_{op}^2\|c\|_2^2\leqslant X\|VV^*\|_{op}.\tag{5.3}$$
Gram 矩阵 $K:=VV^*$ 的元素为
$$K_{ij}=\sum_{n\in U}e\big((\alpha_i-\alpha_j)n^k\big)=w(i-j),\qquad\text{其中 } w(h):=\sum_{n\in U}e\Big(\frac{hn^k}{m^k}\Big)$$
（$h\in\mathbb{Z}/m^k\mathbb{Z}$）。

对 $h\in\mathbb{Z}/m^k\mathbb{Z}$，令 $q(h):=m^k/(h,m^k)$ 为 $h/m^k$ 的既约分母。我们写 $w=w_{\leqslant}+w_{>}$，其中当 $q(h)\leqslant X$ 时 $w_{\leqslant}(h):=w(h)$，否则 $w_{\leqslant}(h):=0$；相应地 $K=K_{\leqslant}+K_{>}$；对角元素（$h=0$、$q(h)=1$）属于 $K_{\leqslant}$。由于 $w(-h)=w(h)$ 且 $q(-h)=q(h)$，矩阵 $K_{\leqslant}$ 与 $K_{>}$ 都是 Hermite 的。

$K_{>}$ 的每个元素要么是 $0$，要么是一个如 (5.1) 中的和，故其模至多为 $C_FX^{1-\delta_F}$。由于 $K_{>}$ 是 Hermite 的，其算子范数至多为各行 $\ell^1$ 范数的最大值，于是
$$\|K_{>}\|_{op}\leqslant\#H\cdot C_FX^{1-\delta_F}.\tag{5.4}$$
矩阵 $K_{\leqslant}$ 是循环矩阵 $\widetilde K:=\big(w_{\leqslant}(i-j)\big)_{i,j}$ 的一个主子矩阵，该循环矩阵的行与列以 $\mathbb{Z}/m^k\mathbb{Z}$ 为指标，且出于同样的理由是 Hermite 的。因此 $\|K_{\leqslant}\|_{op}\leqslant\|\widetilde K\|_{op}=\max_t|\lambda_t|$，其中 $\lambda_t$ 是 $\widetilde K$ 的特征值。向量 $(e(jt/m^k))_j$（$t\in\mathbb{Z}/m^k\mathbb{Z}$）构成特征向量的正交基，并且
$$\lambda_t=\sum_{h\bmod m^k}w_{\leqslant}(h)e\Big(-\frac{ht}{m^k}\Big)=\sum_{n\in U}\sum_{\substack{q\mid m^k\\ q\leqslant X}}\sum_{\substack{b\bmod q\\ (b,q)=1}}e\Big(\frac{b(n^k-t)}{q}\Big),$$
这里我们按 $q=q(h)$ 对 $h$ 排序，并写 $h/m^k=b/q$。最内层的和是 Ramanujan 和，它等于 $\sum_{d\mid(q,n^k-t)}d\mu(q/d)$。因此
$$\lambda_t=\sum_{\substack{q\mid m^k\\ q\leqslant X}}\sum_{d\mid q}\mu(q/d)\,d\,\#\{n\in U:n^k\equiv t\ (\mathrm{mod}\ d)\}.$$
设 $d\mid m^k$ 且 $d\leqslant X$。$d$ 的每个素因子都整除 $m$ 且为奇数，而每个 $n\in U$ 都与 $d$ 互素。由于奇素数幂的既约剩余类群是循环群，同余式 $y^k\equiv t\ (\mathrm{mod}\ d)$ 在 $(y,d)=1$ 时模 $d$ 至多有 $k^J$ 个解，而模 $d$ 的每个剩余类含有至多 $X/d+1$ 个整数 $n\leqslant X$。因此 $d\,\#\{n\in U:n^k\equiv t\ (\mathrm{mod}\ d)\}\leqslant k^J(X+d)\leqslant 2k^JX$。满足 $d\mid q\mid m^k$ 且 $q/d$ 无平方因子的配对 $(d,q)$ 的个数至多为 $(2k+1)^J$，因为对每个素数 $p\mid m$，$(v_p(d),v_p(q))$ 有 $2k+1$ 种可能。于是
$$\|K_{\leqslant}\|_{op}\leqslant\max_t|\lambda_t|\leqslant 2k^J(2k+1)^JX=\tfrac18C_1X.\tag{5.5}$$
把 (5.3)、(5.4)、(5.5) 与 (5.2) 结合起来，得到
$$\frac{\#H}{4W^2}\leqslant\frac{C_1}{8}+\#H\cdot C_FX^{-\delta_F}\leqslant\frac{C_1}{8}+\frac{\#H}{8W^2},$$
即 $\#H\leqslant C_1W^2$。□

若 $m\leqslant X^{1/k}$，则 $m^k$ 的任何因子都不超过 $X$，假设 (5.1) 是空的，而条件 (5.2) 可以通过取大的 $\delta_F$ 对每个 $W\geqslant 1$ 满足，于是命题 5.1 就是纤维上的一个大筛法不等式，对每个 $W\geqslant 1$ 成立。证明没有用到 $m$ 无平方因子，只用到其素因子都是奇数且个数至多 $J$。[12] 的关键之处在于：当 $W$ 小时 $m$ 可以取得大得多，因为此时很小的节省量 $\delta_F$ 就已足够。结合引理 4.5，我们得到下述结论。

**推论 5.2.** 设 $k\geqslant 37$，$\Theta$ 对 $k$ 容许，$\varepsilon>0$。存在数 $C_2=C_2(k,\varepsilon)\geqslant 1$，具有下述性质。设 $J\geqslant 1$，并设 $X\geqslant 2$ 满足 $X^{\varepsilon}\geqslant 8C_2^J$。设 $m$ 如 §4，且对某个 $\theta\in(1,\Theta]$ 有 $m\leqslant X^{\theta/k}$；并设 $W\geqslant 1$ 满足
$$W^2\leqslant X^{(1-\eta_k(\theta))\sigma(\theta)-2\varepsilon}.$$
则命题 5.1 的结论对 $X$、$m$ 与 $W$ 成立。

**证明.** 令 $C_2:=c(k,\varepsilon)$ 为 §4 末尾的数，并置 $C_F:=C_2^J$、$\delta_F:=(1-\eta_k(\theta))\sigma(\theta)-\varepsilon$。由引理 4.5 以及关于对 $J$ 的依赖的说明，假设 (5.1) 以这些数成立；这里 $\delta_F\geqslant\varepsilon>0$，因为 $W\geqslant 1$ 以及关于 $W$ 的假设给出 $(1-\eta_k(\theta))\sigma(\theta)\geqslant 2\varepsilon$。于是 $8C_FW^2\leqslant 8C_2^JX^{-\varepsilon}X^{\delta_F}\leqslant X^{\delta_F}$，这正是 (5.2)。□

### 6. 迭代不等式（The iterative inequality）

我们回到 §3 的设置。下一个引理是 [12, Lemma 4.1] 关于光滑数上的和的对偶物。令 $C_1(J):=16k^J(2k+1)^J$ 为命题 5.1 的常数，并置
$$\omega_1:=\Big\lfloor\frac{L}{6\log L}\Big\rfloor.$$

**引理 6.1.** 设 $4\gamma<x\leqslant 1$ 且 $X:=P^x$，并设 $W\geqslant 1$ 满足 $W\leqslant X^{1/9}$。设 $\theta$ 为实数，$\tfrac32\leqslant\theta\leqslant\Theta$ 且
$$W^2\leqslant X^{(1-\eta_k(\theta))\sigma(\theta)-2\varepsilon}.$$
设 $\mathcal{D}$ 为引理 3.3 中取 $A_1:=X^{\theta/((1+\varepsilon_2)k)}$、$A_2:=X^{\theta/k}$ 的集合，设 $\mathcal{E}$ 为整除某个 $d\in\mathcal{D}$ 的那些 $e>1$ 的集合，并置
$$S_D:=\sum_{d\in\mathcal{D}}\frac1d,\qquad N_W:=\max\{1,\lceil\log_2(4WS_D)\rceil\}.$$
则 $\mathcal{D}$ 非空，并且
$$D(X,W)\leqslant 2N_WC_1(\omega_1)\bigg(\sum_{l=0}^{N_W-1}\frac{W^3}{2^l}\sum_{d\in\mathcal{D}}\frac{D(X/d,2^{l+1})}{d}+\sum_{e\in\mathcal{E}}e^kD\Big(\frac Xe,\frac{2W}{e^{2/3}}\Big)\bigg).\tag{6.1}$$

**证明.** 在整个证明中，设 $P$ 大到使 $R>p_0>k$ 且 $\omega_1\geqslant 1$；下面关于 $P$ 的一切要求都对 $x$、$W$、$\theta$ 与 $a$ 一致，正如 §8 的归纳所需。

*模。* 由于 $\theta\geqslant 1$ 且 $x>4\gamma$，并且由 (3.2) 有 $\varepsilon_2\leqslant\frac1{100}$ 与 $\eta\leqslant 3\gamma\varepsilon_2/k$，我们有
$$\frac{A_2}{A_1}=X^{\theta\varepsilon_2/((1+\varepsilon_2)k)}\geqslant P^{3\gamma\varepsilon_2/k}\geqslant R,\tag{6.2}$$
于是引理 3.3 适用。把引理 3.1 应用于所有可用素数之积，可知 $\mathcal{D}$ 非空。每个 $d\in\mathcal{D}$ 都是无平方因子的，其素因子超过 $p_0=L^3>k$，且 $d\leqslant A_2\leqslant X^{1/2}$，因为 $\Theta<\sqrt{k}\leqslant\frac12k$；于是 $L^{3\omega(d)}<d\leqslant P^{1/2}$，即 $\omega(d)\leqslant\omega_1$。从而对 $d\in\mathcal{D}$ 有
$$\sum_{\substack{e\mid d\\ e>1}}e^{-1/3}=\prod_{p\mid d}\big(1+p^{-1/3}\big)-1\leqslant\Big(1+\frac1L\Big)^{\omega_1}-1\leqslant 1.\tag{6.3}$$
我们对每个 $d\in\mathcal{D}$ 以 $J=\omega_1$ 应用推论 5.2。其假设成立：$d\leqslant X^{\theta/k}$，关于 $W$ 的假设正是这里所作的，且对大的 $P$ 有 $X^{\varepsilon}\geqslant P^{4\gamma\varepsilon}\geqslant 8C_2^{\omega_1}$，因为 $C_2^{\omega_1}=P^{O(1/\log L)}$。于是命题 5.1 的结论对 $X$、$W$ 与 $m=d$ 成立，常数为 $C_1(\omega_1)$。

*分解。* 固定 $a\in\mathcal{W}(X)$，并令 $E^*:=\{\alpha\in\mathbb{T}:|F_a(\alpha)|\geqslant X/W\}$；我们要用 (6.1) 的右端来界定 $X^k\mathrm{meas}(E^*)$。设 $a_1$ 与 $a^{*d}$ 如引理 3.3。由于 $A_2\leqslant X^{1/2}$、$W\leqslant X^{1/9}$ 且 $X\geqslant P^{4\gamma}$，引理 3.3(a) 给出
$$|F_a(\alpha)-F_{a_1}(\alpha)|\leqslant 228\,e^{10L^{3/4}}X^{7/8}\leqslant\frac{X^{8/9}}4\leqslant\frac{X}{4W}\qquad(\alpha\in\mathbb{T})\tag{6.4}$$
对大的 $P$ 成立。我们把 $E^*$ 分成两部分：使某个 $d\in\mathcal{D}$ 满足 $|F_a^{(d)}(\alpha)|<X/(2W)$ 的那些 $\alpha$ 组成的集合 $E'$，以及其补集 $E:=E^*\setminus E'$。

*集合 $E'$。* 设 $\alpha\in E'$，$d\in\mathcal{D}$ 使 $|F_a^{(d)}(\alpha)|<X/(2W)$。则 $|F_a(\alpha)-F_a^{(d)}(\alpha)|>X/(2W)$。由引理 3.3(b) 与 (6.3)，$d$ 的某个因子 $e>1$ 满足 $|F_{a^{[e]}}(e^k\alpha)|>e^{-1/3}X/(2W)$，即
$$|F_{a^{[e]}}(e^k\alpha)|\geqslant\frac{X/e}{W_e},\qquad W_e:=\frac{2W}{e^{2/3}}.$$
这里 $a^{[e]}\in\mathcal{W}(X/e)$，而乘以 $e^k$ 保持 $\mathbb{T}$ 上的测度。因此由对 $e\in\mathcal{E}$ 的并集界，有
$$X^k\mathrm{meas}(E')\leqslant\sum_{e\in\mathcal{E}}X^k\Big(\frac Xe\Big)^{-k}D\Big(\frac Xe,W_e\Big),$$
这正是 (6.1) 中的第二项。

*集合 $E$。* 设 $\alpha\in E$。则对一切 $d\in\mathcal{D}$ 有 $|F_a^{(d)}(\alpha)|\geqslant X/(2W)$，且由 (6.4) 有 $|F_{a_1}(\alpha)|\geqslant\frac34X/W$。对 $d\in\mathcal{D}$ 置 $u_d(\alpha):=\frac dX|F_a^{*d}(d^k\alpha)|$，于是 $0\leqslant u_d(\alpha)\leqslant 1$。由引理 3.3(a)，有 $\sum_{d\in\mathcal{D}}u_d(\alpha)/d\geqslant\frac3{4W}$。由于 $2^{-N_W}S_D\leqslant\frac1{4W}$，那些 $u_d(\alpha)\leqslant 2^{-N_W}$ 的 $d$ 对这一和至多贡献 $\frac1{4W}$。把其余 $d$ 按 $2^{-l-1}<u_d(\alpha)\leqslant 2^{-l}$（$0\leqslant l<N_W$）分类，我们找到下标 $l<N_W$，使
$$\sum_{\substack{d\in\mathcal{D}\\ u_d(\alpha)>2^{-l-1}}}\frac1d\geqslant\frac{2^l}{2WN_W}.\tag{6.5}$$
设 $E_l$ 为使 (6.5) 成立的 $\alpha\in E$ 的集合。对 (6.5) 在 $E_l$ 上积分，得
$$\frac{2^l}{2WN_W}\mathrm{meas}(E_l)\leqslant\sum_{d\in\mathcal{D}}\frac1d\,\mathrm{meas}\{\alpha\in E:u_d(\alpha)>2^{-l-1}\}.\tag{6.6}$$

固定 $d\in\mathcal{D}$。条件 $u_d(\alpha)>2^{-l-1}$ 只依赖于 $\beta:=d^k\alpha$，且它蕴含 $\beta$ 属于集合 $\mathcal{L}:=\{\beta\in\mathbb{T}:|F_a^{*d}(\beta)|\geqslant(X/d)/2^{l+1}\}$，而后者作为 $a^{*d}\in\mathcal{W}(X/d)$ 的集合，测度至多为 $(X/d)^{-k}D(X/d,2^{l+1})$。另一方面，条件 $\alpha\in E$ 蕴含 $|F_a^{(d)}(\alpha)|\geqslant X/(2W)$，并且
$$F_a^{(d)}(\alpha)=\sum_{\substack{n\leqslant X\\ (n,d)=1}}a(n)e(\alpha n^k),\qquad\sum_{n\leqslant X}|a(n)|^2\leqslant X.$$
于是每个 $\beta\in\mathbb{T}$ 在映射 $\alpha\mapsto d^k\alpha$ 下在 $E$ 中至多有 $C_1(\omega_1)W^2$ 个原像。该映射局部地把长度乘以 $d^k$，因此对可测集 $M\subseteq\mathbb{T}$，$\beta$ 在 $M$ 中原像的个数在 $\mathbb{T}$ 上的积分等于 $d^k\mathrm{meas}(M)$。对 $M=\{\alpha\in E:u_d(\alpha)>2^{-l-1}\}$，这个原像个数至多为 $C_1(\omega_1)W^2$，而当 $\beta\notin\mathcal{L}$ 时它为零。因此
$$\mathrm{meas}\{\alpha\in E:u_d(\alpha)>2^{-l-1}\}\leqslant\frac{C_1(\omega_1)W^2}{d^k}\mathrm{meas}(\mathcal{L})\leqslant C_1(\omega_1)W^2X^{-k}D\Big(\frac Xd,2^{l+1}\Big).$$
把它代入 (6.6)，并将 $X^k\mathrm{meas}(E_l)$ 对 $l$ 求和，就得到 (6.1) 的第一项。□

在 [12] 中只用水平 $u_d\geqslant 1/(2W)$，而一步的代价是因子 $W^3$。在 (6.1) 中，当较短的和具有相对大小 $1/V$ 时，代价是 $W^3/V$；由于我们将要使用的 $D(\cdot,V)$ 的界至少随 $V$ 线性增长（引理 8.1(ii)），最坏情形是 $V\approx W$，代价为 $W^2$。因子 $N_W$、$S_D$ 与 $C_1(\omega_1)$ 都是 $P^{o(1)}$ 阶的。(6.1) 中的第二项来自纤维命题所要求的互素条件。它将证明是无害的：沿路径 $e\mapsto(X/e,2W/e^{2/3})$，§8 的势函数减少一个因子 $e^{-4k/3}$（引理 8.2），而每个 $e\in\mathcal{E}$ 都超过 $p_0=(\log P)^3$。这就是为什么可用素数从 $\log P$ 的一个幂开始，以及为什么引理 3.3(b) 的容斥在 (6.3) 中以 $e^{-1/3}$ 加权。若只对 $2^{\omega_1}$ 个因子 $e$ 取朴素的并集界，(6.1) 的第二项将带一个因子 $P^{o(1)}$，而在引理 8.4 的证明中，其界 (8.8) 将含有系数为 $P^{o(1)}$（而不是 $\frac12$）的 $B_j$；那时这一项的吸收就会失败（一条因子链 $e$ 可以有 $\asymp L/\log L$ 个成员）。

在引理内部，假设 $\theta\geqslant\frac32$ 只在 (6.2) 中用到，那里 $\theta\geqslant 1$ 就够；真正起作用的 $\theta$ 下界是 §8 中所用的那个，即 $\theta/(1+\varepsilon_2)>1$。另一方面，条件 $W\leqslant X^{1/9}$ 是 (6.4) 所需要的：仅关于 $W^2$ 的条件只给出 $W\leqslant X^{1/8}$。在 §8 中它以 $W\leqslant X^{1/10}$ 应用；更大的范围用于附录 A。

### 7. 光滑数上的大值与中值（Large values and mean values over smooth numbers）

对 $t\geqslant 0$，设 $\mathfrak{d}(t)\in(0,1]$ 表示方程
$$\mathfrak{d}(t)+\log\mathfrak{d}(t)=1-t/k$$
的解，并对 $0<z\leqslant\frac12$ 令 $\Psi(z):=2+\log\frac{1-z}{z}$。我们需要下述关于带权光滑数上指数和中值的事实：对每个实数 $v\geqslant 0$ 与每个 $\varepsilon'>0$，存在 $\eta'>0$，使得
$$\int_{\mathbb{T}}\Big|\sum_{n\in\mathcal{A}(Y,Z)}w(n)e(\alpha n^k)\Big|^v\mathrm{d}\alpha\ll Y^{v-k+k\mathfrak{d}(v)+\varepsilon'}\qquad(2\leqslant Z\leqslant Y^{\eta'}),\tag{7.1}$$
且该式对所有满足 $|w(n)|\leqslant 1$ 的函数 $w:\mathbb{N}\to\mathbb{C}$ 一致成立，其中隐含常数只依赖于 $k$、$v$ 与 $\varepsilon'$。对 $v\geqslant 4$，这就是 [11, Theorem 2.2]，它是对 $k\geqslant 6$ 陈述的（在本文的主要部分中 $k\geqslant 37$），涉及具有任意复权 $w(n)$ 的 $\mathcal{A}(Y,Z)$ 上的和，并用 $\max_{n\leqslant Y}|w(n)|^v$ 乘以 (7.1) 的右端来界定其 $v$ 阶中值。（对偶数 $v$ 与 $w=1$，该估计是 [44, Theorem 2.1]；另见 [7, §7]。）对 $0\leqslant v\leqslant 4$，我们诉诸 Hua 引理。四阶中值是 $w(n_1)w(n_2)w(n_3)w(n_4)$ 在 $n_1^k+n_2^k=n_3^k+n_4^k$、$n_i\in\mathcal{A}(Y,Z)$ 的解上的和；它至多是 $n_i\leqslant Y$ 的自然数解数，而后者由 [35, Lemma 2.5] 为 $\ll Y^{2+\varepsilon'}$。由 Hölder 不等式，(7.1) 的左端因此为 $\ll Y^{v/2+\varepsilon'}$。这就够了，因为 $\frac v2\leqslant v-k+k\mathfrak{d}(v)$：数 $y:=1-\frac v{2k}$ 落在 $(0,1]$ 中，并满足 $y+\log y\leqslant 2y-1=1-\frac vk$，从而 $y\leqslant\mathfrak{d}(v)$。

**引理 7.1.** 设 $0<z_*\leqslant\frac12$。设 $\eta$ 相对于 $k$、$\gamma$、$\varepsilon$ 与 $z_*$ 足够小。设 $X=P^x$，$\gamma\leqslant x\leqslant 1$，设 $W=P^{\lambda}\geqslant 1$ 且 $z:=\lambda/x$。则 $D(X,W)\leqslant X^k$，且若 $z_*\leqslant z\leqslant\frac12$，则
$$D(X,W)\ll P^{k\lambda\Psi(z)+\varepsilon}.$$

**证明.** 第一个界是平凡的。设 $a\in\mathcal{W}(X)$。系数 $a(n)$ 在 $\mathcal{A}(X,R)$ 之外为零，且 $R=P^{\eta}\leqslant X^{\eta_1}$，其中 $\eta_1:=\eta/\gamma$，因为 $x\geqslant\gamma$。设 $v\geqslant 0$ 为实数。由 Chebyshev 不等式，并利用 (7.1) 取 $Y=X$、$Z=R$、$w=a$、$\varepsilon'=\frac12\varepsilon$，若 $\eta_1\leqslant\eta'(v,\frac12\varepsilon)$，则
$$X^k\mathrm{meas}\{\alpha\in\mathbb{T}:|F_a(\alpha)|\geqslant X/W\}\leqslant W^vX^{k-v}\int_{\mathbb{T}}|F_a(\alpha)|^v\mathrm{d}\alpha\ll W^vX^{k\mathfrak{d}(v)}P^{\varepsilon/2},$$
且关于 $a$ 一致。现在设 $z_*\leqslant z\leqslant\frac12$。置 $\delta:=z/(1-z)\leqslant 1$ 与 $t:=k(1-\delta-\log\delta)\geqslant 0$，于是 $\mathfrak{d}(t)=\delta$；并设 $v$ 为 $\frac12\varepsilon$ 的最小整数倍且 $v\geqslant t$。则 $\mathfrak{d}(v)\leqslant\delta$ 且 $v\leqslant t+\frac12\varepsilon$，而 $\lambda\leqslant x\leqslant 1$，于是
$$W^vX^{k\mathfrak{d}(v)}\leqslant P^{(t+\varepsilon/2)\lambda+k\delta x}=P^{k\lambda(1-\delta-\log\delta+\delta/z)+\varepsilon\lambda/2}\leqslant P^{k\lambda\Psi(z)+\varepsilon/2},$$
因为 $1-\delta+\delta/z=2$ 且 $-\log\delta=\log\frac{1-z}{z}$。由于 $t\leqslant k(1+\log(1/z_*))$，数 $v$ 属于一个只依赖于 $k$、$\varepsilon$ 与 $z_*$ 的有限集合；当 $\eta$ 小时，$\eta_1=\eta/\gamma$ 对该集合的所有元素都足够小。□

此证明中 $t$ 的选取是最优的：对固定的 $x$ 与 $\lambda$，函数 $v\mapsto v\lambda+k\mathfrak{d}(v)x$ 是凸的，其导数 $\lambda-x\mathfrak{d}(v)/(1+\mathfrak{d}(v))$ 在 $v=t$ 处为零。正是在这里，(7.1) 对所有实阶 $v$（而不只是对偶整数）成立这一点起了作用。注意当 $z=\frac12$ 时 $k\lambda\Psi(z)=kx$，因此此时引理的界与平凡界相差因子 $P^{\varepsilon}$。