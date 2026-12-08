#### 2.2. 常数的来源（Where the constant comes from）

下述启发式计算解释了定理 2.3 的形状；它在各证明中不被使用。按 §1.2 的记号，设 $D(X,W)$ 为 $X^k$ 乘以这样的 $\alpha\in\mathbb{T}$ 所成集合的测度：在 $\alpha$ 处，一个取遍到 $X=P^x$ 为止的光滑数、系数模至多 $1$ 的和，其模至少为 $X/W$，其中 $W=P^{\lambda}$。平凡界是 $D(X,W)\leqslant X^k$；而对小的 $W$，真值应当是 $D(X,W)\approx W^{2k}$。记 $z:=\lambda/x$，于是 $W=X^z$；并设对某个函数 $\mathcal{G}$ 有 $D(X,W)\leqslant P^{k\lambda\mathcal{G}(z)}$。有两类信息可用。

(i) Chebyshev 不等式以及光滑 Weyl 和已知的最锐利中值给出
$$\mathcal{G}(z)\leqslant\Psi(z):=2+\log\frac{1-z}{z}\qquad (0<z\leqslant\tfrac12)$$
（引理 7.1）。

(ii) 用因子 $d\approx X^{\theta/k}$ 作一次纤维步骤，把量 $D(X,W)$ 界定为 $W^2D(X/d,W)$（引理 6.1）。当 $W^2$ 小于完全和中的节省量 $X^{\sigma(\theta)}$（命题 5.1）时，即当 $\sigma(\theta)\geqslant 2z$ 时，该步骤是允许的。该步骤把 $(x,\lambda)$ 换成 $(x(1-\theta/k),\lambda)$，因此若 $2\lambda+k\lambda\,\mathcal{G}\big(z/(1-\theta/k)\big)\leqslant k\lambda\,\mathcal{G}(z)$，它与界 $P^{k\lambda\mathcal{G}(z)}$ 相容；对大的 $k$，这意味着 $-z\mathcal{G}'(z)\geqslant 2/\theta$。最佳选择是允许的最大步长，即 $\theta=\theta^*(2z)$。

与 $\Psi$ 对应的量是 $-z\Psi'(z)=1/(1-z)$；由引理 10.1 可以验证，$2/\theta^*(2z)<1/(1-z)$ 恰好当 $z<\frac1{10}$ 时成立。因此最佳策略是：对 $z\geqslant\frac1{10}$ 用 (i)，对 $z<\frac1{10}$ 用 (ii)；这导致
$$\mathcal{G}(z)=\Psi\big(\tfrac1{10}\big)+2\int_z^{1/10}\frac{\mathrm{d}u}{u\,\theta^*(2u)}\longrightarrow 2+\log 9+2I\big(\tfrac15\big)=2+\log 9+2\Lambda\qquad (z\to0).$$
于是，只要 $r>k(2+\log 9+2\Lambda)$，就应有 $\int_{\mathbb{T}}|f|^r\mathrm{d}\alpha\ll P^{r-k+\varepsilon}$。由于光滑 Weyl 和的圆法除了这类中值估计之外不需要别的东西（§9），只需再添 $o(k)$ 个变量，这就给出 $G(k)\leqslant(C_0+o(1))k$，其中 $C_0=(2+\log 9)+2\Lambda$。

实际上只能使用满足 $\theta\leqslant\Theta$ 的步骤，而由于模的舍入，定理 2.3 中的 $\Theta$ 必须小于 $k^{1/2}$。此时对小 $z$ 有 $-z\mathcal{G}'(z)=2/\Theta$，于是 $\mathcal{G}(z)$ 像 $(2/\Theta)\log(1/z)$ 那样增长并且无界。然而，在极端劣弧上（其他弧通过重标度化归到那里），$t$ 个因子 $f$ 的乘积由 Weyl 型界节省一个因子 $P^{t\tau_k}$；而要利用这一点，只需对 $0<\lambda\leqslant 1$ 有 $k\lambda\,\mathcal{G}(\lambda)\leqslant r\lambda+b$，其中某个 $b<t\tau_k$。这就是项 $-2T(\Theta)$ 与 $W_k(\Theta)$ 的来源：前者是上述积分中通过停在 $\sigma(\Theta)$ 而节省下来的部分；后者是在最优选取 $b$ 与 $t$ 之后，$\mathcal{G}$ 的尾部以 $k$ 个变量为单位所付出的代价。结果很简单：$r+t$ 必须超过 $k\mathcal{G}(\tau_k)$，其中 $\tau_k$ 落在满足 $-z\mathcal{G}'(z)=2/\Theta$ 的范围 $z\leqslant\frac12\sigma(\Theta)$ 内：水平 $|f|>P^{1-\tau_k}$ 不出现在极端劣弧上，因此势函数只需用到 $z\geqslant\tau_k$。（当 $\tau_k$ 大于 $\frac12\sigma(\Theta)$ 时，定理 2.3 的界等于这样一个关于 $\log z$ 的线性函数在 $\tau_k$ 处的值的 $k$ 倍：该线性函数在 $z\leqslant\frac12\sigma(\Theta)$ 上与 $\mathcal{G}$ 重合；这大于 $k\mathcal{G}(\tau_k)$。）于是 Weyl 型界的指数只通过 $\mathcal{G}$ 在该指数处的值而进入变量个数；见 §11.2。

### 3. 设置（Setup）

在 [12] 中，变量是取自大量大小递增的不相交区间的素数之积（每个区间取一个），再乘上一个光滑数。我们直接使用光滑数本身：即所有素因子都不超过 $R=P^{\eta}$ 的整数 $n\leqslant P$，其中 $\eta$ 是一个小的正数。方法对一个变量 $n$ 所要求的，是一个任意指定大小、与其余因子互素、且由不太小的素数构成的因子。除一个稀疏集合之外，所有光滑数都有这样的因子（引理 3.1 与 3.2）。用这些因子对光滑数上的和作分解，所得并非我们所出发的那种和的形状，因为一个整数在给定大小下有许多因子；这涉及权（引理 3.3）。因此我们始终使用具有任意模至多 $1$ 的系数的光滑数上的和。

#### 3.1. 参数与集合（Parameters and sets）

在 §§3–9 中，我们固定一个整数 $k\geqslant 37$ 以及一个对 $k$ 容许的数 $\Theta$。参数的选取顺序如下。首先
$$0<\delta_0<\min\Big\{\frac1{40},\frac12\big(1-\eta_k(\Theta)\big)\Big\},\qquad 0<\varepsilon_2\leqslant\min\Big\{\frac1{100},\delta_0\Big\},$$
$$0<\gamma\leqslant\frac1{100k},\qquad 0<\varepsilon\leqslant\tfrac12\delta_0\sigma(\Theta).\tag{3.1}$$
在 §§3–8 中，$\gamma$ 与 $\varepsilon$ 是满足 (3.1) 的任意数；在 §9 中，它们按变量个数取得很小。界 $\gamma\leqslant 1/(100k)$ 只是为了方便而加；证明并不本质地用到它。其次，设 $\eta$ 是一个相对于 $k$、$\Theta$、$\delta_0$、$\varepsilon_2$、$\gamma$ 与 $\varepsilon$ 足够小的正数；特别地
$$\eta\leqslant\frac{3\gamma\varepsilon_2}{k}.\tag{3.2}$$
最后，设 $P$ 是一个相对于此前所有参数都足够大的实数，并令
$$R:=P^{\eta},\qquad L:=\log P,\qquad p_0:=L^3.$$
对实数 $X\geqslant 1$，设 $\mathcal{W}(X)$ 为满足下述条件的函数 $a:\mathbb{N}\to\mathbb{C}$ 的集合：对一切 $n$ 有 $|a(n)|\leqslant 1$，且除非 $n\in\mathcal{A}(X,R)$（即除非 $n\leqslant X$ 且 $n$ 没有超过 $R$ 的素因子），有 $a(n)=0$。对 $a\in\mathcal{W}(X)$，我们置
$$F_a(\alpha):=\sum_n a(n)e(\alpha n^k),$$
并对 $W>0$ 置
$$D(X,W):=\sup_{a\in\mathcal{W}(X)}X^k\,\mathrm{meas}\big\{\alpha\in\mathbb{T}:|F_a(\alpha)|\geqslant X/W\big\}.$$
我们各定理中的指数和是
$$f(\alpha):=\sum_{n\in\mathcal{A}(P,R)}e(\alpha n^k),$$
它是 $\mathcal{A}(P,R)$ 的指示函数 $a$ 所对应的 $F_a$。由于 $|F_a|\leqslant X$，有 $D(X,W)\leqslant X^k$；且当 $W<1$ 时 $D(X,W)=0$。类 $\mathcal{W}(X)$ 在下文出现的各种运算下封闭。设 $a\in\mathcal{W}(X)$、$e\in\mathbb{N}$，并设 $b:\mathbb{N}\to\mathbb{C}$ 满足 $|b|\leqslant 1$。则函数 $n\mapsto a(n)b(n)$ 属于 $\mathcal{W}(X)$，而 $y\mapsto a(ey)b(y)$ 属于 $\mathcal{W}(X/e)$，因为 $ey\in\mathcal{A}(X,R)$ 蕴含 $y\in\mathcal{A}(X/e,R)$。

#### 3.2. 可用素数，以及分解（Usable primes, and the decomposition）

若 $p_0<p\leqslant R$，我们称素数 $p$ 是**可用的**（usable）；对 $n\in\mathbb{N}$，令 $u(n)$ 表示恰好整除 $n$ 一次的那些可用素数之积。§§4 与 5 将要应用到的模是 $u(n)$ 的无平方因子因子。一个所有素因子都可用的无平方因子数 $d$ 整除 $u(n)$，当且仅当 $d\mid n$ 且 $(d,n/d)=1$。

**引理 3.1（窗口内的因子）.** 设 $1<A_1\leqslant A_2$ 且 $A_2\geqslant RA_1$。每个不含超过 $R$ 的素因子、且满足 $v\geqslant A_2$ 的无平方因子数 $v$ 都有一个因子 $d$ 满足 $A_1\leqslant d\leqslant A_2$。

**证明.** 设 $p_1<\cdots<p_t$ 是 $v$ 的素因子，并置 $\pi_i:=p_1\cdots p_i$（$0\leqslant i\leqslant t$）。则 $\pi_0=1<A_1$ 且 $\pi_t=v\geqslant A_2$。设 $i$ 是使 $\pi_i\geqslant A_1$ 的最小下标。则 $i\geqslant 1$，且 $\pi_i=\pi_{i-1}p_i<A_1R\leqslant A_2$。□

**引理 3.2（可用素数很少）.** 对 $X\geqslant 1$ 与 $A\geqslant 1$，有
$$\#\{n\in\mathcal{A}(X,R):u(n)<A\}\leqslant 228\,e^{10L^{3/4}}X^{3/4}A^{1/4}.$$

**证明.** 设 $n\in\mathcal{A}(X,R)$ 且 $v(n):=n/u(n)$。$v(n)$ 的每个素因子要么不超过 $p_0$，要么是至少整除 $v(n)$ 两次的可用素数。因此 $v(n)=bs$，其中 $b$ 没有超过 $p_0$ 的素因子，而 $s$ 是平方满的（squarefull，即每个素因子的指数至少为 $2$）。由于 $n\mapsto(u(n),v(n))$ 是单射，左边至多为 $\sum_{1\leqslant w<A}\mathcal{V}(X/w)$，其中 $\mathcal{V}(V)$ 是这种使得 $bs\leqslant V$ 的配对 $(b,s)$ 的个数。由 Rankin 技巧（Rankin's device），有
$$\mathcal{V}(V)\leqslant V^{3/4}\sum_b b^{-3/4}\sum_s s^{-3/4}=V^{3/4}\prod_{p\leqslant p_0}\big(1-p^{-3/4}\big)^{-1}\prod_p\Big(1+\frac{p^{-3/2}}{1-p^{-3/4}}\Big).$$
有 $p^{-3/4}\leqslant 2^{-3/4}<0.6$，且对 $0\leqslant t\leqslant 0.6$ 有 $-\log(1-t)\leqslant 2.5t$；此外 $1/(1-p^{-3/4})<2.5$。于是两个乘积分别至多为
$$\exp\Big(2.5\sum_{2\leqslant l\leqslant p_0}l^{-3/4}\Big)\leqslant e^{10p_0^{1/4}}=e^{10L^{3/4}}$$
与
$$\exp\Big(2.5\sum_{l\geqslant 2}l^{-3/2}\Big)=e^{2.5(\zeta(3/2)-1)}<57.$$
最后 $\sum_{1\leqslant w<A}w^{-3/4}\leqslant 4A^{1/4}$。□

对 $a\in\mathcal{W}(X)$ 与 $e\in\mathbb{N}$，记 $a^{[e]}(y):=a(ey)$，于是 $a^{[e]}\in\mathcal{W}(X/e)$；对 $d\in\mathbb{N}$，令当 $(n,d)=1$ 时 $a^{(d)}(n):=a(n)$，否则 $a^{(d)}(n):=0$。下一个引理取代了 [12] 中按给定大小的素因子对变量上的和作拆分的那一恒等式。

**引理 3.3（分解）.** 设 $X\geqslant 1$，设 $1<A_1\leqslant A_2$ 且 $A_2\geqslant RA_1$，设 $\mathcal{D}$ 为所有素因子都可用的无平方因子数 $d\in[A_1,A_2]$ 的集合，并对 $n\in\mathbb{N}$ 令 $\mathcal{D}(n):=\{d\in\mathcal{D}:d\mid u(n)\}$。设 $a\in\mathcal{W}(X)$。令当 $u(n)\geqslant A_2$ 时 $a_1(n):=a(n)$，否则 $a_1(n):=0$；并对 $d\in\mathcal{D}$ 令
$$a^{*d}(y):=\begin{cases}a(dy)/\#\mathcal{D}(dy), & (y,d)=1\ \text{且}\ u(dy)\geqslant A_2,\\ 0, & \text{其他情形}.\end{cases}$$
(a) 对 $d\in\mathcal{D}$ 有 $a^{*d}\in\mathcal{W}(X/d)$，且
$$F_{a_1}(\alpha)=\sum_{d\in\mathcal{D}}F_a^{*d}(d^k\alpha),\qquad |F_a(\alpha)-F_{a_1}(\alpha)|\leqslant 228\,e^{10L^{3/4}}X^{3/4}A_2^{1/4}\qquad(\alpha\in\mathbb{T}).$$
(b) 设 $d$ 为无平方因子数。则
$$F_a(\alpha)-F_a^{(d)}(\alpha)=\sum_{\substack{e\mid d\\ e>1}}\big(-\mu(e)\big)F_{a^{[e]}}(e^k\alpha).$$

**证明.** (a) 若 $u(n)\geqslant A_2$，则对 $v=u(n)$ 应用引理 3.1 得 $\mathcal{D}(n)\neq\varnothing$，因为 $u(n)$ 的每个因子都是无平方因子且由可用素数构成的。于是
$$F_{a_1}(\alpha)=\sum_{u(n)\geqslant A_2}a(n)e(\alpha n^k)\sum_{d\in\mathcal{D}(n)}\frac{1}{\#\mathcal{D}(n)}.$$
对 $d\in\mathcal{D}$，条件 $d\in\mathcal{D}(n)$ 意味着 $n=dy$ 且 $(y,d)=1$。交换求和次序即得该恒等式。若 $a^{*d}(y)\neq 0$，则 $a(dy)\neq 0$，于是 $dy\in\mathcal{A}(X,R)$ 且 $y\in\mathcal{A}(X/d,R)$；从而 $a^{*d}\in\mathcal{W}(X/d)$。最后，$F_a-F_{a_1}$ 是遍历那些 $u(n)<A_2$ 的 $n\in\mathcal{A}(X,R)$ 的和，其系数的模至多 $1$，故引理 3.2 适用。

(b) 由于 $1_{(n,d)>1}=-\sum_{e\mid(n,d),\,e>1}\mu(e)$，左端等于
$$\sum_{\substack{e\mid d\\ e>1}}\big(-\mu(e)\big)\sum_{e\mid n}a(n)e(\alpha n^k),$$
而内层和就是 $F_{a^{[e]}}(e^k\alpha)$。□

**约定（Convention）.** 从现在起，隐含常数可以依赖于 $k$、$\Theta$、$\delta_0$、$\varepsilon_2$、$\gamma$、$\varepsilon$ 与 $\eta$，但绝不依赖于 $P$、$X$、$W$ 与 $\alpha$，也不依赖于系数 $a\in\mathcal{W}(X)$。在 §4 中，依赖关系在每个引理中说明。在 §§4 与 5 中（它们不依赖于本节），字母 $m$ 表示一个无平方因子的模；这两节所要应用到的模是引理 3.3 中的数 $d\in\mathcal{D}$。这样的模有 $O(\log P/\log\log P)$ 个素因子，这就是为什么 §4 的常数对 $m$ 的素因子个数的依赖在那里被明确写出。

### 4. 到整除 $m^k$ 的模的指数和（Exponential sums to moduli dividing $m^k$）

本节的结果不依赖于 §3 中所作的选择：这里 $k\geqslant 3$ 与 $J\geqslant 1$ 是任意整数，数 $X\geqslant 2$ 是实数，而 $m$ 是一个至多有 $J$ 个素因子、且所有素因子都超过 $k$ 的无平方因子自然数。我们记
$$\vartheta:=\frac{\log m}{\log X}.$$
进一步，$q$ 是 $m^k$ 的一个满足 $q>X$ 的因子，记 $U:=\log q/\log X$（于是 $1<U\leqslant k\vartheta$），并对 $p\mid m$ 记 $e_p:=v_p(q)$；整数 $a$ 与 $q$ 互素，并且
$$\mathcal{S}:=\sum_{\substack{n\leqslant X\\ (n,m)=1}}e\Big(\frac{an^k}{q}\Big).$$
本节的隐含常数至多依赖于 $k$，在出现时也依赖于 $\varepsilon$，只是它们可能含有因子 $c^J$，其中 $c$ 只依赖于 $k$ 与 $\varepsilon$；这将在本节末尾说明。这些结果将要应用到的模有 $O(\log X/\log\log X)$ 个素因子，因此这样的因子是 $X^{o(1)}$。在 [12, Lemma 3.1] 中，和 $\mathcal{S}$ 是通过把它拆成模 $m$ 的某个幂的合适因子 $A$ 的剩余类、并对每个类应用一个 Weyl 型估计 [3, Theorem 5] 来界定的。我们使用另外两种手段。第一种是带平移的 van der Corput 差分，其中平移量是 $q$ 的因子的倍数，随后作完全化；这符合 van der Corput 方法的 $q$ 类比 [23, 17] 及其 $p$ 进版本 [28] 的精神。第二种也使用具有合适模 $A$ 的等差数列 $n_0+Ay$，如同 Postnikov 与 Gallagher [16] 关于到幂次模的特征和（character sums to powerful moduli）的工作，但同时对所有这些等差数列应用 Vinogradov 中值定理。此外，初始项 $n_0$ 并不局限于模 $A$ 剩余类的一个代表系：它在一个长度约为 $2X$ 的区间上变化，使得每个 $n$ 被表示约 $X/A$ 次，而由此产生的关于 $n_0$ 的平均把所涉及多项式的第二个系数带入其中。对大的 $U$，第二种手段是更好的；与 [12] 的方法的比较见 §12.1。

**引理 4.1（局部和）.** 设 $p>k$ 为素数，设 $e\geqslant 1$ 与 $d$ 为整数且 $2\leqslant d\leqslant k$，设 $\ell\in\mathbb{Z}$，并设 $f\in\mathbb{Z}[t]$ 是一个多项式，其所有系数模 $p$ 与 $ct^d$ 的系数同余，其中 $p\nmid c$。则
$$\sum_{\substack{n\bmod p^e\\ p\nmid n}}e\Big(\frac{f(n)+\ell n}{p^e}\Big)\leqslant dp^{e/2}.$$

**证明.** 置 $f_\ell:=f+\ell t$。则 $f_\ell'\equiv cdt^{d-1}+\ell$ 且 $f_\ell''\equiv cd(d-1)t^{d-2}\ (\mathrm{mod}\ p)$，并且 $p\nmid cd(d-1)$，因为 $2\leqslant d\leqslant k<p$。因此只要 $p\nmid y$ 就有 $f_\ell''(y)\not\equiv 0\ (\mathrm{mod}\ p)$，而同余式 $f_\ell'(y)\equiv 0\ (\mathrm{mod}\ p)$ 在 $p\nmid y$ 的解至多有 $d-1$ 个，且都是单根。

对 $e=1$，$f_\ell$ 模 $p$ 的约化次数为 $d$，其中 $2\leqslant d<p$，故由 Weil 界 [41]，完全和 $\sum_{n\bmod p}e(f_\ell(n)/p)$ 的模至多为 $(d-1)\sqrt{p}$；去掉 $n=0$ 这一项至多损失 $1$，而 $(d-1)\sqrt{p}+1\leqslant d\sqrt{p}$。

设 $e\geqslant 2$ 且 $u:=\lfloor e/2\rfloor$。写 $n=y+p^ut$，其中 $y$ 模 $p^u$、$p\nmid y$，而 $t$ 模 $p^{e-u}$。由于 $3u\geqslant e$，Taylor 公式给出 $f_\ell(n)\equiv f_\ell(y)+f_\ell'(y)p^ut+\frac12f_\ell''(y)p^{2u}t^2\ (\mathrm{mod}\ p^e)$；这里 $\frac12f_\ell''=f_\ell^{(2)}/2!$ 是整系数多项式，而给出 $i\geqslant 3$ 各项的多项式 $f_\ell^{(i)}/i!$ 也是整系数的，并且由于 $iu\geqslant 3u\geqslant e$，它们模 $p^e$ 为零。

若 $e=2u$，则关于 $t$ 的求和当 $p^u\mid f_\ell'(y)$ 时为 $p^u$，否则为 $0$。若 $e=2u+1$，写 $t=t_0+pt_1$，其中 $t_0$ 模 $p$，$t_1$ 模 $p^u$。关于 $t_1$ 的求和除非 $p^u\mid f_\ell'(y)$ 否则为零；而若 $f_\ell'(y)=p^uw$，则关于 $t$ 的求和等于 $p^u$ 乘以二次 Gauss 和 $\sum_{t_0\bmod p}e\big((wt_0+\frac12f_\ell''(y)t_0^2)/p\big)$，其模为 $\sqrt{p}$，因为 $p$ 是奇数且 $p\nmid f_\ell''(y)$。

由第一段，$f_\ell'$ 模 $p$ 在 $p\nmid y$ 时的根都是单根且至多有 $d-1$ 个；Hensel 引理表明，满足 $p\nmid y$ 且 $p^u\mid f_\ell'(y)$ 的剩余类 $y$ 模 $p^u$ 至多有 $d-1$ 个。在两种情形中，所讨论的和的模都至多为 $(d-1)p^{e/2}$。□

**引理 4.2（完全化）.** 设 $q_1\mid m^k$ 且 $(a_1,q_1)=1$，设 $d$ 为整数且 $2\leqslant d\leqslant k$，并设 $f\in\mathbb{Z}[t]$ 使得对每个素数 $p\mid q_1$，$f$ 的系数模 $p$ 与 $c_pt^d$ 的系数同余，其中 $p\nmid c_p$。则对每个长度至多 $X$ 的区间 $I$，有
$$\sum_{\substack{n\in I\\ (n,m)=1}}e\Big(\frac{a_1f(n)}{q_1}\Big)\ll Xq_1^{-1/2}+q_1^{1/2}\log(2q_1m).$$

**证明.** 设 $m_0$ 是整除 $m$ 但不整除 $q_1$ 的素数之积，并令 $q_2:=q_1m_0$。函数 $\psi(n):=e(a_1f(n)/q_1)1_{(n,m)=1}$ 的周期为 $q_2$，于是 $\psi(n)=\sum_{\ell\bmod q_2}\widehat{\psi}(\ell)e(\ell n/q_2)$，其中 $\widehat{\psi}(\ell)=q_2^{-1}\sum_{n\bmod q_2}\psi(n)e(-\ell n/q_2)$。由中国剩余定理，数 $q_2\widehat{\psi}(\ell)$ 是若干局部和之积，对每个素数 $p\mid m$ 有一个。对 $p\mid q_1$，该局部和属于引理 4.1 所处理的那一类，模为 $p^e$、$e=v_p(q_1)$，其中以 $f$ 乘以一个与 $p$ 互素的整数代替 $f$；它的模至多为 $kp^{e/2}$。对 $p\mid m_0$，它是 Ramanujan 和 $\sum_{n\bmod p,\,p\nmid n}e(\ell'n/p)$，其中 $(\ell',p)=(\ell,p)$，其模至多为 $(\ell,p)$。因此 $|\widehat{\psi}(\ell)|\leqslant k^Jq_1^{1/2}(\ell,m_0)/q_2$。我们取满足 $|\ell|\leqslant(q_2-1)/2$ 的代表 $\ell$，这是可能的，因为 $q_2$ 是奇数。由于
$$\Big|\sum_{n\in I}e\Big(\frac{\ell n}{q_2}\Big)\Big|\leqslant\min\Big\{X+1,\frac{1}{2\|\ell/q_2\|}\Big\}=\min\Big\{X+1,\frac{q_2}{2|\ell|}\Big\},$$
所讨论的和至多为
$$k^Jq_1^{1/2}\Big(\frac{X+1}{q_1}+\sum_{1\leqslant\ell\leqslant q_2/2}\frac{(\ell,m_0)}{\ell}\Big)\leqslant k^J\big((X+1)q_1^{-1/2}+2^Jq_1^{1/2}(1+\log q_2)\big),$$
这是因为 $\sum_{\ell\leqslant q_2/2}(\ell,m_0)/\ell\leqslant\sum_{g\mid m_0}\sum_{\ell'\leqslant q_2/(2g)}1/\ell'$，而 $m_0$ 至多有 $2^J$ 个因子。这给出该引理，因为 $X+1\leqslant 2X$ 且 $q_2\leqslant q_1m$。$q_1=1$ 的情形（此时关于 $f$ 的假设是空的）也包含在内；它在引理 4.3(ii) 中会用到。□

我们将使用下述形式的 Weyl–van der Corput 不等式。设 $(\xi_n)_{n\in\mathbb{Z}}$ 为复数，满足对 $n\notin[1,X]$ 有 $\xi_n=0$，并设 $A,Y\in\mathbb{N}$ 且 $AY\leqslant X$。则
$$\Big|\sum_n\xi_n\Big|^2\leqslant\frac{2X}{Y}\sum_{|y|<Y}\Big|\sum_n\xi_{n+yA}\overline{\xi_n}\Big|.\tag{4.1}$$
事实上，有 $Y\sum_n\xi_n=\sum_n\sum_{0\leqslant y<Y}\xi_{n+yA}$，其中 $n$ 取遍 $(-AY,X]$ 中的整数，这样的整数至多有 $2X$ 个。由 Cauchy 不等式，
$$Y^2\Big|\sum_n\xi_n\Big|^2\leqslant 2X\sum_n\Big|\sum_{0\leqslant y<Y}\xi_{n+yA}\Big|^2=2X\sum_{|y|<Y}(Y-|y|)\sum_n\xi_{n+yA}\overline{\xi_n},$$
这就给出 (4.1)。

**引理 4.3（差分）.** (i) 有 $\mathcal{S}\ll q^{1/2}\log(2qm)$。
(ii) 设 $1\leqslant j\leqslant k-2$ 且 $U\geqslant j+2^{-j}$，并置 $\varrho:=(j+2-U)/(2^{j+2}-2)$。若 $\varrho\geqslant\vartheta$，则
$$\mathcal{S}\ll X^{1-\varrho+\vartheta/2}\log(2qm).$$

**证明.** (i) 是引理 4.2 取 $q_1=q$、$a_1=a$、$f=t^k$ 的情形，因为 $X<q$。

(ii) 注意 $\varrho\geqslant\vartheta>0$。假设 $U\geqslant j+2^{-j}$ 等价于 $2^{j+1}\varrho\leqslant 1$，因此各数 $\mu_i:=(1-2^i\varrho)/U$（$1\leqslant i\leqslant j$）都是正的。置
$$s_{i,p}:=\max\{1,\lceil\mu_ie_p\rceil\},\qquad A_i:=\prod_{p\mid m}p^{s_{i,p}},\qquad Y_i:=\lfloor X/A_i\rfloor.$$
则 $A_i\leqslant q^{\mu_i}m=X^{1-2^i\varrho+\vartheta}\leqslant X^{1-\varrho}$，于是 $Y_i\geqslant 1$ 且 $Y_i\geqslant\frac12X^{2^i\varrho-\vartheta}$。整除 $m$ 的每个素数都整除每个 $A_i$；因此平移 $n\mapsto n+yA_i$ 保持条件 $(n,m)=1$。对 $0\leqslant i\leqslant j$ 以及整数元组 $\mathbf{y}=(y_1,\ldots,y_i)$，设 $\Delta_{\mathbf{y}}$ 为 $an^k/q$ 以步长 $y_1A_1,\ldots,y_iA_i$ 所作的 $i$ 重差分，即
$$\Delta_{\mathbf{y}}(n):=\frac{a}{q}\sum_{\boldsymbol{\epsilon}\in\{0,1\}^i}(-1)^{i-\epsilon_1-\cdots-\epsilon_i}\big(n+\epsilon_1y_1A_1+\cdots+\epsilon_iy_iA_i\big)^k,$$
设 $\mathcal{I}_{\mathbf{y}}$ 为使一切 $\boldsymbol{\epsilon}\in\{0,1\}^i$ 都满足 $n+\epsilon_1y_1A_1+\cdots+\epsilon_iy_iA_i\in[1,X]$ 的实数 $n$ 的集合，它是包含在 $[1,X]$ 中的一个区间；并置
$$\mathcal{S}_{\mathbf{y}}:=\sum_{\substack{n\in\mathcal{I}_{\mathbf{y}}\\ (n,m)=1}}e\big(\Delta_{\mathbf{y}}(n)\big);$$
于是当 $i=0$ 时 $\mathcal{S}_{\mathbf{y}}=\mathcal{S}$。我们用关于 $i$ 的归纳法证明
$$|\mathcal{S}|^{2^i}\ll X^{2^i}\sum_{l=1}^iY_l^{-2^{i-l}}+\frac{X^{2^i-1}}{Y_1\cdots Y_i}\sum_{\substack{\mathbf{y}=(y_1,\ldots,y_i)\\ 0<|y_l|<Y_l}}|\mathcal{S}_{\mathbf{y}}|\qquad(1\leqslant i\leqslant j).\tag{4.2}$$
设 $1\leqslant i\leqslant j$，并设 $\mathbf{y}'=(y_1,\ldots,y_{i-1})$。我们把 (4.1) 取 $A=A_i$、$Y=Y_i$ 应用于数 $\xi_n:=e(\Delta_{\mathbf{y}'}(n))$（$n\in\mathcal{I}_{\mathbf{y}'}$，$(n,m)=1$），而对所有其他 $n$ 取 $\xi_n:=0$。由于 $(n+y_iA_i,m)=(n,m)$，且 $\Delta_{\mathbf{y}'}(n+y_iA_i)-\Delta_{\mathbf{y}'}(n)=\Delta_{\mathbf{y}}(n)$（其中 $\mathbf{y}=(y_1,\ldots,y_i)$），(4.1) 右端的内层和在 $y_i\neq 0$ 时就是 $\mathcal{S}_{\mathbf{y}}$，而在 $y_i=0$ 时它等于 $\sum_n|\xi_n|^2\leqslant X$。于是
$$|\mathcal{S}_{\mathbf{y}'}|^2\leqslant\frac{2X^2}{Y_i}+\frac{2X}{Y_i}\sum_{0<|y_i|<Y_i}|\mathcal{S}_{(y_1,\ldots,y_i)}|.$$
对 $i=1$ 这就是 (4.2)。对 $2\leqslant i\leqslant j$，我们把 $i-1$ 时的 (4.2) 平方，对至多 $2^{i-1}Y_1\cdots Y_{i-1}$ 个元组 $\mathbf{y}'$ 上的和用 Cauchy 不等式，再代入上一个显示式；这就给出 $i$ 时的 (4.2)。从现在起在 (4.2) 中取 $i=j$，并令 $\mathbf{y}=(y_1,\ldots,y_j)$。按多项式定理展开 $\Delta_{\mathbf{y}}$，只有含每个步长 $y_iA_i$ 的那些单项式保留下来，于是
$$\Delta_{\mathbf{y}}(n)=\frac{ay_1\cdots y_jA_1\cdots A_j}{q}f_{\mathbf{y}}(n),\qquad f_{\mathbf{y}}\in\mathbb{Z}[t],$$
并且 $f_{\mathbf{y}}$ 的系数模每个素数 $p\mid m$ 与 $\frac{k!}{(k-j)!}t^{k-j}$ 的系数同余，因为其他每一项都多带一个因子 $y_iA_i$。注意 $p\nmid k!$ 且 $k-j\geqslant 2$。令 $q_A:=q/(q,A_1\cdots A_j)$。整除 $q_A$ 的素数不整除 $A_1\cdots A_j/(q,A_1\cdots A_j)$，因此 $ay_1\cdots y_jA_1\cdots A_j/q$ 的既约分母是 $q_A/(q_A,y_1\cdots y_j)$。取 $d=k-j$ 应用引理 4.2 得
$$\mathcal{S}_{\mathbf{y}}\ll X(q_A,y_1\cdots y_j)^{1/2}q_A^{-1/2}+q_A^{1/2}\log(2qm).$$
满足 $g\mid y_1\cdots y_j$ 的 $\mathbf{y}$ 的个数至多为 $d_j(g)2^jY_1\cdots Y_j/g$，其中 $d_j(g)$ 是把 $g$ 分解为 $j$ 个因子所得分解的个数；而 $q_A$ 至多有 $(k+1)^J$ 个因子；因此 $\sum_{\mathbf{y}}(q_A,y_1\cdots y_j)^{1/2}\ll Y_1\cdots Y_j$。于是
$$|\mathcal{S}|^{2^j}\ll X^{2^j}\sum_{i=1}^jY_i^{-2^{j-i}}+X^{2^j-1}\big(Xq_A^{-1/2}+q_A^{1/2}\log(2qm)\big).$$
现在 $v_p(q_A)=\max\{e_p-\sum_is_{i,p},0\}$ 介于 $e_p(1-\sum_i\mu_i)-j$ 与 $e_p(1-\sum_i\mu_i)$ 之间，并且
$$E:=U\Big(1-\sum_{i=1}^j\mu_i\Big)=U-j+(2^{j+1}-2)\varrho=2-2^{j+1}\varrho\geqslant 1,$$
最后一个等式正是 $\varrho$ 的定义。从而 $X^{E-j\vartheta}\leqslant q_A\leqslant X^E$，而上面三项分别至多为
$$2^{2j}jX^{2^j(1-\varrho)+2^{j-1}\vartheta},\qquad X^{2^j-1+2^j\varrho+j\vartheta/2},\qquad X^{2^j(1-\varrho)}\log(2qm).$$
中间一项不超过 $X^{2^j(1-\varrho)+2^{j-1}\vartheta}$，因为 $2^{j+1}\varrho\leqslant 1$ 且 $j\leqslant 2^j$。□

**引理 4.4（平移剩余类上的中值）.** 设 $D$ 为整数，$4\leqslant D\leqslant k-1$ 且 $U/(D+1)+\vartheta<1$。则对每个 $\varepsilon>0$，有
$$\mathcal{S}\ll X^{1+\varepsilon-\varrho'},\qquad \varrho':=\frac{1}{D(D+1)}\min\Big\{\frac{2U}{D+1}-2D\vartheta,\ 1-D\vartheta,\ D\Big(1-\frac{U}{D+1}\Big)-D\vartheta\Big\}.$$

**证明.** 设 $s_p:=\max\{1,\lceil e_p/(D+1)\rceil\}$，$A:=\prod_{p\mid m}p^{s_p}$，于是 $A\leqslant q^{1/(D+1)}m<X$；并置 $Y:=\lfloor X/A\rfloor$；于是 $Y\geqslant 1$ 且 $AY\leqslant X<2AY$。令当 $1\leqslant n\leqslant X$ 且 $(n,m)=1$ 时 $\xi(n):=e(an^k/q)$，而对所有其他整数 $n$ 令 $\xi(n):=0$。整除 $m$ 的每个素数都整除 $A$，因此对一切整数 $n_0$ 与 $y$ 有 $(n_0+Ay,m)=(n_0,m)$。于是每个满足 $\xi(n)\neq0$ 的 $n$ 都恰有 $Y$ 个表示 $n=n_0+Ay$（$0\leqslant y<Y$），且在每个表示中 $n_0$ 属于集合 $\mathcal{R}$——它由所有满足 $-AY<n_0\leqslant X$ 与 $(n_0,m)=1$ 的整数 $n_0$ 组成。从而
$$Y\mathcal{S}=\sum_{n_0\in\mathcal{R}}\sum_{0\leqslant y<Y}\xi(n_0+Ay),\qquad \#\mathcal{R}\leqslant 2X.\tag{4.3}$$
因此，等差数列 $n_0+Ay$ 并非限制为模 $A$ 的每个剩余类只取一个：每个类由同一个等差数列的约 $2Y$ 个平移来代表，而下面要利用的正是对这些平移的平均。

设 $n_0\in\mathcal{R}$。满足 $0\leqslant y<Y$ 与 $1\leqslant n_0+Ay\leqslant X$ 的整数 $y$ 构成一个区间。由于 $(D+1)s_p\geqslant e_p$，$a(n_0+Ay)^k/q$ 中 $y^i$ 的系数对 $i>D$ 是整数，因此对这些 $y$ 有
$$\xi(n_0+Ay)=e\Big(\sum_{i=0}^D\alpha_i(n_0)y^i\Big),\qquad \alpha_i(n_0):=\frac aq\binom ki A^in_0^{k-i}.$$
对 $\beta\in\mathbb{R}^D$ 与 $t\in\mathbb{N}$，令 $g_t(\beta):=\sum_{0\leqslant y<t}e(\beta_1y+\cdots+\beta_Dy^D)$，$g^*(\beta):=\max_{t\leqslant Y}|g_t(\beta)|$，并记 $\boldsymbol{\alpha}(n_0):=(\alpha_1(n_0),\ldots,\alpha_D(n_0))$。(4.3) 中的内层和是两个"从首段起求和"之差，故其模至多为 $2g^*(\boldsymbol{\alpha}(n_0))$。取 $2w:=D(D+1)$，由 Hölder 不等式得
$$Y^{2w}|\mathcal{S}|^{2w}\leqslant\Big(2\sum_{n_0\in\mathcal{R}}g^*(\boldsymbol{\alpha}(n_0))\Big)^{2w}\leqslant 2^{2w}(2X)^{2w-1}\sum_{n_0\in\mathcal{R}}g^*(\boldsymbol{\alpha}(n_0))^{2w}.\tag{4.4}$$
令 $\mathcal{Q}:=\prod_{i\leqslant D}[-Y^{-i},Y^{-i}]$，并设 $\beta\in\boldsymbol{\alpha}+\mathcal{Q}$。每个 $y^i$ 在 $[0,Y]$ 上单调，故多项式 $\sum_i(\alpha_i-\beta_i)y^i$ 在 $[0,Y]$ 上的全变差至多为 $\sum_i|\alpha_i-\beta_i|Y^i\leqslant D$；因此 $y\mapsto e(\sum_i(\alpha_i-\beta_i)y^i)$ 在 $[0,Y]$ 上的全变差至多 $2\pi D$，而分部求和给出 $g^*(\boldsymbol{\alpha})\leqslant(1+2\pi D)g^*(\beta)$。对 $\beta\in\boldsymbol{\alpha}(n_0)+\mathcal{Q}$ 作平均、对 $n_0$ 求和，并利用 $g^*$ 对每个变量以 $1$ 为周期，我们得到（对给定的 $n_0$，$\mathbb{R}^D$ 中的一点至多落在 $3^D$ 个形如 $\boldsymbol{\alpha}(n_0)+\mathcal{Q}+\mathbf{m}$（$\mathbf{m}\in\mathbb{Z}^D$）的集合中，因为 $\mathcal{Q}$ 的边长至多为 $2$）
$$\sum_{n_0\in\mathcal{R}}g^*(\boldsymbol{\alpha}(n_0))^{2w}\ll Y^{D(D+1)/2}\mathcal{N}\int_{\mathbb{T}^D}g^*(\beta)^{2w}\,\mathrm{d}\beta,\tag{4.5}$$
其中
$$\mathcal{N}:=\sup_{\beta\in\mathbb{R}^D}\#\{n_0\in\mathcal{R}:\beta\in\boldsymbol{\alpha}(n_0)+\mathcal{Q}+\mathbb{Z}^D\}.$$
其次，取 $\mathbf{e}_1:=(1,0,\ldots,0)$，有恒等式
$$g_t(\beta)=\int_0^1g_Y(\beta+u\mathbf{e}_1)\sum_{0\leqslant y<t}e(-uy)\,\mathrm{d}u\qquad(t\leqslant Y),$$
而界 $\big|\sum_{0\leqslant y<t}e(-uy)\big|\leqslant\min\{Y,1/(2\|u\|)\}$ 与 Hölder 不等式给出
$$\int_{\mathbb{T}^D}g^*(\beta)^{2w}\,\mathrm{d}\beta\ll(\log 2Y)^{2w}\int_{\mathbb{T}^D}|g_Y(\beta)|^{2w}\,\mathrm{d}\beta\ll Y^{w+\varepsilon},$$
最后一个界是 Bourgain、Demeter 与 Guth [5] 对次数 $D\geqslant 4$ 所证明、以及 Wooley [50] 借助嵌套有效同余法对所有次数所证明的 Vinogradov 中值定理；由平移不变性，$0\leqslant y<Y$ 上的和与 $1\leqslant y\leqslant Y$ 上的和具有相同的中值。（引理中 $D\geqslant 4$ 的限制在证明中并未用到；更小的 $D$ 不需要。）由于 $D(D+1)/2=w$，由 (4.4) 与 (4.5) 推得
$$|\mathcal{S}|^{2w}\ll X^{2w-1}\mathcal{N}Y^{\varepsilon},\qquad\text{即}\qquad \mathcal{S}\ll X^{1+\varepsilon}\Big(\frac{\mathcal{N}}{X}\Big)^{1/(D(D+1))}.\tag{4.6}$$

我们用两个首项系数来界定 $\mathcal{N}$。置 $q_D:=\prod_{p\mid m}p^{\max\{e_p-Ds_p,0\}}$。由于对 $p\mid m$ 有 $p\nmid a\binom kD$，有
$$\alpha_D(n_0)\equiv\frac{bn_0^{k-D}}{q_D}\ (\mathrm{mod}\ 1)\qquad\text{其中 }(b,q_D)=1.$$
此外 $q_D\mid A$，因为 $e_p-Ds_p\leqslant s_p$；于是 $\alpha_D(n_0)$ 只依赖于 $n_0$ 模 $q_D$ 的剩余类。其次，对整数 $\rho$ 与 $t$，二项式定理给出
$$\alpha_{D-1}(\rho+At)=\frac aq\binom{k}{D-1}A^{D-1}\sum_{i\geqslant 0}\binom{k-D+1}{i}\rho^{k-D+1-i}A^it^i\equiv\alpha_{D-1}(\rho)+D\alpha_D(\rho)t\ (\mathrm{mod}\ 1),$$
因为 $q$ 整除 $A^{D+1}$，故 $i\geqslant 2$ 的项都是整数；并且 $(k-D+1)\binom{k}{D-1}$ 等于 $D\binom kD$。若 $(\rho,m)=1$，则 $D\alpha_D(\rho)\equiv b'/q_D\ (\mathrm{mod}\ 1)$，其中 $(b',q_D)=1$，因为 $m$ 的任何素因子都不整除 $D$。于是，当 $t$ 取遍 $q_D$ 个连续整数时，各数 $\alpha_{D-1}(\rho+At)$ 模 $1$ 恰好取遍 $q_D$ 个点 $\alpha_{D-1}(\rho)+j/q_D$（$0\leqslant j<q_D$），每点一次。

现在固定 $\beta\in\mathbb{R}^D$，并把 $\mathcal{R}$ 中的元素写成 $n_0=\rho+At$，其中 $1\leqslant\rho\leqslant A$、$(\rho,m)=1$、$t\in\mathbb{Z}$。对每个 $\rho$，使 $\rho+At\in\mathcal{R}$ 的整数 $t$ 是连续的，且至多有 $2Y+1\leqslant 3Y$ 个，因为它们落在一个长度为 $X/A+Y<2Y+1$ 的半开区间内。条件 $\|\alpha_D(n_0)-\beta_D\|\leqslant Y^{-D}$ 只涉及 $\rho$。模 $q_D$ 的剩余类 $c$ 中至多有 $2q_DY^{-D}+1$ 个满足 $\|c/q_D-\beta_D\|\leqslant Y^{-D}$；映射 $r\mapsto r^{k-D}$ 在模 $q_D$ 的既约剩余类上是至多 $k^J$ 对一的（注意 $k-D\geqslant 1$，且 $q_D$ 至多有 $J$ 个素因子，它们都是奇数）；而模 $q_D$ 的每个剩余类含有 $A/q_D$ 个 $\rho$。因此该条件对至多 $k^J(A/q_D)(2q_DY^{-D}+1)$ 个 $\rho$ 成立。对其中的每个 $\rho$，使 $\rho+At\in\mathcal{R}$ 且 $\|\alpha_{D-1}(\rho+At)-\beta_{D-1}\|\leqslant Y^{1-D}$ 的 $t$ 的个数至多为 $3Y$。由上一段，它也至多为 $(3Y/q_D+1)(2q_DY^{1-D}+1)$：$t$ 的取值可以被至多 $3Y/q_D+1$ 个长为 $q_D$ 的连续整数块覆盖，而在每块中，点 $\alpha_{D-1}(\rho)+j/q_D$ 里至多有 $2q_DY^{1-D}+1$ 个落在 $\beta_{D-1}$ 模 $1$ 的 $Y^{1-D}$ 邻域内。因此
$$\mathcal{N}\leqslant k^J\frac{A}{q_D}\Big(\frac{2q_D}{Y^D}+1\Big)\min\Big\{3Y,\ \Big(\frac{3Y}{q_D}+1\Big)\Big(\frac{2q_D}{Y^{D-1}}+1\Big)\Big\}.$$
若 $q_D>Y^D$，我们用最小值中的第一项，得到 $\mathcal{N}\leqslant 9k^JAY^{1-D}$。若 $q_D\leqslant Y^D$，则第二项给出
$$\mathcal{N}\leqslant 3k^J\frac{A}{q_D}\Big(\frac{6}{Y^{D-2}}+\frac{3Y}{q_D}+\frac{2q_D}{Y^{D-1}}+1\Big).$$
由于 $AY\leqslant X$ 且 $D\geqslant 2$，我们断定在两种情形下都有
$$\frac{\mathcal{N}}{X}\ll\frac{1}{q_D^2}+\frac{1}{q_DY}+\frac{1}{Y^D}.\tag{4.7}$$
最后，$Y\geqslant X/(2A)\geqslant\frac12X^{1-U/(D+1)-\vartheta}$，而不等式 $e_p-Ds_p\geqslant e_p/(D+1)-D$ 给出 $q_D\geqslant q^{1/(D+1)}m^{-D}=X^{U/(D+1)-D\vartheta}$。此外 $A/q_D$ 整除 $m^D$：$p$ 在 $A/q_D$ 中的指数是 $\min\{s_p,(D+1)s_p-e_p\}$，而当 $e_p\geqslant 1$ 时 $(D+1)s_p-e_p\leqslant D$，当 $e_p=0$ 时 $s_p=1$。因此 $q_DY\geqslant q_DX/(2A)\geqslant\frac12Xm^{-D}=\frac12X^{1-D\vartheta}$。该引理现在由 (4.6) 与 (4.7) 推出。□

下一个引理把前面几个引理结合起来。回顾定义 2.1 与 2.2。

**引理 4.5.** 设 $k\geqslant 37$，$\Theta$ 对 $k$ 容许，设 $1<\theta\leqslant\Theta$，并设 $m\leqslant X^{\theta/k}$。则对每个 $\varepsilon>0$，有
$$\mathcal{S}\ll X^{1-(1-\eta_k(\theta))\varsigma(U)+\varepsilon}\leqslant X^{1-(1-\eta_k(\theta))\sigma(\theta)+\varepsilon}.$$

**证明.** 这里 $\vartheta\leqslant\theta/k\leqslant\varpi(\theta)$ 且 $1<U\leqslant k\vartheta\leqslant\theta$，这给出第二个不等式。此外由 (2.2) 有 $\vartheta\kappa(\theta)\leqslant\eta_k(\theta)<1$。我们断言：在表 2 所列的每个 $U$ 的范围内，表中指明的引理给出
$$\mathcal{S}\ll X^{1-(1-\vartheta\kappa(\theta))\varsigma(U)+\varepsilon}.\tag{4.8}$$
这就够了。注意一个范围只当 $\theta$ 超过其左端点时才含有满足 $U\leqslant\theta$ 的点。

**表 2.** 引理 4.5 证明中的各种情形。最后两行中 $D$ 取遍整数 $D\geqslant 4$。

| 行号 | $U$ 的范围 | 引理 | $\varsigma(U)$ | $\varsigma(U)\geqslant$ |
|---|---|---|---|---|
| 1 | $1<U\leqslant\frac32$ | 4.3(i) | $(2-U)/2$ | $\frac14$ |
| 2 | $\frac32<U\leqslant\frac94$ | 4.3(ii)，$j=1$ | $(3-U)/6$ | $\frac18$ |
| 3 | $\frac94<U\leqslant\frac{25}{8}$ | 4.3(ii)，$j=2$ | $(4-U)/14$ | $\frac1{16}$ |
| 4 | $\frac{25}{8}<U\leqslant\frac72$ | 4.3(ii)，$j=3$ | $(5-U)/30$ | $\frac1{20}$ |
| 5 | $\frac72<U\leqslant\frac{15}{4}$ | 4.4，$D=4$ | $\frac1{20}$ | $\frac1{20}$ |
| 6 | $D-\frac1D<U\leqslant\frac{(D+1)^2}{D+2}$ | 用 $D$ 的 4.4 | $(D+1-U)/(D+1)^2$ | $\frac1{(D+1)(D+2)}$ |
| 7 | $\frac{(D+1)^2}{D+2}<U\leqslant D+1-\frac1{D+1}$ | 用 $D+1$ 的 4.4 | $\frac1{(D+1)(D+2)}$ | $\frac1{(D+1)(D+2)}$ |

**第 1 至 4 行.** 在第 1 行，引理 4.3(i) 给出 $\mathcal{S}\ll X^{U/2}\log(2qm)$，而 $1-\varsigma(U)=U/2$。在第 2、3、4 行，引理 4.3(ii) 中的数 $\varrho$ 等于 $\varsigma(U)$，而假设 $U\geqslant j+2^{-j}$ 成立。在这些范围上 $\varsigma$ 递减，因此 $\varsigma(U)$ 分别至少为 $\frac18$、$\frac1{16}$ 与 $\frac1{20}$。第 3 行仅当 $\theta>\frac94$ 时才出现，第 4 行仅当 $\theta>\frac{25}{8}$ 时才出现；因此 $\kappa(\theta)$ 在第 2、3、4 行分别至少为 $4,8,10$，而 $\vartheta\leqslant\varpi(\theta)$ 至多分别为 $\frac1{16},\frac1{16},\frac1{20}$。于是在这三行中都有 $\varrho\geqslant\vartheta$ 且 $\kappa(\theta)\varsigma(U)\geqslant\frac12$。由于 $j\leqslant k-2$，引理 4.3(ii) 适用并给出 $\mathcal{S}\ll X^{1-\varsigma(U)+\vartheta/2}\log(2qm)$，其中 $\frac12\vartheta\leqslant\vartheta\kappa(\theta)\varsigma(U)$。因子 $\log(2qm)\ll\log X$ 被吸收到 $X^{\varepsilon}$ 中。

**第 5 至 7 行.** 设 $D'$ 表示应用引理 4.4 时的次数：第 5 行 $D'=4$，第 6 行 $D'=D$，第 7 行 $D'=D+1$。在这三行中都有
$$\max\Big\{\frac72,\frac{D'^2}{D'+1}\Big\}<U\leqslant\frac{(D'+1)^2}{D'+2},\tag{4.9}$$
因为 $D-\frac1D\geqslant\frac{D^2}{D+1}$ 且 $D'-\frac1{D'}\leqslant\frac{(D'+1)^2}{D'+2}$。置
$$V:=D'\Big(1-\frac{U}{D'+1}\Big)\qquad\text{与}\qquad T_0:=\min\{1,V\}.$$
则由 (4.9) 有 $V\geqslant D'/(D'+2)$，且 $D'(D'+1)\varsigma(U)=T_0$：事实上 $V\geqslant 1$ 恰好当 $U\leqslant D'-\frac1{D'}$ 时成立，而这在第 5 与第 7 行中是情形，那里 $\varsigma(U)=\frac1{D'(D'+1)}$；而在第 6 行中 $V\leqslant 1$ 且 $\varsigma(U)=V/(D'(D'+1))$。记 $\kappa:=\kappa(\theta)$；由于 $\theta\geqslant U>\frac72$，有 $\kappa\geqslant\theta+4\geqslant U+4$。由 (4.9) 得 $D'<U+1$，于是
$$\kappa>D'+2\qquad\text{且}\qquad \kappa U\geqslant U(U+4)>\frac{D'^2(D'+2)^2}{(D'+1)^2}\geqslant D'(D'+1),$$
最后一个不等式等价于 $D'(D'+2)^2\geqslant(D'+1)^3$。此外 $D'\geqslant 4$，且 $D'<\theta+1\leqslant k-1$，因为 $\theta\leqslant\Theta<\sqrt{k}$。最后，由 (4.9) 有 $1-U/(D'+1)\geqslant 1/(D'+2)$，且 $1/(D'+2)>1/\kappa>\vartheta$；因此引理 4.4 可以以 $D'$ 代替 $D$ 来应用。它给出 $\mathcal{S}\ll X^{1+\varepsilon-\varrho'}$，其中
$$D'(D'+1)\varrho'=\min\Big\{\frac{2U}{D'+1}-2D'\vartheta,\ 1-D'\vartheta,\ V-D'\vartheta\Big\},$$
而剩下的就是要证明右端三个数每一个都至少为 $T_0(1-\kappa\vartheta)$。回顾 $0<T_0\leqslant 1$ 且 $0<\vartheta<1/\kappa$。差 $\frac{2U}{D'+1}-2D'\vartheta-(1-\kappa\vartheta)$ 是关于 $\vartheta$ 的线性函数，它在 $\vartheta=0$ 处（因为由 (4.9) 有 $2U\geqslant D'+1$）与在 $\vartheta=1/\kappa$ 处（因为 $\kappa U\geqslant D'(D'+1)$）都非负。因此第一个数至少为 $1-\kappa\vartheta\geqslant T_0(1-\kappa\vartheta)$；第二个数也是如此，因为 $\kappa>D'$。最后，$V-D'\vartheta\geqslant T_0-D'\vartheta\geqslant T_0-T_0\kappa\vartheta$，因为 $T_0\kappa\geqslant D'\kappa/(D'+2)\geqslant D'$。这就证明了第 5 至 7 行中的 (4.8)。□

**对 $J$ 的依赖.** 我们指出数 $J$ 在引理 4.2–4.5 的隐含常数中出现在何处；所有其他常数只依赖于 $k$ 与 $\varepsilon$。在引理 4.2 中，证明给出的界是 $k^J\big((X+1)q_1^{-1/2}+2^Jq_1^{1/2}(1+\log q_2)\big)$，而 $1+\log q_2\leqslant 2\log(2q_1m)$；因此隐含常数至多为 $4(2k)^J$。在引理 4.3 中，第 (i) 部分是引理 4.2 的特殊情形。在第 (ii) 部分，不等式 (4.2) 的证明中所用常数只依赖于 $j<k$，因为它来自 (4.1)、Cauchy 不等式以及元组个数 $2^{i-1}Y_1\cdots Y_{i-1}$，而各和 $\mathcal{S}_{\mathbf{y}}$ 由引理 4.2 估计。此外
$$\sum_{\mathbf{y}}(q_A,y_1\cdots y_j)^{1/2}\leqslant\sum_{g\mid q_A}g^{1/2}\#\{\mathbf{y}:g\mid y_1\cdots y_j\}\leqslant 2^jY_1\cdots Y_j\sum_{g\mid q_A}d_j(g)g^{-1/2},$$
并且 $\sum_{g\mid q_A}d_j(g)\leqslant(k+1)^J\binom{2k}{k}^J$，因为 $q_A$ 整除 $m^k$，故至多有 $J$ 个素因子，每个的指数至多为 $k$，且对 $\nu\leqslant k$、$j<k$ 有 $d_j(p^\nu)=\binom{\nu+j-1}{j-1}\leqslant\binom{2k}{k}$。其余因子只依赖于 $k$。因此 $|\mathcal{S}|^{2^j}$ 的界所带的隐含常数至多为 $c(k)^J$，而 $|\mathcal{S}|$ 的界所带的至多为 $c(k)^{J/2^j}\leqslant c(k)^J$。在引理 4.4 中，$J$ 只通过 $\mathcal{N}$ 的界中的因子 $k^J$ 进入，它贡献因子 $k^{J/(D(D+1))}$。引理 4.5 把这些引理结合起来，其中因子 $\log X$ 与 $\log(2qm)\ll\log X$ 被吸收到 $X^{\varepsilon}$ 中，而其常数只依赖于 $k$ 与 $\varepsilon$（注意 $\theta\leqslant\Theta<\sqrt{k}$）。于是引理 4.5 中的隐含常数至多为 $c(k,\varepsilon)^J$，其中 $c(k,\varepsilon)\geqslant 1$ 只依赖于 $k$ 与 $\varepsilon$；特别地，它对 $\Theta$ 与 $\theta$ 一致，这正是引理 6.1 所需要的。