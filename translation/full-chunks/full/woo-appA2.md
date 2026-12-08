并置 $|\mathfrak{F}|:=\sum_{c\in\mathcal{C}}|T_c|$。若 $\alpha\notin\mathbb{Z}$，则称该系统是**扭曲的**（twisted）。令 $\delta_p(c)$ 为 $\Phi'_{p,c}$ 在圆盘上模 $p$ 的剩余。**重数** $\mu(\mathfrak{F})$ 是满足下述条件的指标 $c$ 的最大个数：它们具有相同的类 $\kappa(c)$，或对所有 $p\mid M$ 具有相同的剩余 $\delta_p(c)$。于是 $|\mathcal{C}|\leqslant\mu(\mathfrak{F})M$，且平凡地 $|\mathfrak{F}|\leqslant\mu(\mathfrak{F})(X'+M)$。

**(O1) 完全化.** 令 $\mu:=\mu(\mathfrak{F})$。则 $|\mathfrak{F}|\leqslant\mu(4X'r^{-1/2}+2r^{1/2}\log(3r))$；并且，若 $\mathfrak{F}$ 不扭曲且所有剩余 $\delta_p(c)$ 均非零，则 $|\mathfrak{F}|\leqslant2\mu r^{1/2}\log(3r)$。事实上，函数
$$\psi_c(n):=\mathbf{1}_{n\equiv\kappa(c)\bmod M}\prod_{p\mid M}e\Bigl(\frac{\Phi_{p,c}(n)}{p^{\epsilon_p}}\Bigr)$$
的周期为 $r$。设 $\bar u_p$ 是 $r/p^{\epsilon_p}$ 模 $p^{\epsilon_p}$ 的逆元；则 $1/r\equiv\sum_p\bar u_p/p^{\epsilon_p}\pmod 1$，而由中国剩余定理
$$\widehat{\psi}_c(\ell):=r^{-1}\sum_{n\bmod r}\psi_c(n)e(-\ell n/r)=r^{-1}\prod_pS_{p,c}(\bar u_p\ell),$$
其中 $S_{p,c}$ 是关于 $\Phi_{p,c}$ 与 $e=\epsilon_p$ 的断言中的和。由该断言，$|\widehat{\psi}_c(\ell)|\leqslant r^{-1/2}$，且除非 $\ell\equiv\kappa^*(c)\pmod M$，有 $\widehat{\psi}_c(\ell)=0$；这里 $\kappa^*(c)$ 是对所有 $p\mid M$ 满足 $\bar u_p\kappa^*(c)\equiv\delta_p(c)\pmod p$ 的类。置 $y:=-\alpha r$，并对 $\ell$ 取 $(y-\frac r2,y+\frac r2]$ 中的整数。则 $T_c=\sum_\ell\widehat{\psi}_c(\ell)G((\ell-y)/r)$，其中 $G(\zeta):=\sum_{n\in\mathcal{I}}e(\zeta n)$ 在 $|\zeta|\leqslant\frac12$ 时满足 $|G(\zeta)|\leqslant\min\{X'+1,1/(2|\zeta|)\}$。每个 $\ell$ 至多属于 $\mu$ 个指标 $c$，因此
$$|\mathfrak{F}|\leqslant\mu r^{-1/2}\sum_\ell\min\Bigl\{X'+1,\frac{r}{2|\ell-y|}\Bigr\}\leqslant\mu r^{-1/2}\bigl(2X'+2+r(1+\log r)\bigr).$$
若 $\alpha\in\mathbb{Z}$，则 $y\equiv0\pmod M$；而当剩余 $\delta_p(c)$ 非零时，对每个 $p\mid M$ 有 $\kappa^*(c)\not\equiv0$。于是所有非零项中 $\ell\neq y$，项 $2X'+2$ 可以略去。

**(O2) 差分.** 令 $\mu:=\mu(\mathfrak{F})$，设 $M\leqslant X'$，并设 $B_0$ 是满足 $M\mid B_0\leqslant X'$ 的自然数；置 $H:=\lfloor X'/B_0\rfloor$。对 $0<|h|<H$，令 $T_{c,h}$ 为
$$\prod_p e\Bigl(\frac{\Phi_{p,c}(n+hB_0)-\Phi_{p,c}(n)}{p^{\epsilon_p}}\Bigr)$$
在满足 $n\equiv\kappa(c)\pmod M$ 且 $n,n+hB_0\in\mathcal{I}$ 的整数 $n$ 上的和，并令 $V_h:=\sum_c|T_{c,h}|$。则
$$|\mathfrak{F}|^2\leqslant3\mu\frac{X'}{H}\Bigl(2\mu X'+\sum_{0<|h|<H}V_h\Bigr). \tag{A.15}$$
事实上，对 $n\in\mathcal{I}$ 令 $\xi_n:=\sum_ce(\alpha n)\psi_c(n)$，否则令 $\xi_n:=0$。如 (4.1) 的证明中那样，有 $H\sum_n\xi_n=\sum_n\sum_{0\leqslant h<H}\xi_{n+hB_0}$；又因 $M\mid B_0$，右端只出现模 $M$ 同余于某个 $\kappa(c)$、且落在长度 $2X'$ 的区间内的整数 $n$，其个数至多为 $3X'/M$。Cauchy 不等式给出 $|T_c|^2\leqslant(3X'/(MH))\sum_{|h|<H}|\sum_n\xi_{n+hB_0}\xi_n|$；$h=0$ 的项至多为 $2X'/M$，而对 $h\neq0$，内层和是 $e(\alpha hB_0)T_{c,h}$。现在对 $c$ 用 Cauchy 不等式（因 $|\mathcal{C}|\leqslant\mu M$）即得 (A.15)。设 $p\mid M$ 且 $j:=v_p(hB_0)\geqslant1$。若 $j<\epsilon_p$，则 $T_{c,h}$ 中属于 $p$ 的因子为 $e(\Psi(n)/p^{\epsilon_p-j})$，其中 $\Psi(x):=(\Phi_{p,c}(x+hB_0)-\Phi_{p,c}(x))p^{-j}$；展开 $(y+hB_0)^l$ 可见 $\Psi$ 是同一圆盘上系数属于 $\mathbb{Z}_p$ 的幂级数，其 $i$ 次系数模 $p$ 同余于 $u(i+1)\alpha_{i+1}$，其中 $u:=hB_0p^{-j}$。由于 $(i+1)\binom{v}{i+1}=v\binom{v-1}{i}$，级数 $\Psi$ 具有类型 $v-1$ 与阶 $N-1$，常数为 $uABv$ 与 $B$，其线性系数 $\equiv uAB^2v(v-1)\not\equiv0$，即它是乘积 $uABv\cdot B\cdot(v-1)$。若 $\epsilon_p-j\leqslant1$，则该因子在类 $\kappa(c)$ 上为常数，因为此时 $\Psi(n)$（或当 $j\geqslant\epsilon_p$ 时的 0）模 $p^{\epsilon_p-j}$ 在该类上为常数。

**(O3) 分离.** 设由 $\mathcal{C}$ 标号的一族成员具有形式
$$T_c=\xi_c\sum_{n\in\mathcal{I},\ n\equiv\kappa(c)\bmod M}\prod_{p\mid M_1}e\Bigl(\frac{\Phi_{p,c}(n)}{p^{\epsilon_p}}\Bigr),\qquad|\xi_c|=1,$$
其中 $M=M_1P$，类 $\kappa(c)$ 模 $M$ 取定，且在 $M_1$ 的素数处的数据是某个模 $r_1:=\prod_{p\mid M_1}p^{\epsilon_p}>1$ 的系统的数据（如上文的诸和 $T_{c,h}$ 那样）。对模 $P$ 的剩余 $y$，令 $\tilde y\in[0,P)$ 为其代表元并写 $n=\tilde y+Pn'$。则满足 $\kappa(c)\equiv y\pmod P$ 的成员，在相差模为 1 的因子之下，是某个系统 $\mathfrak{F}_y$ 的成员：该系统模为 $r_1$、长度为 $X'$、扭曲为 0，类为 $(\kappa(c)-\tilde y)\bar P$ 模 $M_1$（其中 $P\bar P\equiv1\pmod{M_1}$），幂级数为 $x\mapsto\Phi_{p,c}(\tilde y+Px)$，类型相同但 $B$ 换成 $BP$，剩余为 $P\delta_p(c)$。因此 $\sum_c|T_c|\leqslant P\max_y|\mathfrak{F}_y|$。

**(O4) 对偶.** 设 $\mathfrak{F}$ 是一个满足 $r\geqslant X'$ 的系统，并写 $\mathcal{I}=[a,b]\cap\mathbb{Z}$。对由连续整数构成的集合 $\mathcal{J}$ 与实数 $\beta$，令 $\mathfrak{F}^*_{\mathcal{J},\beta}$ 为如下系统：类型 $v/(v-1)$、阶 $N$、模 $r$、集合 $\mathcal{J}$、扭曲 $\beta$、指标集 $\mathcal{C}$、类 $\kappa^*(c)$ 如 (O1) 中那样，以及幂级数 $\ell\mapsto\Phi^*_{p,c}(\bar u_p\ell)$，其中 $\Phi^*_{p,c}$ 是关于 $\Phi_{p,c}$ 的断言中的函数。由该断言，其常数为 $(1-v)A$ 与 $\bar u_p/(vAB)$，其剩余 $\delta^*_p(c)$ 为 $-\bar u_p\kappa(c)$；故其重数至多为 $\mu(\mathfrak{F})$。对 $L\geqslant1$，令 $V^*(L)$ 为诸数 $|\mathfrak{F}^*_{\mathcal{J},\beta}|$（其中 $\beta\in\{a/r,(b+1)/r\}$，且 $\mathcal{J}$ 含于长度 $L$ 的区间内）中的最大者。则
$$|\mathfrak{F}|\leqslant50r^{-1/2}(1+\log X')\max_{r/X'\leqslant L\leqslant r}\frac rLV^*(L). \tag{A.16}$$
事实上，令 $y$ 与 $G$ 如 (O1) 中那样，并令 $\zeta_\ell:=(\ell-y)/r$。由该断言，有
$$T_c=r^{-1/2}g_c\sum_\ell\psi^*_c(\ell)G(\zeta_\ell),$$
其中 $|g_c|=1$，而 $\psi^*_c(\ell)$ 是 $\mathfrak{F}^*_{\mathcal{J},0}$ 的成员的和被加项。我们把 $\ell$ 的范围分成集合 $\mathcal{P}_0$（其中 $|\ell-y|\leqslant r/X'$）与集合 $\mathcal{P}_i^\pm$（其中 $2^{i-1}r/X'<\pm(\ell-y)\leqslant2^ir/X'$，对满足 $2^{i-1}r/X'<\frac r2$ 的整数 $i\geqslant1$）；这样的集合至多 $1+\log_2X'$ 个。在 $\mathcal{P}_i^\pm$ 上写 $G(\zeta)=(e((b+1)\zeta)-e(a\zeta))g(\zeta)$，其中 $g(\zeta):=1/(e(\zeta)-1)=-\frac12-\frac i2\cot\pi\zeta$；因子 $e((b+1)\zeta_\ell)$ 与 $e(a\zeta_\ell)$ 都是常数乘以扭曲 $e(\beta\ell)$（$\beta=(b+1)/r$ 与 $\beta=a/r$），而取 $L_i:=2^{i-1}r/X'$ 时，函数 $g(\zeta_\ell)$ 在 $\mathcal{P}_i^\pm$ 上的模至多为 $r/(4L_i)$、全变差至多为 $r/(2\pi L_i)$。在 $\mathcal{P}_0$ 上写 $G(\zeta)=e(a\zeta)g_0(\zeta)$，其中 $g_0(\zeta):=\sum_{0\leqslant n\leqslant b-a}e(\zeta n)$，它在彼处模至多 $X'+1\leqslant2X'$、全变差至多 $6\pi X'$；取 $L_0:=\min\{2r/X',r\}$，这两个界之和至多 $42r/L_0$。对每一块，对关于 $c$ 的模求和作部分求和，给出
$$\sum_c\Bigl|\sum_{\ell\in\mathcal{P}}f_c(\ell)g(\ell)\Bigr|\leqslant\bigl(\sup|g|+\operatorname{Var}g\bigr)\max_{\mathcal{J}}\sum_c\Bigl|\sum_{\ell\in\mathcal{J}}f_c(\ell)\Bigr|,$$
最大值取遍 $\mathcal{P}$ 的初始片段 $\mathcal{J}$；这些对所有的 $c$ 都相同，这正是为什么一个系统的成员具有共同的区间与共同的扭曲。$\mathcal{P}_i^\pm$ 与 $\mathcal{P}_0$ 中的片段落在长度 $L_i$ 与 $L_0$ 的区间内，而所有这些区间都落在 $[r/X',r]$ 中。相加即得 (A.16)，因为 $42+4(1+\log_2X')\leqslant50(1+\log X')$。

**正则系统.** 下面出现的系统按模 $M_0:=\operatorname{rad}(r_2)$ 的剩余类 $c$ 标号，其中 $r_2$ 是 $q$ 的一个在开头就固定下来的除子，而 $\mathcal{C}$ 由与 $M_0$ 互素的类组成；一个系统的模 $r$ 整除 $r_2$。若存在单位 $a_p,b_p$、$\mathbb{Z}/p\mathbb{Z}$ 的仿射双射 $\varphi_p,\varphi'_p$（它们依赖于系统与 $p$，但不依赖 $c$）以及整数 $t_p$（$0<|t_p|\leqslant K$），使得
（R1）对 $p\mid M$，$\Phi_{p,c}$ 的常数模 $p$ 分别同余于 $a_pc^{s_iv_i}$ 与 $b_pc^{-s_i}$，且 $\kappa(c)\equiv\varphi_p(c^{s_i})\pmod p$；
（R2）对 $p\mid M$，$\delta_p(c)\equiv\varphi'_p(c^{t_p})\pmod p$；
（R3）对 $p\mid M_0$ 且 $p\nmid M$，$c^{t_p}$ 模 $p$ 的剩余对所有 $c\in\mathcal{C}$ 都相同；
则称类型为 $v_i$ 的系统是**正则的**。由于 $c\mapsto c^t$ 在 $(\mathbb{Z}/p\mathbb{Z})^\times$ 上至多 $|t|$ 对一，正则系统的重数至多 $K^J$。若此外对 $p\mid M$ 有 $\delta_p(c)\equiv d_pc^{s_i(v_i-1)}$（$d_p$ 为单位），则称它是**第一种的**。这些操作保持正则性。在 (O2) 中，新的常数为 $a'_pc^{s_i(v_i-1)}$（$a'_p=ua_pb_pv_i$）与 $b_pc^{-s_i}$；由于 $s_{i+1}=s_i$ 且 $v_{i+1}=v_i-1$，这正是类型 $v_{i+1}$ 的 (R1)，而新的剩余为 $a'_pb_p(v_i-1)c^{s_i(v_i-2)}$，属于第一种。在 (O3) 中，常数 $b_p$ 乘以 $P$，映射 $\varphi_p$ 与一个仿射映射复合，剩余乘以 $P$；而对素数 $p\mid P$，条件 (R3) 以 $t_p=s_i$ 成立，因为 $\kappa(c)$ 在 $\mathfrak{F}_y$ 中模 $p$ 固定。在 (O4) 中（应用于一个第一种系统），新的常数为 $(1-v_i)a_pc^{s_iv_i}$ 与 $\bar u_p(v_ia_pb_p)^{-1}c^{-s_i(v_i-1)}$，新的类为 $\kappa^*(c)\equiv\bar u_p^{-1}d_pc^{s_i(v_i-1)}$，新的剩余为 $-\bar u_p\varphi_p(c^{s_i})$；由于 $s_{i+1}=s_i(v_i-1)$ 且 $s_{i+1}v_{i+1}=s_iv_i$，对偶系统是正则的。

**平移模.** 设 $\mathfrak{F}$ 是一个模为 $r$、长度为 $X'$ 的系统，并设 $0<b<1$ 满足 $M<X'^b\leqslant r$。我们按引理 A.14 的规则选取 $B_0$，优先级如下：从 $B_0:=M$ 出发，只要 $B_0<X'^b$，就把 $B_0$ 乘以一个使 $v_p(r/B_0)$ 最大的素数 $p$。于是 $M\mid B_0\mid r$ 且 $X'^b\leqslant B_0<X'^bX^\omega$。令 $\mu$ 为最后一次乘法之前 $r/B_0$ 的最大指数。于是 $r/B_0$ 的所有指数至多为 $\mu$，故 $r/B_0\leqslant m^\mu$；且每个 $p\mid M$ 满足 $v_p(r/B_0)\geqslant\min\{\epsilon_p-1,\mu-1\}$。设 $p_+\leqslant X^\omega$ 是 $m$ 的最大素因子；由于 $\vartheta\geqslant U/k>1/k>\omega$，有 $m>p_+$。从而，若整数 $a\geqslant0$ 满足 $\log(r/X'^b)\geqslant(3+a)\log m$，则 $\mu\log m\geqslant\log(r/B_0)>(3+a)\log m-\log p_+>(2+a)\log m$，故 $\mu\geqslant3+a$，且每个满足 $\epsilon_p\geqslant3+a$ 的素数都有 $v_p(r/B_0)\geqslant2+a$。


**归纳.** 对 $0\leqslant i<j\leqslant r$，令 $\Pi_{i,j}$ 为诸数 $\kappa_l/(1-\lambda_l)$ 在满足 $i<l<j$ 且 $w_l=B$ 的指标 $l$ 上的乘积；这些数落在 $(0,1)$ 中。对 $0\leqslant i\leqslant r$，所谓**第 $i$ 级的系统**，是指一个类型为 $v_i$、阶为 $N_i$ 的正则系统，其长度为 $X'=X^\ell$、指数为 $\nu$，并且满足
$$\ell\Pi_{i,j}\geqslant(3+a_j)\vartheta\qquad\text{对每个满足 }w_j=A\text{ 的 }j>i, \tag{A.17}$$
满足 $\nu\geqslant1$，或 $\mathfrak{F}$ 不扭曲且其所有剩余 $\delta_p(c)$ 均非零；并且，若 $i<r$ 且 $w_{i+1}=B$，则 $\mathfrak{F}$ 是第一种的。若 $i<r$，则因 $w_r=A$，对某个 $j$ 有 (A.17) 成立，并给出 $M\leqslant m\leqslant X'^{1/3}$。若素数 $p\mid M$ 满足 $\epsilon_p\geqslant a_i+2$，则称 $p$ 在第 $i$ 级的系统中是**安全的**；令 $\Xi(\mathfrak{F})$ 为诸数 $p^{1/2}$ 在不安全的素数 $p\mid M$ 上的乘积。置
$$g_i(\nu):=\max\bigl\{1-\tfrac12\nu,\ 1-\lambda_i-\kappa_i(\nu-1)\bigr\}\qquad(\nu\geqslant0),$$
它是非增函数；对 $i=r$ 它等于 $1-\frac12\nu$。我们通过关于 $i$ 的倒推归纳证明：对第 $i$ 级的系统，
$$|\mathfrak{F}|\ll X'^{1-g_i(\nu)}\Xi(\mathfrak{F})X^{(r-i)\omega+\varepsilon}. \tag{A.18}$$
若 $g_i(\nu)=1-\frac12\nu$，这由 (O1) 得到：若 $\nu\geqslant1$，则 $X'r^{-1/2}\leqslant r^{1/2}$，否则 (O1) 的第二个界适用。这也包括 $i=r$ 的情形。现在设 $i<r$ 且 $g_i(\nu)>1-\frac12\nu$；则 $|\mathfrak{F}|\leqslant K^J(X'+M)\leqslant2K^JX'$，故可假设 $X'^{g_i(\nu)}>X^{(r-i)\omega}$。记 $\kappa':=\kappa_{i+1}$、$\lambda':=\lambda_{i+1}$，并设 $\mathfrak{F}$ 的模为 $r$、长度为 $X'$。

**A 步.** 设 $w_{i+1}=A$，于是 $(\kappa_i,\lambda_i)=A(\kappa',\lambda')$ 且 $a_{i+1}=a_i-1$。置 $b:=(\lambda'+\kappa'(\nu-1))/(1+\kappa')$。一个简短的计算表明 $1-\lambda_i-\kappa_i(\nu-1)=\frac12(1-b)$、$1-b=1-\lambda'-\kappa'(\nu-b-1)$，且 $g_i(\nu)>1-\frac12\nu$ 等价于 $\nu>1+\lambda'$，这又等价于 $\nu-b>1$。于是 $\nu>\frac32$ 且 $\frac12\leqslant\lambda'\leqslant b<1$，且 $g_i(\nu)=\frac12(1-b)$。由于 $M\leqslant X'^{1/3}<X'^b<r$，我们可以按上面的方式选取 $B_0$。于是由我们的假设 $B_0<X'^bX^\omega<X'^{(1+b)/2}<X'$，故 $H\geqslant1$ 且 $X'/H\leqslant2B_0$。由 $j=i+1$ 时的 (A.17) 有 $\log(r/X'^b)=(\nu-b)\log X'>\log X'\geqslant(3+a_{i+1})\log m$，因此对安全素数（即满足 $\epsilon_p\geqslant a_i+2=a_{i+1}+3$ 的素数）有 $v_p(r_0)\geqslant a_{i+1}+2$，其中 $r_0:=r/B_0$。我们应用 (O2)。设 $0<|h|<H$ 与 $D_h:=(r_0,h)$。由 (O2)，$T_{c,h}$ 在素数 $p\mid M$ 处的因子属于模 $p^{v_p(r_0/D_h)}$，并且当 $v_p(r_0/D_h)\leqslant1$ 时它在类 $\kappa(c)$ 上为常数。令 $P_h$ 为这些素数之积，并令 $r_h:=\prod_{v_p(r_0/D_h)\geqslant2}p^{v_p(r_0/D_h)}$，于是 $r_h\leqslant r_0$。若 $r_h>1$，我们以 $P=P_h$ 应用 (O3)；所得系统 $\mathfrak{F}_{h,y}$ 具有类型 $v_{i+1}$、阶 $N_{i+1}$、模 $r_h$、长度 $X'$、无扭曲且剩余非零，它们是正则的，并且对 $i+1$ 满足 (A.17)，因为对 $j>i+1$ 的条件包含在对 $i$ 的那些条件之中（乘积相同）。故它们是第 $i+1$ 级的系统。它们的指数至多为 $\log r_0/\log X'\leqslant\nu-b$，且 $g_{i+1}(\nu-b)\geqslant1-\lambda'-\kappa'(\nu-b-1)=1-b$，因此归纳假设给出
$$V_h\leqslant P_h\max_y|\mathfrak{F}_{h,y}|\ll P_h\Xi(\mathfrak{F}_{h,y})X'^bX^{(r-i-1)\omega+\varepsilon}.$$
这里 $P_h\Xi(\mathfrak{F}_{h,y})\leqslant\Xi(\mathfrak{F})^2D_h$。确实，一个在 $\mathfrak{F}$ 中不安全素数 $p\mid M$ 在右端贡献 $p$，在左端至多贡献 $p$。而一个满足 $p\nmid h$ 的安全素数有 $v_p(r_0/D_h)=v_p(r_0)\geqslant a_{i+1}+2$，故它在 $\mathfrak{F}_{h,y}$ 中安全，两端各贡献 1；一个满足 $p\mid h$ 的安全素数整除 $D_h$，在左端至多贡献 $p\leqslant p^{v_p(D_h)}$。若 $r_h=1$，则 $V_h\leqslant2K^JX'$ 且 $D_h\geqslant r_0/m$。这样的 $h$ 的个数至多为 $2Hd(r_0)m/r_0$，并且
$$\frac{X'm}{r_0}<X'^{1-\nu+b}mX^\omega\leqslant X'^bX^\omega,$$
因为 $\nu>\frac32$ 且 $m\leqslant X'^{1/3}$。由于 $\sum_{0<|h|<H}(r_0,h)\leqslant2Hd(r_0)$ 且 $d(r_0)\leqslant(k+1)^J$，我们得到
$$\sum_{0<|h|<H}V_h\ll H\Xi(\mathfrak{F})^2X'^bX^{(r-i)\omega+\varepsilon}.$$
现在 (A.15) 连同不等式 $B_0H\leqslant X'$ 与 $X'/H\leqslant2B_0<2X'^bX^\omega$ 给出
$$|\mathfrak{F}|^2\ll X'^{1+b}\Xi(\mathfrak{F})^2X^{(r-i)\omega+\varepsilon}.$$
由于 $\frac12(1+b)=1-g_i(\nu)$，这正是 (A.18)。

**B 步.** 设 $w_{i+1}=B$，于是 $(\kappa_i,\lambda_i)=(\lambda'-\frac12,\kappa'+\frac12)$ 且 $a_{i+1}=a_i$。这里 $g_i(\nu)>1-\frac12\nu$ 意味着 $(\nu-1)(1-\lambda')>\kappa'$，故 $\nu>1$。由于 $\mathfrak{F}$ 是第一种的，我们可以应用 (O4)。对偶系统是正则的，类型为 $v_{i+1}$、阶为 $N_{i+1}=N_i$，模为 $r$，长度为满足 $r/X'\leqslant L\leqslant r$ 的 $L$，故其指数 $\nu_L:=\log r/\log L$ 至少为 1；它们的安全素数与 $\mathfrak{F}$ 的相同；并且它们对 $i+1$ 满足 (A.17)，因为 $\log L\geqslant(\nu-1)\log X'>\log X'\cdot\kappa'/(1-\lambda')$ 且 $\Pi_{i,j}=\Pi_{i+1,j}\kappa'/(1-\lambda')$。故它们是第 $i+1$ 级的系统。由 $g_{i+1}(\nu_L)\geqslant1-\lambda'-\kappa'(\nu_L-1)$，归纳假设给出
$$\frac rLV^*(L)\ll r^{1+\kappa'}L^{\lambda'-\kappa'-1}\Xi(\mathfrak{F})X^{(r-i-1)\omega+\varepsilon},$$
它在 $L=r/X'$ 处最大，因为 $\lambda'-\kappa'<1$。由 (A.16)，我们有
$$|\mathfrak{F}|\ll r^{\lambda'-1/2}X'^{1+\kappa'-\lambda'}\Xi(\mathfrak{F})X^{(r-i-1)\omega+\varepsilon}=X'^{1-g_i(\nu)}\Xi(\mathfrak{F})X^{(r-i-1)\omega+\varepsilon},$$
其中等式正是 $(\kappa_i,\lambda_i)$ 的定义。这完成了归纳。

**开端.** 我们用容斥去掉 $m$ 的满足 $p\nmid q$ 的素数处的条件 $(n,p)=1$：$\mathcal{S}=\sum_g\mu(g)\mathcal{S}_g$，其中 $\mathcal{S}_g:=\sum_{n\leqslant X/g,\,(n,q)=1}e(ag^kn^k/q)$，求和取遍这些素数之积的至多 $2^J$ 个除子 $g$。设 $r_1$ 是满足 $e_p=1$ 的素数之积，$r_2:=q/r_1$；则 $r_2>1$，因为 $r_1\leqslant m<X<q$。写 $ag^k/q\equiv a_1/r_1+\sum_{p\mid r_2}a_p/p^{e_p}\pmod1$，其中 $a_1$ 与 $a_p$ 是单位，并置 $M_0:=\operatorname{rad}(r_2)$。由引理 4.3(i)，可设 $\sigma':=1-\lambda_w-\kappa_w(U-1)>1-\frac12U$。

设 $w_1=A$。函数 $x\mapsto\mathbf{1}_{(x,r_1)=1}e(a_1x^k/r_1)$ 在 $\mathbb{Z}/r_1\mathbb{Z}$ 上的 Fourier 系数 $\widehat{\chi}(j)$ 满足 $\sum_j|\widehat{\chi}(j)|^2\leqslant1$，故 $\sum_j|\widehat{\chi}(j)|\leqslant r_1^{1/2}$ 且 $|\mathcal{S}_g|\leqslant r_1^{1/2}\max_j|\mathfrak{F}_j|$，其中 $\mathfrak{F}_j$ 是模为 $r_2$、长度为 $X$、扭曲为 $j/r_1$、指标集为 $(\mathbb{Z}/M_0\mathbb{Z})^\times$、类为 $\kappa(c)=c$、幂级数为 $\Phi_{p,c}(x)=a_px^k$ 的系统。它们具有类型 $k=v_0$，常数为 $a_pc^k$ 与 $c^{-1}$，且 $\delta_p(c)=ka_pc^{k-1}$；所以 $\mathfrak{F}_j$ 是正则的且属于第一种。由于 $w_1=A$，$\sigma'>1-\frac12U$ 意味着 $U>1+\lambda_1>\frac32$，而由 $\vartheta\leqslant\vartheta_w\leqslant\frac13$，$\mathfrak{F}_j$ 的指数至少为 $U-\vartheta>1$。$i=0$ 与 $\ell=1$ 时的 (A.17) 读作 $\Pi_{0,j}\geqslant(3+a_j)\vartheta$，而 $\Pi_{0,j}$ 正是 (A.14) 中的数 $\Pi_j$；故它由 $\vartheta\leqslant\vartheta_w$ 推出。因此 $\mathfrak{F}_j$ 是第 0 级的系统，而 (A.18) 给出
$$\mathcal{S}_g\ll r_1^{1/2}X^{1-g_0(\nu)}\Xi X^{r\omega+\varepsilon}\leqslant r_1^{1/2}\Xi X^{1-\sigma'+r\omega+\varepsilon},$$
其中 $\nu\leqslant U$ 是 $\mathfrak{F}_j$ 的指数，而 $\Xi$ 是诸数 $p^{1/2}$ 在满足 $2\leqslant e_p<a_0+2=E_w$ 的素数上的乘积；这里用到了 $1-g_0(\nu)\leqslant1-(1-\lambda_w-\kappa_w(\nu-1))\leqslant1-\sigma'$。

设 $w_1=B$。写 $n=\tilde y+r_1n'$，其中 $\tilde y\in[1,r_1]$ 且与 $r_1$ 互素。则 $e(a_1n^k/r_1)=e(a_1\tilde y^k/r_1)$，且 $|\mathcal{S}_g|\leqslant r_1\max_y|\mathfrak{F}_y|$，其中 $\mathfrak{F}_y$ 是模为 $r_2$、长度为 $X/r_1$、无扭曲、指标集为 $(\mathbb{Z}/M_0\mathbb{Z})^\times$、类为与 $n$ 的类 $c$ 相对应的 $n'$ 的类 $(c-\tilde y)\bar r_1$、幂级数为 $x\mapsto a_p(\tilde y+r_1x)^k$ 的系统，其常数为 $a_pc^k$ 与 $r_1c^{-1}$，剩余为 $ka_pr_1c^{k-1}$。它是正则的且属于第一种，且 $r_2\geqslant X/r_1$。我们对 $\mathfrak{F}_y$ 应用 (O4)：对偶系统的长度 $L\geqslant r_2r_1/X=q/X=X^{U-1}$，故由 $U\geqslant1+c_w\vartheta$ 与 $c_w$ 的定义（注意 $\Pi_{1,j}=\Pi_j$），它们对 $i=1$ 满足 (A.17)；它们也是第 1 级的系统。如 B 步中那样，归纳假设与 (A.16) 给出
$$|\mathfrak{F}_y|\ll r_2^{\lambda_1-1/2}(X/r_1)^{1+\kappa_1-\lambda_1}\Xi X^{(r-1)\omega+\varepsilon},\qquad\text{从而}\quad \mathcal{S}_g\ll r_1^{1-\lambda_w}\Xi X^{1-\sigma'+r\omega+\varepsilon},$$
因为 $r_1\cdot r_2^{\lambda_1-1/2}(X/r_1)^{1+\kappa_1-\lambda_1}=r_1^{1-\lambda_w}X^{\lambda_w-\kappa_w}q^{\kappa_w}$，且 $X^{\lambda_w-\kappa_w}q^{\kappa_w}=X^{1-\sigma'}$；这里 $\Xi$ 如前，因为 $a_1=a(w)$。
两种情形下都有 $r_1^{1/2}\Xi=m_\flat^{1/2}$，且 $\lambda_w\geqslant\frac12$；又因 $r\leqslant10$，命题得证。$\square$

**对计数中的抵消.** 对 $U>D$，推论 A.10 中的节省由引理 A.9 的最后一项控制。它来自那些使 $\alpha_D(n)-\alpha_D(n')$ 不是整数的对 $(n,n')$：这个差模 1 约有 $q_DY^{-D}$ 个可能值 $r/q_D$，而对每个这样的值，引理 A.8 允许约 $X$ 对。Davidson [14, §7] 观察到，对 $r\neq0$ 这个计数可以改进。对 $\alpha_{D-1}$ 的条件由加法特征检测；当对 $n$ 与 $n'$ 的两个所得和都完全化后，两个系数之间的关系 $\alpha'_{D-1}=(D/A)\alpha_D$ 把频率对限制在一条直线上；而沿这条直线，各项是一个 $p$ 进解析相位的值，故它们的和可用上面的方法估计。我们在自己的框架中实现这一点。在 [14] 中，整数 $n$ 与 $n'$ 被限制在模所论素数的一个剩余类中，而沿直线的和用指数对估计；我们保留引理 A.6 的类，因此对角项 $1/X$ 不受影响，并用一到两次差分步估计沿直线的和（见注记 A.43）。对 $\iota\in\{1,2\}$ 置
$$\varkappa_\iota:=\frac{1}{2^{\iota+2}-2},\qquad\text{于是}\ \varkappa_1=\tfrac16,\ \varkappa_2=\tfrac1{14};$$
诸对 $(\varkappa_\iota,1-(\iota+1)\varkappa_\iota)$ 是 $(\frac16,\frac23)$ 与 $(\frac1{14},\frac{11}{14})$，它们分别属于由一个字母 A 与由两个字母 A 组成的字。

**引理 A.16（关于幂级数的差分）.** 设 $0<\omega\leqslant1$，假设 $m\leqslant X$ 且 $m$ 的每个素因子都落在 $(11,X^\omega]$ 中。设 $\iota\in\{1,2\}$。设 $r>1$ 是一个自然数，其所有素因子都整除 $m$，且对每个素数 $p\mid r$ 有 $\epsilon_p:=v_p(r)\geqslant2$，并置 $M:=\operatorname{rad}(r)$。设 $y_0$ 为整数，并对每个素数 $p\mid M$ 设 $\Psi_p(y_0+y)=\sum_{l\geqslant0}\alpha_{p,l}y^l$ 是系数属于 $\mathbb{Z}_p$ 的幂级数，在圆盘 $y_0+p\mathbb{Z}_p$ 上考虑，使得 $\alpha_{p,l}$ 对 $2\leqslant l\leqslant\iota+2$ 是单位。设 $N$ 是满足 $m^3\leqslant N\leqslant r$ 的实数，并设 $\mathcal{J}$ 是由至多 $N$ 个连续整数构成的集合。则
$$\sum_{n\in\mathcal{J},\ n\equiv y_0\bmod M}\prod_{p\mid M}e\Bigl(\frac{\Psi_p(n)}{p^{\epsilon_p}}\Bigr)\ll N^{1-(\iota+2)\varkappa_\iota}r^{\varkappa_\iota}X^{\omega/2}\log(3r),$$
其中隐含常数是绝对的。


**证明（引理 A.16）.** 我们对只有一个成员、没有扭曲的系统使用断言以及命题 A.15 证明中的操作 (O1)–(O3)，因此那里 $\mu=1$；我们用 $N$ 表示长度 $X'$。在这些论证中，幂级数具有类型的假设只按如下方式进入。在断言的前两个结论中，从而在 (O1) 中，用到 $\alpha_2$ 是单位。在 (O2) 中，用到所论的系数 $\alpha_{l+1}$ 是单位；那里的计算表明，级数 $(\Psi_p(x+hB_0)-\Psi_p(x))p^{-j}$（其中 $j=v_p(hB_0)\geqslant1$）的 $l$ 次系数模 $p$ 同余于 $(hB_0p^{-j})(l+1)\alpha_{p,l+1}$。在 (O3) 中，$l$ 次系数乘以 $P^l$。由于 $p>11$，因子 $l+1\leqslant5$ 都是单位。我们说引理中那样的和（以模 $r'$ 代替 $r$）具有**阶** $i$，是指系数 $\alpha_{p,l}$（$2\leqslant l\leqslant i+2$）都是单位；若此外系数 $\alpha_{p,1}$ 也是单位，则称它是**非退化的**。于是：

(a) 一个模 $r'>1$ 的 0 阶非退化和，其模至多为 $2r'^{1/2}\log(3r')$，由 (O1) 的第二个界。

(b) 设 $T$ 是模 $r'$ 的 $i\geqslant1$ 阶和，并设 $B_0$ 是满足 $\operatorname{rad}(r')\mid B_0\mid r'$ 且 $B_0\leqslant N$ 的自然数；置 $H:=\lfloor N/B_0\rfloor$ 与 $r_0:=r'/B_0$。则由 (O2) 有
$$|T|^2\leqslant\frac{3N}{H}\Bigl(2N+\sum_{0<|h|<H}|T_h|\Bigr),$$
其中 $T_h$ 是 $\prod_p e\bigl((\Psi_p(n+hB_0)-\Psi_p(n))/p^{\epsilon_p}\bigr)$ 在满足 $n\equiv y_0\pmod{\operatorname{rad}(r')}$ 且 $n,n+hB_0\in\mathcal{J}$ 的整数 $n$ 上的和。令 $r_h$ 为诸数 $p^{\epsilon_p-v_p(hB_0)}$ 在满足 $v_p(hB_0)\leqslant\epsilon_p-2$ 的素数上的乘积；它整除 $r_0$。在其余素数处，$T_h$ 的因子在 $y_0$ 的类上为常数。若 $r_h>1$，则由 (O2) 与 (O3)，$T_h$ 在相差一个模为 1 的因子之下，是模 $r_h$、在至多 $N$ 个连续整数上的 $i-1$ 阶非退化和。若 $r_h=1$，则 $|T_h|\leqslant N/\operatorname{rad}(r')+1\leqslant N$，且因对所有 $p$ 有 $v_p(h)\geqslant v_p(r_0)-1$，$h$ 是 $r_0/\operatorname{rad}(r_0)$ 的倍数；这样的 $h$ 至多有 $2H\operatorname{rad}(r')/r_0$ 个，而由于 $\operatorname{rad}(r')\leqslant m\leqslant N$，它们对 $h$ 求和总共贡献至多 $4HN/r_0$。

我们对 $\iota=1$ 证明引理，形式如下：一个模 $r'$、满足 $m^3\leqslant N\leqslant r'$ 的 1 阶和 $T$ 满足 $|T|\leqslant6N^{1/2}r'^{1/6}X^{\omega/2}\log(3r')$。若 $r'^{1/3}X^\omega>N$，右端超过 $N\geqslant|T|$。否则按引理 A.14 选取 $B_0$：从 $\operatorname{rad}(r')\leqslant m\leqslant N^{1/3}\leqslant r'^{1/3}$ 出发，只要 $B_0<r'^{1/3}$ 就乘以 $r'/B_0$ 的素因子，得到 $r'^{1/3}\leqslant B_0<r'^{1/3}X^\omega\leqslant N$。在 (b) 中于是有 $N/H\leqslant2B_0$、$r_h\leqslant r_0\leqslant r'^{2/3}$ 与 $N/r_0\leqslant r'^{1/3}X^\omega$，且当 $r_h>1$ 时 (a) 给出 $|T_h|\leqslant2r'^{1/3}\log(3r')$。因此
$$|T|^2\leqslant12B_0N+3N\bigl(4r'^{1/3}\log(3r')+4r'^{1/3}X^\omega\bigr)\leqslant36Nr'^{1/3}X^\omega\log(3r').$$
现在设 $\iota=2$，$T$ 是引理中的和，并置 $B_*:=N^{3/7}r^{1/7}$，于是 $N^{1-4\varkappa_2}r^{\varkappa_2}=(NB_*)^{1/2}$。若 $B_*X^\omega>N$，断言是平凡的。否则选取 $B_0$ 使 $\operatorname{rad}(r)\mid B_0\mid r$ 且 $B_*\leqslant B_0<B_*X^\omega\leqslant N$；这是可能的，因为 $\operatorname{rad}(r)\leqslant m\leqslant N^{1/3}\leqslant B_*<r$。在 (b) 中，满足 $r_h>1$ 的诸和 $T_h$ 是 1 阶非退化的。若 $r_h\leqslant N$，则 (a) 给出 $|T_h|\leqslant2N^{1/2}\log(3r)\leqslant2B_*\log(3r)$，因为 $N\leqslant r^2$。若 $r_h>N$，则 $\iota=1$ 的情形适用于 $T_h$，且由 $r_h\leqslant r/B_*$ 给出
$$|T_h|\leqslant6N^{1/2}(r/B_*)^{1/6}X^{\omega/2}\log(3r)=6B_*X^{\omega/2}\log(3r).$$
$r_h=1$ 的诸和贡献至多 $4HN/r_0\leqslant4HB_*X^\omega$，因为 $N\leqslant r$。于是
$$|T|^2\leqslant12B_0N+3N\cdot16B_*X^\omega\log(3r)\leqslant60NB_*X^\omega\log(3r),$$
这证明了引理。$\square$

对素数 $p\mid m$ 置 $j_p:=(D+1)s_p-e_p\geqslant0$。由定义有
$$v_p(q_D)=\max\{s_p-j_p,0\},\qquad v_p(q_{D-1})=\max\{2s_p-j_p,0\},\qquad v_p(A/q_D)=\min\{j_p,s_p\}, \tag{A.19}$$
并且若 $e_p\geqslant1$ 则 $j_p\leqslant D$，而若 $e_p=0$ 则 $j_p=D+1$、$s_p=1$。特别地 $A/q_D\leqslant m^D$。

**引理 A.17（对计数中的抵消）.** 设 $3\leqslant D\leqslant k-2$，设 $u,A,q_D,q_{D-1}$ 如上，并置 $Y:=\lfloor X/A\rfloor$、$j:=A/q_D$ 与 $L:=A^2/(4X)$。假设 $(D+1)A\leqslant X$ 与 $m\leqslant X$，且 $m$ 的每个素因子都落在 $(3k,X^\omega]$ 中，其中 $0<\omega\leqslant1$。设 $\iota\in\{1,2\}$ 且 $\varkappa:=\varkappa_\iota$。则对每个 $\varepsilon>0$ 有
$$\mathcal{S}\ll X^{1+\varepsilon}\Bigl(\frac1X+\frac1{q_{D-1}}+\frac{q_{D-1}}{Y^{D-1}Xq_D^2}+\frac1{Y^{D-1}q_D}+\frac1{Y^{2D-1}}+\frac{q_D}{Y^DX}\mathcal{E}\Bigr)^{\frac1{D(D+1)}},$$
其中
$$\mathcal{E}:=X^{\varkappa+\omega/2}L^{-(\iota+1)\varkappa}\operatorname{rad}(q_D)j^{1+2(\iota+1)\varkappa}+j^2m^{3/2}L^{-1/2}+\frac{Xj^2}{A^2}.$$
隐含常数至多为 $c(k,\varepsilon)^J$。

**证明.** 本证明中 $c_1,c_2,\ldots$ 表示只依赖 $k$ 与 $\varepsilon$ 的数。如引理 A.9 的证明中那样，取同一个数 $Y$，有
$$\mathcal{S}\ll X^{1+\varepsilon}\max_{\mathcal{V}}\bigl(\mathcal{M}/X^2\bigr)^{\frac1{D(D+1)}},$$
其中 $\mathcal{V}$ 取遍至多 $(6k^5)^J$ 个两两等价的整数 $n$（满足 $(n,m)=1$ 且 $|n|\leqslant X$）的集合，而 $\mathcal{M}$ 是满足 $\|\alpha_i(n)-\alpha_i(n')\|\leqslant2Y^{-i}$（$i=D$ 与 $i=D-1$）的对 $(n,n')\in\mathcal{V}^2$ 的个数；这里 $\alpha_D(n)=b_1n^u/q_D$，$\alpha_{D-1}(n)=b_2n^{u+1}/q_{D-1}$，其中 $b_1/q_D$ 与 $b_2/q_{D-1}$ 是分数 $\frac aq\binom{k}{D}A^D$ 与 $\frac aq\binom{k}{D-1}A^{D-1}$ 的既约形式。由于 $(u+1)\binom{k}{D-1}=D\binom{k}{D}$，有
$$\frac{(u+1)b_2}{q_{D-1}}=\frac DA\cdot\frac{b_1}{q_D},\qquad\text{从而}\quad\alpha_{D-1}(x+Av)\equiv\alpha_{D-1}(x)+Dv\alpha_D(x)\pmod1 \tag{A.20}$$
对所有整数 $x,v$ 成立，因为 $q_{D-1}\mid A^2$。我们固定 $\mathcal{V}$，并对 $p\mid m$ 令 $\mathcal{X}_p$ 为引理 A.6 的划分中含 $\mathcal{V}$ 的元素剩余的那个集合；令 $\mathbf{1}_{\mathcal{X}}(n)$ 当 $n\bmod p\in\mathcal{X}_p$（对所有 $p\mid m$）时为 1，否则为 0。

**满足 $q_D\mid n-n'$ 的对.** 由引理 A.7，这些正是使 $\alpha_D(n)-\alpha_D(n')$ 为整数的对。引理 A.8 证明的第一部分（在那里取 $r_1=q_D$、$r_2=q_{D-1}$、$\delta=2Y^{1-D}$ 与 $L=3X$）表明它们的个数至多为
$$3X+c_1^JX^2\Bigl(\frac1{q_{D-1}}+\frac{q_{D-1}}{Y^{D-1}Xq_D^2}+\frac1{Y^{D-1}q_D}\Bigr).$$
对其余的对，令 $r$ 为 $b_1(n^u-n'^u)$ 模 $q_D$ 的绝对值最小的剩余；则 $0<|r|\leqslant H:=2q_DY^{-D}$。对整数 $r\neq0$，令 $\mathcal{N}(r)$ 是满足 $b_1(n^u-n'^u)\equiv r\pmod{q_D}$ 且 $\|\alpha_{D-1}(n)-\alpha_{D-1}(n')\|\leqslant2Y^{1-D}$ 的对 $(n,n')\in\mathcal{V}^2$ 的个数。剩下要证明
$$\sum_{0<|r|\leqslant H}\mathcal{N}(r)\leqslant c_2^JX^\varepsilon\Bigl(\frac{X^2}{Y^{2D-1}}+\frac{q_DX}{Y^D}\mathcal{E}\Bigr). \tag{A.21}$$
这里 $H<A\leqslant X/4$，因为 $q_D\leqslant A$ 且 $Y\geqslant D+1$。


**权重.** 对实数 $t$ 令 $w(t):=\frac{\pi^2}{4}\bigl(\frac{\sin(\pi t/4X)}{\pi t/4X}\bigr)^2$，并令 $w(0)=\frac{\pi^2}{4}$。则 $w\geqslant0$，且对 $|n|\leqslant X$ 有 $w(n)\geqslant2$。诸数 $w(n)/(\pi^2X)$ 是周期为 1、在 $|\theta|\leqslant\frac12$ 上等于 $(1-4X|\theta|)^+$ 的连续函数的 Fourier 系数，因此
$$\widehat{w}(\theta):=\sum_{n\in\mathbb{Z}}w(n)e(n\theta)=\pi^2X\bigl(1-4X\|\theta\|\bigr)^+.$$
置 $Z:=\lfloor Y^{D-1}/4\rfloor$；则 $Z\geqslant4$，因为 $Y\geqslant4$ 且 $D\geqslant3$。对满足 $\|t\|\leqslant2Y^{1-D}$ 的实数 $t$，有 $\|t\|\leqslant1/(2Z)$，因此
$$\sum_{|g|<Z}\Bigl(1-\frac{|g|}{Z}\Bigr)e(gt)=\frac1Z\Bigl(\frac{\sin\pi Zt}{\sin\pi t}\Bigr)^2\geqslant\frac{4Z}{\pi^2},$$
而左端对一切 $t$ 非负。故
$$\mathcal{N}(r)\leqslant\frac{\pi^2}{4Z}\sum_{|g|<Z}|K_r(g)|, \tag{A.22}$$
其中
$$K_r(g):=\sum_{\substack{n,n'\in\mathbb{Z}\\ b_1(n^u-n'^u)\equiv r\bmod q_D}}w(n)w(n')\mathbf{1}_{\mathcal{X}}(n)\mathbf{1}_{\mathcal{X}}(n')e\bigl(g(\alpha_{D-1}(n)-\alpha_{D-1}(n'))\bigr).$$

**$g=0$ 的项.** 在每个集合 $\mathcal{X}_p$ 上，映射 $x\mapsto x^u$ 是单射，因此由 Hensel 引理，对给定的 $n$ 与 $r$，满足 $\mathbf{1}_{\mathcal{X}}(n')=1$ 及 $b_1n'^u\equiv b_1n^u-r\pmod{q_D}$ 的整数 $n'$ 落在至多一个模 $q_D$ 的剩余类中。$w$ 在一个模 $q_D$ 的剩余类上的和是 $\widehat{w}(t/q_D)$ 对 $t$ 模 $q_D$ 的平均，而 $\widehat{w}(t/q_D)$ 的系数模为 1，故这个和至多为 $\pi^2X(2/(4X)+1/q_D)$。由于 $\widehat{w}(0)=\pi^2X$，得到 $K_r(0)\leqslant\pi^4X(X/q_D+1)$。由 (A.22) 与 $2H/Z\leqslant\frac32q_DY^{1-2D}$ 可知，$g=0$ 的诸项对 (A.21) 的贡献至多为 $c_3X^2Y^{1-2D}$，因为 $q_D\leqslant X$。

**完全化.** 设 $g\neq0$ 且 $r\neq0$。对模 $q_D$ 的 $c$，函数
$$\psi_c(n):=\mathbf{1}_{\mathcal{X}}(n)\mathbf{1}_{b_1n^u\equiv c\bmod q_D}e\bigl(g\alpha_{D-1}(n)\bigr)$$
的周期为 $A^2$，而 $K_r(g)$ 是 $\sum_nw(n)\psi_c(n)$ 与 $\sum_nw(n)\psi_{c-r}(n)$ 的复共轭之积对 $c$ 的和。令 $\widehat{\psi}_c(\ell):=A^{-2}\sum_{n\bmod A^2}\psi_c(n)e(-\ell n/A^2)$。则 $\sum_nw(n)\psi_c(n)=\sum_\ell\widehat{\psi}_c(\ell)\widehat{w}(\ell/A^2)$，其中 $\ell$ 取遍满足 $|\ell|\leqslant\frac12A^2$ 的整数，且 $\widehat{w}(\ell/A^2)=\pi^2X(1-|\ell|/L)^+$。写 $n=x+Av$（$x,v$ 模 $A$），并利用 (A.20) 与 $\alpha_D(x)=b_1x^uj/A$，我们发现对 $v$ 的求和为零，除非 $jgDb_1x^u\equiv\ell\pmod A$，从而
$$\widehat{\psi}_c(\ell)=\frac1A\mathbf{1}_{jgDc\equiv\ell\bmod A}\Lambda(c,\ell),\qquad \Lambda(c,\ell):=\sum_{\substack{x\bmod A\\ b_1x^u\equiv c\bmod q_D}}\mathbf{1}_{\mathcal{X}}(x)e\Bigl(g\alpha_{D-1}(x)-\frac{\ell x}{A^2}\Bigr);$$
当 $jgDc\equiv\ell\pmod A$ 时，被加项只依赖 $x$ 模 $A$。因此一对频率 $\ell,\ell_2$ 对 $K_r(g)$ 有贡献，仅当 $\ell-\ell_2\equiv\ell_0\pmod A$，其中 $\ell_0:=\mathrm{j}Dgr$。

现在 $|\ell_0|<\mathrm{j}DZH\leqslant DA/(2Y)$，且 $2L=A^2/(2X)$、$Y\geqslant DX/((D+1)A)$，故 $|\ell_0|+2L<(D+2)A^2/(2X)\leqslant A$。由于只出现 $|\ell|,|\ell_2|<L$，我们断定
$$K_r(g)=\frac{\pi^4X^2}{A^2}\sum_{|\ell|<L}W(\ell)\Omega(\ell),\qquad W(\ell):=\Bigl(1-\frac{|\ell|}{L}\Bigr)^+\Bigl(1-\frac{|\ell-\ell_0|}{L}\Bigr)^+, \tag{A.23}$$
其中 $\Omega(\ell)$ 是 $\Lambda(c,\ell)\overline{\Lambda(c-r,\ell-\ell_0)}$ 对满足 $jgDc\equiv\ell\pmod A$ 的模 $q_D$ 的剩余 $c$ 的和。函数 $W$ 取值于 $[0,1]$，其全变差至多为 4。

**局部因子.** 置 $\beta:=gb_2A^2/q_{D-1}$。则 $g\alpha_{D-1}(x)=\beta x^{u+1}/A^2$，且由 (A.20) 有 $(u+1)\beta=jgDb_1$。对 $p\mid m$ 写 $s:=s_p$ 与 $j:=j_p$，令 $\tau_p:=v_p(g)$、$\rho_p:=v_p(r)$，并置 $\gamma_p:=\tau_p+j_p$。由 (A.19)，并因 $v_p(b_1)=\max\{j-s,0\}$，有 $v_p(\beta)=\gamma_p$；且当 $j<s$ 时 $v_p(\ell_0)=\gamma_p+\rho_p$。设 $\bar a_p$ 是 $A^2/p^{2s}$ 模 $p^{2s}$ 的逆元。由中国剩余定理 $\Omega(\ell)=\prod_{p\mid m}\Omega_p(\ell)$，其中
$$\Omega_p(\ell):=\sum_{(x,x')}e\Bigl(\frac{\bar a_p(\beta x^{u+1}-\ell x-\beta x'^{u+1}+(\ell-\ell_0)x')}{p^{2s}}\Bigr),$$
求和取遍 $\mathcal{X}_p$ 的类中模 $p^s$ 的剩余对 $(x,x')$，并满足
$$(u+1)\beta x^u\equiv\ell,\qquad (u+1)\beta x'^u\equiv\ell-\ell_0\quad(\bmod p^s),\qquad b_1(x^u-x'^u)\equiv r\quad(\bmod p^{v_p(q_D)}).$$
函数 $\Omega_p$ 的周期为 $p^{2s}$。所论的剩余 $x$ 至多有 $p^{\min\{\gamma_p,s\}}$ 个，且除非 $p^{\min\{\gamma_p,s\}}\mid\ell$ 则没有；而对每个 $x$，如 $g=0$ 的情形那样，最后一个同余式留下至多 $p^{\min\{j,s\}}$ 个剩余 $x'$。故
$$|\Omega_p(\ell)|\leqslant p^{\min\{\gamma_p,s\}+\min\{j,s\}},\qquad \Omega_p(\ell)=0\ \text{除非}\ p^{\min\{\gamma_p,s\}}\mid\ell. \tag{A.24}$$
若 $s>\gamma_p$ 且 $s>\rho_p+j$，则称 $p$ 是（对 $g$ 与 $r$ 的）**核心素数**，并对这些素数计算 $\Omega_p$。设 $p$ 是其中之一，写 $\gamma:=\gamma_p$、$\rho:=\rho_p$、$f:=v_p(q_D)=s-j$、$\epsilon:=2s-\gamma$；于是 $f>\max\{\tau_p,\rho\}$ 且 $\epsilon\geqslant s+1$。用模 $p^f$ 的加法特征检测三个同余式中的最后一个，得到
$$\Omega_p(\ell)=p^{-f}\sum_{\xi\bmod p^f}e\Bigl(-\frac{\xi r}{p^f}\Bigr)T_\xi(\ell)\overline{T_\xi(\ell-\ell_0)},$$
其中
$$T_\xi(\ell):=\sum_{\substack{x\bmod p^s\\ (u+1)\beta x^u\equiv\ell\bmod p^s}}\mathbf{1}_{\mathcal{X}_p}(x)e\Bigl(\frac{\bar a_p(\beta x^{u+1}-\ell x)}{p^{2s}}+\frac{\xi b_1x^u}{p^f}\Bigr),$$
而 $\mathbf{1}_{\mathcal{X}_p}(x)$ 当 $x\bmod p\in\mathcal{X}_p$ 时为 1，否则为 0。如前，数 $p^sT_\xi(\ell)$ 是 $e((p^\gamma\Phi_\xi(n)-\bar a_p\ell n)/p^{2s})$ 在 $\mathcal{X}_p$ 的类中模 $p^{2s}$ 的剩余 $n$ 上的完全和，其中
$$\Phi_\xi(x):=\bar a_p\beta'x^{u+1}+\xi b_1p^{s-\tau_p}x^u,\qquad \beta':=\beta p^{-\gamma};$$
注意 $2s-f-\gamma=s-\tau_p\geqslant1$。替换 $n\mapsto n+p^\epsilon z$ 表明该和为 0，除非 $p^\gamma\mid\ell$。令 $\ell=p^\gamma\ell'$。则
$$T_\xi(\ell)=p^{\gamma-s}\sum_{y_0\in\mathcal{X}_p}\sum_{\substack{n\bmod p^\epsilon\\ n\equiv y_0\bmod p}}e\Bigl(\frac{\Phi_\xi(n)-\bar a_p\ell'n}{p^\epsilon}\Bigr).$$
在圆盘 $y_0+p\mathbb{Z}_p$ 上，多项式 $\Phi_\xi$ 具有类型 $u+1$，常数为 $\bar a_p\beta'y_0^{u+1}$ 与 $y_0^{-1}$（按命题 A.15 证明中的意义）；那里的断言及其证明适用于每个使 $p$ 不整除 $v$ 与 $v-1$ 的分子和分母的有理数 $v$，以及 $p>11$，我们取 $v=u+1$、$N=5$、$e=\epsilon$ 使用它。它表明内层和为零，除非 $(u+1)\beta'y_0^u\equiv\ell'\pmod p$——这至多对一个 $y_0\in\mathcal{X}_p$ 成立；且对这个 $y_0$，它等于 $p^{\epsilon/2}\mathfrak{g}\,e(\Phi^*_{\xi,y_0}(\bar a_p\ell')/p^\epsilon)$，其中 $|\mathfrak{g}|=1$，数 $\mathfrak{g}$ 只依赖 $p,\epsilon,y_0$，而 $\Phi^*_{\xi,y_0}$ 是关于 $\Phi_\xi$ 的断言中在这个圆盘上的函数 $\Phi^*$。由该断言的最后一个结论，函数 $z\mapsto\Phi^*_{\xi,y_0}(\bar a_pz)$ 在使 $z\equiv(u+1)\beta'y_0^u\pmod p$ 的数的圆盘上是系数属于 $\mathbb{Z}_p$ 的幂级数，且对 $2\leqslant l\leqslant5$ 其 $l$ 次系数模 $p$ 同余于
$$\upsilon_ly_0^{u+1-lu},\qquad\text{其中}\quad\upsilon_l:=-u\bar a_p\beta'\bigl((u+1)\beta'\bigr)^{-l}\binom{(u+1)/u}{l} \tag{A.25}$$
是一个不依赖 $y_0$ 与 $\xi$ 的单位。确实，该二项式系数是 $u+1$ 与诸数 $1-iu$（$1\leqslant i\leqslant l-2$）之积除以 $u^ll!$；而 $p>3k$ 不整除 $u$、$u+1$、$l!$ 以及满足 $i\leqslant3$ 的 $iu-1$，同时 $u\geqslant2$。同样的结论适用于 $T_\xi(\ell-\ell_0)$，只需以 $\ell'-\ell_0'$ 代替 $\ell'$，其中 $\ell_0':=\ell_0p^{-\gamma}$ 满足 $v_p(\ell_0')=\rho$；令 $y_0'$ 为 $\mathcal{X}_p$ 中相应的元素。由于 $\gamma-s+\frac12\epsilon=\frac12\gamma$，我们断定：若 $\Omega_p(\ell)\neq0$，则 $p^\gamma\mid\ell$，元素 $y_0,y_0'\in\mathcal{X}_p$ 存在，它们只依赖 $\ell'$ 模 $p$，并且
$$\Omega_p(\ell)=p^\gamma\mathfrak{g}\bar{\mathfrak{g}}p^{-f}\sum_{\xi\bmod p^f}e\Bigl(-\frac{\xi r}{p^f}\Bigr)e\Bigl(\frac{\Psi_\xi(\ell')}{p^{\epsilon-\rho}}\Bigr), \tag{A.26}$$
其中
$$\Psi_\xi(z):=p^{-\rho}\bigl(\Phi^*_{\xi,y_0}(\bar a_pz)-\Phi^*_{\xi,y_0'}(\bar a_p(z-\ell_0'))\bigr).$$
这里 $\epsilon-\rho=2s-\gamma-\rho\geqslant j+2\geqslant2$。我们断言：$\Psi_\xi$ 是关于 $\ell'$ 的圆盘上系数属于 $\mathbb{Z}_p$ 的幂级数，且其 2、3、4 次系数都是单位。若 $\rho\geqslant1$，则 $y_0'=y_0$，而由 (O2) 中的计算，$\Psi_\xi$ 的 $l$ 次系数同余于 $(\ell_0'p^{-\rho})(l+1)\upsilon_{l+1}y_0^{1-lu}$，对 $1\leqslant l\leqslant4$ 是单位。若 $\rho=0$，则 $\ell'\not\equiv\ell'-\ell_0'\pmod p$，故 $y_0^u\not\equiv y_0'^u$ 且 $y_0\neq y_0'$；由 (A.25)，$l$ 次系数同余于 $\upsilon_l(y_0^{-e}-y_0'^{-e})$，其中 $e:=(l-1)u-1$，而对 $l=2,3,4$，这些指数是 $u-1,2u-1$ 与 $3u-1$，对它们 $x\mapsto x^e$ 在 $\mathcal{X}_p$ 上是单射（由划分的选取）。这就证明了该断言。特别地 $|\Omega_p(\ell)|\leqslant p^\gamma$。

**沿直线的和.** 令 $A_n$ 是诸数 $p^{s_p}$ 在非核心素数上的乘积，并置
$$d_c:=\prod_{p\ \text{核心}}p^{\gamma_p},\quad M_c:=\prod_{p\ \text{核心}}p,\quad r_c:=\prod_{p\ \text{核心}}p^{2s_p-\gamma_p-\rho_p},\quad d_n:=\prod_{p\ \text{非核心}}p^{\min\{\gamma_p,s_p\}},$$
再令 $\mathrm{j}_n$ 是诸数 $p^{\min\{j_p,s_p\}}$ 在非核心素数上的乘积。我们把满足 $|\ell|<L$ 的整数 $\ell$ 按模 $R_0:=A_n^2d_c$ 的剩余类分裂。由 (A.24) 及上述，$\Omega$ 在一个类上为零，除非 $d_nd_c\mid\ell$，从而至多留下 $A_n^2/d_n$ 个类。在这样的类上写 $\ell=\ell_1+R_0n$。诸因子 $\Omega_p(\ell)$ 在非核心素数上的乘积不依赖 $n$，且其模至多为 $d_n\mathrm{j}_n$。我们再按 $n$ 模 $M_c$ 的类 $y$ 细分。对每个核心素数 $p$，数 $\ell'=\ell p^{-\gamma_p}$ 等于 $\ell_1p^{-\gamma_p}$ 加上 $n$ 的一个单位倍，故 $y$ 确定 $\ell'$ 模 $p$；而由 (A.26)，诸因子 $\Omega_p(\ell)$ 在核心素数上的乘积等于 $d_c$ 乘以一个模为 1 的数再乘以（对诸元组 $(\xi_p)$ 的、系数模为 1 的）平均，即乘积
$$\prod_{p\ \text{核心}}e\Bigl(\frac{\widetilde{\Psi}_p(n)}{p^{2s_p-\gamma_p-\rho_p}}\Bigr),\qquad \widetilde{\Psi}_p(n):=\Psi_{\xi_p}(\ell_1+R_0n)p^{-\gamma_p}$$
的平均；否则它对所有 $n\equiv y\pmod{M_c}$ 为零。诸级数 $\widetilde{\Psi}_p$ 在圆盘 $y+p\mathbb{Z}_p$ 上系数属于 $\mathbb{Z}_p$，且其 2、3、4 次系数是单位。所论的整数 $n$ 构成至多 $2L/R_0+1$ 个连续整数的集合。因此，若
$$N:=4L/R_0\geqslant m^3, \tag{A.27}$$
则 $r_c>1$，且引理 A.16 可以模 $r_c$ 应用于这个范围内的每个连续整数集合：注意 $r_c\geqslant A^2/(R_0|r|)\geqslant A^2/(R_0H)\geqslant N^2$，因为 $\prod_{p\ \text{核心}}p^{\rho_p}\leqslant|r|\leqslant H\leqslant X/4$。由部分求和（对权重 $W$ 付出因子 $1+4$ 的代价），并因 $N^{1-(\iota+2)\varkappa}r_c^{\varkappa}=N^{1-(\iota+1)\varkappa}(r_c/N)^{\varkappa}\leqslant N^{1-(\iota+1)\varkappa}X^{\varkappa}$，由 (A.23) 得到
$$|K_r(g)|\leqslant c_4\frac{X^2A_n^2}{A^2d_n}\cdot d_n\mathrm{j}_n\cdot M_cd_c\cdot N^{1-(\iota+1)\varkappa}X^{\varkappa+\omega/2}\log(3X)$$
$$\leqslant c_5X^{1+\varkappa+\omega/2}L^{-(\iota+1)\varkappa}M_c\mathrm{j}_nR_0^{(\iota+1)\varkappa}\log(3X),$$
因为 $A_n^2d_cN=4L$ 且 $X^2L/A^2=\frac14X$。在没有假设 (A.27) 时，由 (A.23)、(A.24) 以及核心素数的界 $|\Omega_p|\leqslant p^{\gamma_p}$，
$$|K_r(g)|\leqslant\frac{\pi^4X^2}{A^2}\Bigl(\frac{2L}{d}+1\Bigr)d\mathrm{j}\leqslant c_6\Bigl(X\mathrm{j}+\frac{X^2(g,A)\mathrm{j}^2}{A^2}\Bigr),\qquad d:=\prod_{p\mid m}p^{\min\{\gamma_p,s_p\}}\leqslant(g,A)\mathrm{j}. \tag{A.28}$$

**对 $g$ 与 $r$ 求和.** 令 $G:=(g,A)(r,q_D)$。若 $p$ 不是核心素数且 $s_p>j_p$，则 $v_p(q_D)=s_p-j_p\leqslant\max\{\tau_p,\rho_p\}$，故 $p^{s_p}$ 整除 $p^{j_p}(g,p^{s_p})(r,p^{v_p(q_D)})$；若 $s_p\leqslant j_p$，则 $p^{s_p}=p^{\min\{j_p,s_p\}}$。因此 $A_n\leqslant\mathrm{j}_nG_n$，其中 $G_n$ 是 $G$ 中属于非核心素数的部分；且 $d_c\leqslant(\mathrm{j}/\mathrm{j}_n)(G/G_n)$；从而 $R_0\leqslant\mathrm{j}^2G^2$。此外 $M_c\leqslant\operatorname{rad}(q_D)$，因为对核心素数有 $s_p>j_p$。故若 $4L\geqslant m^3\mathrm{j}^2G^2$，则 (A.27) 成立，且
$$|K_r(g)|\leqslant c_5X^{1+\varkappa+\omega/2}L^{-(\iota+1)\varkappa}\operatorname{rad}(q_D)\mathrm{j}^{1+2(\iota+1)\varkappa}G^{2(\iota+1)\varkappa}\log(3X).$$
这里 $2(\iota+1)\varkappa\leqslant\frac23$。对 $0<\theta\leqslant1$，$(g,A)^\theta$ 在 $0<|g|<Z$ 上的和至多为 $2Z\,d(A)$，而 $(r,q_D)^\theta$ 在 $0<|r|\leqslant H$ 上的和至多为 $2H\,d(q_D)$，其中 $d(\cdot)$ 是除子个数；且在这些范围内满足 $G>G_0$ 的对 $(g,r)$ 的个数对每个 $G_0>0$ 都至多为 $4ZH\,d(A)d(q_D)/G_0$。我们对 $G_0:=2L^{1/2}m^{-3/2}\mathrm{j}^{-1}$ 使用最后一个界，并对这些对使用 (A.28)。由于 $d(A)d(q_D)\leqslant(k+1)^{2J}$ 且 $\log(3X)\ll X^\varepsilon$，由 (A.22) 可知，$g\neq0$ 的诸项对 (A.21) 的贡献至多为
$$c_7^JX^\varepsilon H\Bigl(X^{1+\varkappa+\omega/2}L^{-(\iota+1)\varkappa}\operatorname{rad}(q_D)\mathrm{j}^{1+2(\iota+1)\varkappa}+X\mathrm{j}^2m^{3/2}L^{-1/2}+\frac{X^2\mathrm{j}^2}{A^2}\Bigr)=2c_7^JX^\varepsilon\frac{q_DX}{Y^D}\mathcal{E}.$$
这证明了 (A.21)，从而证明了引理。$\square$


**推论 A.18.** 设 $3\leqslant D\leqslant k-2$ 且 $\iota\in\{1,2\}$，置 $\varkappa:=\varkappa_\iota$，并假设 $U\geqslant D-\frac12$、$U/(D+1)+\vartheta<1$ 以及 $(D+3)\vartheta\leqslant\frac14$。设 $0<\omega\leqslant1$，并假设 $m$ 的每个素因子都落在 $(3k,X^\omega]$ 中。令 $U_1:=U/(D+1)$，设 $E_1$ 与 $E_2$ 如推论 A.10 中那样，并令
$$E_5:=D+1-U+\varkappa\bigl((\iota+1)(2U_1-1)-1\bigr)-\bigl(D+1+2(\iota+1)\varkappa D\bigr)\vartheta,$$
$$E_6:=(2D-1)(1-U_1-\vartheta).$$
则对每个 $\varepsilon>0$ 有
$$\mathcal{S}\ll X^{1+\varepsilon+\omega-\varrho},\qquad\text{其中}\quad\varrho:=\frac1{D(D+1)}\min\{1,E_1,E_2,E_5,E_6\}.$$
隐含常数至多为 $c(k,\varepsilon)^J$。

**证明.** 若最小值不为正，则无需证明；故设 $E_6>0$。由 (A.2) 有 $X^{U_1}\leqslant A\leqslant X^{U_1+\vartheta}$。若 $(D+1)A>X$，则 $X^{1-U_1-\vartheta}<D+1$，故 $X^\varrho\leqslant X^{E_6}<(D+1)^{2D}$，断言平凡。于是设 $(D+1)A\leqslant X$；则 $Y\geqslant\frac{D}{D+1}X/A\geqslant\frac12X^{1-U_1-\vartheta}$，且因 $\vartheta<1$ 有 $m\leqslant X$。如推论 A.10 的证明中那样，引理 A.17 中的前四项为 $\ll X^{-E}$，其中 $E$ 分别等于 $1$、$E_1$、$E_2+1-U_1$ 与 $E_2$；第五项为 $\ll X^{-E_6}$。此外还有 $Y^D\geqslant(\frac{D}{D+1})^D(X/A)^D$ 与 $q_DA^D=A^{D+1}/\mathrm{j}$，其中 $A^{D+1}=q\prod_pp^{j_p}$，于是
$$\frac{q_D}{Y^DX}\leqslant\frac3{\mathrm{j}}X^{U-D-1}\prod_{p\mid m}p^{j_p}.$$
在这个界与 $\mathcal{E}$ 的第一项的乘积中，素数 $p$ 以指数 $j_p+2(\iota+1)\varkappa\min\{j_p,s_p\}$ 出现；若 $p\mid q_D$（即 $s_p>j_p$）则再多 1。由 (A.19) 之后的说明，这在所有情形下都至多为 $D+1+2(\iota+1)\varkappa D$：若 $e_p=0$，则为 $D+1+2(\iota+1)\varkappa$。由于 $L\geqslant\frac14X^{2U_1-1}$，$\mathcal{E}$ 的第一项因此贡献 $\ll X^{-E_5+\omega/2}$。还需证明 $\mathcal{E}$ 的另外两项不超过第一项的常数倍；为此只需
$$m^{3/2}\mathrm{j}^{1-2(\iota+1)\varkappa}\leqslant L^{\frac12-(\iota+1)\varkappa}X^{\varkappa}\qquad\text{与}\qquad X^{1-\varkappa}L^{(\iota+1)\varkappa}\mathrm{j}^{1-2(\iota+1)\varkappa}\leqslant A^2.$$
我们有 $\mathrm{j}\leqslant m^D$、$L\leqslant A^2/X$、$L\geqslant\frac14X^{2U_1-1}$，且由于 $U\geqslant D-\frac12$ 与 $D\geqslant3$ 有 $U_1\geqslant\frac58$。对 $\iota=1$，这两个不等式（在常数因子范围内）由 $(\frac32+\frac13D)\vartheta\leqslant\frac13U_1$ 与 $\frac12+\frac13D\vartheta\leqslant\frac34U_1$ 推出；对 $\iota=2$，则由 $(\frac32+\frac47D)\vartheta\leqslant\frac1{14}(8U_1-3)$ 与 $\frac57+\frac47D\vartheta\leqslant\frac{11}{14}U_1$ 推出。只要 $U_1\geqslant\frac58$ 且 $(D+3)\vartheta\leqslant\frac14$，这四个不等式都成立。$\square$

对 $\vartheta=0$ 与 $D\leqslant U\leqslant D+\frac12$，有 $E_1\geqslant1$ 与 $E_2\geqslant1$，且
$$E_6-E_5=(D-2)(1-U_1)-\eta_{D,\iota}(U),$$
其中
$$\eta_{D,\iota}(U):=\varkappa_\iota\Bigl(\frac{2(\iota+1)U}{D+1}-\iota-2\Bigr),\qquad\text{即}\qquad \eta_{D,1}(U)=\frac{4U-3(D+1)}{6(D+1)},\quad\eta_{D,2}(U)=\frac{3U-2(D+1)}{7(D+1)}. \tag{A.29}$$
在这个范围上 $\eta_{D,\iota}(U)\leqslant\eta_{D,\iota}(D+\frac12)\leqslant\frac{D-2}{2(D+1)}\leqslant(D-2)(1-U_1)$；中间的不等式分别读作 $\iota=1$ 时的 $D-1\leqslant3(D-2)$ 与 $\iota=2$ 时的 $2D-1\leqslant7(D-2)$。于是推论 A.18 的节省为
$$\frac{\min\{1,D+1-U+\eta_{D,\iota}(U)\}}{D(D+1)}.$$
因此节省 $1/(D(D+1))$ 一直保持到 $U-D=\eta_{D,\iota}(U)$ 为止；超过这一点后，推论 A.10 的下降直线向右移动 $\eta_{D,\iota}(U)$。当沿直线所用的估计是一次差分步之后再完全化（$\iota=1$），或两次这样的步骤（$\iota=2$）时，这些就是 [14, (P1)] 中的数。恰当 $U\geqslant\frac9{10}(D+1)$ 时有 $\eta_{D,1}\geqslant\eta_{D,2}$。第三次差分步将以同样的方式导致用 $\frac1{30}\bigl(8U/(D+1)-5\bigr)$ 代替 $\eta_{D,\iota}(U)$；当 $U/(D+1)>\frac{25}{34}$ 时它小于 $\eta_{D,2}(U)$，特别地对 $U\geqslant D$ 如此，故不会有所得。

**带抵消的素数乘子.** 在引理 A.12 中，假设 $4q_D<Y^D$ 把两个中心的首系数条件化为同余式 (A.5)。它把乘子的指数 $\beta$ 限制为 $\beta<(D-U)/D$（推论 A.13），因此对 $U\geqslant D$ 乘子毫无用处。我们现在去掉这个假设，并用引理 A.17 的方法来计数满足 $\alpha_D(n,b)-\alpha_D(n',b')\equiv r/q_D\pmod1$（$r\neq0$）的中心对 $(n,b)$ 与 $(n',b')$。对 $b\neq b'$，频率对于是落在方向为 $(b',b)$ 的直线上，该直线短了因子 $B$，而沿它的相位是对偶相位的两个不同伸缩之差。这样的相位可能在其某些剩余类上使它的 2、3 或 4 次 Taylor 系数之一不是单位，因此引理 A.16 不适用；它被导数检验取代，其中只需 $\iota+2$ 或 $\iota+3$ 次系数在相差 $p$ 的一个公共幂之下是单位（引理 A.21），这些检验依赖于一个 Airy 型的局部引理（引理 A.19）。

对素数 $b\nmid m$ 与整数 $n$，如在引理 A.12 的证明中那样写
$$\alpha_D(n,b):=\frac{b_1b^Dn^u}{q_D},\qquad\alpha_{D-1}(n,b):=\frac{b_2b^{D-1}n^{u+1}}{q_{D-1}};$$
把 (A.20) 中的第一个关系乘以 $b^{D-1}$，如那里一样可得
$$\alpha_{D-1}(x+Av,b)\equiv\alpha_{D-1}(x,b)+Dv\frac{b_1b^{D-1}x^u}{q_D}\pmod1 \tag{A.30}$$
对所有整数 $x,v$ 成立。令 $\mathrm{j}:=A/q_D$ 与 $L:=A^2/(4X)$，如引理 A.17 中那样；并对实数 $\tilde b\geqslant1$ 与 $\iota\in\{1,2\}$，取 $\varkappa:=\varkappa_\iota$，置
$$\mathcal{E}_\iota(\tilde b):=X^{\omega/2}\operatorname{rad}(q_D)\Bigl(X^\varkappa L^{-(\iota+1)\varkappa}\mathrm{j}^{1+2(\iota+1)\varkappa}\tilde b^{-1+(\iota+2)\varkappa}+\mathfrak{s}_\iota(\tilde b)\Bigr)+\frac{\mathrm{j}^2N_\iota(\tilde b)^{1/2}}{(L\tilde b)^{1/2}}+\frac{X\mathrm{j}^2}{A^2},$$
$$\mathfrak{s}_1(\tilde b):=\frac{m^{1/6}\mathrm{j}^{11/9}}{(XL)^{1/9}\tilde b},\qquad\mathfrak{s}_2(\tilde b):=\frac{m^{1/4}\mathrm{j}^{22/21}}{X^{1/21}L^{1/42}\tilde b},\qquad N_1(\tilde b):=m^3,\quad N_2(\tilde b):=(m^7X\tilde b)^{1/3}. \tag{A.31}$$
对素数 $p$、整数 $e\geqslant1$ 与幂级数 $G\in\mathbb{Z}_p[[y]]$ 置
$$S_G(\lambda):=\sum_y e\Bigl(\frac{G(y)-\lambda y}{p^e}\Bigr)\qquad(\lambda\in\mathbb{Z}_p),$$
求和取遍满足 $p\mid y$ 的模 $p^e$ 的剩余 $y$。我们按如下形式使用命题 A.15 证明中断言的前两个结论（这正是其证明所表明的）：若 $\Phi(y_0+y)=\sum_i\alpha_iy^i$ 的系数属于 $\mathbb{Z}_p$，$p$ 为奇素数且 $\alpha_2$ 是单位，并且 $e\geqslant2$，则 $e((\Phi(x)-\ell x)/p^e)$ 在满足 $x\equiv y_0\pmod p$ 的模 $p^e$ 的 $x$ 上的和为零，除非 $\ell\equiv\alpha_1\pmod p$，否则其模为 $p^{e/2}$。

**引理 A.19（局部和）.** 设 $p\geqslant13$ 为素数，$e\geqslant2$ 为整数，并设 $G(y)=\sum_{l\geqslant2}g_ly^l$ 是 $\mathbb{Z}_p[[y]]$ 中的幂级数，其中 $g_2$ 或 $g_3$ 是单位。则存在一个数 $\lambda_*\in p\mathbb{Z}_p$ 以及有限多对 $(\varpi_i,d_i)$（其中 $\varpi_i>0$ 为实数，$d_i$ 为满足 $1\leqslant d_i\leqslant e$ 的整数），使得对所有 $\lambda\in\mathbb{Z}_p$ 有
$$|S_G(\lambda)|\leqslant\sum_i\varpi_i\mathbf{1}_{\lambda\equiv\lambda_*\bmod p^{d_i}},\qquad\sum_i\varpi_ip^{-d_i}\leqslant2p^{e/2-1},\qquad\sum_i\varpi_i\leqslant2p^{(2e+1)/3}.$$
若 $g_2$ 是单位，则可以取 $\lambda_*=0$ 与单对 $(p^{e/2},1)$。

**证明.** 若 $g_2$ 是单位，这就是刚引用的断言（取 $y_0=0$ 与 $\alpha_1=0$）。设 $p\mid g_2$，于是 $g_3$ 是单位。级数 $G''(y)=2g_2+6g_3y+\cdots$ 满足 $G''(0)\equiv0\pmod p$，且以单位 $6g_3$ 为 1 次系数；故它有唯一的零点 $y_*\in p\mathbb{Z}_p$（映射 $y\mapsto-(G''(y)-6g_3y)/(6g_3)$ 是 $p\mathbb{Z}_p$ 上的压缩映射）。在 $y_*$ 附近展开得 $G(y_*+t)=g_0^*+g_1^*t+G^*(t)$，其中 $G^*(t)=\sum_{l\geqslant3}g_l^*t^l$，$g_l^*\in\mathbb{Z}_p$ 且 $g_3^*\equiv g_3\pmod p$；这里 $g_1^*=G'(y_*)\in p\mathbb{Z}_p$。置 $\lambda_*:=g_1^*$。则 $|S_G(\lambda)|=|\mathcal{A}(\lambda-\lambda_*)|$，其中 $\mathcal{A}(\lambda'):=\sum_te((G^*(t)-\lambda't)/p^e)$，求和取遍满足 $p\mid t$ 的模 $p^e$ 的 $t$。令 $i_1:=\lfloor(e+1)/3\rfloor$，于是 $3i_1\geqslant e-1$ 且 $3(i_1-1)\leqslant e-2$。我们按 $i:=v_p(t)$ 对 $i<i_1$ 求和分裂，并把满足 $p^{i_1}\mid t$ 的 $t$ 收进一个和 $\mathcal{R}$。

**$v_p(t)=i$ 的项（$1\leqslant i<i_1$）.** 写 $t=p^i\tau$，其中 $\tau$ 取遍模 $p^{e-i}$ 的单位。则 $G^*(t)=p^{3i}\Gamma(\tau)$，其中 $\Gamma(\tau):=\sum_{l\geqslant3}g_l^*p^{(l-3)i}\tau^l$ 是系数属于 $\mathbb{Z}_p$、在 $\mathbb{Z}_p$ 上收敛的级数。写 $\tau=\tau_0+p^{e-3i}z$（$\tau_0$ 模 $p^{e-3i}$，$z$ 模 $p^{2i}$）。则 $p^{3i}\Gamma(\tau)\equiv p^{3i}\Gamma(\tau_0)\pmod{p^e}$，而 $e(-\lambda'z/p^{2i})$ 对 $z$ 的和，当 $p^{2i}\mid\lambda'$ 时为 $p^{2i}$，否则为 0。故所论诸项贡献 $p^{2i}$ 乘以 $e((\Gamma(\tau_0)-\lambda''\tau_0)/p^{e-3i})$ 在模 $p^{e-3i}$ 的单位 $\tau_0$ 上的和，其中 $\lambda'':=\lambda'p^{-2i}$；且除非 $p^{2i}\mid\lambda'$ 则为零。在圆盘 $c+p\mathbb{Z}_p$（$c$ 为单位）上，$\Gamma$ 的 1 次与 2 次系数模 $p$ 分别同余于 $3g_3^*c^2$ 与 $3g_3^*c$。由 $e-3i\geqslant2$，所引用的断言表明：和中满足 $\tau_0\equiv c\pmod p$ 的部分为零，除非 $3g_3^*c^2\equiv\lambda''\pmod p$（这至多对两个类 $c$ 成立），否则其模为 $p^{(e-3i)/2}$。因此这些项贡献的模至多为 $2p^{(e+i)/2}$，且除非 $p^{2i}\mid\lambda'$ 则贡献为零。

**和 $\mathcal{R}$.** 若 $3i_1\geqslant e$，则对 $p^{i_1}\mid t$ 有 $G^*(t)\equiv0\pmod{p^e}$，而 $\mathcal{R}$ 当 $p^{e-i_1}\mid\lambda'$ 时为 $p^{e-i_1}$，否则为 0。若 $3i_1=e-1$，则 $G^*(p^{i_1}\tau)\equiv p^{e-1}g_3^*\tau^3\pmod{p^e}$，因为 $4i_1\geqslant e$；这里 $\tau$ 模 $p^{2i_1+1}$，写 $\tau=\tau_0+pz$（$z$ 模 $p^{2i_1}$）如前可见 $|\mathcal{R}|\leqslant p^{2i_1+1}$，且除非 $p^{2i_1}\mid\lambda'$ 则 $\mathcal{R}=0$。

于是第一个不等式以诸对 $(2p^{(e+i)/2},2i)$（$1\leqslant i<i_1$）以及额外一对 $(\varpi,d)$ 成立：当 $e\not\equiv1\pmod3$ 时它是 $(p^{e-i_1},e-i_1)$，当 $e\equiv1\pmod3$ 时它是 $(p^{2i_1+1},2i_1)$。第一种情形下 $\varpi p^{-d}=1$ 且 $\varpi\leqslant p^{2e/3}$；第二种情形下有 $e\geqslant4$、$\varpi p^{-d}=p\leqslant p^{e/2-1}$，且 $\varpi=p^{(2e+1)/3}$。其余诸对对第二个和贡献至多 $2p^{e/2-3/2}/(1-p^{-3/2})\leqslant0.57p^{e/2-1}$，而对第三个和（因 $i_1-1\leqslant\frac13(e-2)$）至多 $2p^{(2e-1)/3}/(1-p^{-1/2})\leqslant0.51p^{(2e+1)/3}$。相加即得第二与第三个不等式。所有 $d_i$ 都落在 $[1,e]$ 中。$\square$

**引理 A.20（完全化）.** 设 $r>1$ 是一个素因子都至少为 13 的整数，置 $\epsilon_p:=v_p(r)$ 与 $M:=\operatorname{rad}(r)$，并设 $y_0\in\mathbb{Z}$。对每个素数 $p\mid M$，设
$$\Phi_p(y_0+y)=\beta_{p,0}+\beta_{p,1}y+p^{c_p}G_p(y),$$
其中 $\beta_{p,0},\beta_{p,1}\in\mathbb{Z}_p$，$c_p\geqslant0$ 为整数，$G_p(y)=\sum_{l\geqslant2}g_{p,l}y^l\in\mathbb{Z}_p[[y]]$。设 $A$ 是满足 $c_p\leqslant\epsilon_p-2$ 的素数之集，并假设对 $p\in A$，$g_{p,2}$ 与 $g_{p,3}$ 之一是单位；对 $p\in A$ 置 $e_p:=\epsilon_p-c_p$，并设 $A'$ 是 $A$ 中使 $g_{p,2}$ 不是单位的那些 $p$ 的集合。设 $N\geqslant1$，并设 $\mathcal{J}$ 是由至多 $N$ 个连续整数构成的集合。则
$$\sum_{\substack{n\in\mathcal{J}\\ n\equiv y_0\bmod M}}\prod_{p\mid M}e\Bigl(\frac{\Phi_p(n)}{p^{\epsilon_p}}\Bigr)\leqslant2N\prod_{p\in A\setminus A'}p^{-e_p/2}\prod_{p\in A'}2p^{-(e_p-1)/3}+(2+\log r)\prod_{p\in A}2p^{e_p/2-1}.$$


**证明（引理 A.20）.** 令 $\psi(n)$ 在 $n\equiv y_0\pmod M$ 时取被加项、否则为 0；它的周期为 $r$。如命题 A.15 的 (O1) 中那样，系数 $\widehat{\psi}(\ell):=r^{-1}\sum_{n\bmod r}\psi(n)e(-\ell n/r)$ 等于 $r^{-1}\prod_pS_p(\bar u_p\ell)$，其中 $\bar u_p$ 是 $r/p^{\epsilon_p}$ 模 $p^{\epsilon_p}$ 的逆元，而 $S_p(\ell)$ 是 $e((\Phi_p(x)-\ell x)/p^{\epsilon_p})$ 在满足 $x\equiv y_0\pmod p$ 的模 $p^{\epsilon_p}$ 的 $x$ 上的和；引理中的和等于 $\sum_\ell\widehat{\psi}(\ell)G(\ell/r)$，其中 $\ell$ 取遍 $(-\frac r2,\frac r2]$ 中的整数，且 $|G(\zeta)|\leqslant\min\{N+1,1/(2|\zeta|)\}$。

固定 $p$，并分别以 $\epsilon,c,G,\beta_1$ 表示 $\epsilon_p,c_p,G_p,\beta_{p,1}$。令 $x=y_0+y$，则 $|S_p(\ell)|$ 是 $e(((\beta_1-\ell)y+p^cG(y))/p^\epsilon)$ 在满足 $p\mid y$ 的模 $p^\epsilon$ 的 $y$ 上的和的模。若 $p\notin A$，则 $p^cG(y)\in p^{c+2}\mathbb{Z}_p\subseteq p^{\epsilon+1}\mathbb{Z}_p$，故当 $\ell\equiv\beta_1\pmod{p^{\epsilon-1}}$ 时 $|S_p(\ell)|=p^{\epsilon-1}$，否则 $S_p(\ell)=0$。设 $p\in A$，并写 $y=y_1+p^{\epsilon-c}z$（$y_1$ 模 $p^{\epsilon-c}$，$z$ 模 $p^c$）。则 $p^cG(y)\equiv p^cG(y_1)\pmod{p^\epsilon}$，对 $z$ 的求和当 $\ell\equiv\beta_1\pmod{p^c}$ 时为 $p^c$，否则为 0；而对 $\ell=\beta_1+p^c\lambda$ 得到 $|S_p(\ell)|=p^c|S_G(\lambda)|$，其中 $S_G$ 的定义中 $e=\epsilon-c\geqslant2$。由引理 A.19，存在诸对 $(\varpi_{p,i},d_{p,i})$ 与一个类 $\kappa_p$，使得
$$p^{-\epsilon}|S_p(\bar u_p\ell)|\leqslant p^{-e_p}\sum_i\varpi_{p,i}\mathbf{1}_{\ell\equiv\kappa_p\bmod p^{c_p+d_{p,i}}},$$
并且若 $p\notin A'$ 则取单对 $(p^{e_p/2},1)$。相乘可知 $|\widehat{\psi}(\ell)|$ 至多为诸元组 $i=(i_p)_{p\in A}$ 上 $w_i\mathbf{1}_{\ell\equiv\kappa_i\bmod Q_i}$ 的和，其中
$$w_i:=\prod_{p\notin A}p^{-1}\prod_{p\in A}p^{-e_p}\varpi_{p,i_p},\qquad Q_i:=\prod_{p\notin A}p^{\epsilon_p-1}\prod_{p\in A}p^{c_p+d_{p,i_p}},$$
且 $Q_i$ 整除 $r$。一个模 $Q$ 的剩余类中至多有一个整数 $\ell$ 满足 $|\ell|<\frac12Q$；而对 $t\geqslant1$，至多有两个满足 $(t-\frac12)Q\leqslant|\ell|<(t+\frac12)Q$；因此对 $Q\mid r$ 有
$$\sum_{\substack{|\ell|\leqslant r/2\\ \ell\equiv\kappa\bmod Q}}\min\Bigl\{N+1,\frac r{2|\ell|}\Bigr\}\leqslant N+1+\frac{2r}{Q}\sum_{1\leqslant t\leqslant\frac r{2Q}+\frac12}\frac1{2t-1}\leqslant2N+(2+\log r).$$
由于 $r/Q_i=\prod_{p\notin A}p\prod_{p\in A}p^{e_p-d_{p,i_p}}$，引理中的和至多为
$$2N\prod_{p\in A}p^{-e_p}\sum_i\varpi_{p,i}+(2+\log r)\prod_{p\in A}\sum_i\varpi_{p,i}p^{-d_{p,i}},$$
而引理 A.19 的界给出断言。$\square$

**引理 A.21（幂级数的导数检验）.** 设 $0<\omega\leqslant1$，假设 $m\leqslant X$ 且 $m$ 的每个素因子都落在 $[13,X^\omega]$ 中。设 $\iota\in\{1,2\}$ 与 $l_0:=\iota+2$。设 $r>1$ 是一个自然数，其所有素因子都整除 $m$，且对 $p\mid r$ 有 $\epsilon_p:=v_p(r)\geqslant2$，并置 $M:=\operatorname{rad}(r)$。设 $y_0\in\mathbb{Z}$，并对每个素数 $p\mid M$ 设 $\Psi_p(y_0+y)=\sum_{l\geqslant0}\alpha_{p,l}y^l$ 是系数属于 $\mathbb{Z}_p$ 的幂级数，且 $a_p\geqslant0$ 为整数，使得
(i) 对一切 $l\geqslant l_0$ 有 $p^{a_p}\mid\alpha_{p,l}$；
(ii) 若 $a_p\leqslant\epsilon_p-2$，则 $\alpha_{p,l_0}p^{-a_p}$ 或 $\alpha_{p,l_0+1}p^{-a_p}$ 是单位。
设 $r_*$ 是诸数 $p^{\epsilon_p-a_p}$ 在满足 $a_p\leqslant\epsilon_p-2$ 的素数上的乘积。设 $N\geqslant1$，$\mathcal{J}$ 是由至多 $N$ 个连续整数构成的集合，并令
$$T:=\sum_{\substack{n\in\mathcal{J}\\ n\equiv y_0\bmod M}}\prod_{p\mid M}e\Bigl(\frac{\Psi_p(n)}{p^{\epsilon_p}}\Bigr).$$
(a) 设 $\iota=1$。对每个满足 $M\mid B_0$ 与 $B_0\leqslant N$ 的自然数 $B_0$，有
$$|T|^2\leqslant\frac{12NB_0}{M^2}+4^J\Bigl(12N^2M^{1/3}R^{-1/3}+6N(2+\log r)R^{1/2}\Bigr),\qquad R:=\frac{r_*}{(r_*,B_0)}.$$
(b) 设 $\iota=1$，并假设对所有 $p\mid M$ 有 $a_p\leqslant\epsilon_p-2$ 且 $m^3\leqslant N\leqslant r_*$。则
$$|T|^2\leqslant4^J12\log(3r)X^\omega\bigl(Nr_*^{1/3}+N^2m^{1/3}r_*^{-2/9}\bigr).$$
(c) 设 $\iota=2$，并假设对所有 $p\mid M$ 有 $a_p\leqslant\epsilon_p-2$，$m^7\leqslant N\leqslant r_*$ 且 $m^7r_*\leqslant N^4$。则
$$|T|^2\leqslant4^J42\log(3r)X^\omega\bigl(N^{10/7}r_*^{1/7}+N^{43/21}m^{1/2}r_*^{-2/21}\bigr).$$

当所有满足 $2\leqslant l\leqslant\iota+2$ 的系数 $\alpha_{p,l}$ 都是单位时，(i) 与 (ii) 在 $a_p=0$ 时成立，而 (b) 与 (c) 中的第一项在相差因子 $4^J$ 之下就是引理 A.16 的界的平方；第二项来自差分和的驻定点，引理 A.16 通过其关于低次系数的假设排除了这些点。

**证明.** 由命题 A.15 中 (O2) 的证明（在尚未对 $c$ 使用 Cauchy 不等式之前）应用于单个和 $T$：若 $M\mid B_0\leqslant N$ 且 $H:=\lfloor N/B_0\rfloor$，则
$$|T|^2\leqslant\frac{3N}{MH}\Bigl(\frac{2N}{M}+\sum_{0<|h|<H}|T_h|\Bigr)\leqslant\frac{12NB_0}{M^2}+\frac{3N}{H}\sum_{0<|h|<H}|T_h|, \tag{A.32}$$
其中 $T_h$ 是 $\prod_pe((\Psi_p(n+hB_0)-\Psi_p(n))/p^{\epsilon_p})$ 在满足 $n\equiv y_0\pmod M$ 且 $n,n+hB_0\in\mathcal{J}$ 的整数 $n$ 上的和。固定 $h$ 与 $p$，并置 $j:=v_p(hB_0)\geqslant1$、$a:=a_p$。则
$$\Psi_p(y_0+y+hB_0)-\Psi_p(y_0+y)=\sum_{i\geqslant0}\gamma_iy^i,\qquad\gamma_i=\sum_{l>i}\binom li\alpha_{p,l}(hB_0)^{l-i}.$$
由 (i)，对 $i\geqslant l_0-1$，$\gamma_i$ 的每一项都被 $p^{a+j}$ 整除，而除第一项外都被 $p^{a+2j}$ 整除；故对这些 $i$ 有 $p^{a+j}\mid\gamma_i$，且 $\gamma_ip^{-a-j}\equiv(i+1)\alpha_{p,i+1}p^{-a}(hB_0p^{-j})\pmod p$。这里对 $i\leqslant l_0$ 有 $i+1\leqslant5<p$。因此，若 (ii) 适用于 $p$：
$$\gamma_{l_0-1}p^{-a-j}\ \text{或}\ \gamma_{l_0}p^{-a-j}\ \text{是单位，且对一切}\ i\geqslant l_0-1\ \text{有}\ p^{a+j}\mid\gamma_i. \tag{A.33}$$
确实，若 $\alpha_{p,l_0}p^{-a}$ 不是单位，则 $\gamma_{l_0-1}p^{-a-j}\equiv0$，而
$$\gamma_{l_0}p^{-a-j}\equiv(l_0+1)\alpha_{p,l_0+1}p^{-a}(hB_0p^{-j})$$
是单位。

(a) 设 $\iota=1$。由 (A.33)，$T_h$ 在 $p$ 处的级数具有引理 A.20 的形式，其中 $c_p:=a_p+j_p$、$j_p:=v_p(hB_0)$：对适用 (ii) 的素数，$g_{p,2},g_{p,3}$ 之一是单位；对其他素数，$c_p\geqslant\epsilon_p$。于是引理 A.20 适用，其中 $A$ 是满足 $a_p+j_p\leqslant\epsilon_p-2$ 的素数之集。置 $\beta_p:=v_p(B_0)\geqslant1$ 与 $E_p:=\epsilon_p-a_p-\beta_p$，于是 $R=\prod_{E_p\geqslant1}p^{E_p}$，而对 $p\in A$ 有 $e_p=E_p-v_p(h)$。在引理 A.20 的第一项中，$p\in A$ 的因子至多为 $2p^{-(e_p-1)/3}=2p^{1/3}p^{-(E_p-v_p(h))/3}$；而若 $p\notin A$ 且 $E_p\geqslant1$，则 $v_p(h)\geqslant E_p-1$，故 $1\leqslant2p^{1/3}p^{-(E_p-\min\{v_p(h),E_p\})/3}$。在第二项中，$p\in A$ 的因子至多为 $2p^{E_p/2}$。因此
$$|T_h|\leqslant2N\,2^JM^{1/3}R^{-1/3}(h,R)^{1/3}+(2+\log r)2^JR^{1/2}.$$
$(h,R)^{1/3}$ 在 $0<|h|<H$ 上的和至多为 $2H\,d(R)^{2/3}\leqslant2H\,2^J$，而 (a) 由 (A.32) 得到。

(b) 若 $r_*^{1/3}X^\omega>N$，则该界超过 $N^2$。否则 $\operatorname{rad}(r_*)=M\leqslant m\leqslant N^{1/3}\leqslant r_*^{1/3}$；把 $M$ 乘以 $r_*$ 的素因子直到乘积不小于 $r_*^{1/3}$，得到 $B_0$，满足 $M\mid B_0\mid r_*$ 且 $r_*^{1/3}\leqslant B_0<r_*^{1/3}X^\omega\leqslant N$。于是 $r_*^{2/3}X^{-\omega}<R=r_*/B_0\leqslant r_*^{2/3}$，而 (a) 给出界
$$4^JX^\omega(24+6\log r)Nr_*^{1/3}+12N^2m^{1/3}r_*^{-2/9};$$
这里 $24+6\log r\leqslant12\log(3r)$。

(c) 置 $B_*:=N^{3/7}r_*^{1/7}$。若 $B_*X^\omega>N$，则该界超过 $N^2$；故设 $B_*X^\omega\leqslant N$。假设给出
$$M\leqslant m\leqslant N^{1/7}\leqslant B_*\leqslant r_*^{4/7},\qquad mB_*\leqslant N,\qquad MN\leqslant B_*^2,\qquad(r_*/B_*)^{1/3}=B_*^2/N; \tag{A.34}$$
第二个是 $m^7r_*\leqslant N^4$，第三个由 $M^7N\leqslant N^2\leqslant r_*^2$ 推出。如在 (b) 中那样，存在 $B_0$ 满足 $M\mid B_0\mid r_*$ 且 $B_*\leqslant B_0<B_*X^\omega\leqslant N$；置 $r_0:=r_*/B_0$，则 $r_0\leqslant B_*^2/N$ 且 $r_0>r_*/(B_*X^\omega)$，并置 $E_p:=v_p(r_0)$。我们使用 (A.32)。由取 $l_0=4$ 的 (A.33)，和 $T_h$ 对 $\iota=1$ 满足 (i) 与 (ii)，其中以 $a_p+j_p$ 代替 $a_p$，而相应的数 $r_*$ 为
$$r_h:=\prod_{p:\,E_p-v_p(h)\geqslant2}p^{E_p-v_p(h)},$$
它是 $r_0$ 的除子。我们对 $T_h$ 应用 (a)，取数 $B'=MB''$，其中 $B''$ 整除 $r_h/\operatorname{rad}(r_h)$，选取如下：若 $r_h=1$ 则 $B''=1$；否则从 $B''=1$ 出发，只要 $\operatorname{rad}(r_h)B''<r_h^{2/3}/r_0^{2/3}$ 就乘以素因子。于是 $R'=r_h/(r_h,B')=r_h/(\operatorname{rad}(r_h)B'')\leqslant r_0$；此外 $B''\leqslant\max\{1,X^\omega r_0^{1/3}\}\leqslant\max\{1,X^\omega B_*^2/N\}$，并且或者 $B''=1$ 且 $R'\geqslant r_h/M$，或者 $R'>r_0^{2/3}X^{-\omega}$。由 (A.34) 有
$$B'\leqslant\max\{m,(mB_*)(X^\omega B_*)/N\}\leqslant N,\qquad12NB'/M^2\leqslant12NB''\leqslant12B_*^2X^\omega,$$
且 $R'^{1/3}\leqslant r_0^{1/3}\leqslant B_*^2/N$。故 (a) 给出
$$|T_h|^2\leqslant12X^\omega+4^J6(2+\log r)B_*^2+4^J12N^2M^{1/3}r_0^{-2/9}X^{\omega/3}+M^{1/3}r_h^{-1/3}.$$
其次，$r_0/r_h=\prod_pp^{c_p(h)}$，其中当 $v_p(h)\leqslant E_p-2$ 时 $c_p(h)=v_p(h)$，否则 $c_p(h)=E_p$。满足 $E_p\leqslant1$ 的素数对这个乘积贡献至多 $M$。对其余素数，条件 $c_p(h)=d\geqslant1$ 蕴含 $p^{\max\{d-1,1\}}\mid h$；故诸数 $p^{c_p(h)/6}$（在 $E_p\geqslant2$ 的素数上）之积对 $0<|h|<H$ 的和至多为
$$2H\prod_p\Bigl(1+\sum_{d\geqslant1}p^{d/6-\max\{d-1,1\}}\Bigr)\leqslant2H\,2^J,\qquad\text{从而}\quad\sum_{0<|h|<H}r_h^{-1/6}\leqslant2H\,2^JM^{1/6}r_0^{-1/6}.$$
取平方根并求和（因 $12X^\omega+12+6\log r\leqslant12X^\omega\log(3r)$ 且 $r_0^{-1/6}\leqslant r_0^{-1/9}$）得到
$$\frac{3N}{H}\sum_{0<|h|<H}|T_h|\leqslant4^J\Bigl(21NB_*X^{\omega/2}\log^{1/2}(3r)+42N^2m^{1/2}r_0^{-1/9}X^{\omega/6}\Bigr).$$
最后 $r_0^{-1/9}<(B_*X^\omega/r_*)^{1/9}=N^{1/21}r_*^{-2/21}X^{\omega/9}$ 且 $NB_*=N^{10/7}r_*^{1/7}$，而 (c) 由 (A.32) 得到。$\square$


**引理 A.22（两个乘子的抵消）.** 设 $3\leqslant D\leqslant k-2$ 且 $B\geqslant2$，置 $Y:=\lfloor X/(2AB)\rfloor$，并假设 $(2D+2)AB\leqslant X$、$m^{14}\leqslant X$，且 $m$ 的每个素因子都落在 $(3k,X^\omega]$ 中，其中 $0<\omega\leqslant1$。设 $b,b'$ 是 $[B,2B)$ 中不整除 $m$ 的素数，并置当 $b\neq b'$ 时 $\tilde b:=B$，当 $b=b'$ 时 $\tilde b:=1$。设 $\mathcal{V}$ 是两两等价、满足 $(n,m)=1$ 与 $|n|\leqslant X$ 的整数的集合，置 $H:=2q_DY^{-D}$，并对整数 $r\neq0$ 令 $\mathcal{N}(r)$ 是满足
$$b_1(b^Dn^u-b'^Dn'^u)\equiv r\ \ (\bmod q_D)\qquad\text{与}\qquad\|\alpha_{D-1}(n,b)-\alpha_{D-1}(n',b')\|\leqslant2Y^{1-D}$$
的对 $(n,n')\in\mathcal{V}^2$ 的个数。设 $\iota\in\{1,2\}$。则对每个 $\varepsilon>0$，以 (A.31) 中的 $\mathcal{E}_\iota$，有
$$\sum_{0<|r|\leqslant H}\mathcal{N}(r)\leqslant c_1^JX^\varepsilon\Bigl(\frac{X^2}{Y^{2D-1}}+\frac{q_DX}{Y^D}\mathcal{E}_\iota(\tilde b)\Bigr).$$

**证明.** 我们指出引理 A.17 的证明中需要作何改动。这里 $Y\geqslant D+1\geqslant4$，且 $Y\geqslant DX/(2(D+1)AB)$ 与 $H<A\leqslant X/8$。

**权重与 $g=0$ 的项.** 取与那里相同的 $w$、$Z$ 与 $\mathbf{1}_{\mathcal{X}}$，其中 $Z=\lfloor Y^{D-1}/4\rfloor$；有
$$\mathcal{N}(r)\leqslant\frac{\pi^2X}{4Z}\sum_{|g|<Z}|K_r(g)|,$$
其中现在
$$K_r(g):=\sum_{\substack{n,n'\in\mathbb{Z}\\ b_1(b^Dn^u-b'^Dn'^u)\equiv r\bmod q_D}}w(n)w(n')\mathbf{1}_{\mathcal{X}}(n)\mathbf{1}_{\mathcal{X}}(n')e\bigl(g(\alpha_{D-1}(n,b)-\alpha_{D-1}(n',b'))\bigr).$$
对给定的 $n$ 与 $r$，所出现的满足 $\mathbf{1}_{\mathcal{X}}(n')=1$ 的整数 $n'$ 落在模 $q_D$ 的一个剩余类中，因为对 $p\mid m$ 有 $p\nmid b'$；故 $K_r(0)\leqslant\pi^4X(X/q_D+1)$，而 $g=0$ 的诸项如前对 $r$ 的和贡献至多 $c_2X^2Y^{1-2D}$。

**完全化.** 设 $g\neq0$ 且 $r\neq0$。对素数 $b\nmid m$ 与模 $q_D$ 的 $c$，令
$$\psi_c^{b}(n):=\mathbf{1}_{\mathcal{X}}(n)\mathbf{1}_{b_1b^Dn^u\equiv c\bmod q_D}e\bigl(g\alpha_{D-1}(n,b)\bigr),\qquad \widehat{\psi}_c^{b}(\ell):=\frac1{A^2}\sum_{n\bmod A^2}\psi_c^{b}(n)e\Bigl(-\frac{\ell n}{A^2}\Bigr);$$
函数 $\psi_c^{b}$ 的周期为 $A^2$。写 $n=x+Av$ 并利用 (A.30)，我们发现对 $v$ 的求和为零，除非 $jgDb_1b^{D-1}x^u\equiv\ell\pmod A$；乘以 $b$，并因 $jq_D=A$，这就是条件 $jgDc\equiv b\ell\pmod A$。于是
$$\widehat{\psi}_c^{b}(\ell)=\frac1A\mathbf{1}_{jgDc\equiv b\ell\bmod A}\Lambda_{b}(c,\ell),\qquad \Lambda_{b}(c,\ell):=\sum_{\substack{x\bmod A\\ b_1b^Dx^u\equiv c\bmod q_D}}\mathbf{1}_{\mathcal{X}}(x)e\Bigl(g\alpha_{D-1}(x,b)-\frac{\ell x}{A^2}\Bigr).$$
由于 $K_r(g)$ 是诸数
$$\Bigl(\sum_nw(n)\psi_c^{b}(n)\Bigr)\overline{\Bigl(\sum_nw(n)\psi_{c-r}^{b'}(n)\Bigr)}$$
对 $c$ 的和，一对频率 $(\ell,\ell_2)$ 有贡献，仅当 $b\ell-b'\ell_2\equiv\ell_0\pmod A$，其中 $\ell_0:=\mathrm{j}Dgr$。只出现满足 $|\ell|<L$ 与 $|\ell_2|<L$ 的频率，故
$$|b\ell-b'\ell_2|<4BL=A^2B/X,\qquad|\ell_0|<\mathrm{j}DZH\leqslant DA/(2Y)\leqslant(D+1)A^2B/X.$$
由于 $(D+2)AB<X$，该同余式是一个等式，并且
$$K_r(g)=\frac{\pi^4X^2}{A^2}\sum_{\substack{|\ell|,|\ell_2|<L\\ b\ell-b'\ell_2=\ell_0}}W(\ell,\ell_2)\Omega(\ell,\ell_2),\qquad W(\ell,\ell_2):=\Bigl(1-\frac{|\ell|}{L}\Bigr)\Bigl(1-\frac{|\ell_2|}{L}\Bigr), \tag{A.35}$$


