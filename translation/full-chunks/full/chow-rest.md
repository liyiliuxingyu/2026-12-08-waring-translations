### 2. Setup（设置）

对 $k\le10^8$，我们应用 (1.1) 得到

$$G(k)\le\lceil k(\log k+4.20032)\rceil\le23k.$$

于是，我们可以在全文中假定 $k>10^8$，且 $P$ 相对于 $k$ 充分大。

令

$$\gamma=k^{-3},\qquad L=\log(1/\gamma)=3\log k,\qquad R=k^{10},\qquad I=[1,R]\cap\mathbb{Z}.$$

对 $i\in I$，令

$$a_i=\frac{1-2\gamma}{R}\left(1+\frac{i-(R+1)/2}{2R}\right),$$

于是

$$0<a_i<\frac{5}{4R},\qquad \sum_{i\in I}a_i=1-2\gamma.$$

注意到，对某个 $\omega=\omega(k)\in(0,\gamma/10)$，我们有

$$(1+\omega)a_i<a_{i+1}\qquad(1\le i<R).\tag{2.1}$$

对每个 $i\in I$，记

$$\mathcal{P}_i=\{p: P^{a_i}<p\le P^{(1+\omega)a_i}\}.$$

对 $T\subseteq I$，令

$$\mathcal{D}_T=\Big\{\prod_{i\in T}p_i: p_i\in\mathcal{P}_i\Big\}.\tag{2.2}$$

各区间 $\mathcal{P}_i$ 互不相交，这保证 $\mathcal{D}_T$ 的元素与数组 $(p_i)_{i\in T}$ 之间存在双射。取定一个充分小的正常数 $\eta<\min\{a_i: i\in I\}$，并定义

$$f_Y(\alpha)=\sum_{\substack{u\le Y\\ p\mid u\Rightarrow p\le Y^\eta}}e(\alpha u^k).$$

条件 $\eta<\min\{a_i: i\in I\}$ 保证光滑余因子 $n/m$ 与粗糙因子 $m$ 互素。

设 $S\subseteq I$，并假定对每个 $i\notin S$ 都已选定 $p_i\in\mathcal{P}_i$。有了这些数据，定义

$$X=\frac{P}{\prod_{i\notin S}p_i}=P^x,\qquad F_S(\alpha;X)=\sum_{m\in\mathcal{D}_S}f_{X/m}(m^k\alpha),\qquad F(\alpha)=F_I(\alpha;P).\tag{2.3}$$

注意 $F$ 是一个三角多项式，其支集位于

$$\mathcal{A}_k(P)=\{mu\le P: m\in\mathcal{D}_I,\ u\ \text{是}\ (P/m)^\eta\text{-光滑的}\}$$

中元素的 $k$ 次幂上。

**引理 2.1（Lemma 2.1）.** 我们有

$$\gamma\le x\le1,\qquad 0\le x-\sum_{i\in S}a_i\le2\gamma.\tag{2.4}$$

若 $\emptyset\ne T\subseteq S$，则

$$F_S(\alpha;X)=\sum_{m\in\mathcal{D}_T}F_{S\setminus T}(m^k\alpha;X/m),\qquad \sum_{m\in\mathcal{D}_T}\frac{1}{m}\le1.\tag{2.5}$$

对 $T_1\subseteq T$ 与 $m_1\in\mathcal{D}_{T_1}$，

$$\sum_{\substack{m\in\mathcal{D}_T\\ m_1\mid m}}F_{S\setminus T}(m^k\alpha;X/m)=F_{S\setminus T_1}(m_1^k\alpha;X/m_1).$$

**证明（Proof）.** 不等式 (2.4) 由如下观察得出：

$$x-\sum_{i\in S}a_i=2\gamma-\sum_{i\notin S}(\log_P p_i-a_i)\in[2\gamma-\omega,2\gamma].$$

光滑余因子在任何 $\mathcal{P}_i$ 中都没有因子，因此和式 $F_S(\alpha;X)$ 中任何整数 $n=mu$ 都决定了其分解方式。(2.5) 中的恒等式通过对以 $T$ 为下标的那些素数进行分组得到，最后的恒等式同理可得。

由 Mertens 定理，

$$\sum_{p\in\mathcal{P}_i}p^{-1}\sim\log(1+\omega)\qquad(P\to\infty),$$

对 $T$ 取乘积，每个因子都以 $1$ 为界，故乘积亦然。这就验证了 (2.5) 中的不等式。$\square$

### 3. Large values on a fibre（纤维上的大值）

本节中，我们将建立主命题。贯穿本节，我们假定

$$P^{k^{-3}}=P^{\gamma}\le X\le P,\qquad 1\le M\le L=3\log k,$$

并且

$$m\le X^{M/k}$$

是一个正的、无平方因子的整数，它是至多 $R=k^{10}$ 个大于 $k$ 的素数之积。注意集合 $\mathcal{P}_i$（$i\in I$）中的所有素数都大于 $k$。

我们的下一个引理是某个 Weyl 型不等式的推论。

**引理 3.1（Lemma 3.1）.** 令 $c=1/1000$。设 $q\mid m^k$ 且 $q>X$。又设 $a$ 是一个与 $q$ 互素的整数。则

$$\sum_{\substack{n\le X\\ (n,m)=1}}e(an^k/q)\ll_k X^{1-c/M^2}.\tag{3.1}$$

**证明（Proof）.** 定义

$$U=\log_X q,\qquad D=\lceil4U\rceil,$$

并注意 $1<U\le M$。由于 $k>10^8$，我们有 $L=3\log k<k^{1/4}$。因此

$$D\le4L+1<k,\qquad \frac{L}{k}<\frac{1}{12},\qquad \frac{4L(L+1)}{k}<\frac{5}{\sqrt{k}}<\frac{1}{132}.$$

对任何素数 $p\mid m$，令

$$e_p=v_p(q)$$

为 $p$ 整除 $q$ 的最高幂次，并记

$$s_p=\max\Big\{1,\Big\lceil\frac{e_p}{D+1/2}\Big\rceil\Big\},\qquad A=\prod_{p\mid m}p^{s_p}.$$

我们把对 $n$ 的求和按模 $A$ 的剩余类拆分。由于 $m$ 无平方因子且对一切 $p\mid m$ 有 $s_p\ge1$，故 $m\mid A$。于是由求和条件 $(n,m)=1$，对一个形如 $n=n_0+Ay$ 的剩余类，条件 $(n,m)=1$ 成立当且仅当 $(n_0,m)=1$。因此

$$\sum_{\substack{n\le X\\ (n,m)=1}}e(an^k/q)=\sum_{\substack{1\le n_0\le A\\ (n_0,m)=1}}\ \sum_{\substack{y\ge0\\ n_0+Ay\le X}}e\Big(\frac{a(n_0+Ay)^k}{q}\Big).\tag{3.2}$$

现在固定 $n_0$，使 $(n_0,A)=1$。由二项式定理，

$$\frac{a(n_0+Ay)^k}{q}=\sum_{j=0}^k\frac{a}{q}\binom{k}{j}n_0^{k-j}A^jy^j.$$

注意当 $j>D$ 时，系数

$$\frac{a}{q}\binom{k}{j}n_0^{k-j}A^j$$

是整数。事实上，设 $p\mid q$。则 $p$ 也整除 $m$，从而

$$\nu_p(A^j)=js_p\ge(D+1)s_p\ge(D+1)\frac{e_p}{D+1/2}\ge e_p.$$

因此在 (3.2) 中，我们可以把 $a(n_0+Ay)^k$ 替换为截断到 $y^D$ 幂次的二项式展开。$y^D$ 的系数是

$$\lambda_D:=\frac{a}{q}\binom{k}{D}n_0^{k-D}A^D.$$

现在来确定该系数化为最简分式后的分母。$q$ 的每个素因子都整除 $m$，并且大于 $k$，因此不整除 $\binom{k}{D}$。此外

$$(a,q)=1,\qquad(n_0,q)=1,$$

第二个断言由 $(n_0,m)=1$ 与 $q\mid m^k$ 推出。因此 $\lambda_D$ 中的约分只能来自因子 $A^D$。由于 $v_p(A^D)=Ds_p$，$\lambda_D$ 化为最简分式后的分母是

$$q_D:=\prod_{p\mid m}p^{\max\{e_p-Ds_p,0\}}.$$

这就是我们将要施加 $D$ 次 Weyl 型估计的那个分母。

$s_p$ 的定义保证

$$\frac{e_p}{D+1/2}\le s_p\le\frac{e_p}{D+1/2}+1.$$

在 $A$ 的定义中取对数，并利用 $m$ 无平方因子，我们得到

$$\log A=\sum_{p\mid m}s_p\log p\le\frac{1}{D+1/2}\sum_{p\mid m}e_p\log p+\sum_{p\mid m}\log p=\frac{\log q}{D+1/2}+\log m.$$

除以 $\log X$ 得

$$\log_X A\le\frac{U}{D+1/2}+\log_X m.\tag{3.3}$$

其次，由于 $s_p\ge\frac{e_p}{D+1/2}$，我们有

$$e_p-Ds_p\le e_p\Big(1-\frac{D}{D+1/2}\Big)=\frac{e_p}{2D+1},$$

从而 $\max\{e_p-Ds_p,0\}\le\frac{e_p}{2D+1}$。对 $m$ 的素因子求和给出

$$\log q_D\le\frac{\log q}{2D+1}.$$

为得到 $\log q_D$ 的下界，我们利用 $s_p\le\frac{e_p}{D+1/2}+1$ 得出

$$\max\{e_p-Ds_p,0\}\ge e_p-Ds_p\ge\frac{e_p}{2D+1}-D.$$

因此，

$$\log q_D\ge\sum_{p\mid m}\Big(\frac{e_p}{2D+1}-D\Big)\log p=\frac{\log q}{2D+1}-D\log m.$$

要点是

$$\frac{U}{2D+1}-D\log_X m\le\log_X q_D\le\frac{U}{2D+1}.\tag{3.4}$$

现在把这些估计写成显式形式。由于 $U>1$ 且 $4U\le D<4U+1$，

$$\frac{1}{11}<\frac{U}{8U+3}<\frac{U}{2D+1}\le\frac{U}{8U+1}<\frac{1}{8}.$$

另一方面，

$$D\log_X m\le(4L+1)\frac{M}{k}\le\frac{(4L+1)L}{k}<\frac{1}{132}.$$

由于 $1/11-1/132=1/12$，由 (3.4) 便得出

$$X^{1/12}\le q_D\le X^{1/7}.\tag{3.5}$$

类似地，在 (3.3) 中使用 $D\ge4U$，我们得到

$$\log_X A\le\frac{U}{D+1/2}+\frac{M}{k}\le\frac{1}{4}+\frac{L}{k}\le\frac{1}{3},$$

于是 $A\le X^{1/3}$。现在固定 $n_0\in[1,A]$ 且与 $m$ 互素，并令

$$Y=Y_{n_0}=\#\{y\ge0: n_0+Ay\le X\}\asymp\frac{X}{A}\gg X^{2/3}.\tag{3.6}$$

由 Bourgain [2, Theorem 5] 的 $D$ 次 Weyl 型估计，对每个 $\varepsilon>0$ 有

$$\sum_{y=0}^{Y-1}e\Big(\frac{a(n_0+Ay)^k}{q}\Big)\ll_{D,\varepsilon}Y^{1+\varepsilon}\big(q_D^{-1}+Y^{-1}+q_DY^{-D}\big)^{1/[D(D-1)]}.\tag{3.7}$$

由 (3.5) 与 (3.6)，

$$q_D^{-1}\le X^{-1/12},\qquad Y^{-1}\ll X^{-2/3},\qquad q_DY^{-D}\ll_D X^{1/7-2D/3}.$$

由于 $D\ge5$，从而

$$q_D^{-1}+Y^{-1}+q_DY^{-D}\ll X^{-1/12}.$$

将其代入 (3.7)，我们得到

$$\sum_{y=0}^{Y-1}e\Big(\frac{a(n_0+Ay)^k}{q}\Big)\ll_{k,\varepsilon}Y^{1+\varepsilon}X^{-1/[12D(D-1)]}.$$

回顾 (3.2) 并对 $n_0$ 求和，得

$$\sum_{\substack{n\le X\\ (n,m)=1}}e(an^k/q)\ll X^{\varepsilon-1/[12D(D-1)]}\sum_{\substack{n_0\le A\\ (n_0,m)=1}}Y_{n_0}\ll X^{1+\varepsilon-1/[12D(D-1)]}.$$

由于 $U\le M$ 且 $M\ge1$，我们有 $D=\lceil4U\rceil\le4M+1\le5M$，特别地 $12D(D-1)\le300M^2$。因此，

$$\sum_{\substack{n\le X\\ (n,m)=1}}e(an^k/q)\ll_{k,\varepsilon}X^{1+\varepsilon-1/(300M^2)}.$$

取

$$\varepsilon=\frac{1}{2000L^2}\le\frac{1}{2000M^2}$$

便给出 (3.1)。$\square$

我们的主命题如下。

**命题 3.2（Proposition 3.2）.** 设 $P^{\gamma}\le X\le P$，$1\le M\le L$。设 $m$ 是至多 $R$ 个大于 $k$ 的素数之积，且无平方因子，并满足

$$m\le X^{M/k}.$$

令 $c>0$ 如引理 3.1 中那样，并设 $W\ge1$。若 $m^k>X$，则假定

$$W^2\le X^{c/(2M^2)}.\tag{3.8}$$

设 $(c_n)_{n\le X}$ 是满足

$$\sum_{n\le X}|c_n|^2\le X$$

的复系数。则对每个固定的 $\beta\in\mathbb{T}$，满足 $m^k\alpha=\beta$ 且

$$\Big|\sum_{\substack{n\le X\\ (n,m)=1}}c_ne(\alpha n^k)\Big|\ge\frac{X}{2W}$$

的 $\alpha\in\mathbb{T}$ 至多有 $O_k(W^2)$ 个。

**证明（Proof）.** 固定 $\beta\in\mathbb{T}$。令

$$\alpha_j=\frac{\beta+j}{m^k}\qquad(0\le j<m^k)$$

为方程

$$m^k\alpha=\beta$$

的解 $\alpha\in\mathbb{T}$。

设 $\mathcal{J}$ 为满足

$$\Big|\sum_{\substack{n\le X\\ (n,m)=1}}c_ne(\alpha_jn^k)\Big|\ge\frac{X}{2W}$$

的下标 $j$ 之集合。我们希望证明 $J:=\#\mathcal{J}\ll_k W^2$。

令

$$\mathcal{U}=\{n\in\mathbb{N}: n\le X,\ (n,m)=1\}.$$

考虑矩阵

$$V=\big(e(\alpha_jn^k)\big)_{\substack{j\in\mathcal{J}\\ n\in\mathcal{U}}}.$$

令 $K=VV^{*}$ 为其各行构成的 Gram 矩阵，其中 $V^{*}$ 表示 $V$ 的共轭转置。这是一个 $J$ 维 Hermite 矩阵，其元素为

$$K_{ij}=\sum_{n\in\mathcal{U}}e((\alpha_i-\alpha_j)n^k)=\sum_{\substack{n\le X\\ (n,m)=1}}e\Big(\frac{(i-j)n^k}{m^k}\Big).$$

记

$$\frac{i-j}{m^k}=\frac{a}{q},\qquad(a,q)=1,$$

其中

$$q=\frac{m^k}{\gcd(i-j,m^k)}\tag{3.9}$$

是对应于元素 $K_{ij}$ 的分母。于是每个 $K_{ij}$ 都是引理 3.1 中所考虑的那类指数和。

设 $d\mid m^k$。则 $q\mid d$ 当且仅当 $i\equiv j\bmod m^k/d$。令 $K^{(d)}$ 为元素由

$$K^{(d)}_{ij}=\begin{cases}K_{ij},&\text{若 } i\equiv j\bmod m^k/d\\ 0,&\text{否则}\end{cases}$$

给出的矩阵。这是一个由 $m^k/d$ 个方块组成的矩阵，每个剩余类对应一个。一个方块的维数是落在其剩余类中的 $j\in\mathcal{J}$ 的个数；这个数至多为 $d$。每个方块都是 $\tilde{K}^{(d)}$ 的主子矩阵，而 $\tilde{K}^{(d)}$ 的元素为

$$\tilde{K}^{(d)}_{ij}=\sum_{\substack{n\le X\\ (n,m)=1}}e((i-j)n^k/d)\qquad(0\le i,j<d).$$

矩阵 $\tilde{K}^{(d)}$ 是循环矩阵，因而可由离散 Fourier 变换对角化 [9, Theorem 3.2.2]。事实上，对 $b\bmod d$，向量 $\mathbf{v}^{(b)}=(e(jb/d))_{0\le j<d}$ 是一个特征向量，因为

$$\begin{aligned}(\tilde{K}^{(d)}\mathbf{v}^{(b)})_i&=\sum_{\substack{n\le X\\ (n,m)=1}}e(in^k/d)\sum_{j\bmod d}e(j(b-n^k)/d)\\ &=d\,e(ib/d)\#\{n\le X: (n,m)=1,\ n^k\equiv b\bmod d\}.\end{aligned}$$

这些向量构成一组正交基，而 $\tilde{K}^{(d)}$ 的特征值恰为

$$\lambda_b:=d\,\#\{n\le X: (n,m)=1,\ n^k\equiv b\bmod d\},$$

其中 $b$ 跑遍模 $d$ 的剩余类。

由于 $d\mid m^k$，$d$ 的每个素因子都大于 $k$。对每个可逆的 $b\bmod d$，Hensel 引理与中国剩余定理告诉我们，$n^k\equiv b\bmod d$ 至多有 $k^{\omega(d)}\le k^R$ 个解。对不可逆的 $b$，在与 $m$ 互素的整数中无解。因此，

$$\lambda_b\le dk^R\Big(\frac{X}{d}+1\Big)=k^R(X+d).$$

对 $\tilde{K}^{(d)}$ 的任何算子范数界也对其主子矩阵成立，因此

$$\|K^{(d)}\|_{\mathrm{op}}\le k^R(X+d).$$

特别地，

$$\|K^{(d)}\|_{\mathrm{op}}\ll_k X\qquad(d\le X).$$

注意 $K=\sum_{q\mid m^k}K^{(=q)}$，其中当 (3.9) 成立时 $K^{(=q)}_{ij}$ 就是 $K_{ij}$，否则为 $0$。由 Möbius 反演，

$$K^{(=q)}=\sum_{d\mid q}\mu(q/d)K^{(d)}.$$

由于 $m^k$ 至多有 $(k+1)^R$ 个因子，从而

$$\Big\|\sum_{\substack{q\mid m^k\\ q\le X}}K^{(=q)}\Big\|_{\mathrm{op}}\ll X.$$

若 $m^k\le X$，则每个 $q\mid m^k$ 都满足 $q\le X$，我们得到 $\|K\|_{\mathrm{op}}\ll X$。于是

$$\frac{JX^2}{4W^2}\le\|V\mathbf{c}\|_2^2\le X\|V\|_{\mathrm{op}}^2=X\|K\|_{\mathrm{op}}\ll X^2,$$

从而 $J\ll W^2$。因此我们可以改为假定 $m^k>X$，这就给出 (3.8)。

由引理 3.1，

$$\sum_{\substack{q\mid m^k\\ q>X}}K^{(=q)}$$

的任何一行的 $L^1$ 范数为 $O_k(JX^{1-c/M^2})$。该和是 Hermite 矩阵，故这同样是其算子范数的界。记 $\mathbf{c}=(c_n)$，则

$$\frac{JX^2}{4W^2}\le X\|K\|_{\mathrm{op}}\ll X^2\big(1+JX^{-c/M^2}\big).$$

对大的 $P$，关于 $W^2$ 的界 (3.8) 排除了 $1<JX^{-c/M^2}$ 的可能性。我们必须有 $1\ge JX^{-c/M^2}$，于是所要的结论 $J\ll W^2$ 便出现了。$\square$

### 4. Main iterator（主迭代）

在 (2.3) 的语境下，对 $W>0$ 定义

$$D_S(X,W)=X^k\operatorname{meas}\{\alpha\in\mathbb{T}: |F_S(\alpha;X)|\ge X/W\}.$$

注意若 $W<1$ 则 $D_S(X,W)=0$。还要注意 $D_S(X,W)$ 依赖于以 $I\setminus S$ 为下标的那些素数的选取。令 $K_0=2^{R+1}$，并回顾 (2.2) 中的集合 $\mathcal{D}_T$。下面这个不等式很重要，它在概念上与 [20, Lemma 2.1] 类似。

**引理 4.1（Lemma 4.1）.** 设 $W\ge1$ 且 $\emptyset\ne T\subseteq S$。假设命题 3.2 对 $X,W$、对某个 $M\in[1,L]$ 以及一切 $m\in\mathcal{D}_T$ 都适用。则

$$\begin{aligned}D_S(X,W)\ll_k\ &W^3\sum_{m\in\mathcal{D}_T}m^{-1}D_{S\setminus T}(X/m,2W)\\ &+\sum_{\emptyset\ne T_1\subseteq T}\ \sum_{m_1\in\mathcal{D}_{T_1}}m_1^kD_{S\setminus T_1}(X/m_1,K_0W/m_1).\end{aligned}\tag{4.1}$$

**证明（Proof）.** 令

$$E_S=\{\alpha\in\mathbb{T}: |F_S(\alpha;X)|\ge X/W\},$$

并对 $m\in\mathcal{D}_T$ 令

$$H_m(\alpha)=\sum_{\substack{r\in\mathcal{D}_S\\ (r,m)=1}}f_{X/r}(r^k\alpha).$$

我们首先处理满足下列条件的 $\alpha\in E_S$：存在某个 $m\in\mathcal{D}_T$ 使 $|H_m(\alpha)|<X/(2W)$。此时，

$$|F_S(\alpha;X)-H_m(\alpha)|\ge X/(2W).$$

由容斥原理，

$$F_S(\alpha;X)-H_m(\alpha)=\sum_{\substack{r\in\mathcal{D}_S\\ (r,m)>1}}f_{X/r}(r^k\alpha)$$

是形如 $1<m_1\mid m$ 的子和的一个 $\pm1$ 线性组合。于是，对某个 $m_1\in\mathcal{D}_{T_1}$（$T_1\subseteq T$）有

$$|F_{S\setminus T_1}(m_1^k\alpha;X/m_1)|\ge X/(K_0W),$$

这里我们用到了引理 2.1。回想乘以正整数在 $\mathbb{T}$ 上是保测度的，再计入 $D_S(X,W)$ 定义中的归一化因子，便可看出这一情形贡献了 (4.1) 右端的第二项。

下面转而考察满足下列条件的 $\alpha\in E_S$：对一切 $m\in\mathcal{D}_T$ 都有 $|H_m(\alpha)|\ge X/(2W)$；记这类 $\alpha$ 的集合为 $E$。令

$$u_m(\alpha)=\frac{m}{X}|F_{S\setminus T}(m^k\alpha;X/m)|\in[0,1].$$

由 (2.5)，若 $\alpha\in E$ 则

$$\sum_m\frac{u_m(\alpha)}{m}\ge\frac{1}{W},\qquad\sum_{\substack{m\in\mathcal{D}_T\\ u_m(\alpha)\ge1/(2W)}}\frac{1}{m}\ge\frac{1}{2W},$$

从而

$$\sum_{m\in\mathcal{D}_T}\frac{\operatorname{meas}\{\alpha\in E: u_m(\alpha)\ge1/(2W)\}}{m}\ge\frac{\operatorname{meas}(E)}{2W}.$$

给定 $m\in\mathcal{D}_T$，量 $u_m(\alpha)$ 依赖于像 $\beta=m^k\alpha$，而不特别依赖于 $\alpha$。因此，把命题 3.2 应用于系数属于 $\{0,1\}$ 的三角多项式 $H_m(\alpha)$，得

$$\operatorname{meas}\{\alpha\in E: u_m(\alpha)\ge1/(2W)\}\ll_k W^2m^{-k}(X/m)^{-k}D_{S\setminus T}(X/m,2W).$$

要点是

$$X^k\operatorname{meas}(E)\ll W^3\sum_{m\in\mathcal{D}_T}m^{-1}D_{S\setminus T}(X/m,2W),$$

于是这一情形贡献了 (4.1) 右端的第一项。$\square$

### 5. Restricted mean value estimate（受限中值估计）

本节中，我们用引理 4.1 以更显式的形式建立定理 1.3。令 $c$ 如引理 3.1 中那样。取

$$A_0=640,\qquad b=1/64.$$

对 $x\in[\gamma,1]$ 与 $\lambda\ge0$，定义

$$B(x,\lambda)=A_0k\lambda\left(1+\frac{\log(x/\gamma)}{L}+\frac{1}{1+\sqrt{\lambda/x}}\right).$$

**命题 5.1（Proposition 5.1）.** 在 (2.3) 的语境下，对 $X=P^x$ 与 $W=P^\lambda\ge1$ 一致地有

$$D_S(X,W)\ll_k P^{4k\gamma+B(x,\lambda)}.$$

**证明（Proof）.** 我们对 $\#S$ 作归纳。若 $x\le4\gamma$ 或 $B(x,\lambda)\ge kx$，则平凡估计 $D_S(X,W)\le X^k$ 即可。由 (2.4)，这解决了基情形 $S=\emptyset$。现在可假定

$$\#S\ge1,\qquad x>4\gamma,\qquad z:=\lambda/x<1/A_0.$$

取

$$M=\max\{1,\min\{L,b/\sqrt{z}\}\},$$

并约定当 $z=0$ 时 $M=L$。由 (2.4)，

$$\sum_{i\in S}a_i\ge x-2\gamma>\frac{x}{2}>\frac{3xM}{4k}.$$

此外，

$$0<a_i<\frac{5}{4R}=\frac{5}{4k^{10}}<\frac{xM}{8k}.$$

我们可以选取 $T\subseteq S$ 使得

$$\frac{3xM}{4k}\le\sum_{i\in T}a_i\le\frac{7xM}{8k}.$$

对 $m\in\mathcal{D}_T$，

$$3xM/(4k)\le d:=\log_P m\le xM/k\le x/2,\tag{5.1}$$

于是 $m\le X^{M/k}$。若 $M=1$，则 $m^k\le X$，命题 3.2 对一切 $W\ge1$ 都适用。若 $M>1$，则 $zM^2\le b^2$ 且 $4b^2=1/1024<c$，因此

$$W^2=X^{2z}\le X^{c/(2M^2)}.$$

所以引理 4.1 在两种情形下都适用。

我们断言

$$B(x,\lambda)-B(x-d,\lambda)\ge3\lambda.\tag{5.2}$$

若 $\lambda=0$ 这是显然的。现设 $\lambda>0$。对 $x-d\le u\le x$，由 (5.1) 看出

$$z\le\frac{\lambda}{u}\le2z<\frac{1}{320},$$

从而

$$u\frac{\partial}{\partial u}\frac{1}{1+\sqrt{\lambda/u}}=\frac{\sqrt{\lambda/u}}{2(1+\sqrt{\lambda/u})^2}\ge\frac{\sqrt{z}}{2(1+1/16)^2}\ge\frac{2\sqrt{z}}{5}.$$

现在

$$\begin{aligned}B(x,\lambda)-B(x-d,\lambda)&=\int_{x-d}^{x}u\partial_uB(u,\lambda)\frac{\mathrm{d}u}{u}\ge A_0k\lambda\Big(\frac{1}{L}+\frac{2\sqrt{z}}{5}\Big)\int_{x-d}^{x}\frac{\mathrm{d}u}{u}\\ &\ge A_0k\lambda\Big(\frac{1}{L}+\frac{2\sqrt{z}}{5}\Big)\frac{d}{x}.\end{aligned}$$

因此由 (5.1)，

$$B(x,\lambda)-B(x-d,\lambda)\ge\frac{3A_0\lambda M}{4}\Big(\frac{1}{L}+\frac{2\sqrt{z}}{5}\Big).$$

若 $M=L$，则 $B(x,\lambda)-B(x-d,\lambda)\ge3A_0\lambda/4\ge3\lambda$。否则 $M\sqrt{z}\ge b$，于是

$$B(x,\lambda)-B(x-d,\lambda)\ge3A_0\lambda b/10=3\lambda.$$

我们已在所有情形下确认了断言 (5.2)。

上述分析表明 $B(x,\lambda)-A_0k\lambda$ 关于 $x$ 不减，也容易确认它关于 $\lambda$ 不减。现在注意

$$0\le\partial_\lambda B(x,\lambda)\le3A_0k,\tag{5.3}$$

其中偏导数在 $0$ 处取右导数。

引理 4.1 给出 $D_S(X,W)\ll_k S_1+S_2$，其中

$$S_1=W^3\sum_{m\in\mathcal{D}_T}m^{-1}D_{S\setminus T}(X/m,2W),$$

$$S_2=\sum_{\emptyset\ne T_1\subseteq T}\ \sum_{m_1\in\mathcal{D}_{T_1}}m_1^kD_{S\setminus T_1}(X/m_1,K_0W/m_1),$$

且 $K_0=2^{R+1}$。注意若 $2W<1$ 则 $D_{S\setminus T}(X/m,2W)=0$，故由归纳假设，

$$S_1\ll W^3\sum_{m\in\mathcal{D}_T}m^{-1}P^{4k\gamma+B(x-d,\lambda+\log_P2)}.$$

由 (5.2)、(5.3) 与中值定理，

$$S_1\ll W^3P^{4k\gamma+B(x,\lambda)-3\lambda+3A_0k\log_P2}\sum_{m\in\mathcal{D}_T}m^{-1}\le P^{4k\gamma+B(x,\lambda)}2^{3A_0k}\ll_k P^{4k\gamma+B(x,\lambda)}.$$

为估计 $S_2$，记 $d_1=\log_P m_1$。当 $d_1>\lambda+\log_P K_0=:\nu$ 时，我们有

$$D_{S\setminus T_1}(X/m_1,K_0W/m_1)=0.$$

现在改设 $\nu-d_1\ge0$。我们还有 $d_1\le d\le x/2$，从而

$$x-d_1\ge x/2>\lambda.$$

由于 $B(x,\lambda)-A_0k\lambda$ 关于每个变量都不减，

$$B(x-d_1,\nu-d_1)\le B(x,\nu)-A_0kd_1.$$

于是，由归纳假设与 (5.3)，

$$\begin{aligned}S_2&\ll\sum_{\emptyset\ne T_1\subseteq T}\ \sum_{\substack{m_1\in\mathcal{D}_{T_1}\\ d_1\le\nu}}m_1^kP^{4k\gamma+B(x-d_1,\nu-d_1)}\le P^{4k\gamma+B(x,\nu)}\sum_{m_1=1}^\infty m_1^{(1-A_0)k}\\ &\ll K^{3A_0k}P^{4k\gamma+B(x,\lambda)}\sum_{m_1=1}^\infty m_1^{(1-A_0)k}\ll_k P^{4k\gamma+B(x,\lambda)}.\end{aligned}$$

$\square$

**推论 5.2（Corollary 5.2）.** 对 $r=3A_0k+1$ 以及 (2.3) 中的 $F$，

$$\int_{\mathbb{T}}|F(\alpha)|^r\,\mathrm{d}\alpha\ll_k P^{r-k+4/k^2}.$$

**证明（Proof）.** 对 $t\in(0,1]$，应用命题 5.1 并取 $W=1/t$ 可得

$$P^k\operatorname{meas}\{\alpha\in\mathbb{T}: |F(\alpha)|\ge tP\}\ll P^{4k\gamma+B(1,\lambda)},$$

其中 $W=P^\lambda$。由于 $B(1,\lambda)\le3A_0k\lambda$，我们得到

$$\operatorname{meas}\{\alpha\in\mathbb{T}: |F(\alpha)|\ge tP\}\ll P^{(4\gamma-1)k}t^{-3A_0k}.$$

由于

$$(|F(\alpha)|/P)^r=\int_0^{|F(\alpha)|/P}rt^{r-1}\,\mathrm{d}t=\int_0^1rt^{r-1}1_{|F(\alpha)|\ge tP}\,\mathrm{d}t,$$

我们有

$$\begin{aligned}\int_{\mathbb{T}}|F(\alpha)|^r\,\mathrm{d}\alpha&\ll P^r\int_0^1rt^{r-1}\operatorname{meas}\{\alpha\in\mathbb{T}: |F(\alpha)|\ge tP\}\,\mathrm{d}t\\ &\ll P^{r+(4\gamma-1)k}\int_0^1rt^{r-1-3A_0k}\,\mathrm{d}t.\end{aligned}$$

由于 $k\gamma=k^{-2}$ 且 $r=3A_0k+1$，这是 $O(P^{r-k+4/k^2})$。$\square$

### 6. The circle method（圆法）

本节中，我们完成定理 1.1 的证明。对 $1\le Q\le P$，定义优弧

$$\mathfrak{M}(Q)=\bigcup_{\substack{1\le a\le q\le Q\\ (a,q)=1}}\{\alpha\in\mathbb{T}: \|\alpha-a/q\|\le Q/(qP^k)\},$$

并记 $\mathfrak{m}=\mathbb{T}\setminus\mathfrak{M}(P)$ 为劣弧。令

$$S(q,a)=\sum_{x\le q}e(ax^k/q),\qquad V(\xi)=\int_0^1e(\xi t^k)\,\mathrm{d}t.$$

自 Vaughan 的里程碑式文章 [20] 以来，光滑 Weyl 和在 Waring 问题中一直占据显著位置。为方便起见，我们采用 Brüdern 与 Wooley 最近所作的分析。

注意推论 5.2 与所需的相对于平凡界的 $P^k$ 节省之间只差一个 $P^{4/k^2}$ 因子。下面的引理将使我们能借助额外的 $2k$ 个变量，在劣弧上节省超过 $P^{4/k^2}$。回想 $\eta$ 是 §2 中引入的光滑性参数。

**引理 6.1（Lemma 6.1，Smooth Weyl sum estimates）.** 固定 $k\ge14$ 以及充分小的 $\eta>0$。则：

(a) 取 $\rho_k^{-1}=k(\log k+8.02113)$，有

$$\sup_{\alpha\in\mathfrak{m}}|f_P(\alpha)|\ll_k P^{1-\rho_k}.$$

(b) 存在某个 $\kappa_k>0$，使得对 $1\le Q\le P$ 一致地有

$$\int_{\mathfrak{M}(P)\setminus\mathfrak{M}(Q)}|f_P(\alpha)|^{2k}\,\mathrm{d}\alpha\ll_k P^kQ^{-\kappa_k}.$$

(c) 存在 $c_\eta>0$，使得对任何固定的 $Q$，对

$$q\le Q,\qquad(a,q)=1,\qquad|\xi|\le Q\tag{6.1}$$

一致地有逼近式

$$f_Y(a/q+\xi/Y^k)=c_\eta Yq^{-1}S(q,a)V(\xi)+o(Y)\qquad(Y\to\infty).$$

**证明（Proof）.** (a) 应用 [5, Theorem 1.1]。

(b) 应用 [4, Theorem 1.3]，取

$$u=2k,\qquad t=\lfloor k/2\rfloor,\qquad \omega=\omega'=1.$$

(c) 由 [3, Equation (6.15)] 之前紧邻处所用的估计，我们有

$$f_Y(a/q+\xi/Y^k)=c_\eta q^{-1}S(q,a)v(\xi/Y^k)+o(Y),$$

其中 $v(\beta)=k^{-1}\sum_{m\le Y^k}m^{-1+1/k}e(\beta m)$。如 [21] 第 16 页所述，

$$v(\beta)+O(1+Y^k|\beta|)=\int_0^Ye(\beta\gamma^k)\,\mathrm{d}\gamma=YV(\beta Y^k).$$

$\square$

回想 (2.1) 中的小正常数 $\omega$，并令 $\tau=(\log(1+\omega))^R$。再回想 $\mathcal{A}_k(P)=\{mu\le P: m\in\mathcal{D}_I,\ u\ \text{是}\ (P/m)^\eta\text{-光滑的}\}$。

**引理 6.2（Lemma 6.2，Major arc asymptotic）.** 对任何固定的 $Q$，对 (6.1) 一致地有

$$F(a/q+\xi/P^k)=c_\eta\tau Pq^{-1}S(q,a)V(\xi)+o(P)\qquad(P\to\infty).$$

特别地，

$$\#\mathcal{A}_k(P)=(c_\eta\tau+o(1))P.$$

**证明（Proof）.** 回顾 §2 的设定，我们有 $\sum_{i\in I}a_i\le1-2\gamma$。对 $m\in\mathcal{D}_I$，我们应用引理 6.1 的 (c) 部分，取 $Y=P/m\ge P^\gamma$。注意 $(m,q)=1$，因为 $P$ 很大，所以通过置换剩余类有 $S(q,m^ka)=S(q,a)$。对 $m$ 求和得

$$\begin{aligned}F(a/q+\xi/P^k)&=\sum_{m\in\mathcal{D}_I}f_Y(m^ka/q+\xi/Y^k)\\ &=\sum_{m\in\mathcal{D}_I}\big(c_\eta Pm^{-1}q^{-1}S(q,a)V(\xi)+o(P/m)\big).\end{aligned}$$

由 Mertens 定理，

$$\sum_{m\in\mathcal{D}_I}m^{-1}\sim\tau\qquad(P\to\infty),$$

将其代入便完成证明。$\square$

注意推论 5.2 与引理 6.2 以 $d_k=c_\eta\tau$ 蕴含定理 1.3。

**定理 1.1 的证明（Proof of Theorem 1.1）.** 设 $N$ 是一个大的正整数，并令

$$P=N^{1/k},\qquad r=3A_0k+1,\qquad s\ge2k+r=1922k+1.$$

由正交性，

$$R_{s,k}(N)\ge\int_{\mathbb{T}}f_P(\alpha)^{s-r}F(\alpha)^re(-N\alpha)\,\mathrm{d}\alpha=:\tilde{R}(N).$$

由引理 6.1 的 (a) 部分与推论 5.2，

$$\begin{aligned}\int_{\mathfrak{m}}|f_P(\alpha)^{s-r}F(\alpha)^r|\,\mathrm{d}\alpha&\le P^{s-r-2k}\big(\sup_{\alpha\in\mathfrak{m}}|f_P(\alpha)|\big)^{2k}\int_{\mathbb{T}}|F(\alpha)|^r\,\mathrm{d}\alpha\\ &\ll_k P^{s-k+4/k^2-2/(\log k+8.02113)}=o(P^{s-k}).\end{aligned}\tag{6.2}$$

平凡界 $|f_P(\alpha)|\le P$ 与 $|F(\alpha)|\le P$，连同引理 6.1 的 (b) 部分，给出

$$\int_{\mathfrak{M}(P)\setminus\mathfrak{M}(Q)}|f_P(\alpha)^{s-r}F(\alpha)^r|\,\mathrm{d}\alpha\ll P^{s-k}Q^{-\kappa_k},\tag{6.3}$$

对 $1\le Q\le P$ 一致成立。

我们取 $Q$ 很大但固定。定义截断奇异级数与截断奇异积分分别为

$$\mathfrak{S}_{s,Q}(N)=\sum_{q\le Q}\sum_{\substack{a\bmod q\\ (a,q)=1}}\big(q^{-1}S(q,a)\big)^se(-Na/q),\qquad\mathfrak{J}_{s,Q}=\int_{-Q}^QV(\xi)^se(-\xi)\,\mathrm{d}\xi.$$

我们还定义一组扩大的优弧

$$\mathfrak{K}(Q)=\bigcup_{\substack{1\le a\le q\le Q\\ (a,q)=1}}\Big\{\alpha\in\mathbb{T}: \Big|\alpha-\frac{a}{q}\Big|\le Q/P^k\Big\}.$$

它们的宽度都相同，这将把我们引向奇异积分 $\mathfrak{J}_{s,Q}$。对 $f_P$ 使用引理 6.1 的 (c) 部分，对 $F$ 使用引理 6.2，我们得到

$$\int_{\mathfrak{K}(Q)}f_P(\alpha)^{s-r}F(\alpha)^re(-N\alpha)\,\mathrm{d}\alpha=c_\eta^s\tau^rP^s\mathfrak{S}_{s,Q}(N)\mathfrak{J}'_{s,Q}+o(P^{s-k}),$$

其中

$$\mathfrak{J}'_{s,Q}=\int_{|\beta|\le QP^{-k}}V(P^k\beta)^se(-N\beta)\,\mathrm{d}\beta=P^{-k}\mathfrak{J}_{s,Q}.$$

于是，

$$\int_{\mathfrak{K}(Q)}f_P(\alpha)^{s-r}F(\alpha)^re(-N\alpha)\,\mathrm{d}\alpha=c_\eta^s\tau^r\mathfrak{S}_{s,Q}(N)\mathfrak{J}_{s,Q}P^{s-k}+o(P^{s-k}).\tag{6.4}$$

结合 (6.2)、(6.3) 与 (6.4) 可得

$$R_{s,k}(N)\ge\tilde{R}(N)=c_\eta^s\tau^r\mathfrak{S}_{s,Q}(N)\mathfrak{J}_{s,Q}P^{s-k}+o(P^{s-k})+O(P^{s-k}Q^{-\kappa_k}).$$

经典理论 [21, Chapter 4] 告诉我们，当 $Q\to\infty$ 时，截断量 $\mathfrak{S}_{s,Q}(N)$、$\mathfrak{J}_{s,Q}$ 分别关于 $N$ 一致收敛到某个 $\mathfrak{S}_s(N)$ 与 $\mathfrak{J}_s>0$，并且 $\mathfrak{S}_s(N)\gg_s1$。$O(P^{s-k}Q^{-\kappa_k})$ 中的隐含常数不依赖于 $Q$。取 $Q$ 为充分大的常数，再取 $P$ 充分大，我们便得出

$$R_{s,k}(N)\gg P^{s-k}.$$

$\square$

