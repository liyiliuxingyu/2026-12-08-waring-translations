这就是条件 $jg_Dc\equiv b\ell\pmod A$。因此
$$\hat\psi_c^{\,b}(\ell)=\frac{1}{A}\mathbf 1_{jg_Dc\equiv b\ell\,(\mathrm{mod}\ A)}\Lambda_b(c,\ell),$$
$$\Lambda_b(c,\ell):=\sum_{\substack{x\bmod A\\ b_1b^Dx^u\equiv c\ (\mathrm{mod}\ q_D)}}\mathbf 1_X(x)e\Big(g\alpha_{D-1}(x,b)-\frac{\ell x}{A^2}\Big).$$
由于 $K_r(g)$ 是下列数对 $c$ 的和
$$\Big(\sum_n w(n)\psi_c^{\,b}(n)\Big)\Big(\sum_n w(n)\psi_{c-r}^{\,b'}(n)\Big),$$
频率对 $(\ell,\ell_2)$ 只有在 $b\ell-b'\ell_2\equiv\ell_0\pmod A$ 时才作贡献，其中 $\ell_0:=jDgr$。只有频率满足 $|\ell|<L$ 与 $|\ell_2|<L$ 时才出现，故
$$|b\ell-b'\ell_2|<4BL=A^2B/X,\qquad |\ell_0|<jDZH\leqslant DA/(2Y)\leqslant(D+1)A^2B/X.$$
由于 $(D+2)AB<X$，该同余式实为等式，并且
$$K_r(g)=\frac{\pi^4X^2}{A^2}\sum_{\substack{|\ell|,|\ell_2|<L\\ b\ell-b'\ell_2=\ell_0}}W(\ell,\ell_2)\,\Omega(\ell,\ell_2),\qquad W(\ell,\ell_2):=\Big(1-\frac{|\ell|}{L}\Big)\Big(1-\frac{|\ell_2|}{L}\Big), \tag{A.35}$$
其中 $\Omega(\ell,\ell_2)$ 是 $\Lambda_b(c,\ell)\Lambda_{b'}(c-r,\ell_2)$ 对满足 $jg_Dc\equiv b\ell\pmod A$ 的 $c\bmod q_D$ 之和。方程 $b\ell-b'\ell_2=\ell_0$ 的解为 $(\ell,\ell_2)=(\ell_*,\ell_{*2})+t(\tilde b',\tilde b'')$，$t\in\mathbb Z$，其中当 $b\ne b'$ 时 $(\tilde b',\tilde b'')=(b',b)$，当 $b=b'$ 时 $(\tilde b',\tilde b'')=(1,1)$（若 $b=b'\nmid\ell_0$ 则无解）。于是在 (A.35) 中参数 $t$ 取遍由少于 $2L/\tilde b+1$ 个连续整数组成的集合 $T$，而作为 $t$ 的函数，权 $W$ 取值于 $[0,1]$ 且全变差至多为 4。

**局部因子。** 置 $\beta:=gb^2A^2/q^{D-1}$，$\tau_p:=v_p(g)$，$\rho_p:=v_p(r)$，$\gamma_p:=\tau_p+j_p$，并按引理 A.17 证明中的方式取 $\bar a_p$；于是 $v_p(\beta)=\gamma_p$ 且 $(u+1)\beta=jg_Db_1$。则 $\Omega=\prod_{p\mid m}\Omega_p$，其中
$$\Omega_p(\ell,\ell_2):=\sum_{(x,x')}e\Big(\frac{\bar a_p\beta b^{D-1}x^{u+1}-\ell x-\beta b'^{D-1}x'^{u+1}+\ell_2x'}{p^{2s}}\Big),$$
求和取遍模 $p^s$ 的、落在 $\mathcal X_p$ 的类中的剩余对 $(x,x')$，且满足
$$(u+1)\beta b^{D-1}x^u\equiv\ell,\qquad (u+1)\beta b'^{D-1}x'^u\equiv\ell_2\pmod{p^s},$$
$$b_1\big(b^Dx^u-b'^Dx'^u\big)\equiv r\pmod{p^{v_p(q_D)}};$$
第二个同余式由另外两个以及 $b\ell-b'\ell_2=\ell_0$ 推出。如前，我们有
$$|\Omega_p|\leqslant p^{\min\{\gamma_p,s\}+\min\{j,s\}},\qquad \Omega_p(\ell,\ell_2)=0\ \text{除非}\ p^{\min\{\gamma_p,s\}}\mid\ell\ \text{且}\ p^{\min\{\gamma_p,s\}}\mid\ell_2. \tag{A.36}$$
设 $p$ 是核心素数，即满足 $s>\gamma_p$ 与 $s>\rho_p+j$ 的素数，并照那里的做法写 $\gamma,\rho,f=s-j$ 与 $\epsilon=2s-\gamma$。用特征检测第三个同余式，并照那里的做法对两个乘子分别论证，我们得到：若 $\Omega_p(\ell,\ell_2)\ne0$，则 $\ell=p^\gamma\ell'$ 且 $\ell_2=p^\gamma\ell_2'$，存在唯一的 $y_0,y_0'\in\mathcal X_p$ 使 $(u+1)\beta'b^{D-1}y_0^u\equiv\ell'$ 与 $(u+1)\beta'b'^{D-1}y_0'^u\equiv\ell_2'\pmod p$，其中 $\beta'=\beta p^{-\gamma}$，并且
$$\Omega_p(\ell,\ell_2)=p^\gamma gg'p^{-f}\sum_{\xi\bmod p}e\Big(-\frac{\xi r}{p^f}\Big)e\Big(\frac{\Phi^{b,*}_{\xi,y_0}(\bar a_p\ell')-\Phi^{b',*}_{\xi,y_0'}(\bar a_p\ell_2')}{p^{\epsilon}}\Big), \tag{A.37}$$
其中 $|g|=|g'|=1$，这两个数不依赖于 $\xi$，且只通过 $y_0$ 与 $y_0'$ 依赖于 $\ell'$ 与 $\ell_2'$；而 $\Phi^{b,*}_{\xi,y}$ 是命题 A.15 的断言中函数 $\Phi^*$ 对多项式
$$\Phi_\xi^b(x):=\bar a_p\beta'b^{D-1}x^{u+1}+\xi b_1b^Dp^{s-\tau_p}x^u$$
在圆盘 $y+p\mathbb Z_p$ 上的取值。特别地 $|\Omega_p|\leqslant p^\gamma$。

**两个对偶相位。** 设 $\Phi_\xi:=\Phi_\xi^1$ 为引理 A.17 证明中的多项式。则 $\Phi_\xi^b(x)=b^k\Phi_\xi(x/b)$，因为 $k-u-1=D-1$。若 $x$ 是 $(\Phi_\xi^b)'-z$ 在 $y+p\mathbb Z_p$ 中的零点，则 $\hat x:=x/b$ 是 $\Phi_\xi'-b^{1-k}z$ 在圆盘 $\hat y:=y/b$ 中的零点，因此
$$\Phi^{b,*}_{\xi,y}(z)=b^k\big(\Phi_\xi(\hat x)-zb\hat x\big)=b^k\Phi^*_{\xi,\hat y}(b^{1-k}z).$$
对单位 $\hat y$ 置 $F_{\hat y}(\zeta):=\Phi^*_{\xi,\hat y}(\bar a_p\zeta)$。如引理 A.17 的证明中那样（那里断言现在取 $N=6$ 使用），可以看出 $F_{\hat y}$ 在满足 $\zeta\equiv(u+1)\beta'\hat y^u\pmod p$ 的数 $\zeta$ 所成的圆盘上是系数属于 $\mathbb Z_p$ 的幂级数，且它在圆盘上任一点 $\zeta$ 处的 $l$ 次 Taylor 系数 $f_{l\hat y}(\zeta)$ 满足
$$f_{l\hat y}(\zeta)\equiv\upsilon_l\hat y^{-e_l}\pmod p\quad(2\leqslant l\leqslant 6),\qquad e_l:=lu-u-1, \tag{A.38}$$
其中数 $\upsilon_l=-u\bar a_p\beta'\big((u+1)\beta'\big)^{-l}\binom{(u+1)/u}{l}\in\mathbb Z_p$ 取自 (A.25)；当 $l\leqslant5$ 时它们是单位，且 $(l+1)(u+1)\beta'\upsilon_{l+1}=(\kappa_u-l)\upsilon_l$，其中 $\kappa_u:=(u+1)/u$。置 $\hat y:=y_0/b$ 与 $\hat y':=y_0'/b'$，并设
$$z_1:=b^{1-k}\ell',\qquad z_2:=b'^{1-k}\ell_2',\qquad \theta:=(b'/b)^k,\qquad \mu:=b^{-k}\ell_0p^{-\gamma},$$
于是 $z_1=\theta z_2+\mu$ 且 $v_p(\mu)=\rho$，而 $z_2\equiv(u+1)\beta'\hat y'^u$ 是单位。(A.37) 中的相位为
$$b^k\big(F_{\hat y}(\theta z_2+\mu)-\theta F_{\hat y'}(z_2)\big). \tag{A.39}$$

**沿直线的 Taylor 系数。** 若把 $z_2$ 换成 $z_2+\sigma w$（$\sigma$ 为单位），则 (A.39) 中 $w^l$ 的系数为 $b^k\sigma^l\theta\Gamma_l$，其中
$$\Gamma_l:=\theta^{l-1}f_{l\hat y}(z_1)-f_{l\hat y'}(z_2).$$
我们断言：存在整数 $a$（$0\leqslant a\leqslant\rho$），它只依赖于 $p,b,b',r,g$ 以及 $z_2\bmod p$，使得对所有 $l\geqslant1$ 都有 $p^a\mid\Gamma_l$，并且对每个 $l\in\{2,3,4\}$，$\Gamma_lp^{-a}$ 与 $\Gamma_{l+1}p^{-a}$ 中总有一个是单位。

**情形 A：$\hat y\not\equiv\hat y'\pmod p$。** 取 $a:=0$。由 (A.38)，当 $2\leqslant l\leqslant5$ 时 $\Gamma_l\equiv\upsilon_l(\theta^{l-1}\hat y^{-e_l}-\hat y'^{-e_l})$。若对某个 $l\in\{2,3,4\}$ 有 $\Gamma_l\equiv\Gamma_{l+1}\equiv0$，则由 $e_{l+1}=e_l+u$，作除法给出 $\theta\equiv(\hat y/\hat y')^u$，于是第一个同余式说明 $(\hat y/\hat y')^{u(l-1)-e_l}=\hat y/\hat y'\equiv1$，矛盾。

**情形 B：$\hat y\equiv\hat y'\pmod p$。** 此时 $F_{\hat y}=F_{\hat y'}=:F$，其 Taylor 系数为 $f_l$，而 $\Delta:=z_1-z_2=(\theta-1)z_2+\mu$ 被 $p$ 整除。由 $f_l$ 的 Taylor 展开，我们得到
$$\Gamma_l=(\theta^{l-1}-1)f_l(z_2)+\theta^{l-1}(l+1)f_{l+1}(z_2)\Delta+\Delta^2R_l,\qquad R_l\in\mathbb Z_p. \tag{A.40}$$

设 $a_1:=v_p(\theta-1)\in[0,\infty]$。由 (A.40)，数 $p^{\min\{a_1,v_p(\Delta)\}}$ 整除每个 $\Gamma_l$。

(B0) $a_1=0$。取 $a:=0$。则 $\Gamma_l\equiv(\theta^{l-1}-1)f_l(z_2)\pmod p$，而当 $l\leqslant5$ 时 $f_l(z_2)$ 是单位；若 $\Gamma_l\equiv\Gamma_{l+1}\equiv0$，则 $\theta^{l-1}\equiv\theta^l\equiv1$，从而 $\theta\equiv1$，矛盾。

(B1) $1\leqslant a_1<\rho$。取 $a:=a_1$，并写 $\theta=1+p^a\tilde\theta$。则 $\Delta\equiv p^a\tilde\theta z_2$，且 $\theta^{l-1}-1\equiv(l-1)p^a\tilde\theta\pmod{p^{a+1}}$，于是由 (A.38) 以及 $\upsilon_l$ 与 $\upsilon_{l+1}$ 之间的关系，
$$\Gamma_lp^{-a}\equiv\tilde\theta\big((l-1)f_l(z_2)+(l+1)z_2f_{l+1}(z_2)\big)\equiv\tilde\theta\upsilon_l\hat y^{-e_l}\big((l-1)+(\kappa_u-l)\big)=\tilde\theta\upsilon_l\hat y^{-e_l}/u,$$
当 $l\leqslant5$ 时这是单位。

(B2) $\rho<a_1$（此时 $\rho\geqslant1$）。取 $a:=\rho$。则 $\Delta\equiv\mu\pmod{p^{\rho+1}}$，且 $\Gamma_lp^{-\rho}$ 同余于 $(l+1)f_{l+1}(z_2)\mu p^{-\rho}$，当 $l\leqslant4$ 时这是单位。

(B3) $a_1=\rho=:a\geqslant1$。取 $\tilde\mu:=\mu p^{-a}$，同样得到，对 $2\leqslant l\leqslant5$，
$$\Gamma_lp^{-a}\equiv\tilde\theta(l-1)f_l(z_2)+(l+1)f_{l+1}(z_2)(\tilde\theta z_2+\tilde\mu)\equiv\upsilon_l\hat y^{-e_l}\Big(\frac{\tilde\theta}{u}+(\kappa_u-l)\frac{\tilde\mu}{z_2}\Big).$$
对相邻的 $l$，括号相差单位 $\tilde\mu/z_2$，故它们不能同时模 $p$ 消失。

这就证明了该断言。（当 $b=b'$ 时，$\theta=1$，只出现 A 与 B2 两种情形；且由划分的选取，所有 $l\leqslant4$ 的 $\Gamma_lp^{-a}$ 都是单位；这正是引理 A.17 的情形。）

**沿直线的和。** 按引理 A.17 的证明定义 $A_n$、$d_c$、$M_c$、$d_n$、$j_n$ 以及 $R_0=A_n^2d_c$，并把 $T$ 按模 $R_0$ 的剩余类划分。由于 $\tilde b'$ 与 $\tilde b''$ 都与 $m$ 互素，界 (A.36) 与上述结果说明：$\Omega$ 在至多 $A_n^2/d_n$ 个类之外全为零；并且在某个类 $t=t_1+R_0n$ 上，非核心素数处的因子 $\Omega_p$ 之积不依赖于 $n$，且其模至多为 $d_nj_n$。对一个核心素数 $p$，有 $z_2=\zeta_0+\sigma n$，其中 $\sigma:=b'^{1-k}\tilde b''R_0p^{-\gamma_p}$ 是单位。再按 $n$ 模 $M_c$ 的类 $y$ 细分；它确定 $z_2$ 与 $z_1$ 模 $p$，从而确定 $\hat y,\hat y'$、情形以及该断言中的数 $a=:a_p$。由 (A.37) 与 (A.39)，对 $n\equiv y\pmod{M_c}$，核心素数处的 $\Omega_p$ 之积等于 $d_c$ 乘以一个模为 1 的数，再乘以（对元组 $(\xi_p)$、系数模为 1 的）乘积 $\prod_{p\ \mathrm{core}}e(\Psi_p(n)/p^{\epsilon_p})$ 的均值，或者对所有这些 $n$ 都为零；这里 $\epsilon_p=2s_p-\gamma_p\geqslant2$，而 $\Psi_p$ 是 $y+p\mathbb Z_p$ 上系数属于 $\mathbb Z_p$ 的幂级数，其 $l$ 次系数是 $\Gamma_l$ 的单位倍。由该断言，这些级数对 $\iota=1$ 与 $\iota=2$ 满足引理 A.21 的 (i) 与 (ii)，其中 $a_p\leqslant\rho_p\leqslant\epsilon_p-2$（回想对核心素数有 $\epsilon_p-\rho_p\geqslant j_p+2$）。模为 $r:=\prod p^{\epsilon_p}=A^2/R_0$，而该引理中的数 $r_*$ 满足
$$\frac{A^2}{R_0\varrho}\leqslant r_*\leqslant\frac{A^2}{R_0},\qquad \varrho:=\prod_{p\ \mathrm{core}}p^{\rho_p}\leqslant|r|\leqslant H.$$
所讨论的整数 $n$ 构成少于 $2L/(\tilde bR_0)+1$ 个连续整数。置 $N:=4L/(\tilde bR_0)$，使 $A^2/R_0=X\tilde bN$，并假设
$$N\geqslant N_\iota(\tilde b). \tag{A.41}$$
则 $N\geqslant2$；$N\leqslant X\tilde bN/\varrho\leqslant r_*$，因为 $\varrho\leqslant H\leqslant X$；若 $\iota=1$，则 $m^3\leqslant N$；若 $\iota=2$，则 $m^7\leqslant N_2(\tilde b)\leqslant N$，因为 $X\geqslant m^{14}$，且 $m^7r_*\leqslant m^7X\tilde bN\leqslant N^4$。于是引理 A.21(b) 或 (c) 适用于此范围内任一连续整数集合，而由 $\log(3r)\leqslant3\log(3X)$ 它给出
$$|T|\leqslant c_32^J\log^{1/2}(3X)X^{\omega/2}\cdot\begin{cases}N^{2/3}(X\tilde b)^{1/6}+N^{8/9}m^{1/6}(\varrho/(X\tilde b))^{1/9}&(\iota=1),\\ N^{11/14}(X\tilde b)^{1/14}+N^{41/42}m^{1/4}(\varrho/(X\tilde b))^{1/21}&(\iota=2).\end{cases}$$
由分部求和（如引理 A.17 的证明中那样），并由于 $X^2R_0/A^2=X/(\tilde bN)$，我们从 (A.35) 得到
$$|K_r(g)|\leqslant5\pi^4\frac{X^2}{A^2}\cdot\frac{A_n^2}{d_n}\cdot d_nj_n\cdot M_cd_c\cdot\max|T|=5\pi^4\frac{X}{\tilde bN}j_nM_c\max|T|.$$
代入 $N^{-1}=\tilde bR_0/(4L)$，我们发现在 (A.41) 之下
$$|K_r(g)|\leqslant c_4^J\log(3X)X^{1+\omega/2}M_cj_n\Big(X^{\varkappa}L^{-(\iota+1)\varkappa}R_0^{(\iota+1)\varkappa}\tilde b^{-1+(\iota+2)\varkappa}+s'\Big), \tag{A.42}$$
其中对 $\iota=1$ 有 $s':=m^{1/6}(R_0\varrho)^{1/9}/((XL)^{1/9}\tilde b)$，对 $\iota=2$ 有 $s':=m^{1/4}R_0^{1/42}\varrho^{1/21}/(X^{1/21}L^{1/42}\tilde b)$（这里用到 $\tilde b^{-43/42}\leqslant\tilde b^{-1}$）。在没有假设 (A.41) 时，界 (A.35) 与 (A.36) 给出，取 $d:=\prod_p p^{\min\{\gamma_p,s_p\}}\leqslant(g,A)j$，
$$|K_r(g)|\leqslant\frac{\pi^4X^2}{A^2}\Big(\frac{2L}{\tilde bd}+2\Big)dj\leqslant c_5\Big(\frac{Xj}{\tilde b}+\frac{X^2(g,A)j^2}{A^2}\Big). \tag{A.43}$$

**对 $g$ 与 $r$ 求和。** 置 $G:=(g,A)(r,q_D)$。如引理 A.17 的证明中那样，有 $R_0\leqslant j^2G^2$、$M_c\leqslant\operatorname{rad}(q_D)$、$j_n\leqslant j$；故当 $G\leqslant G_0:=(4L/(\tilde bj^2N_\iota(\tilde b)))^{1/2}$ 时 (A.41) 成立。设 $\varrho_+(r)$ 为 $r$ 的、由 $q_D$ 的素因子组成的最大除子；则 $(r,q_D)\leqslant\varrho_+(r)$ 且 $\varrho\leqslant\varrho_+(r)$，并且对 $0<\theta\leqslant\frac32$，$\varrho_+(r)^\theta$ 在 $0<|r|\leqslant H$ 上的和至多 $2H\prod_{p\mid q_D}(1-p^{\theta-1})^{-1}\leqslant2H\,2^J$，而 $(g,A)^\theta$ 在 $0<|g|<Z$ 上的和至多 $2Zd(A)$。在 (A.42) 中，$r$ 与 $g$ 通过因子 $G^{2(\iota+1)\varkappa}$ 以及 $G^{2/9}\varrho^{1/9}$ 或 $G^{1/21}\varrho^{1/21}$ 进入，它们的指数加起来至多 $\frac23$。对 $G>G_0$ 的那些对（至多 $4ZHd(A)d(q_D)/G_0$ 个），我们用 (A.43)。由 $\mathcal N(r)\leqslant\frac{\pi^2}{4Z}\sum_g|K_r(g)|$ 推出：$g\ne0$ 的项至多贡献
$$c_6^JX^{\varepsilon}H\Big(X^{1+\omega/2}\operatorname{rad}(q_D)\big(X^{\varkappa}L^{-(\iota+1)\varkappa}j^{1+2(\iota+1)\varkappa}\tilde b^{-1+(\iota+2)\varkappa}+s_\iota(\tilde b)\big)+\frac{Xj}{\tilde bG_0}+\frac{X^2j^2}{A^2}\Big),$$
且 $Xj/(\tilde bG_0)=\frac12Xj^2N_\iota(\tilde b)^{1/2}(L\tilde b)^{-1/2}$。这是 $2c_6^JX^{\varepsilon}(q_DX/Y^D)\mathcal E_\iota(\tilde b)$。 $\square$

**引理 A.23（带相消的素数乘子）。** 设 $3\leqslant D\leqslant k-2$，$B\geqslant2$ 且 $Y:=\lfloor X/(2AB)\rfloor$，$j$ 与 $L$ 同引理 A.17，并假设 $(2D+2)AB\leqslant X$、$B\leqslant q_D\leqslant X/B$、$m^{14}\leqslant X$，且 $m$ 的每个素因子都落在 $(3k,X^{\omega}]$ 中，其中 $0<\omega\leqslant1$。设 $\mathcal P$ 为 $[B,2B)$ 中不整除 $m$ 的素数之集，并假设 $\#\mathcal P\geqslant B/(4\log2B)$。设 $\iota\in\{1,2\}$ 且 $\varkappa:=\varkappa_\iota$。则对每个 $\varepsilon>0$，
$$\mathcal S\ll X^{1+\varepsilon}\Big(\frac{1}{BX}+\frac{q_D-1}{Y^{D-1}q_D^3}+\frac{1}{B}\Big(\frac{1}{q_D-1}+\frac{q_D-1}{Y^{D-1}Xq_D^2}+\frac{1}{Y^{D-1}q_D}\Big)+\frac{1}{Y^{2D-1}}+\frac{q_D}{Y^DX}\mathcal E_\iota(B)\Big)^{\frac{1}{D(D+1)}},$$
其中 $\mathcal E_\iota$ 如 (A.31)。隐含常数至多 $c(k,\varepsilon)^J$。

前五项是引理 A.12 中的那些项，但没有作假设 $4q_D<Y^D$。项 $Y^{1-2D}$ 是满足大小分别为 $Y^{-D}$ 与 $Y^{1-D}$ 的两个条件的对的占比。在最后一项中，因子 $q_D/(Y^DX)$ 乘以 $X/B$ 会是平凡界，而 $\mathcal E_\iota(B)$ 的第一个成员节省了因子 $(XB)^{\varkappa}(L/B)^{-(\iota+1)\varkappa}$，这正是形如引理 A.16 的估计对长度为 $L/B$、模的大小为 $A^2$ 的和所能给出的。数 $s_\iota$ 来自退化类；除因子 $m$ 与 $j$ 外，项 $s_1$ 小于第一个成员，而当 $L\leqslant X^{5/8}$ 时 $s_2$ 更小。

*证明.* 如引理 A.12 的证明中那样，我们有
$$\mathcal S\ll X^{1+\varepsilon}\max_V\big(\mathcal M/(X\#\mathcal P)^2\big)^{1/(D(D+1))},\qquad \mathcal M=\sum_{b,b'\in\mathcal P}\mathcal M(b,b'),$$
其中 $\mathcal M(b,b')$ 是满足对 $i=D$ 与 $i=D-1$ 有 $\|\alpha_i(n,b)-\alpha_i(n',b')\|\leqslant2Y^{-i}$ 的对 $(n,n')\in V^2$ 的个数。对这样的对，令 $r$ 为 $b_1(b^Dn^u-b'^Dn'^u)$ 模 $q_D$ 的绝对值最小的剩余；则 $|r|\leqslant H=2q_DY^{-D}$。

*$r=0$ 的对。* 它们满足 (A.5) 与 (A.6)。对 $b=b'$，它们是满足 $q_D\mid n-n'$ 的对，而引理 A.8 证明的第一部分表明（如引理 A.17 的证明中那样）这样的对至多有 $3X+c_7^JX^2\mathcal B$ 个，把 $2Y^{1-D}$ 换成 $4Y^{1-D}$ 也一样；这里 $\mathcal B$ 是该引理内层括号中三项之和。对任意的 $b,b'$，把引理 A.12 证明中的盒子论证应用于取定 $\alpha_D$ 值的点以及 $\alpha_{D-1}$ 的弧，即知 $r=0$ 的对的个数至多 $9c_7^JX^2(1/X+\mathcal B)$。该证明中“不同乘子”部分只用 (A.5)、(A.6) 与 $B\leqslant q_D\leqslant X/B$。因此恰如那里，$r=0$ 的对对 $\mathcal M/(X\#\mathcal P)^2$ 的贡献至多为 $c_8^JX^{2\varepsilon}$ 乘以该引理前五项之和。

*$r\ne0$ 的对。* 由引理 A.22，它们的个数至多
$$c_1^JX^{\varepsilon}\Big((\#\mathcal P)^2\Big(\frac{X^2}{Y^{2D-1}}+\frac{q_DX}{Y^D}\mathcal E_\iota(B)\Big)+\#\mathcal P\frac{q_DX}{Y^D}\mathcal E_\iota(1)\Big),$$
且 $\mathcal E_\iota(1)/\#\mathcal P\leqslant4\log(2B)\,\mathcal E_\iota(B)$，因为 $\mathcal E_\iota(1)/B$ 的每个成员都至多是对应于 $\mathcal E_\iota(B)$ 的成员。引理得证。 $\square$

**推论 A.24.** 设 $3\leqslant D\leqslant k-2$ 且 $\iota\in\{1,2\}$，置 $\varkappa:=\varkappa_\iota$，设 $0<\omega\leqslant1$，并假设 $m$ 的每个素因子都落在 $(3k,X^{\omega}]$ 中，$(D+3)\vartheta\leqslant\frac14$ 且 $U\geqslant\frac12(D+1)(1+(D-1)\vartheta)$。置 $U_1:=U/(D+1)$，设 $\varepsilon>0$ 且 $\varepsilon\leqslant\beta\leqslant1-U_1-\vartheta-\varepsilon$，并假设 $J\leqslant X^{\varepsilon/2}$。设 $G_1$ 与 $G_3$ 如推论 A.13，并置
$$E_5':=D+1-U+\varkappa\big((\iota+1)(2U_1-1)-1\big)-\big(D-1+(\iota+2)\varkappa\big)\beta-\big(D+1+2(\iota+1)\varkappa D\big)\vartheta,$$
$$E_6':=(2D-1)(1-U_1-\vartheta-\beta),$$
$$E_7:=\begin{cases}D+1-U+\frac29U_1-(D-1)\beta-\big(\frac{11}9D+\frac76\big)\vartheta&(\iota=1),\\ D+1-U+\frac1{42}(2U_1+1)-(D-1)\beta-\big(\frac{22}{21}D+\frac54\big)\vartheta&(\iota=2),\end{cases}$$
$$E_8:=\begin{cases}D+1-U+U_1-\frac12-\big(D-\frac12\big)\beta-\big(2D+\frac23\big)\vartheta&(\iota=1),\\ D+1-U+U_1-\frac32-\big(D-\frac13\big)\beta-\big(2D+\frac67\big)\vartheta&(\iota=2),\end{cases}$$
$$E_9:=D-U+2U_1-D\beta-2D\vartheta.$$
则 $\mathcal S\ll X^{1+2\varepsilon+\omega-\varrho}$，其中 $\varrho:=\min\{1+\beta,G_1,G_3,E_5',E_6',E_7,E_8,E_9\}/(D(D+1))$，而隐含常数至多 $c(k,\varepsilon)^J$。

*证明.* 置 $B:=X^{\beta}$，并令 $G_2:=2U_1+\beta-(D-1)\vartheta$ 如推论 A.13。由于 $2U_1\geqslant1+(D-1)\vartheta$，有 $G_2\geqslant1+\beta$ 以及 $U_1-D\vartheta\geqslant1-U_1-\vartheta\geqslant\beta+\varepsilon$。如推论 A.13 的证明中那样，对 $X\geqslant X_0(k,\varepsilon)$，引理 A.23 的假设成立：有 $(2D+2)AB\leqslant(2D+2)X^{U_1+\vartheta+\beta}\leqslant X$ 与 $B\leqslant X^{U_1-D\vartheta}\leqslant q_D\leqslant X^{U_1}\leqslant X/B$，同时 $m^{14}\leqslant X$（因为 $\vartheta\leqslant\frac1{24}$），且 $\#\mathcal P\geqslant B/(4\log2B)$。我们有 $Y\geqslant X/(3AB)\geqslant\frac13X^{1-U_1-\vartheta-\beta}$、$L\geqslant\frac14X^{2U_1-1}$、$A\geqslant X^{U_1}$ 与 $j\leqslant m^D$，并且如推论 A.18 的证明中那样，
$$\frac{q_D}{Y^DX}\leqslant\frac{3^D}{j}X^{U-D-1+D\beta}\prod_{p\mid m}p^{j_p}.$$
引理 A.23 的前六项 $\ll X^{-E}$，其中 $E$ 依次取 $1+\beta$、$G_1$、$G_2\geqslant1+\beta$、$G_3$、$G_1+\beta+D\vartheta\geqslant G_1$ 与 $E_6'$。在最后一个显示式与 $\mathcal E_\iota(B)$ 中含 $\operatorname{rad}(q_D)j^{1+\theta}$ 的成员之积中，素数 $p$ 以指数 $j_p+\theta\min\{j_p,s_p\}$ 出现，若 $s_p>j_p$ 再增加 1，故由 (A.19) 之后的评注，至多出现 $D+1+\theta D$ 次；在与 $j^2$ 的乘积中它至多出现 $2D$ 次。数指数可知四个成员分别给出 $\ll X^{-E+\omega/2}$，其中 $E$ 依次为 $E_5'$、$E_7$、$E_8$ 与 $E_9$。 $\square$

当 $\vartheta=0$ 时，条件 $E_5'\geqslant1+\beta$ 读作
$$\big(D+(\iota+2)\varkappa_\iota\big)\beta\leqslant D-U+\eta_{D,\iota}(U), \tag{A.44}$$
其中 $\eta_{D,\iota}$ 取自 (A.29)，它取代了推论 A.13 的条件 $D\beta\leqslant D-U$；而 $E_6'\geqslant1+\beta$ 读作 $2D\beta\leqslant(2D-1)(1-U_1)-1$。于是乘子现在对 $U\geqslant D$ 也给出大于 $1/(D(D+1))$ 的节省，本质上直到 $U-D=\eta_{D,\iota}(U)$ 为止；$\vartheta=0$ 时的节省在 §A.3 中 (A.45) 之后描述。

#### A.3 节省函数、舍入与链（The saving function, rounding, and chains）

在引理 4.5 中，§4 的每个估计被指定给 $U$ 的一个固定范围，而模的舍入造成的损失由公因子 $1-\eta_k(\theta)$ 控制。这很方便但有浪费。例如，引理 A.14 在引理 4.3(ii) 节省 $\varrho-\frac12\vartheta$ 的 $U$ 范围内节省指数 $\varrho=(j+2-U)/(2^{j+2}-2)$，而引理 4.5 用的是 $\varrho-\kappa(\theta)\vartheta\varrho$；定义 2.2 的条件只是为了使每个估计在其被指定的整个范围内适用。现在我们让这些估计相互竞争。

**定义 A.25.** 设 $k\geqslant5$。对 $U>1$ 与 $\vartheta\geqslant0$，用 $\varsigma^\star(U,\vartheta)$ 表示下列数中的最大者，一个数只有在与其一并陈述的条件成立时才被计入：

(a) $0$ 与 $1-\frac12U$；

(b) $s_j(U,\vartheta)$，其中 $s_j$ 如 (A.9)，对满足 $1\leqslant j\leqslant k-2$ 的整数 $j$；

(c) $\min\{1,E_1,E_2,E_3,E_4\}/(D(D+1))$，其中 $E_1,\ldots,E_4$ 如推论 A.10，对满足 $3\leqslant D\leqslant k-1$ 且 $U/(D+1)+\vartheta<1$ 的整数 $D$；

(d) 对每个关于 $k$ 可容许的字 $w\in W$，在 $\vartheta\leqslant\vartheta_w$ 与 $U\geqslant1+c_w\vartheta$ 之下（$c_w$ 与 $\vartheta_w$ 如 (A.14)）：数 $1-\lambda_w-\kappa_w(U-1)-\frac12\vartheta$，并且当 $\kappa_w(k-E_w+1)\geqslant1$ 时还有数
$$1-\lambda_w-\kappa_w(U-1)-\frac{(k\vartheta-U)^+}{2(k-E_w+1)},$$
其中 $x^+:=\max\{x,0\}$；

(e) 对满足 $3\leqslant D\leqslant k-1$ 且 $\beta_D^*\geqslant0$ 的整数 $D$（$\beta_D^*$ 如推论 A.13）：数
$$\max_{0\leqslant\beta\leqslant\beta_D^*}\frac{\min\{1+\beta,G_1,G_2,G_3,E_3,E_4\}}{D(D+1)},$$
其中 $G_1,G_2,G_3$ 如推论 A.13（它们依赖于 $\beta$），$E_3,E_4$ 如推论 A.10；

(f) 对满足 $3\leqslant D\leqslant k-2$ 的整数 $D$ 与 $\iota\in\{1,2\}$，在 $U\geqslant D-\frac12$、$U/(D+1)+\vartheta<1$ 且 $(D+3)\vartheta\leqslant\frac14$ 之下：数
$$\frac{\min\{1,E_1,E_2,E_5,E_6\}}{D(D+1)},$$
其中 $E_1,E_2$ 如推论 A.10，$E_5,E_6$ 如推论 A.18（其中数 $E_5$ 依赖于 $\iota$）；

(g) 对满足 $3\leqslant D\leqslant k-2$ 的整数 $D$ 与 $\iota\in\{1,2\}$，在 $(D+3)\vartheta\leqslant\frac14$、$U/(D+1)+\vartheta\leqslant1$ 且 $2U\geqslant(D+1)(1+(D-1)\vartheta)$ 之下：数
$$\max_{0\leqslant\beta\leqslant1-U/(D+1)-\vartheta}\frac{\min\{1+\beta,G_1,G_3,E_5',E_6',E_7,E_8,E_9\}}{D(D+1)},$$
其中 $G_1,G_3$ 如推论 A.13，$E_5',\ldots,E_9$ 如推论 A.24（它们依赖于 $\beta$，而 $E_5',E_7$ 与 $E_8$ 依赖于 $\iota$）。

此外置
$$\sigma_k(\theta):=\inf\{\varsigma^\star(U,\theta/k):1<U\leqslant\theta\}\quad(1<\theta\leqslant\tfrac12k),\qquad\sigma_k(1):=\tfrac12,$$
$$\theta_k(t):=\sup\{\theta\in[1,\tfrac12k]:\sigma_k(\theta)\geqslant t\}\quad(0<t\leqslant\tfrac12).$$
$\theta_k$ 定义中的集合包含 1。下文引理 A.27 表明 $\sigma_k$ 非增且左连续，故上确界可达且 $\theta_k$ 非增。数 $\sigma_k(\theta)$ 是对所有模 $q$（当 $m\leqslant X^{\theta/k}$ 且 $m$ 的素因子是 $X$ 的小幂时）在和 $S$ 中所保证的节省，所有损失都计入（引理 A.27(i)）；它取代 $(1-\eta_k(\theta))\sigma(\theta)$，而 $\theta_k(t)$ 是保证节省 $t$ 的最大步长。

为看出常数 $C_0^\star$ 如何产生，令 $\vartheta=0$。对 $U\geqslant1$ 置
$$\varsigma^\star(U):=\begin{cases}1-\frac12U,&1\leqslant U\leqslant\frac{11}{10},\\ 1-\lambda_w-\kappa_w(U-1),& U \text{ 落在表 6 中 } w \text{ 的区间内},\\ (6-U)/36,&\frac{264}{95}\leqslant U\leqslant3,\\ \max\{\varsigma_D^Q(U),\varsigma_D^M(U)\},&U\geqslant3,\end{cases} \tag{A.45}$$
只是当 $U\geqslant\frac{264}{95}$ 时，该值被替换为它与下文定义的数 $\omega_{D'}^\sharp(U)$ 中的最大者，其中 $D'\geqslant3$ 为满足 $U-1<D'\leqslant U+1$ 的整数；最后一行中 $D\geqslant3$ 是满足 $D\leqslant U\leqslant D+1$ 的整数，而我们置
$$\varsigma_D^Q(U):=\frac{\min\{1,D+1-U+\eta_D(U)\}}{D(D+1)},\qquad \varsigma_D^M(U):=\frac{2D+2-U}{(D+1)^2(D+2)},$$
且 $\eta_D(U):=\max\{\eta_{D,1}(U),\eta_{D,2}(U)\}$，其中 $\eta_{D,\iota}$ 如 (A.29)。此外，对 $D\geqslant3$ 与 $\iota\in\{1,2\}$，置 $U_1:=U/(D+1)$，令 $\beta_{D,\iota}^\sharp(U)$ 为下列六个数中的最小者
$$\frac{(D-2)(1-U_1)}{D},\quad\frac{(2D-1)(1-U_1)-1}{2D},\quad\frac{D-U+\eta_{D,\iota}(U)}{D+(\iota+2)\varkappa_\iota}, \tag{A.46}$$
$$\frac{D-U+e_\iota(U)}{D},\quad\frac{D-c_\iota-U+U_1}{D+c_\iota},\quad\frac{D-1-U+2U_1}{D+1},$$
其中 $e_1(U):=\frac29U_1$，$e_2(U):=\frac1{42}(2U_1+1)$，$c_1:=\frac12$，$c_2:=\frac23$；令 $\beta_D^\sharp:=\max\{\beta_{D,1}^\sharp,\beta_{D,2}^\sharp\}$，并置：当 $\frac12(D+1)\leqslant U\leqslant D+1$ 且 $\beta_D^\sharp(U)\geqslant0$ 时 $\omega_D^\sharp(U):=(1+\beta_D^\sharp(U))/(D(D+1))$，否则 $\omega_D^\sharp(U):=0$。

表 6 的区间覆盖 $[\frac{11}{10},\frac{264}{95}]$，相邻区间有公共端点，在端点处两个线性函数一致；在 $\frac{11}{10}$ 与 $\frac{264}{95}$ 处的两种描述也一致。在整数 $D\geqslant3$ 处，(A.45) 中适用的那些描述（在计入数 $\omega_{D'}^\sharp$ 之前）给出值 $1/(D(D+1))$。确实有 $\eta_D(D)\geqslant0$，因为 $\eta_{D,1}(D)=\frac{D-3}{6(D+1)}$ 且 $\eta_{3,2}(3)=\frac1{28}$，故 $\varsigma_D^Q(D)=1/(D(D+1))>\varsigma_D^M(D)$；而对 $D\geqslant4$ 有 $\varsigma_{D-1}^M(D)=1/(D(D+1))$ 以及
$$\varsigma_{D-1}^Q(D)=\frac{\eta_{D-1}(D)}{(D-1)D}=\frac{1}{6(D-1)D}\leqslant\frac{1}{D(D+1)}.$$
在上述区间上，表达式 $(6-U)/36$ 正是 (A.8) 中的函数 $\omega_3$。此外，当 $U\geqslant\frac23(D+2)$ 时 $\varsigma_D^M$ 与 $\omega_{D+1}$ 一致，即当 $D\geqslant4$ 时在整个 $[D,D+1]$ 上一致。数 $\varsigma_D^Q(U)$ 是推论 A.18 在 $\iota$ 的两种选择中取较优者时的节省（见该推论之后的评注）；它一直为常数，直到 $U-D=\eta_D(U)$ 之处。类似地，数 $\omega_D^\sharp(U)$ 是推论 A.24 在 $\vartheta=0$ 时取 $\iota$ 的较优选择与 $\beta$ 的最佳选择所得的节省，只要该节省至少为 $1/(D(D+1))$：当 $\vartheta=0$ 时，对定义 A.25 的 (g) 中的项 $X=G_1,E_6',E_5',E_7,E_8,E_9$，条件 $X\geqslant1+\beta$ 就是说 $\beta$ 不超过 (A.46) 中相应的数（见引理 A.26 的证明）。这六个数随 $U$ 增大而减小，而 $\beta_D^\sharp(U)>\beta_D(U)$ 在一个以 $D$ 为内点的区间上成立；引理 A.23 的乘子正是在这里改进了引理 A.12 的乘子。例如，由 $\iota=2$ 的第三个数，当 $\frac{48}{17}\leqslant U\leqslant\frac{76}{25}$ 时 $\omega_3^\sharp(U)=(168-25U)/1104$，当 $\frac{40}{11}\leqslant U\leqslant\frac{65}{16}$ 时 $\omega_4^\sharp(U)=(35-4U)/375$；在这些区间上 $\varsigma^\star=\omega_3^\sharp$ 与 $\varsigma^\star=\omega_4^\sharp$。对 $D\geqslant6$，$\iota=1$ 的第三个数在 $U=D$ 附近是最小者，故 $\beta_D^\sharp(D)=(D-3)/(3(D+1)(2D+1))$，而 $\beta_D^\sharp$ 在点 $(D+1)(6D-3)/(6D+2)$ 处消失，该点满足 $U-D=\eta_{D,1}(U)$；于是 $\varsigma^\star$ 直到该点都超过 $1/(D(D+1))$，而该点介于 $D$ 与 $D+\frac16$ 之间。

**引理 A.26.** 设 $k\geqslant5$。

(i) (A.45) 中的函数 $\varsigma^\star$ 连续且非增。

(ii) 对 $U>1$ 有 $\varsigma^\star(U,0)\leqslant\varsigma^\star(U)$，且当 $U\leqslant k-2$ 时取等号。

(iii) 当 $\vartheta=0$ 时，引理 4.4 以及引理 4.3(ii)（$j\geqslant4$）所节省的指数不超过 $\varsigma^\star(U)$。因此 $\varsigma\leqslant\varsigma^\star$。

*证明.* 部分 (i) 由 (A.45)、表 6 与刚才的评注得出，适用于由 (A.45) 去掉数 $\omega_{D'}^\sharp$ 所定义的函数 $\varsigma_\circ^\star$；在 (A.45) 的最后一行中，函数 $D+1-U+\eta_{D,\iota}(U)$ 的斜率均为 $-1+2(\iota+1)\varkappa_\iota/(D+1)<0$。函数 $\omega_D^\sharp$ 非增且连续，除了在 $\beta_D^\sharp$ 消失的点处

或在 $U=\frac12(D+1)$ 处，此时它降到 0。在满足 $U\geqslant D$ 且 $\beta_D^\sharp(U)=0$ 的点处，由 (A.46) 中的第三个数，对某个 $\iota$ 有 $D+1-U+\eta_{D,\iota}(U)\geqslant1$，故 $\varsigma_\circ^\star(U)=1/(D(D+1))=\omega_D^\sharp(U)$；而对 $D\geqslant3$，当 $\frac12(D+1)\leqslant U\leqslant D$ 时 $\beta_D^\sharp(U)>0$，而当 $U\geqslant D+1$ 时第二个数为负。此外，由 (A.46) 中的第三个数（因为 $\eta_{D+1,\iota}\leqslant\frac16$ 于 $[D,D+2]$ 上），有
$$\omega_{D+1}^\sharp(D)\leqslant\frac{1+7/(6(D+1))}{(D+1)(D+2)}<\frac{1}{D(D+1)}.$$
由于对 $U-1<D'\leqslant U+1$，区间 $[\frac12(D'+1),D'+1]$ 包含 $[D'-1,D'+1]$，由此可知 $\varsigma^\star$ 连续且非增，并且对每个整数 $D\geqslant3$ 有 $\varsigma^\star(D)=\omega_D^\sharp(D)$。我们先对 $\vartheta=0$ 考虑定义 A.25 中的 (a)、(b) 与 (c) 三类数。对整数 $D'\geqslant3$ 与 $1<U<D'+1$，置
$$c_{D'}(U):=\frac{1}{D'(D'+1)}\min\Big\{1,\frac{2U}{D'+1},D'+1-U\Big\}.$$
由推论 A.10 之后的评注，这正是定义 A.25 的 (c) 中对应于 $\vartheta=0$ 与次数 $D'$ 的数；当 $U\geqslant D'+1$ 时该数不被计入。设 $D\geqslant3$ 且 $D\leqslant U\leqslant D+1$。则当 $U<D+1$ 时 $c_D(U)=(D+1-U)/(D(D+1))$，而 $c_{D+1}(U)=1/((D+1)(D+2))$，且对 $D'\geqslant D+2$ 有 $c_{D'}(U)\leqslant1/((D+2)(D+3))$。对 $1<U\leqslant3$ 有 $c_3(U)=\min\{1,\frac12U\}/12$，且对 $D'\geqslant4$ 有 $c_{D'}(U)\leqslant\frac1{20}$。对 $\vartheta=0$ 与 $U>1$，$s_j$ 定义中最小值的第一项至少为 $2^{-j-1}$，故 (b) 中属于 $j$ 的数为 $\min\{\varrho_j,2^{-j-1}\}$，其中 $\varrho_j:=(j+2-U)/(2^{j+2}-2)$（只要它为正）；当 $U\geqslant j+2^{-j}$ 时它等于 $\varrho_j$，而当 $U<j+2^{-j}$ 时取 $\varrho_j$ 在 $j+2^{-j}$ 处的值 $2^{-j-1}$。对 $j\leqslant3$ 与 $U\geqslant j+2^{-j}$，这些数依次为：$U\geqslant\frac32$ 时的 $\frac16(3-U)$，然后 $U\geqslant\frac94$ 时的 $\frac1{14}(4-U)$，再是 $U\geqslant\frac{25}8$ 时的 $\frac1{30}(5-U)$（只要它们为正）。在 $[1,\frac{17}6]$ 上，这些数与 (a) 中数 $1-\frac12U$ 的最大者是 $\varsigma(U)$，它在那里至少为 $\varsigma(\frac{17}6)=\frac1{12}$。比较表明，迄今列出的那些数的最大者是数 $\varsigma_\circ(U)$，它等于：$\varsigma(U)$ 于 $1\leqslant U\leqslant\frac{17}6$；$\frac1{12}$ 于 $\frac{17}6\leqslant U\leqslant3$；$\frac1{12}(4-U)$ 于 $3\leqslant U\leqslant\frac{10}3$；$\frac1{30}(5-U)$ 于 $\frac{10}3\leqslant U\leqslant\frac72$；最后是 $\max\{(D+1-U)/(D(D+1)),1/((D+1)(D+2))\}$（其中 $D\geqslant3$、$D\leqslant U\leqslant D+1$）于 $U\geqslant\frac72$；点 $\frac{17}6$、$\frac{10}3$ 与 $\frac72$ 分别是 $\frac1{14}(4-U)=\frac1{12}$、$\frac1{12}(4-U)=\frac1{30}(5-U)$ 以及 $\frac1{30}(5-U)=\frac1{20}$ 之处；而对 $U\geqslant4$ 有 $\frac1{30}(5-U)\leqslant\frac1{20}(5-U)=c_4(U)$。对 $j\geqslant4$ 与 $U\geqslant j+2^{-j}$，数 $\varrho_j$ 至多为 $\varsigma_\circ(U)$，这将在下文 (iii) 的证明中说明。最后，对每个 $j$ 与 $U<j+2^{-j}$，由上所述数 $2^{-j-1}$ 至多为 $\varsigma_\circ(j+2^{-j})$，从而至多为 $\varsigma_\circ(U)$，因为 $\varsigma_\circ$ 非增。于是 (a)、(b)、(c) 中诸数的最大者至多为 $\varsigma_\circ(U)$，而当定义 A.25 中次数 $D'=D$ 与 $D'=D+1$ 以及 $j\leqslant3$ 的 (b) 中诸数被计入时（即当 $D+1\leqslant k-1$ 时，注意 $k\geqslant5$）它等于 $\varsigma_\circ(U)$；对 $U\leqslant k-1$ 这可做到。对 $\vartheta=0$，(d) 中两个数都是 $1-\lambda_w-\kappa_w(U-1)$，因为 $(k\vartheta-U)^+=0$，而附于它们的条件成立。

其次看 $\vartheta=0$ 时 (e) 中的数。设 $D'\geqslant3$，$U_1:=U/(D'+1)$。属于 $D'$ 的数只有在 $U\leqslant D'$ 时才被计入，因为对 $\vartheta=0$ 有 $\beta_{D'}^*=\min\{(D'-U)/D',U_1\}$。若 $\frac12(D'+1)\leqslant U\leqslant D'$，它等于 $\omega_{D'}(U)$：由推论 A.13 之后的评注，因为 $E_4=D'+1-U\geqslant1+(D'-U)/D'$ 且
$$E_3-1-\frac{D'-U}{D'}=\frac{D'^2-3D'+(D'-U)(2D'^2-3D'-1)}{D'(D'+1)}\geqslant0,$$
故 $E_3$ 与 $E_4$ 都至少为 $1+\beta_{D'}(U)$。若 $1<U<\frac12(D'+1)$，则 $G_2=2U_1+\beta<1+\beta$，而由 $\beta\leqslant(D'-U)/D'$ 知该数至多
$$\omega_{D'}^\flat(U):=\frac{2U_1+(D'-U)/D'}{D'(D'+1)}.$$
两种情形下它都至多 $(2D'-U)/(D'^2(D'+1))$，因为 $\beta_{D'}(U)\leqslant(D'-U)/D'$ 且 $2U_1<1$。现在设 $U\geqslant4$，并设 $D\geqslant4$ 是满足 $D\leqslant U\leqslant D+1$ 的整数。对 $D'=D+1$，该数为 $\omega_{D+1}(U)=(2D+2-U)/((D+1)^2(D+2))$，因为 $U\geqslant\frac23(D+2)$，故 (A.8) 中的最小值取其第一项。对 $D'=D+j$（$j\geqslant2$），它至多 $(2D'-D)/(D'^2(D'+1))\leqslant1/((D+1)(D+2))$：关于 $j$ 的函数 $(D+j)^2(D+j+1)-(D+2j)(D+1)(D+2)$ 在 $j=2$ 时等于 $2D+4$，并随 $j$ 增大。对 $D'\leqslant D$，它只在 $D'=U=D$ 时被计入，而此时它至多 $1/(D(D+1))=\varsigma^\star(D)$，因为 $\beta_D^*=0$。于是对 $U\geqslant4$，(c) 与 (e) 中诸数的最大者为 $\max\{c_D(U),\omega_{D+1}(U)\}$，且当次数 $D$ 与 $D+1$ 都被计入时取到。对 $U<4$ 与 $D'\geqslant12$，该数至多 $2/(D'(D'+1))<\frac1{20}\leqslant\varsigma^\star(U)$。

再看 $\vartheta=0$ 时 (f) 中的数。设 $D'\geqslant3$，$\iota\in\{1,2\}$。属于 $D'$ 与 $\iota$ 的数只有在 $D'-\frac12\leqslant U<D'+1$ 时才被计入。若 $U\leqslant D'$，它至多 $1/(D'(D'+1))=c_{D'}(U)$。设 $D'\leqslant U<D'+1$。则 $E_5=D'+1-U+\eta_{D',\iota}(U)$，且由推论 A.18 之后的评注，当 $U\leqslant D'+\frac12$ 时该数等于 $\min\{1,E_5\}/(D'(D'+1))$。若 $U\geqslant D'+\frac12$，它至多 $E_5/(D'(D'+1))$，而后者不超过 $\omega_{D'+1}(U)=(2D'+2-U)/((D'+1)^2(D'+2))$（注意 $U\geqslant\frac23(D'+2)$）：两边关于 $U$ 都是线性的；在 $U=D'+1$ 处该不等式读作 $\iota\varkappa_\iota(D'+2)\leqslant D'$，而在 $U=D'+\frac12$ 处读作
$$\frac{2D'+1}{3D'}\leqslant\frac{2D'+3}{2(D'+2)}\ (\iota=1),\qquad\frac{3(3D'+2)}{14D'}\leqslant\frac{2D'+3}{2(D'+2)}\ (\iota=2),$$
即不等式 $2D'^2-D'-4\geqslant0$ 与 $10D'^2-6D'-24\geqslant0$。再设 $U\geqslant4$，$D\leqslant U\leqslant D+1$，其中整数 $D\geqslant4$。(f) 中的数此时只对 $D'=D$ 被计入，而当 $U\geqslant D+\frac12$ 时也对 $D'=D+1$ 被计入。$D'=D+1$ 的那些数不超过 $1/((D+1)(D+2))$，而后者至多 $\omega_{D+1}(U)$。由于 $c_D(U)\leqslant\varsigma_D^Q(U)$，可知对 $U\geqslant4$，(c)、(e)、(f) 中诸数的最大者就是 (A.45) 最后一行中的数，并且当次数 $D$ 在 (f) 中被计入、次数 $D+1$ 在 (e) 中被计入（即 $D\leqslant k-2$）时取到。

再看 $\vartheta=0$ 时 (g) 中的数。设 $D'\geqslant3$，$\iota\in\{1,2\}$，置 $U_1:=U/(D'+1)$，并假设属于 $D'$ 与 $\iota$ 的数被计入，即 $\frac12(D'+1)\leqslant U\leqslant D'+1$。对 $\vartheta=0$ 有 $G_2\geqslant1+\beta$，而条件 $X\geqslant1+\beta$（对 $X=G_1,E_6',E_5',E_7,E_8,E_9$）说的是 $\beta$ 不超过 (A.46) 中相应的数（把其中的 $D$ 换成 $D'$）；条件 $G_3\geqslant1+\beta$ 说的是 $\beta\leqslant1-U_1$，这由 $E_6'\geqslant1+\beta$ 推出。除 $1+\beta$ 外的所有项都随 $\beta$ 增大而减小。因此当 $\beta_{D',\iota}^\sharp(U)\geqslant0$ 时该数等于 $(1+\beta_{D',\iota}^\sharp(U))/(D'(D'+1))$，最大值在 $\beta=\beta_{D',\iota}^\sharp(U)\leqslant1-U_1$ 处取到；否则它是 $\beta=0$ 时各项中的最小者，而后者更小

于 $1/(D'(D'+1))$。在第二种情形该数至多 $\varsigma^\star(U)$：若 $U\leqslant D'$，因为 $\varsigma^\star(U)\geqslant\varsigma^\star(D')\geqslant1/(D'(D'+1))$；若 $U>D'$，因为此时 (f) 中属于 $D'$ 与 $\iota$ 的数被计入且至少同样大，这是由于当 $\beta=0$ 时 $1\leqslant E_1$、$G_1=E_2$、$E_5'=E_5$、$E_6'=E_6$。在第一种情形该数至多 $\omega_{D'}^\sharp(U)$。设 $U\geqslant4$，并设 $D\geqslant4$ 是满足 $D\leqslant U\leqslant D+1$ 的整数。对 $D'\in\{D,D+1\}$，数 $\omega_{D'}^\sharp(U)$ 出现在 (A.45) 中。若 $D'\leqslant D-1$，第一种情形只在 $U=D'+1$ 时出现，而此时 (A.46) 中的第二个数为负。设 $D'=D+j$，$j\geqslant2$。由于 $\eta_{D',\iota}(U)\leqslant\eta_{D',\iota}(D'+1)\leqslant\frac16$，(A.46) 中的第三个数至多 $(D'-U+\frac16)/D'$，故
$$\omega_{D'}^\sharp(U)\leqslant f(U):=\frac{2D'-U+\frac16}{D'^2(D'+1)}.$$
在 $[D,D+1]$ 上，函数 $\varsigma^\star$ 至少是
$$g_1(U):=\frac{D+1-U}{D(D+1)}\qquad\text{与}\qquad g_2(U):=\omega_{D+1}(U)$$
中较大者，因为 $\eta_D(U)\geqslant0$。这两条直线交于点
$$U_c:=D+1-\frac{D(D+1)}{D^2+2D+2},$$
在该点两者都等于 $1/(D^2+2D+2)$。对 $j=2$，不等式 $f\leqslant\max\{g_1,g_2\}$ 在 $U=D$、$U=U_c$ 与 $U=D+1$ 处成立，在这些点处乘开分母后它读作
$$(D+\tfrac{25}{6})D(D+1)\leqslant(D+2)^2(D+3),$$
$$(2D+4-U_c+\tfrac16)(D^2+2D+2)\leqslant(D+2)^2(D+3),$$
$$(D+\tfrac{19}{6})(D+1)\leqslant(D+2)(D+3),$$
而中间一个由 $U_c\geqslant D$ 与 $(D+\frac{25}{6})(D^2+2D+2)\leqslant(D+2)^2(D+3)$ 推出；由于 $f$ 线性而 $\max\{g_1,g_2\}$ 凸且分段线性、只有一个拐角 $U_c$，该不等式在 $[D,D+1]$ 上成立。对 $j\geqslant3$，只需 $f(D)\leqslant g_2(D+1)=1/((D+1)(D+2))$，即 $(D+2j+\frac16)(D+1)(D+2)\leqslant(D+j)^2(D+j+1)$；这对 $j=3$ 成立，且右端随 $j$ 增长更快。对 $U<4$ 与 $D'\geqslant12$，该数至多 $2/(D'(D'+1))<\frac1{20}\leqslant\varsigma^\star(U)$。于是对 $U\geqslant4$，(g) 中的数不超过 $\varsigma^\star(U)$，而当次数 $D$ 与 $D+1$ 在 (g) 中被计入（即 $D\leqslant k-3$）时 $\omega_D^\sharp(U)$ 与 $\omega_{D+1}^\sharp(U)$ 被取到。

把 (d) 中 133 个字 $w$ 的线性函数彼此比较，并与 $\varsigma_\circ$、与 $\omega_{D'}$ 在 $[\frac12(D'+1),D']$ 上的线性片段及 $\omega_{D'}^\flat$ 在 $[1,\frac12(D'+1)]$ 上的线性片段（$3\leqslant D'\leqslant11$）、与 (f) 中诸数在 $[D'-\frac12,D'+1]$ 上的线性片段及 (g) 中诸数在 $[\frac12(D'+1),D'+1]$ 上的线性片段（$3\leqslant D'\leqslant11$）比较，在 $1\leqslant U\leqslant10$ 上用有理算术计算，表明所有这些数中的最大者是 $\varsigma^\star(U)$（$1\leqslant U\leqslant10$），并且表 6 之外的字可以从这个最大值中略去。表 6 的端点是相邻函数相合的点，而每个数 $1-\lambda_w-\kappa_w(U-1)$ 在 $U>\frac{19}{2}$ 时为负（§10.4 的程序执行这一比较）。对 $U\geqslant4$，已证内容已足够。由于表 6 的 43 个字对每个 $k\geqslant5$ 都可容许（其中没有一个以三个字母 A 开头），由于给出 $\omega_3$ 与 $\omega_3^\sharp$ 的次数 $D'=3$ 至多为 $k-2$，且对 $3\leqslant U\leqslant k-2$，(A.45) 最后一行的整数 $D$ 可取为满足 $D\leqslant k-3$ 者，这就证明了 (ii)。

(iii) 设 $4\leqslant D'\leqslant k-1$ 且 $U<D'+1$，并置 $U_1:=U/(D'+1)$。对 $\vartheta=0$，引理 4.4 的指数为 $\min\{2U_1,1,D'(1-U_1)\}\big/(D'(D'+1))$，它至多 $c_{D'}(U)$，因为 $D'(1-U_1)\leqslant D'+1-U$；而 $c_{D'}(U)\leqslant\varsigma_\circ(U)\leqslant\varsigma^\star(U)$。现设 $j\geqslant4$ 且 $U\geqslant j+2^{-j}$。引理 4.3(ii) 的指数 $\varrho=(j+2-U)/(2^{j+2}-2)$ 至多 $2^{-j-1}$，当 $U=j+2^{-j}$ 时取等号，且 $2^{j+1}\geqslant(j+1)(j+2)$。由于当 $U\leqslant j+1$ 时 $\varsigma_\circ(U)\geqslant1/((j+1)(j+2))$，而当 $j+1\leqslant U\leqslant j+2$ 时 $\varsigma_\circ(U)\geqslant(j+2-U)/((j+1)(j+2))$，我们得到 $\varrho\leqslant\varsigma_\circ(U)\leqslant\varsigma^\star(U)$。最后，定义 2.1 中函数 $\varsigma$ 的每个值都是 $\vartheta=0$ 时由引理 4.3(i)、引理 4.3(ii) 或引理 4.4 所节省的指数（比较表 2），而对其中的第一个以及对 $j\leqslant3$ 的第二个，该指数是 (a) 与 (b) 中的数之一。在刚才所作的比较中，限制 $D'\leqslant k-1$ 不起作用，故 $\varsigma\leqslant\varsigma_\circ\leqslant\varsigma^\star$。 $\square$

函数 $\varsigma^\star$ 在 $U>\frac{11}{10}$ 时大于 $\varsigma$。对 $0<t\leqslant\frac12$，令 $\theta^\star(t)$ 为使 $\varsigma^\star(U)\geqslant t$ 的最大 $U$；并把引理 A.26 证明中的函数 $\varsigma_\circ^\star$（即去掉数 $\omega_{D'}^\sharp$ 后的 (A.45)）代替 $\varsigma^\star$，以同样的方式定义 $\theta_\circ^\star(t)$。对 $D\geqslant3$ 置 $p_D:=1/(D(D+1))$，
$$\varphi_{D,1}(t):=\frac{3(D+1)}{3D+1}\Big(D+\frac12-D(D+1)t\Big),\qquad\varphi_{D,2}(t):=\frac{7(D+1)}{7D+4}\Big(D+\frac57-D(D+1)t\Big),$$
$$\varphi_{D,0}(t):=(D+1)\big(2-(D+1)(D+2)t\big),\quad\text{以及}$$
$$t_D^{(1)}:=\frac{6D+1}{2(D+1)(3D^2+4D+2)},\qquad t_D^{(2)}:=\frac{7D+3}{(D+1)(7D^2+11D+8)}. \tag{A.47}$$
数 $\varphi_{D,\iota}(t)$ 是方程 $D+1-U+\eta_{D,\iota}(U)=D(D+1)t$ 的解 $U$，而 $t_D^{(\iota)}$ 是 $\varphi_{D,\iota}(t)=\varphi_{D,0}(t)$ 的点；有 $p_{D+1}<t_D^{(\iota)}<p_D$。设 $D\geqslant3$ 且 $p_{D+1}<t\leqslant p_D$。则 $D\leqslant\theta_\circ^\star(t)<D+1$，且由 (A.45) 的最后一行
$$\theta_\circ^\star(t)=\max\{\varphi_{D,0}(t),\varphi_{D,1}(t),\varphi_{D,2}(t)\};$$
注意 $\varphi_{D,1}(t)\geqslant\varphi_{D,1}(p_D)\geqslant D$。函数 $\varphi_{D,0}$ 的斜率最陡，故它恰在 $t<t_D^{(\iota)}$ 时超过 $\varphi_{D,\iota}(t)$；而 $\varphi_{D,1}(t)\geqslant\varphi_{D,2}(t)$ 恰在
$$t\leqslant t_D^\times:=\frac{D+2}{10D(D+1)}$$
时成立，该点是两函数都等于 $\frac9{10}(D+1)$ 之处。当 $D\geqslant8$ 时 $t_D^\times\geqslant p_D$，而当 $D\leqslant6$ 时 $t_D^{(2)}\leqslant t_D^\times$，因为此时 $7D^3-45D^2+16\leqslant0$。对 $D=7$ 有 $t_7^\times=\frac9{560}$ 以及 $t_7^{(1)}=\frac{43}{2832}<t_7^{(2)}<\frac9{560}$。因此
$$\theta_\circ^\star(t)=\begin{cases}\varphi_{D,2}(t),&t_D^{(2)}<t\leqslant p_D,\ 3\leqslant D\leqslant6,\\ \varphi_{7,2}(t),&\frac9{560}<t\leqslant\frac1{56},\\ \varphi_{7,1}(t),&\frac{43}{2832}<t\leqslant\frac9{560},\\ \varphi_{D,1}(t),&t_D^{(1)}<t\leqslant p_D,\ D\geqslant8,\\ \varphi_{D,0}(t),&\text{对 }(p_{D+1},p_D]\text{ 中其余的 }t,\ D\geqslant3.\end{cases} \tag{A.48}$$

在点 $p_D$（$D\geqslant3$）处函数 $\theta_\circ^\star$ 不连续：$\theta_\circ^\star(p_D)$ 是 $\varsigma_\circ^\star$ 保持常数的那个点，而当 $t$ 从上方趋于 $p_D$ 时 $\theta_\circ^\star(t)\to D$。

数 $\omega_{D'}^\sharp$ 消除了这些跳跃的大部分。对 $D\geqslant3$ 置
$$\varphi_{D,1}^\sharp(t):=\frac{3D(D+1)}{3D+1}\Big(2-\big(D+\tfrac12\big)(D+1)t\Big),$$
$$\varphi_{D,2}^\sharp(t):=\frac{D(D+1)}{7D+4}\Big(14-(7D+2)(D+1)t\Big),$$
$$\varphi_{D,3}^\sharp(t):=\frac{D+1}{42D+40}\Big(84D+1-42D^2(D+1)t\Big). \tag{A.49}$$
对 $\iota\in\{1,2\}$，数 $\varphi_{D,\iota}^\sharp(t)$ 是方程
$$D-U+\eta_{D,\iota}(U)=\big(D+(\iota+2)\varkappa_\iota\big)D(D+1)t-1$$
的解 $U$，而 $\varphi_{D,3}^\sharp(t)$ 是方程 $D-U+\frac1{42}(2U/(D+1)+1)=D\big(D(D+1)t-1\big)$ 的解；故对 $t\geqslant p_D$，它们分别是使 (A.46) 中 $\iota=1$ 的第三个数、$\iota=2$ 的第三个数以及 $\iota=2$ 的第四个数至少为 $D(D+1)t-1$ 的最大 $U$。设 $D\geqslant3$ 且 $p_{D+1}<t\leqslant p_D$，并令 $\Theta_{D+1}^\sharp(t)$ 为使 $\omega_{D+1}^\sharp(U)\geqslant t$ 的最大 $U$（若不存在则取 $0$）。则
$$\theta^\star(t)=\max\{\theta_\circ^\star(t),\Theta_{D+1}^\sharp(t)\},\qquad D\leqslant\theta^\star(t)<D+\tfrac76. \tag{A.50}$$
确实，有 $\varsigma^\star(D)\geqslant p_D\geqslant t$。对 $U\geqslant D$，(A.45) 中的数 $\omega_{D'}^\sharp(U)$ 满足 $D'\geqslant D$ 且 $D'\geqslant U-1$。现在 $\omega_{D'}^\sharp(U)\geqslant t$ 仅当 $\beta_{D'}^\sharp(U)\geqslant0$，而由 (A.46) 中的第三个数，这蕴涵对某个 $\iota$ 有 $U\leqslant\varphi_{D',\iota}^\sharp(p_D)\leqslant\varphi_{D',\iota}^\sharp(t)$；并且对 $D'\geqslant D+2$ 有 $\omega_{D'}^\sharp(U)\leqslant\omega_{D'}^\sharp(D-1)<p_{D'-1}\leqslant p_{D+1}$（见引理 A.26 的证明）。对 $U\geqslant D+1$，$\varsigma_\circ^\star$ 的值至多 $p_{D+1}<t$。最后，不等式 $\omega_{D+1}^\sharp(U)\geqslant t>p_{D+1}$ 蕴涵 $\beta_{D+1}^\sharp(U)>0$，从而对某个 $\iota$ 有 $U-(D+1)<\eta_{D+1,\iota}(U)\leqslant\frac16$。由于 (A.46) 中每个数随 $U$ 增大而减小，数 $\Theta_{D+1}^\sharp(t)$ 等于（对 $\iota\in\{1,2\}$ 取较大者）使这些数（把 $D$ 换成 $D+1$）等于 $(D+1)(D+2)t-1$ 的六个 $U$ 值中的最小者；特别地 $\Theta_{D+1}^\sharp(t)\leqslant\max\{\varphi_{D+1,1}^\sharp(t),\varphi_{D+1,3}^\sharp(t)\}$。

对 $3\leqslant D\leqslant14$，$\theta^\star$ 在 $(p_{D+1},p_D]$ 上的片段列于表 7。对 $D\geqslant15$ 有 $p_{D+1}<t_D^{(1)}<t_D^N<p_D$，其中
$$t_D^N:=\frac{6D^2+17D+4}{6D^4+29D^3+57D^2+48D+12}$$
是 $\varphi_{D+1,1}^\sharp(t)=\varphi_{D,1}(t)$ 的点，并且
$$\theta^\star(t)=\varphi_{D+1,1}^\sharp(t)\ (p_{D+1}<t\leqslant t_D^N),\qquad \theta^\star(t)=\varphi_{D,1}(t)\ (t_D^N<t\leqslant p_D). \tag{A.51}$$
为看出这一点，注意对 $D\geqslant8$ 有 $\theta_\circ^\star=\max\{\varphi_{D,0},\varphi_{D,1}\}$，$\varphi_{D+1,1}^\sharp$ 的斜率比 $\varphi_{D,1}$ 更陡，且 $\varphi_{D,0}(p_{D+1})=D+1<\varphi_{D+1,1}^\sharp(p_{D+1})$。因此只需证明：对 $p_{D+1}<t\leqslant t_D^N$ 与 $U=\varphi_{D+1,1}^\sharp(t)$，(A.46) 中 $\iota=1$、把 $D$ 换成 $D+1$ 后的其余五个数都至少是第三个数（从而 $\Theta_{D+1}^\sharp(t)\geqslant U$）；以及 $\varphi_{D+1,3}^\sharp\leqslant\varphi_{D+1,1}^\sharp$ 于 $(p_{D+1},t_D^N]$ 上、$\varphi_{D+1,3}^\sharp\leqslant\varphi_{D,1}$ 于 $(t_D^N,p_D]$ 上。这些是区间上线性函数之间的不等式，故只需在端点处验证，而在端点处它们是 $D$ 的有理函数之间的不等式。清分母后所得的关于 $D-15$ 的多项式具有正系数（程序验证了这一点）；不等式 $\varphi_{D+1,3}^\sharp(t_D^N)\leqslant\varphi_{D+1,1}^\sharp(t_D^N)$ 对 $D=14$ 不成立。特别地，对 $D\geqslant8$ 有 $\theta^\star(p_D)=\varphi_{D,1}^\sharp(p_D)=\varphi_{D,1}(p_D)$，并且 $\theta^\star$ 在 $(0,\frac12]$ 上连续，唯有在点 $p_5$、$p_6$ 与 $p_7$ 处例外，它在那里分别下降 $\frac{21}{1625}$、$\frac7{874}$ 与 $\frac2{583}$。

**表 7. 函数 $\theta^\star$ 在 $(p_{D+1},p_D]$ 上（$3\leqslant D\leqslant14$）：其从左到右的线性片段、相邻片段相合的点，以及该范围对 $\Lambda^\star$ 的贡献 $\Lambda_D^\dagger$（见 (A.1)）。$D\geqslant15$ 的情形见 (A.51)。**

| $D$ | 片段 | 内端点 | $\Lambda_D^\dagger$ |
|---|---|---|---|
| 3 | $\varphi_{4,2}^\sharp,\ \varphi_{3,0},\ \varphi_{3,2}$ | $\frac3{55},\ \frac3{52}$ | |
| 4 | $\varphi_{5,3}^\sharp,\ \varphi_{5,2}^\sharp,\ \varphi_{4,0},\ \varphi_{4,2}$ | $\frac{1081}{31800},\ \frac1{27},\ \frac{31}{820}$ | 0.093377852675... |
| 5 | $\varphi_{6,1}^\sharp,\ \varphi_{6,3}^\sharp,\ \varphi_{6,2}^\sharp,\ \varphi_{5,2}$ | $\frac{131}{5436},\ \frac{649}{26376},\ \frac{991}{37212}$ | 0.062960622165... |
| 6 | $\varphi_{7,1}^\sharp,\ \varphi_{7,3}^\sharp,\ \varphi_{7,2}^\sharp,\ \varphi_{6,2}$ | $\frac{535}{29316},\ \frac{505}{27104},\ \frac{887}{44854}$ | 0.045325327436... |
| 7 | $\varphi_{8,1}^\sharp,\ \varphi_{8,3}^\sharp,\ \varphi_{8,2}^\sharp,\ \varphi_{7,1},\ \varphi_{7,2}$ | $\frac{1223}{85536},\ \frac{433}{29664},\ \frac{79}{5182},\ \frac9{560}$ | 0.034191925112... |
| 8 | $\varphi_{9,1}^\sharp,\ \varphi_{9,3}^\sharp,\ \varphi_{9,2}^\sharp,\ \varphi_{8,1}$ | $\frac{688}{59805},\ \frac{1949}{165960},\ \frac{3583}{296056}$ | 0.026711284764... |
| 9 | $\varphi_{10,1}^\sharp,\ \varphi_{10,3}^\sharp,\ \varphi_{10,2}^\sharp,\ \varphi_{9,1}$ | $\frac{139}{14700},\ \frac{361}{37400},\ \frac{2203}{223956}$ | 0.021444283625... |
| 10 | $\varphi_{11,1}^\sharp,\ \varphi_{11,3}^\sharp,\ \varphi_{11,2}^\sharp,\ \varphi_{10,1}$ | $\frac{841}{106326},\ \frac{2383}{295152},\ \frac{1771}{217284}$ | 0.017596748713... |
| 11 | $\varphi_{12,1}^\sharp,\ \varphi_{12,3}^\sharp,\ \varphi_{12,2}^\sharp,\ \varphi_{11,1}$ | $\frac{1835}{273312},\ \frac{25}{3648},\ \frac{788}{114827}$ | 0.014700317437... |
| 12 | $\varphi_{13,1}^\sharp,\ \varphi_{13,3}^\sharp,\ \varphi_{12,1}$ | $\frac{142}{24609},\ \frac{280499}{47909472}$ | 0.012465096843... |
| 13 | $\varphi_{14,1}^\sharp,\ \varphi_{14,3}^\sharp,\ \varphi_{13,1}$ | $\frac{2141}{427140},\ \frac{29177}{5773964}$ | 0.010703841143... |
| 14 | $\varphi_{15,1}^\sharp,\ \varphi_{15,3}^\sharp,\ \varphi_{14,1}$ | $\frac{1147}{261000},\ \frac{430393}{97694100}$ | 0.009291352789... |

对 $\frac1{12}<t\leqslant\frac3{34}$ 有 $\theta^\star(t)=\varphi_{3,2}^\sharp(t)=(168-1104t)/25$，对 $\frac3{34}<t\leqslant\frac{17}{190}$ 有 $\theta^\star(t)=6-36t$，而对 $\frac{17}{190}<t\leqslant\frac12$ 有 $\theta^\star(t)=(P_w-t)/\kappa_w$，其中 $P_w:=1-\lambda_w+\kappa_w$，而 $w$ 是表 6 中使 $t$ 落在其区间端点处 $1-\lambda_w-\kappa_w(U-1)$ 的值之间的那个字，只是当 $t\geqslant\frac9{20}$ 时 $\theta^\star(t)=2-2t$。对 $\frac{17}{190}<t\leqslant\frac{41}{191}$ 出现十六个字，即从 BABAABAAA 到 ABABAAA 的那些；$t$ 在 $\frac1{20}$ 与 $\frac{41}{191}$ 之间的二十一个范围的端点是数 $\frac1{20},\frac3{55},\frac3{52},\frac1{12},\frac3{34},\frac{17}{190},\frac5{54},\frac5{166},\frac5{46},\frac4{33},\frac{17}{132},\frac{41}{300},\frac9{64},\frac7{47},\frac{11}{72},\frac{11}{68},\frac16,\frac{93}{544},\frac5{28},\frac8{41},\frac{17}{83}$ 与 $\frac{41}{191}$。由引理 10.2(ii) 的公式，$1/(t\theta^\star(t))$ 在 $(0,\frac{41}{191}]$ 上的积分等于 (A.1) 中二十一个对数项（按 $t$ 递减的次序）与诸数 $\Lambda_D^\dagger$（$D\geqslant4$）之和，其中每个 $\Lambda_D^\dagger$ 是范围 $(p_{D+1},p_D]$ 的贡献；也就是说它等于 $\Lambda^\star$。若以 $\theta_\circ^\star$ 代替 $\theta^\star$（即去掉定义 A.25 中 (g) 的诸数），则 $(p_{D+1},p_D]$ 的贡献将是 $\Lambda_D^\sharp$。若去掉 (f) 与 (g) 中的数，则当 $D\geqslant4$ 时对 $1/(D^2+2D+2)<t\leqslant p_D$ 有 $\theta^\star(t)=(D+1)(1-Dt)$、对 $p_{D+1}<t\leqslant1/(D^2+2D+2)$ 有 $\theta^\star(t)=\varphi_{D,0}(t)$，而 $(p_{D+1},p_D]$ 的贡献将是 $\Lambda_D^\star$；若只有帐篷函数，则其贡献为 $\Lambda_D$。

以 $\varsigma^\star$ 代替 $\varsigma$，§2.2 的启发式论证（在点 $z_0$ 处改变区制）给出常数
$$2+\log\frac{1-z_0}{z_0}+2\int_0^{2z_0}\frac{dt}{t\,\theta^\star(t)}.$$

它关于 $z_0$ 的导数是 $z_0^{-1}\big(2/\theta^\star(2z_0)-1/(1-z_0)\big)$。函数 $\theta^\star$ 非增，且其每个线性片段的斜率都小于 $-1$（当 $t>\frac{41}{191}$ 时，这些片段是表 6 中以 B 开头的那些字所对应直线的反函数，以及 $t\geqslant\frac9{20}$ 时的 $2-2t$），故 $\theta^\star(t)+t$ 递减。由于 $\theta^\star(\frac{41}{191})=\frac{341}{191}$，可知当 $t<\frac{41}{191}$ 时 $\theta^\star(t)>2-t$，而当 $t>\frac{41}{191}$ 时 $\theta^\star(t)<2-t$；也就是说，当 $u<\frac{41}{382}$ 时 $2/\theta^\star(2u)<1/(1-u)$，而当 $u>\frac{41}{382}$ 时不等号反向。于是该常数在 $z_0=\frac{41}{382}$ 处最小，那里它等于 $C_0^\star$。若像 §8 那样在 $z_0=\frac1{10}$ 处改变区制，则得到 $2+\log9+2\int_0^{1/5}dt/(t\theta^\star(t))=6.220804\ldots$。在下面的势函数中，区制改变取在点 $z_0<\frac{13}{120}$ 处（引理 A.30），故引理 6.1 以 $W\leqslant X^{1/9}$ 应用。

**引理 A.27.** 设 $k\geqslant5$。

(i) 设 $p_1(k)$ 为 $3k$ 与命题 A.15 中关于 $k$ 可容许的那些字 $w\in W$ 的数 $p_1$ 的最大者。在 §4 的情形中，设 $0<\omega<1/k$，并假设 $m\leqslant X$ 且 $m$ 的每个素因子都落在 $(p_1(k),X^{\omega}]$ 中。则对每个 $\varepsilon>0$ 有 $\mathcal S\ll X^{1-\varsigma^\star(U,\vartheta)+10\omega+\varepsilon}$，其隐含常数至多 $c(k,\varepsilon)^J$，其中 $c(k,\varepsilon)$ 只依赖于 $k$ 与 $\varepsilon$。

(ii) 函数 $\varsigma^\star$ 关于 $\vartheta$ 非增且上半连续，并且 $\varsigma^\star\leqslant\frac12$。函数 $\sigma_k$ 在 $[1,\frac12k]$ 上非增且左连续。

(iii) 对 $\frac32\leqslant\theta\leqslant\min\{\frac94,\frac k2\}$ 有 $\sigma_k(\theta)\geqslant\frac16(3-\theta)$。此外 $\frac18\leqslant\sigma_k(\frac94)\leqslant\frac{271}{1944}$，故对 $0<t\leqslant\frac18$ 有 $\theta_k(t)\geqslant\frac94$。

*证明.* (i) 数 $1-\frac12U$ 是引理 4.3(i) 所节省的指数，(b) 中的数是引理 A.14 的那些，(c) 中的数是推论 A.10 的那些，而由命题 A.15 的最后一个断言，当 $U\leqslant k\vartheta$ 时 (d) 中的数至多是命题 A.15 的那些。(f) 中的数是推论 A.18 的那些；其关于 $m$ 的素因子的假设成立，因为 $p_1(k)\geqslant3k$。(e) 中的数：设 $\beta_D^*\geqslant0$，并令 $f(\beta)$ 为 (e) 中的最小值。若 $\beta=0$，则 $G_2=E_1$ 且 $G_1\leqslant E_2$，故 $f(0)/(D(D+1))$ 不超过 (c) 中的数，而后者被计入，因为 $U/(D+1)+\vartheta\leqslant(D+\vartheta)/(D+1)<1$。若 $0<\beta<\beta_D^*$，则 $f(\beta)/(D(D+1))\leqslant\varrho_\beta$，且由于 $f$ 连续，推论 A.13 对小的 $\varepsilon$ 适用；其假设 $J\leqslant X^{\varepsilon/2}$ 对大 $X$ 成立，因为 $m$ 的素因子超过 $p_1(k)\geqslant11$ 且 $m\leqslant X$。引理 4.3(i) 中的因子 $\log(2qm)\ll\log X$，因为 $q\leqslant m^k$ 且 $m\leqslant X$。(g) 中的数同样地是推论 A.24 的那些：若 $0<\beta<1-U/(D+1)-\vartheta$，则对小的 $\varepsilon$ 该推论适用，其关于 $m$ 的素因子的假设成立，因为 $p_1(k)\geqslant3k$；(g) 中的最小值是 $\beta$ 的连续函数，故可从内部逼近区间的端点（若区间为单点 $\beta=0$，则 $E_6'=0$）。对给定的 $k$ 与 $\varepsilon$ 只涉及有限多个估计；由连续性，在 (e) 与 (g) 中取有限多个 $\beta$ 即可。

(ii) (b)–(g) 中每个数关于 $\vartheta$ 非增，且当 $\vartheta$ 减小时，(c)–(g) 诸数所附的条件仍成立；在 (e) 中 $G_i,E_3,E_4$ 与 $\beta_D^*$ 随 $\vartheta$ 减小，而在 (g) 中最小值中的各项与端点 $1-U/(D+1)-\vartheta$ 也随 $\vartheta$ 减小。把其中一个数看作 $(U,\vartheta)$ 的函数，在未被计入或为负处取值为 0。在情形 (b) 中，由其为 0 与若干线性函数的最小值之较大者的定义，该函数连续。在情形 (c) 中它连续，因为当 $U/(D+1)+\vartheta=1$ 时 $E_3=-(D+1)\vartheta\leqslant0$。在情形 (d)–(g) 中，它是某个闭集上连续函数的正部、并在该集之外为 0，故上半连续；在 (e) 与 (g) 中，关于其端点连续依赖于 $(U,\vartheta)$ 的 $\beta$ 区间取最大值仍连续；在 (f) 中条件 $U/(D+1)+\vartheta<1$ 可以换成 $U/(D+1)+\vartheta\leqslant1$，因为等号情形下 $E_6=0$。因此 $\varsigma^\star$ 上半连续。(a)–(g) 中的数分别小于 $\frac12$、至多 $\frac14$、至多 $\frac1{12}$、小于 $1-\lambda_w\leqslant\frac12$、至多 $2/(D(D+1))\leqslant\frac16$、至多 $\frac1{12}$，以及至多 $2/(D(D+1))\leqslant\frac18$（因 (g) 中 $1-U/(D+1)\leqslant\frac12$）。若 $1<\theta<\theta'$，则 $\sigma_k(\theta')\leqslant\inf_{U\leqslant\theta}\varsigma^\star(U,\theta'/k)\leqslant\sigma_k(\theta)$。最后，设 $\theta_n\uparrow\theta$（$\theta>1$），并设 $1<U\leqslant\theta$。则 $U_n:=\min\{U,\theta_n\}$ 趋于 $U$，且 $\limsup\sigma_k(\theta_n)\leqslant\limsup\varsigma^\star(U_n,\theta_n/k)\leqslant\varsigma^\star(U,\theta/k)$。对 $U$ 取下确界得 $\lim\sigma_k(\theta_n)\leqslant\sigma_k(\theta)$，而反向不等式由 $\sigma_k$ 非增得到。

(iii) 设 $\frac32\leqslant\theta\leqslant\min\{\frac94,\frac k2\}$，置 $\vartheta:=\theta/k$，并设 $1<U\leqslant\theta$；则 $\vartheta\leqslant\frac12$。若 $U\leqslant\frac32$，则 $\varsigma^\star(U,\vartheta)\geqslant1-\frac12U\geqslant\frac14\geqslant\frac16(3-\theta)$。若 $U>\frac32$，则 $\frac14(U-\vartheta)\geqslant\frac14$ 且 $\frac12(1-\vartheta)\geqslant\frac14\geqslant\frac16(3-U)$，故 $s_1(U,\vartheta)=\frac16(3-U)\geqslant\frac16(3-\theta)$。这证明了第一个断言，它给出 $\sigma_k(\frac94)\geqslant\frac18$，因为 $\frac94\leqslant\frac12k$。由 (ii) 与引理 A.26(ii)，有 $\sigma_k(\frac94)\leqslant\varsigma^\star(\frac94,\frac4{9k})\leqslant\varsigma^\star(\frac94,0)\leqslant\varsigma^\star(\frac94)$，而后者的值为 $\frac{271}{1944}$，即字 ABAABAAA 的直线（表 6）在 $\frac94$ 处的值。最后一个断言由 $\theta_k$ 的定义得到。 $\square$

$\theta_k$ 的下界由下述引理给出，其中各估计被排成一条链。它的最后两部分涉及从 $v$ 开始的一步的端点 $v/(1-\theta_k(2v)/k)$（见 §A.6）。

**引理 A.28（链）。** 设 $k\geqslant5$ 且 $t>0$，并设 $0\leqslant\vartheta\leqslant\frac12$。令 $I_0:=(1,2-2t]$；对满足 $1\leqslant j\leqslant k-2$ 且 $2^{j+1}t\leqslant1$ 的整数 $j$，令
$$I_j:=\big[j\vartheta+2^{j+1}t,\ j+2-(2^{j+2}-2)t\big];$$
并对满足 $3\leqslant D\leqslant k-1$ 且 $t_D:=D(D+1)t\leqslant1$ 的整数 $D$，令 $T_D:=[l_D,r_D]$（我们称这些区间为帐篷），其中
$$l_D:=\frac12\big((D+1)t_D+(D-1)\vartheta\big),$$
$$r_D:=\min\Big\{\frac{(D+1)\big(D-1-t_D-(2D-1)\vartheta\big)}{D-2},\ (D+1)\Big(1-\frac{t_D+(3D-1)\vartheta}{2D-2}\Big),\ D+1-t_D-D\vartheta\Big\}.$$
对满足 $3\leqslant D\leqslant k-1$ 的整数 $D$，令 $M_D:=[(D+1)\mu_D^-,(D+1)\mu_D^+]$，其中记 $T:=D(D+1)t$，
$$\mu_D^-:=\max\Big\{T-1+D\vartheta,\ D\vartheta,\ T-\frac{D-1}{D}+(D+1)\vartheta,\ \frac{D(T-1+D\vartheta)}{D-1},\ \frac{T+(2D-1)\vartheta}{3},\ \frac{(D-1)T-D+(D^2-D+1)\vartheta}{D-3}\Big\},$$
$$\mu_D^+:=\min\Big\{\frac{2D-2-DT-(3D-1)\vartheta}{D-2},\ 2-T-\frac{(2D-1)\vartheta}{D-1},\ \frac{D(2-T-\vartheta)}{D+1},\ \frac{D-1-T-(3D-1)\vartheta}{D-2},\ \frac{D-T-(2D-1)\vartheta}{D-1},\ \frac{D(1-\vartheta)}{D+1},\ 1-\frac{T+(3D-1)\vartheta}{2D-2},\ 1-\frac{T+D\vartheta}{D+1}\Big\};$$

对 $D=3$，$\mu_3^-$ 的最后一项略去；且若 $2T+7\vartheta>3$，则 $M_3:=\varnothing$。对满足 $3\leqslant D\leqslant k-2$ 与 $t_D\leqslant1$ 的整数 $D$，以及 $\iota\in\{1,2\}$，若 $(D+3)\vartheta\leqslant\frac14$，令 $Q_{D,\iota}:=[\max\{l_D,D-\frac12\},r_{D,\iota}^Q]$，否则令 $Q_{D,\iota}:=\varnothing$，其中记 $\varkappa:=\varkappa_\iota$，
$$r_{D,\iota}^Q:=\min\Big\{\frac{(D+1)\big(D-1-t_D-(2D-1)\vartheta\big)}{D-2},\ (D+1)\Big(1-\vartheta-\frac{t_D}{2D-1}\Big),\ \frac{(D+1)\big(D+1-(\iota+2)\varkappa-t_D-(D+1+2(\iota+1)\varkappa D)\vartheta\big)}{D+1-2(\iota+1)\varkappa}\Big\}.$$
对满足 $3\leqslant D\leqslant k-2$ 的整数 $D$ 与 $\iota\in\{1,2\}$，若 $(D+3)\vartheta\leqslant\frac14$ 则令 $N_{D,\iota}:=[l_D^N,r_{D,\iota}^N]$，否则令 $N_{D,\iota}:=\varnothing$，其中 $l_D^N:=\frac12(D+1)(1+(D-1)\vartheta)$，而 $r_{D,\iota}^N$ 为下列十四个数中的最小者
$$\frac{x_0+x_\beta L+x_\vartheta\vartheta-T}{-x_U}\qquad(L\in\{0,T-1\}),$$
对定义 A.25 的 (g) 中最小值里除 $1+\beta$ 外的七个项 $x_0+x_UU+x_\beta\beta+x_\vartheta\vartheta$ 各取一对，即对该 $D$ 与 $\iota$ 下的 $G_1,G_3,E_5',E_6',E_7,E_8$ 与 $E_9$。此外，对满足 $0\leqslant J\leqslant k-2$ 且 $2^{J+1}t\leqslant1$ 的整数 $J$，置 $R_J(t):=J+2-(2^{J+2}-2)t$。最后，对每个关于 $k$ 可容许的字 $w\in W$，若 $\vartheta\leqslant\vartheta_w$，置 $P_w:=1-\lambda_w+\kappa_w$ 与 $(\gamma_1,\delta_1):=(\kappa_w,\frac12)$；并且，若 $c:=k-E_w+1$ 满足 $\kappa_wc\geqslant1$，置 $(\gamma_2,\delta_2):=(\kappa_w-\frac1{2c},\frac{k}{2c})$；对使 $(\gamma_\nu,\delta_\nu)$ 有定义的指标 $\nu$，令
$$P_{w,\nu}:=\big[1+c_w\vartheta,\ R_{w,\nu}(t)\big],\qquad\text{其中}\ R_{w,\nu}(t):=\frac{P_w-t-\delta_\nu\vartheta}{\gamma_\nu}.$$

(i) 满足 $1<U\leqslant k\vartheta$ 的数 $U$ 使 $\varsigma^\star(U,\vartheta)\geqslant t$，当且仅当它落在上述某个区间中。因此，若 $\theta:=k\vartheta>1$，则 $\sigma_k(\theta)\geqslant t$ 当且仅当这些区间覆盖 $(1,\theta]$。

(ii) 设 $J$ 如上。则 $I_0\cup\cdots\cup I_J\supseteq(1,R_J(t)]$。

(iii) 设 $\theta:=k\vartheta>1$。令 $J_0$ 或为某个如上 $J$ 的 $(1,R_J(t)]$，或为某个 $c_w=0$ 的区间 $P_{w,\nu}$；并令 $J_1,\ldots,J_m$（$m\geqslant0$）为 $P_{w,\nu},T_D,M_D,Q_{D,\iota}$ 与 $N_{D,\iota}$ 型（在它们有定义时）的区间。假设对 $1\leqslant i\leqslant m$，$J_i$ 的左端点不超过 $J_{i-1}$ 的右端点，且 $\theta$ 不超过 $J_m$ 的右端点。则 $\sigma_k(\theta)\geqslant t$，从而 $\theta_k(t)\geqslant\theta$。我们称这样的序列为一条链。

(iv) 固定一条链中各区间的类型，即诸数 $J$、诸字 $w$ 与指标 $\nu$、帐篷与区间 $M_D$ 的次数 $D$、以及区间 $Q_{D,\iota}$ 与 $N_{D,\iota}$ 的配对 $(D,\iota)$（按其次序），并假设没有区间 $Q_{D,\iota}$ 直接接在区间 $(1,R_J(t)]$ 之后。则 (iii) 中关于 $\vartheta$ 的每个条件，连同区间 $P_{w,\nu}$ 的条件 $\vartheta\leqslant\vartheta_w$、区间 $Q_{D,\iota}$ 与 $N_{D,\iota}$ 的条件 $(D+3)\vartheta\leqslant\frac14$，以及当 $M_3$ 出现时的条件 $2T+7\vartheta\leqslant3$，都等价于有限多个形如 $\vartheta\leqslant a_1-a_2t$ 的条件，其中实数 $a_1$ 与 $a_2\geqslant0$ 不依赖于 $t$ 与 $\vartheta$。令 $\hat\theta(t)$ 为 $\frac12k$ 与 $k$ 乘以相应于这些条件的数 $\min\{a_1,1\}-a_2t$ 中最小者的较小者。则对每个使这些类型可容许（即对所出现的数 $J$ 有 $2^{J+1}t\leqslant1$，对帐篷 $T_D$ 与区间 $Q_{D,\iota}$ 有 $t_D\leqslant1$）的 $t>0$，有 $\theta_k(t)\geqslant\hat\theta(t)$。在这样的 $t$ 的每个区间上，函数 $\hat\theta$ 凹、分段线性且非增，而 $t\mapsto t/(1-\hat\theta(t)/k)$ 为正且非减。

(v) 设 $I$ 是这样的区间，且设 $0<a<b$ 使 $[2a,2b]\subseteq I$。则
$$\frac{v}{1-\theta_k(2v)/k}\geqslant\frac{a}{1-\hat\theta(2a)/k}\qquad(a\leqslant v\leqslant b).$$

*证明.* (i) 由于 $t>0$，定义 A.25 中 (a) 里的数 $0$ 无关紧要；只需证明所列每个区间都是这样的 $U>1$ 之集：在该处定义中另一个数被计入且至少为 $t$。对 $I_0$ 与数 $1-\frac12U$ 这是显然的。对 $I_j$ 与 $s_j(U,\vartheta)$，它由 (A.9) 得出，因为那里的条件 $2^jt\leqslant1-\vartheta$ 由 $2^{j+1}t\leqslant1$ 蕴涵（因 $\vartheta\leqslant\frac12$）。对 $T_D$ 与该 $D$ 对应的 (c) 中的数，不等式 $U\geqslant l_D$ 等价于 $E_1\geqslant t_D$，而 $U\leqslant r_D$ 等价于 $\min\{E_2,E_3,E_4\}\geqslant t_D$；此外 $E_3\geqslant t_D>0$ 蕴涵 $U/(D+1)+\vartheta<1$，而 $\min\{1,E_1,\ldots,E_4\}\geqslant t_D$ 要求 $t_D\leqslant1$。对 $P_{w,\nu}$ 与 (d) 中第 $\nu$ 个数，条件 $\vartheta\leqslant\vartheta_w$ 与 $U\geqslant1+c_w\vartheta$ 正是 (d) 的条件；并且由于 $U\leqslant k\vartheta$，该数与 $t$ 之间的不等式读作 $\gamma_\nu U\leqslant P_w-t-\delta_\nu\vartheta$，即 $U\leqslant R_{w,\nu}(t)$；这里 $\gamma_\nu>0$，因为 $\gamma_2\geqslant\frac12\kappa_w$。对 $M_D$ 与该 $D$ 对应的 (e) 中的数，令 $U_1:=U/(D+1)$。(e) 中的最大值可达到，故该数被计入且至少为 $t$，当且仅当存在满足 $0\leqslant\beta\leqslant\beta_D^*$ 的 $\beta$ 使 $1+\beta\geqslant T$、$G_1\geqslant T$、$G_2\geqslant T$、$G_3\geqslant T$，并且 $E_3\geqslant T$、$E_4\geqslant T$。就 $\beta$ 解出后，这些条件说的是：$\beta$ 至少是 $0$、$T-1$ 与 $T-2U_1+(D-1)\vartheta$ 这三个数中的每一个，至多是 $1-\frac{D}{D+1}U_1-\vartheta$ 与 $U_1-D\vartheta$ 这四个数（其最小者为 $\beta_D^*$）、由 $G_1\geqslant T$ 得来的数 $((D-1)(1-U_1)+U_1-(3D-1)\vartheta-T)/(D-1)$、以及由 $G_3\geqslant T$ 得来的数 $(1+(D-1)(1-U_1)-(2D-1)\vartheta-T)/(D-2)$ 中的每一个。这样的 $\beta$ 存在，当且仅当三个下界中的每一个都不超过四个上界中的每一个。这十二个不等式以及 $E_3\geqslant T$、$E_4\geqslant T$ 关于 $U_1$ 都是线性的。对 $D\geqslant4$，其中六个说明 $U_1$ 至少是 $\mu_D^-$ 六项之一，另外八个说明 $U_1$ 至多是 $\mu_D^+$ 八项之一；例如条件 $T-1\leqslant U_1-D\vartheta$ 给出 $\mu_D^-$ 的第一项，而 $T-1\leqslant1-\frac{D}{D+1}U_1-\vartheta$ 给出 $\mu_D^+$ 的第三项。对 $D=3$ 同样成立，只是 $T-2U_1+2\vartheta$ 与由 $G_3\geqslant T$ 所得界之间的不等式不含 $U_1$，它读作 $2T+7\vartheta\leqslant3$。因此 (e) 中的数被计入且至少为 $t$，恰好当 $U\in M_D$。对 $Q_{D,\iota}$ 与该 $D,\iota$ 对应的 (f) 中的数，不等式 $U\geqslant l_D$ 等价于 $E_1\geqslant t_D$，而 $r_{D,\iota}^Q$ 的三项分别是使 $E_2\geqslant t_D$、$E_6\geqslant t_D$ 与 $E_5\geqslant t_D$ 的最大数 $U$；此外 $E_6\geqslant t_D>0$ 蕴涵 $U/(D+1)+\vartheta<1$，(f) 的另外两个条件是 $U\geqslant D-\frac12$ 与 $(D+3)\vartheta\leqslant\frac14$，而 $t_D\leqslant1$ 的要求与帐篷情形相同。对 $N_{D,\iota}$ 与该 $D,\iota$ 对应的 (g) 中的数，上述七个项 $X$ 的每一个都满足 $x_U<0$ 与 $x_\beta<0$。因此 (g) 中的最大值至少为 $T$，当且仅当七个项在 $\beta=\max\{0,T-1\}$（使 $1+\beta\geqslant T$ 的最小 $\beta$）处都至少为 $T$；(g) 的条件 $\beta\leqslant1-U/(D+1)-\vartheta$ 随后由 $E_6'\geqslant T>0$ 推出，后者还给出 $U/(D+1)+\vartheta<1$。由于各项随 $\beta$ 递减，这成立当且仅当它们在 $\beta=0$ 与 $\beta=T-1$ 处都至少为 $T$，即当且仅当 $U\leqslant r_{D,\iota}^N$；(g) 的另外两个条件是 $U\geqslant l_D^N$ 与 $(D+3)\vartheta\leqslant\frac14$。(i) 的第二个断言由此推出，因为 $\theta\leqslant\frac12k$，而 $\sigma_k(\theta)\geqslant t$ 意味着对 $1<U\leqslant\theta$ 有 $\varsigma^\star(U,\vartheta)\geqslant t$。

(ii) 我们对 $J$ 作归纳；$J=0$ 时断言显然，因为 $R_0(t)=2-2t$。设 $J\geqslant1$。则 $2^Jt\leqslant1$，且由归纳假设，区间 $I_0,\ldots,I_{J-1}$ 覆盖 $(1,R_{J-1}(t)]$。区间 $I_J$ 止于 $R_J(t)$，其起点不超过 $R_{J-1}(t)$，即 $J\vartheta\leqslant J+1-(2^{J+2}-2)t$：当 $J=1$ 时这读作 $\vartheta\leqslant2-6t$，而此式

