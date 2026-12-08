【译注：本分片自原文第 125 页中段起（源文件第 7314 行），首句承接上一分片末尾的"……因为每个 $x_\vartheta$"，故开头为句中残句；之后按原文连续翻译。】

为负。因此，左端点的一项与右端点的一项之间的条件可写成

$$(\lambda_2+\rho_2)\vartheta\leqslant\rho_0-\lambda_0-(\lambda_1+\rho_1)t,$$

其中 $\lambda_2+\rho_2>0$：若 $\rho_2=0$，则右端点是 $R_J(t)$，而左端点属于某个帐篷、某个区间 $\mathcal{M}_D$ 或 $\mathcal{N}_{D,\iota}$，或属于某个满足 $c_w>0$ 的区间 $\mathcal{P}_{w,\nu}$，因为 $\mathcal{J}_0$ 的左端点没有被比较，且 $(1,R_J(t)]$ 之后不接任何区间 $\mathcal{Q}_{D,\iota}$。$\theta=k\vartheta$ 与右端点的一项之间的条件可写成 $(k+\rho_2)\vartheta\leqslant\rho_0-\rho_1t$。所以所有这些条件都具有 $\vartheta\leqslant a_1-a_2t$ 的形式，其中 $a_2\geqslant0$；条件 $\vartheta\leqslant\vartheta_w$、$(D+3)\vartheta\leqslant\frac14$ 与 $2T+7\vartheta\leqslant3$ 也是如此，因为最后一个中 $T=12t$。例如，条件 $l_{D_1}\leqslant R_J(t)$ 可写成

$$\vartheta\leqslant\frac{2(J+2)}{D_1^2-1}-\frac{t}{D_1-1}\Big(\frac{2(2^{J+2}-2)}{D_1+1}+D_1(D_1+1)\Big),$$

而这里的数 $a_1=2(J+2)/(D_1^2-1)$ 可能超过 $1$。对于 $(1,R_J(t)]$ 之后的区间 $\mathcal{P}_{w,\nu}$，条件 $1+c_w\vartheta\leqslant R_J(t)$ 可写成 $c_w\vartheta\leqslant J+1-(2^{J+2}-2)t$；条件 $\theta\leqslant R_{w,\nu}(t)$ 可写成 $(k\gamma_\nu+\delta_\nu)\vartheta\leqslant P_w-t$；而条件 $l_{D_1}\leqslant R_{w,\nu}(t)$ 可写成

$$\bigl(\tfrac12\gamma_\nu(D_1^2-1)+\delta_\nu\bigr)\vartheta\leqslant P_w-\bigl(1+\tfrac12\gamma_\nu D_1(D_1+1)^2\bigr)t.$$

对于帐篷之间的条件 $l_{D+1}\leqslant r_D$ 与 $\theta\leqslant r_D$，有 $a_1<1$：$r_D$ 的三项满足 $\rho_2\geqslant3$ 且 $\rho_0\leqslant\rho_2+1$，而 $l_{D+1}$ 满足 $\lambda_0=0$ 且 $\lambda_2=\frac12(D+2)D\geqslant4$，于是对第一个条件有 $a_1=\rho_0/(\lambda_2+\rho_2)\leqslant(\rho_2+1)/(\rho_2+4)$，对第二个条件有 $a_1=\rho_0/(k+\rho_2)<1$。由于 $\min\{a_1,1\}-a_2t\leqslant a_1-a_2t$，数 $\theta:=\hat\theta(t)$ 满足 (iii) 的所有条件，且 $\theta\leqslant\frac12k$；所以当 $\hat\theta(t)>1$ 时有 $\theta_k(t)\geqslant\hat\theta(t)$，否则有 $\theta_k(t)\geqslant1\geqslant\hat\theta(t)$。$\frac12$ 与有限多个形如 $\min\{a_1,1\}-a_2t$（$a_2\geqslant0$）的函数的最小值是凹的、分段线性的且非增的。最后，

$$\frac{t}{1-\hat\theta(t)/k}=\min\Big\{2t,\ \min\frac{t}{1-\min\{a_1,1\}+a_2t}\Big\},$$

其中内层最小值取遍满足 $1-\min\{a_1,1\}+a_2t>0$ 的那些条件（其余条件不影响 $\hat\theta(t)$，因为 $\hat\theta(t)\leqslant\frac12k$）；右端每个函数对 $t>0$ 都是正的非降函数，因为 $1-\min\{a_1,1\}\geqslant0$。

(v) 设 $a\leqslant v\leqslant b$。由 (iv)，我们有 $\theta_k(2v)\geqslant\hat\theta(2v)$；又因 $\theta_k(2v)\leqslant\frac12k$，(v) 中不等式的左端至少为 $v/(1-\hat\theta(2v)/k)$。由 (iv)，这个数至少等于它在 $v=a$ 处的值。$\square$

#### A.4. 势函数（Potentials）

在 §8 中，势函数 $\mathcal{G}$ 通过引理 8.1 进入归纳论证，而那里的证明依赖于它的特殊形状、$\Theta$ 的容许性以及假设 $k\geqslant37$。在本附录中，还使用了另外两个势函数，对一切 $k\geqslant6$ 都适用。因此我们先记录当 $k<37$ 时 §§3–9 中要用到的东西，然后分离出命题 8.3 所依赖的势函数的性质（引理 A.30）。

**$k$ 的范围。** 设 $k\geqslant6$。§§3–7 与 §9 是为 $k\geqslant37$ 以及为对 $k$ 容许的数 $\Theta$ 而写的。除 §8 以及 §9.2 中对那一节势函数的求值之外，$\Theta$ 的容许性用在了 (3.1)、引理 4.5、推论 5.2 与引理 6.1 中，最后一处是通过不等式 $\Theta\leqslant\frac12k$。假设 $k\geqslant37$ 只用在下列地方：§9.1 中的不等式 $s>4.19k\geqslant4k+1$，它要求 $k\geqslant6$；命题 9.2 证明中的不等式 $s>4.19k\geqslant2k+3$，它在下面并不需要；定理 2.5 之后及其证明中的不等式 $\varrho^\dagger>1.5$，它要求 $k\geqslant27$，同样也不需要（见定理 A.36 的证明）；以及不等式 $h_k\leqslant\frac15$，定理 2.3 的第二个断言依赖于它。这些节中引用的本文之外的结果对 $k\geqslant6$ 成立：[11, Theorem 2.2] 对 $k\geqslant6$ 与一切实阶 $t\geqslant4$ 陈述，且带有任意权，因此 (7.1) 如 §7 所解释的那样可用；§4 对 $k\geqslant3$ 成立；而 §9.1 及以下所引用的 [7, 8, 34] 的结果在那里用于 $k\geqslant4$。在 §8 中，两个假设还在另外若干处被用到；该节由下面的引理 A.30 代替。

**参数。** 设 $\Theta$ 为实数，满足 $1<\Theta\leqslant\frac12k$ 且 $\sigma_k(\Theta)>0$。代替 (3.1)，我们假设

$$0<\delta_0<\tfrac{1}{40},\qquad 0<\varepsilon_2\leqslant\min\{\tfrac{1}{100},\delta_0\},\qquad 0<\gamma\leqslant\frac{1}{100k},\qquad 0<\varepsilon\leqslant\tfrac14\delta_0\sigma_k(\Theta);\tag{A.52}$$

于是 $\sigma(\Theta)$ 被 $\frac12\sigma_k(\Theta)$ 代替，而条件 $\delta_0<\frac12(1-\eta_k(\Theta))$ 被略去。其他参数按 §3.1 选取；特别地 (3.2) 成立，并且我们另外假设 $\eta\leqslant\gamma\varepsilon/(4k)$。在这些参数下，推论 5.2 对 $1<\theta\leqslant\Theta$ 成立，其中以 $\sigma_k(\theta)$ 代替 $(1-\eta_k(\theta))\sigma(\theta)$，对每个素因子都落在 $(p_1(k),X^{\varepsilon/(16k)}]$ 中的模数 $m$ 成立，其中 $p_1(k)$ 如引理 A.27(i)；这覆盖了引理 6.1 中所用的那些 $d\in\mathcal{D}$，因为它们的素因子都可用，从而当 $P$ 很大时它们超过 $p_0=L^3>p_1(k)$，而在那里它们至多为 $R=P^\eta\leqslant X^{\eta/(4\gamma)}\leqslant X^{\varepsilon/(16k)}$。的确，若 $m\leqslant X^{\theta/k}$，且 $q$ 是 $m^k$ 的一个满足 $q>X$ 的因子，则 $\vartheta\leqslant\theta/k\leqslant\frac12$ 且 $1<U\leqslant k\vartheta\leqslant\theta$，于是由引理 A.27(ii) 有 $\varsigma^\star(U,\vartheta)\geqslant\varsigma^\star(U,\theta/k)\geqslant\sigma_k(\theta)$；而引理 A.27(i)（取 $\omega=\varepsilon/(16k)$、并以 $\frac12\varepsilon$ 代替 $\varepsilon$）在证明中代替引理 4.5，因为 $10\omega<\frac12\varepsilon$。引理 A.27(i) 中的隐含常数至多为 $c(k,\varepsilon)^J$，如 §4 中那样，其中 $J$ 是 $m$ 的素因子个数：该引理取引理 4.3 与 A.14、推论 A.10 与 A.13、命题 A.15 中各指数中的最大者；在引理 A.14、推论 A.13 与命题 A.15 的证明中，数 $J$ 只通过形如 $c(k,\varepsilon)^J$ 的常数进入，而在引理 A.8、A.9 与推论 A.10 的证明中，它只通过等价整数类的个数 $(6k^5)^J$、常数 $C_1'=4k^J(k+1)^J$、引理 A.8 中的因子 $u^J$ 与 $d(r_2)\leqslant(k+1)^J$，以及只依赖于 $k$ 的因子进入，所有这些因子都只升到至多为 $1$ 的正幂（数 $(6k^5)^J$ 在引理 A.9 的根号之外以 $1$ 次幂出现）。因此，引理 6.1 对 $\frac32\leqslant\theta\leqslant\Theta$ 成立，其中以 $\sigma_k(\theta)$ 代替 $(1-\eta_k(\theta))\sigma(\theta)$。下面置

$$M(\theta):=\tfrac12(1-\delta_0)\sigma_k(\theta)\quad(1\leqslant\theta\leqslant\Theta),\qquad u_\Theta:=M(\Theta),$$
$$\theta(z):=\max\{\theta\in[1,\Theta]:\ M(\theta)\geqslant z\}\quad(0<z\leqslant\tfrac{13}{60}).$$

由引理 A.27(ii)，函数 $M$ 是正的、非增的且左连续的，并且 $M(1)=\frac14(1-\delta_0)>\frac{13}{60}$。所以 $\theta(z)$ 有定义，函数 $\theta(\cdot)$ 非增、取值于 $[1,\Theta]$，有 $M(\theta(z))\geqslant z$，且 $\theta(z)=\Theta$ 恰好当 $z\leqslant u_\Theta$。由 $\theta_k$ 的定义，我们有

$$\theta(z)=\min\{\Theta,\ \theta_k(2z/(1-\delta_0))\}\quad(0<z\leqslant\tfrac{13}{60}).\tag{A.53}$$

代替 (8.1)，我们有

$$\sigma_k(\theta(z))\geqslant2z+2\delta_0u_\Theta\geqslant2z+2\varepsilon\quad(0<z\leqslant\tfrac{13}{60}),\tag{A.54}$$

因为当 $z\geqslant u_\Theta$ 时 $\sigma_k(\theta(z))\geqslant2z/(1-\delta_0)\geqslant2z+2\delta_0z$，而当 $z<u_\Theta$ 时 $\sigma_k(\Theta)=2u_\Theta/(1-\delta_0)\geqslant2u_\Theta+2\delta_0u_\Theta$；此外由 (A.52) 有 $2\delta_0u_\Theta\geqslant\frac12\delta_0\sigma_k(\Theta)\geqslant2\varepsilon$。

**先验界。** 我们用 $(\Psi^\circ,\tau^\circ)$ 表示下列两对之一。第一种情形：$\Psi^\circ:=\Psi$ 在 $(0,\frac12]$ 上，其中 $\Psi(z)=2+\log\frac{1-z}{z}$ 如 §7 中那样，而 $\Psi^\circ(z):=1/z$ 对 $z>\frac12$，且 $\tau^\circ:=\tau_k$。第二种情形：$7\leqslant k\leqslant20$，而 $\Psi^\circ$ 与 $\tau^\circ$ 由 Vaughan 与 Wooley [38, §§9–22] 所列表的许可指数构成，具体如下。对 [38] 中 $k$ 所对应的表中记录的数，我们记 $\lambda_s=\lambda_s^{(k)}$（$3\leqslant s\leqslant S_k$）；这里

$$S_k=16,\ 20,\ 22,\ 26,\ 29,\ 32,\ 36,\ 40,\ 43,\ 47,\ 50,\ 54,\ 58,\ 62\qquad(k=7,8,\ldots,20).$$

对 $k=8$，最后一个数即 $\lambda_{20}$ 是在 [38, §10] 中通过 [38, §8] 的 $D_s$ 过程得到的；其余条目连同产生它们的迭代的参数 $\phi_1$ 一起给出（见 §A.11）。再令 $\lambda_0:=0$、$\lambda_1:=1$ 与 $\lambda_2:=2$。这些数在 [38, §2] 的意义下是许可指数：对每个 $\varepsilon'>0$ 存在 $\eta'>0$，使得方程

$$n_1^k+\cdots+n_s^k=n_{s+1}^k+\cdots+n_{2s}^k\qquad(n_i\in\mathcal{A}(Y,Z))$$

的解的个数在 $2\leqslant Z\leqslant Y^{\eta'}$ 时 $\ll Y^{\lambda_s+\varepsilon'}$。对 $s\leqslant2$ 这是平凡的，或由 Hua 引理得到，如 §7 中那样；对 $s\geqslant3$，[38, §8] 中说明所记录的数是在那里计算出的指数的上界。置

$$\Delta_s:=\lambda_s-2s+k\quad(0\leqslant s\leqslant S_k),\qquad z^{(s)}:=\tfrac12(\Delta_s-\Delta_{s+1})\quad(0\leqslant s<S_k),$$
$$\Psi_k^{\mathrm{VW}}(z):=\frac1k\min_{0\leqslant s\leqslant S_k}\Big(2s+\frac{\Delta_s}{z}\Big)\ (z>0),\qquad\tau_k^{\mathrm{VW}}:=\frac1{T_k},$$

其中 $k=7,8,\ldots,20$ 对应的数 $T_k$ 为

$$48.47,\quad 58.01,\quad 67.51,\quad 76.95,\quad 86.40,\quad 95.66,\quad 104.95,$$
$$114.19,\quad 123.40,\quad 132.60,\quad 141.78,\quad 150.95,\quad 160.07,\quad 169.18,$$

并令 $\Psi^\circ:=\Psi_k^{\mathrm{VW}}$ 且 $\tau^\circ:=\tau_k^{\mathrm{VW}}$。第一种情形我们置 $\zeta^\circ:=\frac{13}{60}$，第二种情形置 $\zeta^\circ:=\frac15$。下列事实由 §10.4 的程序以精确有理算术验证：

(V1) 序列 $(\lambda_s)_{0\leqslant s\leqslant S_k}$ 是凸的，且 $\lambda_{s+1}-\lambda_s<2$，$\Delta_{S_k}>0$；

(V2) $\lambda_k-\lambda_{k-1}\leqslant\frac85$，等价地 $z^{(k-1)}\geqslant\frac15$；

(V3) 取 $u:=k-1$，有 $\tau_k^{\mathrm{VW}}<(k-2\Delta_u)/(4u^2)$。

这里 $\Delta_s$ 以方程每侧的变量个数 $s$ 为下标；它就是 §9.1 与下文引理 A.29(iii) 中记作 $\Delta_{2s}$ 的指数，那里的下标是矩的阶 $2s$。由 (V1)，数 $\Delta_s$ 为正且递减，数 $z^{(s)}$ 为正且不随 $s$ 增大，而定义 $\Psi_k^{\mathrm{VW}}(z)$ 的最小值在 $z^{(s)}\leqslant z\leqslant z^{(s-1)}$ 时于 $s$ 处取到，其中 $z^{(-1)}:=\infty$ 且 $z^{(S_k)}:=0$；注意 $z^{(0)}=\frac12$，故 $\Psi_k^{\mathrm{VW}}(z)=1/z$ 对 $z\geqslant\frac12$ 成立。数 $T_k$ 是 $4u^2/(k-2\Delta_u)$ 的向上取整值；例如 $1/\tau_{17}=153.47\ldots$，而 $T_{17}=141.78$。

**引理 A.29.** 设 $k\geqslant6$，并设 $(\Psi^\circ,\tau^\circ)$ 如上。

(i) 函数 $\Psi^\circ$ 在 $(0,\infty)$ 上连续、递减且局部 Lipschitz 连续，并且对 $z\geqslant\frac12$ 有 $\Psi^\circ(z)=1/z$。函数 $\mathfrak{g}^\circ(z):=-z\frac{d}{dz}\Psi^\circ(z)$ 几乎处处满足 $0\leqslant\mathfrak{g}^\circ\leqslant\Psi^\circ$，且

$$\Psi^\circ(z)-\mathfrak{g}^\circ(z)\geqslant2\qquad\text{对几乎所有的 }z\in(0,\zeta^\circ].\tag{A.55}$$

特别地 $\Psi^\circ\geqslant2$ 在 $(0,\zeta^\circ]$ 上。

(ii) 设 $0<z_\ast\leqslant\frac12$。在引理 7.1 的情形下，对一切 $z=\lambda/x\geqslant z_\ast$ 有 $D(X,W)\ll P^{k\lambda\Psi^\circ(z)+\varepsilon}$。

(iii) §9.1 中 (B1) 的容许指数 $\Delta_{2w}$ 可以这样选取，使得 $\tau(k)\geqslant\tau^\circ$。

**证明.** (i) 第一种情形，$\mathfrak{g}^\circ(z)$ 在 $z<\frac12$ 时等于 $1/(1-z)$，在 $z>\frac12$ 时等于 $1/z$。所以 $\Psi^\circ-\mathfrak{g}^\circ$ 在 $z>\frac12$ 时为零，而在 $z<\frac12$ 时等于 $\Psi(z)-\frac{1}{1-z}$，后者递减，在 $z=\frac12$ 处为零，且对 $z\leqslant\frac{13}{60}$ 至少为 $2+\log\frac{47}{13}-\frac{60}{47}>2$。第二种情形设 $z^{(s)}<z<z^{(s-1)}$。则

$$\mathfrak{g}^\circ(z)=\frac{\Delta_s}{kz}\geqslant0\qquad\text{且}\qquad\Psi^\circ(z)-\mathfrak{g}^\circ(z)=\frac{2s}{k}\geqslant0,$$

并且若 $z<\frac15$，则由 (V2) 有 $s\geqslant k$。由 (V1)，每个函数 $2s+\Delta_s/z$ 都是递减的，因此它们的最小值也递减。

(ii) 第一种情形，当 $z\leqslant\frac12$ 时这是引理 7.1；当 $z\geqslant\frac12$ 时这是平凡界 $D(X,W)\leqslant X^k=P^{kx}$，因为 $k\lambda\Psi^\circ(z)=kx$。第二种情形设 $0\leqslant s\leqslant S_k$ 且 $a\in\mathcal{W}(X)$。由于 $|a(n)|\leqslant1$，$F_a$ 的 $2s$ 阶均值至多是上面展示的方程在 $n_i\in\mathcal{A}(X,R)$ 时的解的个数。所以当 $\eta$ 很小时，它在 $a$ 上一致地 $\ll X^{2s-k+\Delta_s+\varepsilon'}$，因为 $R\leqslant X^{\eta/\gamma}$；而把引理 7.1 证明中的论证以 $v=2s$ 应用，给出 $D(X,W)\ll W^{2s}X^{\Delta_s}P^{\varepsilon/2}=P^{\lambda(2s+\Delta_s/z)+\varepsilon/2}$。剩下只需选取使指数最小的 $s$。

(iii) 第一种情形这是 (B1)。第二种情形 $7\leqslant k\leqslant20$；令 $u:=k-1$，于是 $\Delta_u=\lambda_u-2u+k$。对 $1\leqslant R'\leqslant P$，$f(\cdot;P,R')$ 的 $2u$ 阶均值是上面展示的方程在 $n_i\in\mathcal{A}(P,R')$ 时的解的个数，而当 $R'\leqslant P^{\eta'}$ 时它 $\ll P^{\lambda_u+\varepsilon'}=P^{2u-k+\Delta_u+\varepsilon'}$。所以 $\Delta_u$ 是 $2u$ 阶矩的容许指数，而 $\tau(k)$ 定义中的项 $w=u$ 给出 $\tau(k)\geqslant(k-2\Delta_u)/(4u^2)>\tau^\circ$，由 (V3)。$\square$

**引理 A.30（势函数）.** 设 $k\geqslant6$，设 $(\Psi^\circ,\tau^\circ)$ 如上，并设 $\Theta$、各参数与函数 $\theta(\cdot)$ 如"参数"一段中那样。设 $u$ 与 $z_0$ 为实数，满足

$$0<u\leqslant z_0<\tfrac12\zeta^\circ\qquad\text{且}\qquad\theta(z_0)\geqslant\tfrac32,$$

并设 $\mathcal{G}$ 是 $(0,\infty)$ 上的实函数，具有以下性质：

(G1) $\mathcal{G}(z)=\Psi^\circ(z)$ 对 $z\geqslant z_0$；

(G2) $\mathcal{G}$ 非增且局部 Lipschitz 连续，并且对几乎所有的 $z\in(0,z_0)$ 有 $-z\mathcal{G}'(z)\leqslant\mathcal{G}(z)-2$；

(G3) 只要 $0<z<z_0$ 且 $z'\geqslant z/\bigl(1-\theta(z)/((1+\varepsilon_2)k)\bigr)$，就有 $\mathcal{G}(z')\leqslant\mathcal{G}(z)-\frac{2}{k}$。

对 $\gamma\leqslant x\leqslant1$ 置 $\Phi(x,\lambda):=k\lambda\mathcal{G}(\max\{\lambda,\gamma u\}/x)$（$\lambda>0$）与 $\Phi(x,0):=0$，并令 $\mathcal{G}_\gamma:=\mathcal{G}(\gamma u)$。

(i) 对 $\gamma\leqslant x\leqslant1$，函数 $\lambda\mapsto\Phi(x,\lambda)$ 与 $\lambda\mapsto\mathcal{G}_\gamma k\lambda-\Phi(x,\lambda)$ 在 $[0,\infty)$ 上非降，且函数 $\lambda\mapsto\Phi(x,\lambda)-2k\lambda$ 在 $[0,\zeta^\circ x]$ 上非降。

(ii) 设 $\gamma\leqslant x\leqslant1$ 与 $\lambda\geqslant0$，假设 $z:=\lambda/x<z_0$，置 $\theta:=\theta(z)$，并设 $(1+\varepsilon_2)^{-1}\theta x/k\leqslant y\leqslant\min\{\theta x/k,\ x-\gamma\}$。则 $\Phi(x,\lambda)-\Phi(x-y,\lambda)\geqslant2\lambda$。

(iii) 当 $\eta$ 充分小时，命题 8.3 的断言对此函数 $\Phi$ 成立。

(i) 与 (ii) 就是引理 8.1(ii) 与 (iii) 在命题 8.3 证明中所用形式下的断言；$z_0$ 起 $z_c$ 的作用，$u$ 起 $u_\Theta$ 的作用。

**证明.** (i) 令 $\mathfrak{g}(z):=-z\mathcal{G}'(z)$（几乎处处有定义且非负），$\mathfrak{h}(z):=z\mathcal{G}(z)$。函数 $\mathfrak{h}$ 局部 Lipschitz 连续，且几乎处处 $\mathfrak{h}'=\mathcal{G}-\mathfrak{g}$。由 (G1) 与引理 A.29(i)，在 $(z_0,\infty)$ 上几乎处处有 $\mathcal{G}-\mathfrak{g}=\Psi^\circ-\mathfrak{g}^\circ\geqslant0$；而在 $(z_0,\zeta^\circ)$ 上几乎处处有 $\mathcal{G}-\mathfrak{g}\geqslant2$；由 (G2)，后者在 $(0,z_0)$ 上也成立。因此几乎处处 $0\leqslant\mathfrak{h}'\leqslant\mathcal{G}$，且 $\mathfrak{h}'\geqslant2$ 在 $(0,\zeta^\circ)$ 上几乎处处成立。此外对 $z\leqslant\zeta^\circ$ 有 $\mathcal{G}(z)\geqslant\mathcal{G}(\zeta^\circ)=\Psi^\circ(\zeta^\circ)\geqslant2$。现在固定 $x$。对 $0\leqslant\lambda\leqslant\gamma u$，函数 $\Phi(x,\lambda)=k\lambda\mathcal{G}(\gamma u/x)$ 是线性的，其斜率介于 $2k$ 与 $\mathcal{G}_\gamma k$ 之间，因为 $\gamma u\leqslant\gamma u/x\leqslant u<\zeta^\circ$。对 $\lambda\geqslant\gamma u$ 有 $\Phi(x,\lambda)=kx\,\mathfrak{h}(\lambda/x)$，它是 $\lambda$ 的局部 Lipschitz 连续函数，其导数 $k\mathfrak{h}'(\lambda/x)$ 几乎处处介于 $0$ 与 $k\mathcal{G}(\lambda/x)\leqslant\mathcal{G}_\gamma k$ 之间，而对几乎所有的 $\lambda<\zeta^\circ x$ 至少为 $2k$。局部 Lipschitz 连续函数是其导数的积分，于是 (i) 得证。

(ii) 令 $z_1:=\max\{\lambda,\gamma u\}/x$，$z_1':=\max\{\lambda,\gamma u\}/(x-y)=z_1/(1-y/x)$。由于 $0<y\leqslant x-\gamma$，有 $x>\gamma$，从而 $\gamma u/x<u\leqslant z_0$；于是 $z\leqslant z_1<z_0$。由于 $\theta(\cdot)$ 非增，有

$$\frac{y}{x}\geqslant\frac{\theta(z)}{(1+\varepsilon_2)k}\geqslant\frac{\theta(z_1)}{(1+\varepsilon_2)k},\qquad\text{从而}\qquad z_1'\geqslant\frac{z_1}{1-\theta(z_1)/((1+\varepsilon_2)k)}.$$

在 $z_1$ 处应用 (G3) 即得 $\mathcal{G}(z_1')\leqslant\mathcal{G}(z_1)-\frac{2}{k}$，亦即

$$\Phi(x,\lambda)-\Phi(x-y,\lambda)=k\lambda\bigl(\mathcal{G}(z_1)-\mathcal{G}(z_1')\bigr)\geqslant2\lambda.$$

(iii) 我们遵循命题 8.3 即引理 8.4 的证明，以 $z_0$ 代替 $z_c$、以 $u$ 代替 $u_\Theta$；函数 $\mathfrak{n}$ 与数 $\mathfrak{B}_m$、$\Upsilon$ 按那里的方式定义，而从引理 8.4 推出命题 8.3 的推导不变。常数 $C_3$ 现在取为引理 A.29(ii) 在 $z_\ast:=z_0$ 时的隐含常数，并且 $\eta$ 取得足够小，使得该引理在 $z_\ast=z_0$ 时适用，此外再加上 §3.1 的要求。情形 1 不变。情形 2 现在是 $x>4\gamma$ 且 $z\geqslant z_0$ 的情形。于是 $\lambda=zx\geqslant z_0\gamma\geqslant\gamma u$，从而由 (G1) 有 $\Phi(x,\lambda)=k\lambda\Psi^\circ(z)$；当 $z\leqslant\frac12$ 时断言是引理 A.29(ii) 取 $z_\ast=z_0$，当 $z>\frac12$ 时是平凡界。情形 3 是 $x>4\gamma$ 且 $z<z_0$。这里 $\theta=\theta(z)\in[\frac32,\Theta]$，因为 $\theta(\cdot)$ 非增且 $\theta(z_0)\geqslant\frac32$，而 $\Theta\leqslant\frac12k$，所以 (8.7) 成立。由 (A.54) 有 $W^2=X^{2z}\leqslant X^{\sigma_k(\theta)-2\varepsilon}$，且 $W\leqslant X^{1/9}$，因为 $z<z_0<\frac12\zeta^\circ\leqslant\frac{13}{120}$；所以引理 6.1 以"参数"一段所述的形式适用，并给出 (6.1)。(6.1) 的两项按引理 8.4 的证明来估计。对第二项使用引理 8.2，该引理关于 $\mathcal{G}$ 的假设由 (G1)、(G2) 与引理 A.29(i) 成立（如 (i) 的证明所示），并以本引理的部分 (i) 代替引理 8.1(ii)；$l>L^3$ 上的和 $\sum l^{-k/3}$ 很小，因为 $k>3$。对第一项用部分 (i) 与 (ii) 代替引理 8.1(ii) 与 (iii)。此外还需要不等式 $\lambda'\leqslant\frac15x$ 与 $\lambda^+/(x-y_d)\leqslant\zeta^\circ$，第二个代替引理 8.4 证明中的界 $\frac15$；它们对大 $P$ 成立，因为 $\lambda'\leqslant zx+\log2/L$ 且 $\lambda^+/(x-y_d)\leqslant2z+\log(16L)/(2\gamma L)$，而 $z<z_0<\frac12\zeta^\circ\leqslant\frac{13}{120}$，且 $z_0$ 不依赖于 $P$。$\square$

#### A.5. 具有最大步长的势函数与大 $k$（A potential with a largest step, and large k）

我们两个势函数中的第一个是 §8 中那个的类似物。设 $k\geqslant37$，设 $\tau_k=1/(9.027901\,k)$ 如 §2，并置 $\Theta_k:=\theta_k(2\tau_k)$；于是由引理 A.27(iii) 有 $\Theta_k\geqslant\frac94$。状态的改变将在我们称为**种子**（seed）的点 $z_k$ 处进行：满足 $\frac{1}{10}\leqslant z_\star\leqslant\frac{41}{382}$ 的数 $z_\star$ 称为 $k$ 的种子，如果存在数 $c>0$ 使得

$$\theta_k(t)\geqslant2-t+c(2z_\star-t)\qquad(2z_\star-c\leqslant t\leqslant2z_\star).\tag{A.56}$$

也就是说，在 $t=2z_\star$ 处，长度为 $\theta_k(t)$ 的一步至少与 $2-t$ 一样长——后者是 $\Psi(z)=2+\log\frac{1-z}{z}$ 中两项与下面积分中的项相平衡时的长度——而在此点左侧，它以正速率追赶 $2-t$。数 $\frac{1}{10}$ 对每个 $k\geqslant37$ 都是种子，取 $c=\frac{1}{20}$：由引理 A.27(iii) 有 $\sigma_k(3-6t)\geqslant t$，从而对 $\frac18\leqslant t\leqslant\frac14$ 有 $\theta_k(t)\geqslant3-6t=2-t+5(\frac15-t)$。在引理 A.32 中我们将证明 $\frac{41}{382}$ 对每个 $k\geqslant5000$ 都是种子，并置

$$z_k:=\tfrac{1}{10}\ (37\leqslant k<5000),\qquad z_k:=\tfrac{41}{382}\ (k\geqslant5000).$$

对满足 $\frac94\leqslant\Theta\leqslant\Theta_k$ 的实数 $\Theta$，置

$$\mathcal{Y}_k(\Theta):=k\Big(\Psi(z_k)+2\int_{\tau_k}^{z_k}\frac{dv}{v\min\{\Theta,\theta_k(2v)\}}\Big)-\log\frac{z_k}{\tau_k},\qquad\text{其中 }\Psi(z)=2+\log\frac{1-z}{z}.$$

数 $\mathcal{Y}_k(\Theta)$ 关于 $\Theta$ 非增；当 $\Theta=\Theta_k$ 时被积函数中的最小值等于 $\theta_k(2v)$。项 $-\log(z_k/\tau_k)=-\log(9.027901\,k\,z_k)$ 在 $k<5000$ 时约为 $-\log(0.90k)$，在 $k\geqslant5000$ 时约为 $-\log(0.97k)$；它在定理 2.3 中没有对应项：它来自势函数中各步的精确长度（见定理 A.31 证明之后的注记）。

**定理 A.31.** 设 $k\geqslant37$ 且 $\frac94\leqslant\Theta\leqslant\Theta_k$，并设 $z_k$ 是 $k$ 的种子。

(i) 有 $G(k)\leqslant\lfloor\mathcal{Y}_k(\Theta)\rfloor+1$。

(ii) 当在定理 2.4 与 2.5 中处处以 $\mathcal{Y}_k(\Theta)$ 代替数 $k(C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta))$ 时，这两个定理对 $k$ 与 $\Theta$ 成立。

(iii) 当把关于 $s_0$ 的条件换成

$$2s_0>\mathcal{Y}_k(\Theta)-\frac{2k}{\Theta'}\Big(1+\log\frac{9.027901\,\Theta'b}{2}\Big),\qquad\text{其中 }\Theta':=\frac{\Theta}{1-\Theta/(2k)}$$

时，定理 2.7 对 $k$ 与 $\Theta$ 成立。

在这些陈述中，$\Theta$ 不必在定义 2.2 的意义下容许。任何在 $[2\tau_k,2z_k]$ 上满足 $\tilde\theta\leqslant\theta_k$ 的正函数 $\tilde\theta$ 都给出 $\mathcal{Y}_k(\Theta)$ 的一个上界，即在积分中以 $\tilde\theta$ 代替 $\theta_k$ 所得的数；并且它表明 $\tilde\theta(2\tau_k)\leqslant\Theta_k$。定理将以这种方式应用。对 $k\leqslant5000$，部分 (i) 与 (ii) 被定理 A.36 取代；我们对 $k\geqslant5000$ 使用它们（命题 A.33），而部分 (iii) 对所有 $k\geqslant37$ 使用（§A.8）。

**证明.** 我们以定理中的 $k$ 与 $\Theta$ 逐节复核 §§3–11。在这些节中，§3.1 与 §11 开头所作"$\Theta$ 对 $k$ 容许"的假设被替换为 $\frac94\leqslant\Theta\leqslant\Theta_k$。该假设曾用于 (3.1)；引理 4.5、推论 5.2 与引理 6.1；整个 §8.1 以及引理 8.1 与命题 8.3（即引理 8.4）的证明中，即用于 $M$ 的正性与严格单调性、(8.1)、(8.2) 与 (8.3)、不等式 $2\varepsilon\leqslant\delta_0\sigma(\Theta)$，以及不等式 $\theta\leqslant\Theta<\sqrt{k}\leqslant\frac12k$（该不等式也用于引理 6.1 与 §4 末尾）；还用于引理 8.1(i)，它被 §§9.2、11.1 与 11.3 引用。我们有 $\Theta\leqslant\Theta_k\leqslant\frac12k$ 且 $\sigma_k(\Theta)\geqslant\sigma_k(\Theta_k)\geqslant2\tau_k>0$。因此 §A.4 关于参数的那一段适用：参数满足 (A.52)，推论 5.2 与引理 6.1 以其所述形式成立，且 $M$、$u_\Theta$ 与 $\theta(\cdot)$ 按那里的方式定义。

**势函数。** 设 $c>0$ 为使 (A.56) 在 $z_\star=z_k$ 时成立的数，并置

$$\eta:=\frac{(1+c)\delta_0+2\varepsilon_2}{c},\qquad z_c:=z_k-\eta,\qquad \theta_0:=2(1+\varepsilon_2)(1-z_c),\qquad t_c:=\frac{2z_c}{1-\delta_0}.$$

我们可以假设 $\delta_0$ 与 $\varepsilon_2$ 足够小，使得 $\eta\leqslant\min\{\frac12c,\frac{1}{100}\}$。由于 $\eta\geqslant\delta_0\geqslant\delta_0z_k$，有 $t_c\leqslant2z_k$ 且

$$2z_k-t_c=\frac{2\eta-2\delta_0z_k}{1-\delta_0}\geqslant2\eta-2\delta_0,$$

又 $t_c\geqslant2z_c\geqslant2z_k-c$。所以 (A.56) 给出

$$\theta_k(t_c)\geqslant2-2z_k+(1+c)(2z_k-t_c)\geqslant2-2z_k+2\eta+2c\eta-2(1+c)\delta_0=2-2z_k+2\eta+4\varepsilon_2\geqslant\theta_0,$$

因为 $\theta_0=2-2z_k+2\eta+2\varepsilon_2(1-z_c)$。由 $\theta_k$ 的定义与 $\sigma_k$ 的左连续性推出 $\sigma_k(\theta_0)\geqslant t_c$，等价地 $M(\theta_0)\geqslant z_c$；且 $\theta_0<\frac94\leqslant\Theta$。因此 $\theta(z_c)\geqslant\theta_0$，从而 (8.2) 成立，且 $\theta_0\geqslant2(1-\frac{41}{382})>1.78$。此外 $z_c\geqslant\frac{1}{10}-\frac{1}{100}$，而由引理 A.27(iii) 有 $u_\Theta\leqslant M(\frac94)\leqslant\frac12\sigma_k(\frac94)\leqslant\frac{271}{3888}<0.07$，且 $z_c<z_k\leqslant\frac{41}{382}<\frac{13}{120}$。代替 (8.3)，我们使用不等式 $u_\Theta<z_c<\frac{13}{120}$、$\tau_k<z_c$ 与 $u_\Theta\leqslant\frac15$；(8.3) 的其余内容都不需要。我们按 §8.1 定义 $\mathcal{G}$，但作一处改动：对 $0<z\leqslant z_c$ 置

$$\mathcal{G}(z):=\mathcal{G}(z_c)+\int_z^{z_c}\Big(\frac{2(1+\varepsilon_2)}{\theta(v)}-\frac1k\Big)\frac{dv}{v},\qquad\text{相应地}\qquad c_\Theta:=\frac{2(1+\varepsilon_2)}{\Theta}-\frac1k$$

用于 (8.4)。被积函数为正，因为 $\theta(v)\leqslant\frac12k$，且它比 §8.1 中的那个更小。项 $-\frac1k$ 表示：长度为 $y$ 的一步把比 $z=\lambda/x$ 换成 $z/(1-y/x)$，而后者大于 $z(1+y/x)$。函数 $\theta(\cdot)$ 是单调的，因此除一个可数集外连续；在每个连续点 $z<z_c$ 处函数 $\mathcal{G}$ 可微，且

$$\mathfrak{g}(z):=-z\mathcal{G}'(z)=\frac{2(1+\varepsilon_2)}{\theta(z)}-\frac1k.$$

我们验证引理 A.30 的假设（第一种情形），取 $z_0:=z_c$、$u:=u_\Theta$。如刚才所示，有 $u_\Theta<z_c<\frac12\zeta^\circ$ 且 $\theta(z_c)\geqslant\theta_0>\frac32$，而 (G1) 由 $\mathcal{G}$ 的定义成立。函数 $\mathcal{G}$ 非增且局部 Lipschitz 连续。对几乎所有 $z<z_c$ 有 $\mathfrak{g}(z)\leqslant2(1+\varepsilon_2)/\theta_0\leqslant\frac{2.02}{1.78}<1.14$，而 $\mathcal{G}(z)\geqslant\Psi(z_c)\geqslant\Psi(\frac{13}{120})>4.1$；这给出 (G2)。为证 (G3)，设 $0<z<z_c$，置 $\theta:=\theta(z)$、$w_0:=\theta/((1+\varepsilon_2)k)$、$z':=z/(1-w_0)$；由于 $\mathcal{G}$ 非增，只需考虑这个数 $z'$。这里 $0<w_0\leqslant\frac12$，故 $z'\leqslant2z<2z_c$。对 $0\leqslant w<1$ 有

$$-\log(1-w)\geqslant\frac{2w}{2-w},$$

因为两边在 $w=0$ 处为零，而两边之差有导数 $w^2/((1-w)(2-w)^2)$。因此 $\log(z'/z)\geqslant2w_0/(2-w_0)$。另一方面，对几乎所有 $v\in(z,z')$ 有

$$\mathfrak{g}(v)\geqslant\frac{2(1+\varepsilon_2)}{\theta}-\frac1k=\frac{2-w_0}{kw_0}:$$

若 $v<z_c$，这成立是因为 $\theta(v)\leqslant\theta$；而若 $z_c<v<2z_c$，则由 (8.2) 有 $\mathfrak{g}(v)=1/(1-v)\geqslant1/(1-z_c)$，且不小于 $2(1+\varepsilon_2)/\theta(z_c)\geqslant2(1+\varepsilon_2)/\theta$。因此

$$\mathcal{G}(z)-\mathcal{G}(z')=\int_z^{z'}\mathfrak{g}(v)\frac{dv}{v}\geqslant\frac{2-w_0}{kw_0}\cdot\frac{2w_0}{2-w_0}=\frac2k,$$

这就是 (G3)。于是引理 A.30 适用：引理 8.1 的部分 (ii) 与 (iii) 以其所用形式成立，命题 8.3 也成立。引理 8.1 的部分 (iv) 以同样的证明成立。该证明只通过三条性质用到 $(0,z_c)$ 上的函数 $\mathfrak{g}$：它非降、至多为 $2(1+\varepsilon_2)/\theta(z_c)$、且至少为 $c_\Theta$。此外它还要求 $\Theta\geqslant\frac94$ 且 $\mathcal{G}$ 是其导数的积分。该引理的部分 (i) 不需要：由 $\mathcal{G}$ 的定义，有

$$\mathcal{G}(u_\Theta)=\Psi(z_c)+\int_{u_\Theta}^{z_c}\Big(\frac{2(1+\varepsilon_2)}{\theta(v)}-\frac1k\Big)\frac{dv}{v}.\tag{A.57}$$

推论 8.5 的证明不变。

**§9 与 §11。** 这些节只通过引理 8.1(iv)、推论 8.5、(8.3) 以及数 $\mathcal{G}(u_\Theta)$、$u_\Theta$ 与 $c_\Theta$ 用到势函数。所以它们照原样适用，而 §§9.2–9.4 与 §11.3 中的证明表明：当 $\delta_0$ 与 $\varepsilon_2$ 趋于 $0$ 时，定理 2.3、2.4 与 2.5 的断言在把数 (9.3) 的上极限代替 $k(C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta))$ 后成立；且当 $2s_0$ 超过 $k(\mathcal{G}(u_\Theta)+a_*(b))$ 的上极限时，定理 2.7 成立。（在 §9.2 中用到不等式 $c_\Theta\leqslant1$；它对新数 $c_\Theta$ 也成立。）剩下只需计算这些极限。我们有 $z_c\to z_k$ 与 $c_\Theta\to\frac2\Theta-\frac1k=\frac{2}{\Theta'}$（其中 $\Theta'$ 如 (iii)），且 $u_\Theta\to\bar u:=\frac12\sigma_k(\Theta)$，其中 $\bar u\geqslant\tau_k$。由 (A.53)，当 $\delta_0$ 减至 $0$ 时数 $\theta(v)$ 不减少，且除一个可数集外对所有 $v$ 趋于 $\min\{\Theta,\theta_k(2v)\}$，因为 $\theta_k$ 单调。在 (A.57) 的积分范围上，由 (8.2) 被积函数至多为 $\frac{2.02}{1.78v}$，且 $v\geqslant u_\Theta\geqslant\frac{39}{80}\sigma_k(\Theta)$。由控制收敛，数 (9.3) 因此趋于

$$k\Big(\Psi(z_k)+\int_{\bar u}^{z_k}\Big(\frac{2}{\min\{\Theta,\theta_k(2v)\}}-\frac1k\Big)\frac{dv}{v}+\Big(\frac2\Theta-\frac1k\Big)\log\frac{\bar u}{\tau_k}\Big)=\mathcal{Y}_k(\Theta);$$

最后一个等式成立是因为对 $\tau_k\leqslant v\leqslant\bar u$ 有 $\theta_k(2v)\geqslant\Theta$。类似地，由 (8.11)，$a_*(b)$ 趋于 $\frac2{\Theta'}\big(\log\frac{\bar u}{\tau_k}-1-\log\frac{9.027901\Theta'b}{2}\big)$，于是 $k(\mathcal{G}(u_\Theta)+a_*(b))$ 趋于 (iii) 中条件的右端。$\square$

新出现的项 $-\log(z_k/\tau_k)$ 之所以出现，是因为在 §8 中，长度为 $\theta$ 的一步被看作与长度为 $\theta'=\theta/(1-\theta/(2k))$ 的一步同样有效：有 $\frac{2}{\theta'}=\frac2\theta-\frac1k$。如果在 (G3) 的证明中保留对数而不取其下界，则被积函数 $2/\theta-1/k$ 会变成 $2/(-k\log(1-\theta/k))$，其中 $\theta=\min\{\Theta,\theta_k(2v)\}$。用由定义 A.25 计算 $\theta_k$ 的数值求积表明，对 $\Theta=\Theta_k$，这会把 $\mathcal{Y}_k(\Theta_k)$ 分别降低 $0.068$、$0.046$、$0.018$ 与 $0.008$（对应 $k=37,100,1000,5000$）；我们宁可取较简单的表达式，而且 §A.6 的递推无论如何都会把各步的精确长度考虑进去。

当 $\sigma_k(\Theta)=2\tau_k$ 时，最大步所能获得的节省是 Weyl 指数的两倍，此时 $\mathcal{Y}_k(\Theta)$ 等于势函数的极限在 $\tau_k$ 处的值乘以 $k$，与 §2.2 末尾的注记一致。定理 2.3 中的项 $W_k(\Theta)$ 对应于积分在 $\theta_k(2v)>\Theta$ 的范围上的部分。

**大 $k$。** 现在我们借助引理 A.28 的链，对 $k\geqslant5000$ 使定理 A.31 的界变为显式。设 $D_\star=D_\star(k)$ 为使 $D^2+6D+32\leqslant k$ 的最大整数 $D$，设 $D_M=D_M(k)$ 为使 $2D^2+11D+57\leqslant\sqrt{k}$ 的最大整数 $D$，并设 $D_Q=D_Q(k)$ 为使 $(2D+1)(2D+6)\leqslant k$ 的最大整数 $D$。则 $D_\star=\lfloor\sqrt{k-23}\rfloor-3$；此外对 $k\geqslant5000$ 有 $D_\star\geqslant67$、$D_M\geqslant47$ 与 $D_Q\geqslant33$，且 $D_Q<D_M\leqslant D_\star$。对 $D\geqslant3$，设 $p_D$、$\phi_{D,\iota}$（$0\leqslant\iota\leqslant2$）与 $t_D^{(\iota)}$ 如 §A.3，并置

$$\gamma_{D,1}:=\frac{(D+1)(5D+3)}{3D+1},\qquad \gamma_{D,2}:=\frac{(D+1)(10D+7)}{7D+4}.$$

再令 $q_3:=\frac{3}{52}$，并对 $D\geqslant4$ 令 $q_D:=1/(D^2+2D+2)$（若 $D<D_M$），$q_D:=p_{D+1}$（若 $D\geqslant D_M$）。对 $p_{D_Q}<t\leqslant\frac{17}{190}$，设 $\gamma^\star(t)$ 是 $\theta^\star$ 的含 $t$ 的线性片段所对应的数（表 7 与 (A.51)，端点归于其左侧的片段）：在片段 $6-36t$ 上 $\gamma^\star(t):=3$；在片段 $\phi_{D,\iota}$ 与 $\phi^\sharp_{D,\iota}$（$\iota\in\{1,2\}$）上 $\gamma^\star(t):=\gamma_{D,\iota}$；在片段 $\phi_{D,0}$ 上 $\gamma^\star(t):=D+1$；在片段 $\phi^\sharp_{D,3}$ 上 $\gamma^\star(t):=\gamma_{D,2}$；例外的是，在 $3\leqslant D\leqslant5$ 的片段 $\phi^\sharp_{D,2}$ 上 $\gamma^\star(t):=(D+1)(12D+7)/(6D)$。

**引理 A.32.** 设 $k\geqslant5000$，并置 $\Theta:=D_\star/(1+D_\star/k)$。则 $\Theta\leqslant\Theta_k$，数 $\frac{41}{382}$ 是 $k$ 的种子，且

$$\theta_k(t)\geqslant\begin{cases}\theta^\star(t), & \frac{17}{190}<t\leqslant\frac{41}{191},\\[2pt] \theta^\star(t)/(1+\gamma^\star(t)/k), & p_{D_Q}<t\leqslant\frac{17}{190},\\[2pt] \phi_{D,\iota}(t)/(1+\gamma_{D,\iota}/k), & t_D^{(\iota)}<t\leqslant p_D,\ 3\leqslant D\leqslant D_Q,\ \iota\in\{1,2\},\\[2pt] (D+1)(1-Dt)/(1+\frac{D}{k}), & q_D<t\leqslant p_D,\ 4\leqslant D<D_\star,\\[2pt] \phi_{D,0}(t)/(1+\frac{D+1}{k}), & p_{D+1}<t\leqslant q_D,\ 3\leqslant D<D_M,\\[2pt] \Theta, & 0<t\leqslant p_{D_\star}.\end{cases}$$

例如，第二行给出 $\theta_k(t)\geqslant(6-36t)/(1+\frac{3}{k})$ 对 $\frac34<t\leqslant\frac{17}{190}$，以及 $\theta_k(t)\geqslant(168-1104t)/(25+\frac{2150}{9k})$ 对 $\frac{1}{12}<t\leqslant\frac34$ 与 $\theta_k(t)\geqslant(104-336t)/(25+\frac{148}{k})$ 对 $\frac{3}{52}<t\leqslant\frac{1}{12}$；第二行中的片段 $\phi_{D,\iota}$ 与 $\phi_{D,0}$ 分别由第三行与第五行覆盖。

**证明.** 设 $\theta$ 表示给定 $t$ 时右端的数，$\vartheta:=\theta/k$。所有情形下 $\theta<D_\star\leqslant\sqrt{k}-3$，故 $\vartheta<k^{-1/2}<0.0142$；此外对 $t>\frac{1}{20}$ 有 $\theta<4$，故 $\vartheta<0.0008$，但第二行的片段 $\phi^\sharp_{4,2}$ 例外，那里 $\theta<\frac{65}{16}$；在第三行中 $\theta<D+\frac12$（下面将会证明），而在第二行中当 $t\leqslant p_D$ 时由 (A.50) 有 $\theta<D+\frac76$，且 $D_Q<D_\star$。我们应用引理 A.28(iii)。令 $\check t_3:=(k+18)/(12k+126)$；则 $\frac{1}{12}<\check t_3<\frac34$，因为 $k\geqslant118$；又因 $2D^2+11D+57>D^2+6D+32$ 有 $D_M\leqslant D_\star$，而 $D_Q<D_M$，因为对 $D\geqslant6$ 有

$$2(D+1)^2+11(D+1)+57\leqslant(2D+1)(2D+6).$$

**词。** 第一行中 $\theta=(P_w-t)/\kappa_w$，其中 $w$ 是表 6 中以引理 A.26 命名的十六个词之一。这些词对 $k$ 容许，且 $\kappa_w(k-E_w+1)\geqslant1$，因为 $\kappa_w\geqslant\frac{4}{49}$ 且 $E_w\leqslant9$；所以只要 $\vartheta\leqslant\vartheta_w$，$P_{w,2}$ 就有定义。对以 A 开头的十二个词，这成立，因为 $\vartheta_w\geqslant\frac{2}{435}>0.0008$；对以 B 开头的四个词，有 $\vartheta_w=\frac12$ 且 $c_w\leqslant113$，故 $1+c_w\vartheta<1.1<2-2t=R_0(t)$。于是若 $w$ 以 A 开头，可用链 $P_{w,2}$；若 $w$ 以 B 开头，可用链 $(1,R_0(t)],P_{w,2}$。条件 $\theta\leqslant R_{w,2}(t)$ 可写成 $(k\gamma_2+\delta_2)\vartheta\leqslant P_w-t$，而 $k\gamma_2+\delta_2=k\kappa_w$，故它可写成 $\theta\leqslant(P_w-t)/\kappa_w$。

**种子。** 取 $w$ 为词 BABAABAAA，对此 $P_w=\frac{145}{243}$ 且 $\kappa_w=\frac{52}{243}$。由第一行，对 $\frac{17}{83}<t\leqslant\frac{41}{191}$ 有 $\theta_k(t)\geqslant(P_w-t)/\kappa_w$。这条线经过点 $(\frac{41}{191},\frac{341}{191})$，因为 $\frac{341}{191}$ 是 $w$ 在表 6 中的区间的端点，于是

$$\theta_k(t)-(2-t)\geqslant\Big(\frac{1}{\kappa_w}-1\Big)\Big(\frac{41}{191}-t\Big)=\frac{191}{52}\Big(\frac{41}{191}-t\Big)\qquad\Big(\frac{17}{83}<t\leqslant\frac{41}{191}\Big).$$

由于 $\frac{41}{191}-\frac{17}{83}>\frac{1}{102}$，条件 (A.56) 对 $z_\star=\frac{41}{382}$ 且 $c=\frac{1}{102}$ 成立。

**片段 $6-36t$。** 设 $\frac{1}{12}<t\leqslant\frac{17}{190}$。我们使用链 $(1,R_2(t)],M_3$。这里 $1<T=12t\leqslant\frac{102}{95}$，而 $\mu_3^-$ 的五个项至多为 $0.08$、$0.003$、$0.42$、$0.12$ 与 $0.36$，故 $4\mu_3^-<1.7<R_2(t)$；且 $2T+7\vartheta<3$。$\mu_3^+$ 的项中，第三与第七个分别是 $\frac34(2-T-\vartheta)$ 与 $1-\frac14(T+8\vartheta)$；第一、二、四、五项分别比第三个大 $\frac14(10-9T-29\vartheta)$、$\frac14(2-T-7\vartheta)$、$\frac14(2-T-29\vartheta)$ 与 $\frac14(T-7\vartheta)$，第六个比第三个大 $\frac34(T-1)$，而第八个比第七个大 $\frac54\vartheta$。由于 $T\leqslant\frac{102}{95}$ 且 $\vartheta<0.0008$，推出 $\theta\leqslant4\mu_3^+$ 当且仅当 $\theta\leqslant3(2-T-\vartheta)$ 且 $\theta\leqslant4-T-8\vartheta$，亦即当且仅当 $\theta\leqslant(6-36t)/(1+\frac3k)$ 且 $\theta\leqslant(4-12t)/(1+\frac8k)$。这两个数中第一个较小恰好当 $t\geqslant\check t_3$，这给出片段 $6-36t$ 上的第二行，即对 $\frac34<t\leqslant\frac{17}{190}$。

**关于 $D=3$ 的第五行。** 设 $\frac{1}{20}<t\leqslant\frac{3}{52}$。我们使用链 $(1,R_3(t)],M_4$。这里 $1<T=20t\leqslant\frac{13}{15}<\frac{319}{370}$，且对 $1<T\leqslant\frac{319}{370}$，$\mu_4^-$ 的六个项分别至多为 $0.17$、$0.004$、$0.42$、$0.22$、$0.39$ 与 $-0.5$，故 $5\mu_4^-<2.1<5-30t=R_3(t)$。又 $\theta=4(2-T-\vartheta)$ 是 $\mu_4^+$ 第三个项的 $5$ 倍，而其余七项分别比第三个大

$$\frac{1}{10}(14-12T-47\vartheta),\quad \frac{1}{15}(6-3T-23\vartheta),\quad \frac{1}{10}(3T-1-47\vartheta),\quad \frac{1}{15}(7T-4-23\vartheta),$$
$$\frac45(T-1),\quad \frac{1}{30}(19T-18-31\vartheta),\quad \frac35(T-1),$$

它们都为正，因为 $12T\leqslant\frac{4440}{319}<13.92$ 且 $\vartheta<0.0008$。

**帐篷。** 设 $4\leqslant D\leqslant D_\star$ 且 $\frac{1}{(D+1)(D+2)}<t\leqslant\frac{1}{D(D+1)}$，于是 $\frac{D}{D+2}<t_D\leqslant1$，并设 $\theta:=(D+1-t_D)/(1+D/k)$；对 $D<D_\star$，这正是第四行中 $q_D<t\leqslant p_D$ 时的数。我们要证明：当 $D<D_\star$ 时，以及当 $D=D_\star$ 且 $t_D=1$ 时，引理 A.28(iii) 的条件对链 $(1,R_3(t)],T_4,\ldots,T_D$ 成立。在后一情形 $\theta=\Theta$，且由于 $t$ 减小而 $\vartheta$ 固定时右端点不降、左端点不升，引理的最后一行对一切 $t\leqslant p_{D_\star}$ 成立。特别地 $\theta_k(2\tau_k)\geqslant\Theta$，因为 $D_\star(D_\star+1)<k$。

这里 $16t\leqslant1$，且由 $t\leqslant\frac{1}{20}$ 有 $l_4=50t+\frac{15}{2}\vartheta\leqslant5-30t=R_3(t)$。设 $4\leqslant D'<D$。当 $t$ 增大时，数 $l_{D'+1}$ 不降而 $r_{D'}$ 不升，且 $t\leqslant1/((D'+1)(D'+2))$。所以只需验证 $t_{D'+1}=1$ 且 $t_{D'}=D'/(D'+2)$ 时 $l_{D'+1}\leqslant r_{D'}$。计算表明这成立当且仅当

$$\vartheta\leqslant\min\Big\{\frac{D'^3+4}{(D'+2)(D'^3+4D'^2-2D'-2)},\ \frac{D'(D'^2-3)}{(D'+2)(D'^3+4D'^2-1)},\ \frac{D'}{(D'+2)(D'+4)}\Big\},$$

这三个项对应于 $r_{D'}$ 的三项。对 $4\leqslant D'\leqslant7$ 该最小值超过 $0.066$；对 $D'\geqslant8$ 它至少为 $1/(D'+8)$：对这三个项而言，这分别等价于 $2D'^3-6D'^2+10D'+36\geqslant0$、$2D'^3-11D'^2-23D'+2\geqslant0$ 与 $D'\geqslant4$。因此只须证明 $\vartheta\leqslant1/(D+7)$，因为由证明第一段有 $\vartheta<0.0142<0.066$。对 $D<D_\star$ 这成立，因为 $\theta(D+7)<(D+1)(D+7)\leqslant D_\star(D_\star+6)<k$；对 $D=D_\star$ 且 $t_D=1$ 有 $\vartheta=D_\star/(k+D_\star)$，且 $D_\star(D_\star+7)\leqslant k+D_\star$。

剩下要证明 $\theta\leqslant r_D$。由 $\theta$ 的选取，$r_D$ 的第三项等于 $\theta$。代入 $\theta=D+1-t_D-D\vartheta$ 后，$\theta$ 与 $r_D$ 的第二、第一项之间的不等式变成

$$(D^2+4D-1)\vartheta\leqslant(D-3)t_D\qquad\text{与}\qquad(D^2+3D-1)\vartheta\leqslant D+1-3t_D.$$

由于 $\vartheta=(D+1-t_D)/(k+D)$，第一个不等式在 $t_D$ 最小时最严格，第二个在 $t_D=1$ 时最严格；对第二个注意两边都随 $t_D$ 增大而减小，右端以速率 $3$，左端以速率 $(D^2+3D-1)/(k+D)<3$，因为 $D^2<k$。对 $t_D=1$，这两个不等式成为 $k+D\geqslant D(D^2+4D-1)/(D-3)$ 与 $k+D\geqslant D(D^2+3D-1)/(D-2)$，即

$$k\geqslant D^2+6D+20+\frac{60}{D-3}\qquad\text{与}\qquad k\geqslant D^2+4D+9+\frac{18}{D-2}.$$

右端对 $D\geqslant5$ 随 $D$ 增大，其导数为 $2D+6-60/(D-3)^2$ 与 $2D+4-18/(D-2)^2$；且两个不等式对 $D=D_\star$ 成立，因为 $k\geqslant D_\star^2+6D_\star+32$ 且 $D_\star\geqslant67$；对 $D=4$，右端分别为 $120$ 与 $50$。所以两者对 $4\leqslant D\leqslant D_\star$ 都成立。这解决了 $D=D_\star$ 的情形以及一般情形下的第二个不等式。对 $D<D_\star$ 且 $t_D=D/(D+2)$，第一个不等式成为

$$k+D\geqslant\frac{(D^2+2D+2)(D^2+4D-1)}{D(D-3)}=D^2+9D+36+\frac{114D-2}{D(D-3)}.$$

若 $D\geqslant41$，右端的分数小于 $3$，且 $D^2+8D+39\leqslant D_\star^2+6D_\star+32\leqslant k$，因为 $D\leqslant D_\star-1$。若 $D\leqslant40$，右端小于 $2000$。

**关于 $D\geqslant4$ 的第五行。** 设 $4\leqslant D<D_M$ 且 $p_{D+1}<t\leqslant q_D$，置 $D':=D+1$，于是 $5\leqslant D'\leqslant D_M$ 且 $2D'^2+11D'+57\leqslant k$，并令 $T':=D'(D'+1)t$。则 $1<T'\leqslant T'_{\max}:=D'(D'+1)/(D'^2+1)$，且 $\theta=D'(2-T')/(1+D'/k)$，等价地 $\theta=D'(2-T'-\vartheta)$ 且 $\vartheta=D'(2-T')/(k+D')\leqslant D'/(k+D')$；特别地 $D'\vartheta<\frac12$。我们使用链 $(1,R_3(t)],T_4,\ldots,T_D,M_{D'}$。到 $T_D$ 为止的条件由前面各段成立，因为它们对 $\vartheta\leqslant1/(D+7)$ 且 $\theta(D+7)<D'(D'+6)\leqslant k$ 成立。

**末尾条件 $\theta\leqslant(D'+1)\mu_{D'}^+$。** 数 $\theta$ 是 $\mu_{D'}^+$ 第三个项的 $D'+1$ 倍。按定义顺序记 $\mu_{D'}^+$ 的各项为 $\rho_1,\ldots,\rho_8$。可得

$$\rho_6-\rho_3=\frac{D'(T'-1)}{D'+1},\qquad \rho_8-\rho_3=\frac{(D'-1)(T'-1)}{D'+1},\qquad \rho_4-\rho_1=\frac{(D'-1)(T'-1)}{D'-2},$$
$$(D'^2-1)(\rho_5-\rho_3)=(D'^2-2D'-1)(T'-1)+D'-1-(D'^2+2D'-1)\vartheta,$$
$$(D'^2-1)(\rho_2-\rho_3)=(D'-1)(2-T')-(D'^2+2D'-1)\vartheta,$$
$$2(D'^2-1)(\rho_7-\rho_3)=(2D'^2-3D'-1)(T'-1)+D'-3-(D'^2+4D'-1)\vartheta,$$
$$(D'-2)(D'+1)(\rho_1-\rho_3)=4D'-2-3D'T'-(2D'^2+4D'-1)\vartheta.$$

由于 $T'\geqslant1$ 且 $(D'-1)(2-T')\geqslant(D'-1)(D'^2-D'+2)/(D'^2+1)\geqslant D'-3$，若 $(D'^2+4D'-1)\vartheta\leqslant D'-3$，则项 $\rho_5$、$\rho_2$ 与 $\rho_7$ 都至少为 $\rho_3$；而这成立是因为 $\vartheta\leqslant D'/(k+D')$ 且 $k\geqslant D'^2+6D'+20+60/(D'-3)$，如前。剩下要证 $\rho_1\geqslant\rho_3$。该条件关于 $t$ 是线性的，故只需对 $T'=1$ 与 $T'=T'_{\max}$ 检验。对 $T'=1$ 它成为 $k\geqslant2D'^2+7D'+15+30/(D'-2)$。对 $T'=T'_{\max}$ 有 $\vartheta=D'(D'^2-D'+2)/((D'+1)(k+D'))$，而条件成为

$$k\geqslant2D'^2+11D'+51+\epsilon(D'),\qquad \epsilon(D'):=\frac{220D'^2-182D'+102}{D'^3-5D'^2+4D'-2}.$$

对 $D'\geqslant42$ 有 $\epsilon(D')\leqslant6$，因为 $6D'^3-250D'^2+206D'-114>0$；对 $5\leqslant D'\leqslant41$ 有 $\epsilon(D')<261$，所以右端小于 $4200$。在所有情形下，该条件都由 $k\geqslant2D'^2+11D'+57$ 与 $k\geqslant5000$ 推出。

**衔接 $(D'+1)\mu_{D'}^-\leqslant r_D$。** 由于 $T'-1\leqslant(D'-1)/(D'^2+1)<1/D'$ 且 $D'\vartheta<\frac12$，$\mu_{D'}^-$ 的六个项分别至多为

$$\frac12+\frac1{D'},\quad \frac{1}{2},\quad \frac{1}{2D'},\quad \frac{D'+5}{2D'},\quad \frac{D'+2}{2(D'-1)},\quad \frac{2+1/D'}{3},\quad \frac{D'}{2(D'-3)},$$

对 $D'\geqslant14$ 它们至多为 $0.7$。另一方面 $t_D<1$ 且 $\vartheta<1/(2D')$，而 $r_D$ 的三项至少为 $D-3/(D-2)$、$D+1-\frac54(D+1)/(D-1)$ 与 $D-\frac12$，从而 $r_D\geqslant D-\frac32$。对 $D\geqslant13$ 有 $0.7(D+2)<D-\frac32$，故衔接条件成立。对 $4\leqslant D\leqslant12$ 有 $\vartheta\leqslant13/5013<0.0026$；此时 $\mu_{D'}^-$ 的六个项至多为 $0.24$、$0.04$、$0.44$、$0.36$、$0.43$ 与 $0.22$，而 $r_D$ 的三项至少为 $0.99(D+1)$、$0.82(D+1)$ 与 $0.99D$，于是同样有 $(D'+1)\mu_{D'}^-\leqslant0.44(D+2)<0.82D\leqslant r_D$。

**第三行。** 设 $3\leqslant D\leqslant D_Q$ 且 $\iota\in\{1,2\}$，并设 $t_D^{(\iota)}<t\leqslant p_D$。记 $T:=t_D=D(D+1)t$ 与 $\varkappa:=\varkappa_\iota$，并置 $P:=(\iota+1)\varkappa$ 与 $c:=D+1+2PD$。则

$$\phi_{D,\iota}(t)=\frac{(D+1)(D+1-P-\varkappa-T)}{D+1-2P},\qquad \gamma_{D,\iota}=\frac{(D+1)c}{D+1-2P},$$

于是 $\theta=\phi_{D,\iota}(t)/(1+\gamma_{D,\iota}/k)$ 是 $r_{D,\iota}^Q$ 的第三项，其中 $\vartheta=\theta/k$。因为 $D(D+1)t_D^{(\iota)}\geqslant\frac12$，有 $\frac12<T\leqslant1$；这对 $\iota=1$ 等价于 $3D^2-3D-2\geqslant0$，对 $\iota=2$ 等价于 $7D^2-5D-8\geqslant0$。此外 $\theta<\phi_{D,\iota}(t_D^{(\iota)})$，而这个数为

$$D+\frac{(D+2)(D+3)}{2(3D^2+4D+2)}\quad(\iota=1),\qquad D+\frac{(D+2)(D+5)}{7D^2+11D+8}\quad(\iota=2),$$

它至多为 $D+\frac12$。于是 $\vartheta<(D+\frac12)/k$，且由 $D_Q$ 的定义有 $(D+3)\vartheta<(2D+1)(2D+6)/(4k)\leqslant\frac14$；特别地 $\vartheta\leqslant1/(D+7)$。我们使用链：若 $D=3$，用 $(1,R_2(t)],T_3,Q_{3,\iota}$；若 $D\geqslant4$，用 $(1,R_3(t)],T_4,\ldots,T_D,Q_{D,\iota}$。对 $D=3$ 有 $8t\leqslant1$ 且 $l_3=24t+4\vartheta\leqslant4-14t=R_2(t)$，因为 $38t+4\vartheta\leqslant4$。对 $D\geqslant4$，直到 $T_D$ 的条件由关于帐篷的那一段成立，因为它们对 $t\leqslant p_D$ 且 $\vartheta\leqslant1/(D+7)$ 成立。

**衔接 $\max\{l_D,D-\frac12\}\leqslant r_D$。** 由于 $T\leqslant1$ 且 $(D+3)\vartheta\leqslant\frac14$，有

$$l_D\leqslant\tfrac12(D+1)\bigl(1+(D-1)\vartheta\bigr)\leqslant D-\tfrac12,$$

因为 $D^2-1\leqslant4(D+3)(D-2)$。$r_D$ 的三项至少为

$$D+1-\frac{(D+1)(2D-1)}{D-2}\vartheta,\qquad D+\frac12-\frac{1}{D-1}-\frac{(D+1)(3D-1)}{2D-2}\vartheta,\qquad D-D\vartheta,$$

而当 $\vartheta$ 分别至多为 $\frac{3(D-2)}{2(D+1)(2D-1)}$、$\frac{2(D-2)}{(D+1)(3D-1)}$ 与 $\frac{1}{2D}$ 时，这些量至少为 $D-\frac12$。这三个界都至少为 $1/(4(D+3))$；对前两个，这分别等价于 $4D^2+5D-35\geqslant0$ 与 $5D^2+6D-47\geqslant0$。

**末尾条件 $\theta\leqslant r_{D,\iota}^Q$。** $r_{D,\iota}^Q$ 的第二项超过第三项

$$\frac{(D+1)\bigl((D-2+2P)T-(P-\varkappa)(2D-1)\bigr)}{(2D-1)(D+1-2P)}+\frac{2P(D+1)^2}{D+1-2P}\vartheta,$$

该式非负：$P-\varkappa$ 为 $\frac16$ 或 $\frac17$，故

$$(P-\varkappa)(2D-1)\leqslant\tfrac12(D-2+2P)\leqslant(D-2+2P)T.$$

第一项超过第三项

$$\frac{(D+1)\bigl(D+1-(P-\varkappa)D-2\varkappa-(3-2P)T\bigr)}{(D-2)(D+1-2P)}-\Big(\frac{(D+1)(2D-1)}{D-2}-\gamma_{D,\iota}\Big)\vartheta.$$

由于 $T\leqslant1$，第一个分式对 $\iota=1$ 至少为 $\frac{5(D+1)}{2(3D+1)}$，对 $\iota=2$ 至少为 $\frac{6(D+1)}{7D+4}$，而 $\vartheta$ 的系数为

$$\frac{(D+1)^2(D+5)}{(D-2)(3D+1)}\quad(\iota=1),\qquad \frac{2(D+1)^2(2D+5)}{(D-2)(7D+4)}\quad(\iota=2).$$

所以当 $\vartheta$ 分别至多为 $\frac{5(D-2)}{2(D+1)(D+5)}$ 与 $\frac{3(D-2)}{(D+1)(2D+5)}$ 时，差非负；而这两个界都至少为 $1/(4(D+3))$，因为 $9D^2+4D-65\geqslant0$ 与 $10D^2+5D-77\geqslant0$。

**第二行。** 设 $p_{D_Q}<t\leqslant\frac{17}{190}$，并设 $A-Bt$ 是 $\theta^\star$ 的含 $t$ 的线性片段，于是 $\theta=(A-Bt)/(1+\gamma/k)$，其中 $\gamma:=\gamma^\star(t)$。对片段 $6-36t$ 这已证明。$\iota\in\{1,2\}$ 的片段 $\phi_{D,\iota}$ 位于 $(t_D^{(\iota)},p_D]$ 中且 $D<D_Q$；片段 $\phi_{D,0}$ 只对 $D\in\{3,4\}$ 出现，位于 $(p_{D+1},q_D]$；这些分别由第三行与第五行覆盖。还剩下片段 $\phi^\sharp_{D',\iota}$ 与 $\phi^\sharp_{D',3}$。这样的片段位于 $(p_{D+1},p_D]$ 中，其中 $D':=D+1$，或者当 $t>\frac{1}{20}$ 时 $D'\in\{3,4\}$（表 7），并且它是右端点 $r_{D',\iota'}^N$ 的一项，其中 $\iota'=\iota$，而对 $\phi^\sharp_{D',3}$ 有 $\iota'=2$：即来自 $E_5'$（或来自 $E_7$，在 $\vartheta=0$ 时形成）的、$L=T-1$ 的那一项。我们使用链：若 $D'=3$ 用 $(1,R_2(t)],N_{3,2}$；若 $D'=4$ 用 $(1,R_3(t)],N_{4,2}$；若 $D'\geqslant5$ 用 $(1,R_3(t)],T_4,\ldots,T_D,N_{D+1,\iota'}$。直到 $T_D$ 的条件由关于帐篷的那一段成立，因为 $t\leqslant p_D$ 且 $\vartheta\leqslant1/(D+7)$，而 $\theta(D+7)<(D+\frac67)(D+7)<k$。所有其他条件关于 $t$ 与 $\vartheta$ 都是线性的，且 $0\leqslant\vartheta=\theta/k\leqslant(A-Bt)/5000$。对 $r_{D',\iota'}^N$ 的一项的末尾条件 $\theta\leqslant\rho_0-\rho_1t-\rho_2\vartheta$，它可写成 $(A-Bt)(k+\rho_2)/(k+\gamma)\leqslant\rho_0-\rho_1t$，故只需

$$(A-Bt)\bigl(1+\max\{\rho_2-\gamma,0\}/5000\bigr)\leqslant\rho_0-\rho_1t;$$

这关于 $t$ 是线性的。对 $D'\leqslant15$ 有 $31$ 个这样的片段，程序在片段端点处以 $\vartheta=0$ 与 $\vartheta=(A-Bt)/5000$ 验证这些条件、衔接条件以及条件 $(D'+3)\vartheta\leqslant\frac14$，使用的是有理算术。（因子 $(D+1)(12D+7)/(6D)$ 是来自 $E_8$ 的项的系数 $\rho_2$；对 $3\leqslant D\leqslant5$，这一项经过片段 $\phi^\sharp_{D,2}$ 的右端点，而片段 $6-36t$、$\phi_{3,0}$ 或 $\phi_{4,0}$ 分别在该点开始。）

现在设 $15\leqslant D<D_Q$ 且 $p_{D+1}<t\leqslant t_D^N$，于是该片段为 $\phi^\sharp_{D+1,1}$，且 $\gamma=\gamma_{D+1,1}$，即该片段来源的 $r_{D+1,1}^N$ 的项的系数 $\rho_2$。由于 $\theta<D+\frac76$ 且 $k\geqslant(2D+3)(2D+8)$（因为 $D+1\leqslant D_Q$），有

$$\vartheta\leqslant\vartheta_D:=\frac{D+\frac76}{(2D+3)(2D+8)},$$

故 $(D+4)\vartheta\leqslant\frac14$ 且 $D\vartheta<\frac14$。因此

$$l_{D+1}^N=\tfrac12(D+2)(1+D\vartheta)\leqslant\tfrac58(D+2)\leqslant D-\tfrac32\leqslant r_D,$$

其中最后一个不等式如关于第五行的那一段中对 $D\geqslant4$ 所证，因为 $t_D<1$ 且 $\vartheta<1/(2D+2)$。最后，$r_{D+1,1}^N$ 的其余十三项中每一项减去等于 $\theta$ 的那一项（两者取同一 $\vartheta$）都是 $(t,\vartheta)$ 的线性函数，而在 $t\in\{p_{D+1},t_D^N\}$ 与 $\vartheta\in\{0,\vartheta_D\}$ 的四个点上，它是 $D$ 的有理函数，且对 $D\geqslant15$ 非负：程序验证它为零，或者把它写成 $D-15$ 的多项式后分子与分母的系数同号。$\square$

**命题 A.33.** 设 $k\geqslant5000$，并设 $D_\star$、$D_M$、$D_Q$ 与 $\Theta$ 如引理 A.32。对 $D\geqslant4$ 置

$$\Lambda_D^{\mathrm{T}}:=\frac{1}{D+1}\log\frac{D^2+D+2}{D^2},\qquad \Lambda_D^{\mathrm{M}}:=\Lambda_D^\star-\Lambda_D^{\mathrm{T}}.$$

对 $D\geqslant8$ 令 $\rho_D:=\gamma_{D,1}a_D+(D+1)b_D$，其中 $a_D$ 与 $b_D$ 表示 $\Lambda_D^{(1)}$ 定义中的第一项与第二项。设 $\rho_3$ 为 (A.1) 中最后五个对数项之和，每项乘以它所在片段的数 $\gamma^\star$，即

$$\rho_3:=\tfrac12\log\tfrac{34}{33}+\tfrac{1075}{756}\log\tfrac{57}{50}+\tfrac{37}{26}\log\tfrac{275}{171}+\tfrac12\log\tfrac{25}{22}+\tfrac{55}{42}\log\tfrac{39}{32},$$

并且对 $D\geqslant4$ 设 $\rho_D^\dagger$ 为 $\Lambda_D^\dagger$ 的项 $c\log x$ 之和，每项乘以它所在片段的数 $\gamma^\star$；于是对 $D\geqslant15$ 有 $\rho_D^\dagger=\gamma_{D+1,1}a_D^\dagger+\gamma_{D,1}b_D^\dagger$，其中 $a_D^\dagger$ 与 $b_D^\dagger$ 表示 $\Lambda_D^\dagger$ 定义中的第一项与第二项。则

$$\begin{aligned}\mathcal{Y}_k(\Theta)\leqslant k\Big(&C_0^\star+2\sum_{D\geqslant D_Q}(\Lambda_D^\sharp-\Lambda_D^\dagger)+2\sum_{D>D_Q}(\Lambda_D^\star-\Lambda_D^\sharp)-2\sum_{D\geqslant D_\star}\Lambda_D^\star\\ &+2\sum_{D=D_M}^{D_\star-1}(\Lambda_D-\Lambda_D^\star)+\frac2\Theta\log\frac{9.027901\,k}{2D_\star(D_\star+1)}\Big)+2\rho_3+2\sum_{D=4}^{D_Q-1}\rho_D^\dagger\\ &+2\rho_{D_Q}+2\sum_{D=D_Q+1}^{D_M-1}\bigl(D\Lambda_D^{\mathrm{T}}+(D+1)\Lambda_D^{\mathrm{M}}\bigr)+2\sum_{D=D_M}^{D_\star-1}D\Lambda_D-\log\frac{z_k}{\tau_k}\\ &<C_0^\star k-c_\star\sqrt{k}+\tfrac73\log k+11,\end{aligned}$$

其中 $c_\star:=4-2\log\frac{9.027901}{2}=0.98565\ldots$。于是 $G(k)\leqslant C_0^\star k-0.9856\sqrt{k}+\frac73\log k+12$。

**证明.** 由引理 A.32 有 $\Theta\leqslant\Theta_k$，数 $z_k=\frac{41}{382}$ 是 $k$ 的种子，且那里右端的各函数是 $\min\{\Theta,\theta_k(t)\}$ 在 $[2\tau_k,2z_k]$ 上的下界；注意 $2\tau_k<p_{D_\star}$，且前五行中的数都小于 $\Theta$：第二行是因为 $\gamma^\star(t)\geqslant\theta^\star(t)$ 且 $\theta^\star(t)<D_Q+1<D_\star$（因为 $x/(1+x/k)$ 随 $x$ 增大），第三、四、五行是因为它们小于 $(D+1)/(1+\frac{D+1}{k})\leqslant\Theta$（因为 $t>p_{D+1}$ 且 $\gamma_{D,\iota}>D+1$，以及 $D+1\leqslant D_\star$）。把这些界代入 $\mathcal{Y}_k(\Theta)$ 的定义，并在代换 $t=2v$ 之后，如下进行。在 $(p_{D_Q},\frac{41}{191}]$ 上我们用前两行。对 $D=D_Q$，我们在 $(t_D^{(1)},p_D]$ 上用第三行（取 $\iota=1$），而在 $(p_{D+1},t_D^{(1)}]$ 上用第五行，后者含于 $(p_{D+1},q_D]$ 中，因为 $t_D^{(1)}\leqslant1/(D^2+2D+2)$ 等价于 $D^2-2D+2\geqslant0$。对 $D_Q<D<D_M$ 我们用第四行与第五行，而对 $D_M\leqslant D<D_\star$ 用第四行。由于

$$\int\frac{dt}{t(c-c't)}=\frac1c\log\frac{t}{c-c't},$$

$\frac{17}{190}$ 以上的十六个词的范围对 $2\int dt/(t\theta_k(t))$ 的贡献恰好是 (A.1) 中前十六个对数项的两倍；$\theta^\star$ 在 $(p_{D_Q},\frac{17}{190}]$ 中的每个片段贡献其 $\Lambda^\star$ 项的两倍（乘以 $1+\gamma/k$，其中 $\gamma$ 是该片段的数），所以这些片段给出 (A.1) 第一部分最后五项的两倍、数 $\Lambda_D^\dagger$（$4\leqslant D<D_Q$）的两倍，以及 $2\rho_3/k$ 与 $2\rho_D^\dagger/k$。区间 $(p_{D+1},p_D]$（$D=D_Q$）由导致 $\Lambda_D^{(1)}$ 的计算贡献 $2\Lambda_D^\sharp+2\rho_D/k$。区间 $(q_D,p_D]$ 与 $(p_{D+1},q_D]$ 在 $D_Q<D<D_M$ 时分别贡献 $2(1+\frac{D}{k})\Lambda_D^{\mathrm{T}}$ 与 $2(1+\frac{D+1}{k})\Lambda_D^{\mathrm{M}}$，如引理 10.2 的证明中那样；而在 $D_M\leqslant D<D_\star$ 时贡献 $2(1+\frac{D}{k})\Lambda_D$；区间 $2\tau_k\leqslant t\leqslant p_{D_\star}$ 贡献 $\frac2\Theta\log\frac{9.027901k}{2D_\star(D_\star+1)}$。由于 $\Lambda_D^{\mathrm{T}}+\Lambda_D^{\mathrm{M}}=\Lambda_D^\star$，把与 $C_0^\star$ 中的数 $\Lambda_D^\dagger$ 的差写成 $\Lambda_D^\star-\Lambda_D^\dagger=(\Lambda_D^\star-\Lambda_D^\sharp)+(\Lambda_D^\sharp-\Lambda_D^\dagger)$，并顺带保留 $\mathcal{Y}_k(\Theta)$ 的最后一项，即得第一个不等式。

对第二个不等式，记 $n:=D_\star$、$m:=D_M$、$\xi:=k/n$，并置 $L_1:=\log(9.027901/2)=1.50717\ldots$，于是 $c_\star=4-2L_1$。由 $n$ 的定义有

$$n^2+6n+32\leqslant k<(n+1)^2+6(n+1)+32,$$

且因 $n\geqslant67$ 推出

$$n+6<\xi<\bar\xi:=n+8+\frac{39}{n}\qquad\text{与}\qquad \sqrt{k}-4.164<n<\sqrt{k}-3;$$

对最后一个断言注意 $n+4>\sqrt{k-23}>\sqrt{k}-0.164$。此外 $m\geqslant47$，且由 $m$ 的定义有 $k<2(m+1)^2+11(m+1)+57=2m^2+15m+70$。最后令 $d:=D_Q$。则 $d\geqslant33$ 且

$$(2d+1)(2d+6)\leqslant k<(2d+3)(2d+8),$$

故 $2d+1<\sqrt{k}$；且 $2d\leqslant n$，因为 $(2d+\frac72)^2\leqslant k+\frac{25}{4}$ 给出 $2d<\sqrt{k}-3.45<n+0.72$。

**级数。** 有 $\Lambda_D\geqslant\frac{2}{D^2}-\frac{2}{D^3}-\frac{2}{D^4}$，因为对 $x\geqslant0$ 有 $\log(1+x)\geqslant x-\frac12x^2$，且

$$\Lambda_D-\Lambda_D^\star=\frac{1}{2(D+1)}\log\Big(1+\frac{D^2}{(D^2+D+2)(D^2+3D+2)}\Big)\leqslant\frac{1}{2D^3}.$$

因此 $\Lambda_D^\star\geqslant\frac{2}{D^2}-\frac{5}{2D^3}-\frac{2}{D^4}$。函数 $x^{-2}$ 是凸的，故与梯形法则比较有 $\sum_{D\geqslant n}D^{-2}\geqslant\frac1n+\frac{1}{2n^2}$，而与中点法则比较，和 $\sum_{D\geqslant n}D^{-3}$ 与 $\sum_{D\geqslant n}D^{-4}$ 分别至多为 $\frac12(n-\frac12)^{-2}$ 与 $\frac13(n-\frac12)^{-3}$。对 $n\geqslant67$，这给出 $\sum_{D\geqslant n}\Lambda_D^\star\geqslant\frac2n-\frac{4}{n^2}-\frac{2}{n^3}$，从而

$$-2k\sum_{D\geqslant n}\Lambda_D^\star\leqslant-4\xi+\frac{\xi}{2n}+\frac{4\xi}{n^2}<-4\xi+0.64.$$

【译注：源 txt 自第 140 页（约本文件上一段起）至第 142 页的公式层提取质量较差；凡下文中标注"（重构）"的式子，以及上一段末尾由 txt 重排的若干估计，均建议总装时对照 PDF 第 140–142 页复核。】

同理，由于 $k<2m^2+15m+70$ 且 $k\geqslant n^2+6n+32$，有

$$2k\sum_{D=m}^{n-1}(\Lambda_D-\Lambda_D^\star)\leqslant k\Big(\frac{1}{2(m-\frac12)^2}-\frac{1}{2(n-\frac12)^2}\Big)<\frac{2m^2+15m+70}{2(m-\frac12)^2}-\frac12<0.71.$$

下面我们证明

$$0\leqslant\Lambda_D^\star-\Lambda_D^\sharp\leqslant\frac{1}{5D^3}\qquad(D\geqslant14).$$

数 $\Lambda_D^\sharp$ 与 $\Lambda_D^\star$ 分别是 $1/(t\theta(t))$ 在 $(p_{D+1},p_D]$ 上的积分，其中 $\theta$ 分别是 (A.48) 中的函数 $\theta^\star$ 与 (A.48) 之后所描述的函数。这两个函数在 $t\leqslant t_D^{(1)}$ 时一致。当 $t_D^{(1)}<t\leqslant p_D$ 时，前者是 $\phi_{D,1}(t)$，后者至少为 $(D+1)(1-Dt)\geqslant D$ 且至多为前者；并且有

$$\phi_{D,1}(t)-(D+1)(1-Dt)=\frac{2}{3D+1}\Big(D+\frac12-t_D^{(1)}-\frac{D-1}{2}\Big)\leqslant\frac{D-1}{2(3D+1)}<\frac16\quad\text{（重构）}.$$

于是两个被积函数之差至多为 $1/(6D^2t)$。由 $p_D/t_D^{(1)}=1+\frac{7D+4}{D(6D+1)}$，得到

$$\Lambda_D^\star-\Lambda_D^\sharp\leqslant\frac{7D+4}{6D^3(6D+1)}\leqslant\frac{1}{5D^3}\qquad(D\geqslant14).$$

因此

$$2k\sum_{D>d}\bigl(\Lambda_D^\star-\Lambda_D^\sharp\bigr)\leqslant\frac{k}{5(d+\frac12)^2}<\frac{(2d+3)(2d+8)}{5(d+\frac12)^2}\leqslant0.91,$$

最后一个分式关于 $d$ 递减，且对 $d=33$ 小于 $0.91$。类似地，对 $D\geqslant15$ 有 $0\leqslant\Lambda_D^\sharp-\Lambda_D^\dagger\leqslant1/(6D^3)$。这里两个被积函数是 $1/(t\theta^{\circ\star}(t))$ 与 $1/(t\theta^\star(t))$；由 (A.48) 与 (A.51)，它们在 $t_D^N<t\leqslant p_D$ 时一致，而对 $p_{D+1}<t\leqslant t_D^N$ 有 $D\leqslant\theta^{\circ\star}(t)\leqslant\theta^\star(t)=\phi^\sharp_{D+1,1}(t)$ 且 $\theta^{\circ\star}(t)\geqslant\phi_{D,0}(t)$。差 $\phi^\sharp_{D+1,1}-\phi_{D,0}$ 随 $t$ 增大而减小，因为 $\phi^\sharp_{D+1,1}$ 的斜率更陡；而在 $p_{D+1}$ 处它等于 $(D+2)(6D+3)/(6D+8)-(D+1)=(D-2)/(6D+8)$。于是两个被积函数之差至多为 $(D-2)/((6D+8)D^2t)$；又因 $\log(t_D^N/p_{D+1})\leqslant t_D^N/p_{D+1}-1$，该断言可由 $D$ 的有理函数之间的一个不等式推出，而程序按与上面相同的方式（$D-15$ 的多项式）验证了它。因此同理有

$$2k\sum_{D\geqslant d}\bigl(\Lambda_D^\sharp-\Lambda_D^\dagger\bigr)\leqslant\frac{k}{6(d-\frac12)^2}<\frac{(2d+3)(2d+8)}{6(d-\frac12)^2}\leqslant0.81.$$

**各和。** 对 $D\geqslant4$ 有 $D\Lambda_D\leqslant\frac{2}{D}-\frac{2}{D^2}+\frac{4}{D^3}$?? （重构），并且同样的界对 $D\Lambda_D^{\mathrm{T}}+(D+1)\Lambda_D^{\mathrm{M}}=\frac12\log(1+y_2)+\frac{D-1}{2(D+1)}\log(1+y_1)$ 成立，其中 $y_1:=(D+2)/D^2$ 与 $y_2:=(3D+2)/D^2$。两者都由 $\log(1+x)\leqslant x-\frac12x^2+\frac13x^3$ 推出；对第二个，在乘以 $12(D+1)D^6$ 后，两边之差成为 $37s^4+507s^3+2340s^2+3776s+640$，其中 $s:=D-4$。此外

$$\rho_D\leqslant\frac{25}{9D}+\frac{1}{2D^2}\quad(D\geqslant8),\qquad \rho_D^\dagger\leqslant\frac{10}{3D}+\frac{5}{4D^2}\quad(D\geqslant15).$$

这里 $\rho_D=\frac{2(5D+3)}{3(2D+1)}\log(1+y_3)+\frac12\log(1+y_4)$，其中 $y_3:=(14D^2+15D+4)/(D(6D+1)(2D-1))$ 与 $y_4:=(10D-4)/(3(2D^2+D+2))$。用关于对数的同一不等式，该断言化为 $D$ 的有理函数之间的不等式；在乘以 $72D^2(2D+1)^3\bigl(D(6D+1)(2D-1)\bigr)^3\bigl(3(2D^2+D+2)\bigr)^3$ 之后，两边之差成为 $s:=D-8$ 的 $16$ 次多项式，其系数为正（§10.4 的程序验证了这一点）。对 $\rho_D^\dagger$，把关于对数的同一不等式应用于 $\log x_{D,1}$ 与 $\log x_{D,2}$（其中 $x_{D,1}$ 与 $x_{D,2}$ 是 $\Lambda_D^\dagger$ 定义中对数的自变量），便得到 $D$ 的有理函数之间的不等式，而两边之差写成 $s:=D-15$ 的多项式之商后系数为正（程序验证了这一点）。此外 $2\rho_3+2\sum_{D=4}^{14}\rho_D^\dagger<11.416$。由于 $D^{-1}$ 是凸的，推出

$$2\rho_3+2\sum_{D=4}^{d-1}\rho_D^\dagger+2\rho_d+2\sum_{D=d+1}^{m-1}\bigl(D\Lambda_D^{\mathrm{T}}+(D+1)\Lambda_D^{\mathrm{M}}\bigr)+2\sum_{D=m}^{n-1}D\Lambda_D$$

$$\leqslant11.416+\frac{20}{3}\log\frac{d-\frac12}{14.5}+\frac{5}{29}+\frac{50}{9d}+\frac{1}{d^2}+4\log\frac{n-\frac12}{d+\frac12}\Big(1-\frac13\Big)-\frac{13}{d+1}+\frac{3}{n}+\frac{1}{4(d+\frac12)^2}.$$

【译注：以上两式（重构）按 txt 提取重排，结构可能有误，建议对照 PDF 第 141 页复核。】

这里 $-\frac{3}{d+1}+\frac{3}{n}\leqslant-\frac{3}{d+1}+\frac{3}{2d}<0$，因为 $n\geqslant2d$；而 $\frac{50}{9d}+\frac{1}{d^2}+\frac{13}{4(d+\frac12)^2}<0.1722$，因为 $d\geqslant33$。由于 $d-\frac12<d+\frac12<2\sqrt{k}$ 且 $n-\frac12<\sqrt{k}$，以及

$$11.416+\frac{5}{29}+0.1722-\frac{20}{3}\log14.5-\frac83\log2<-7.91,$$

这些和合起来小于 $\frac{10}{3}\log k-7.91$。

**最后一项。** 这里 $2k/\Theta=2\xi+2$ 且 $k/(n(n+1))=\xi/(n+1)$。函数

$$F(\xi):=-4\xi+(2\xi+2)\Big(L_1+\log\frac{\xi}{n+1}\Big)$$

对 $\xi>\frac{n+1}{2}$ 是递增的，因为 $F'(\xi)=2L_1-2+2\log\frac{\xi}{n+1}+\frac{2\xi}{n+1}>0$。故 $F(\xi)<F(\bar\xi)$；又因 $\xi/(n+1)=1+\frac{7n+39}{n(n+1)}$ 与 $2\bar\xi+2=(2n^2+18n+78)/n$，有

$$F(\bar\xi)\leqslant-c_\star n+\Big(8+\frac{39}{n}\Big)+2L_1+14+\frac{190n^2+1248n+3042}{n^2(n+1)}$$

$$<-c_\star n-7.885+3.015+14+2.505;$$

这里 $-39c_\star/n+(190n^2+1248n+3042)/(n^2(n+1))$ 随 $n$ 增大而减小，且对 $n=67$ 小于 $2.505$。最后 $-c_\star n<-c_\star\sqrt{k}+4.105$，且

$$-\log\frac{z_k}{\tau_k}=-\log\Big(9.027901\cdot\frac{41}{382}k\Big)<-\log k+0.0316.$$

相加得到

$$\mathcal{Y}_k(\Theta)<C_0^\star k-c_\star\sqrt{k}+\tfrac73\log k+0.64+0.71+0.91+0.81-7.91+11.635+4.105+0.0316,$$

这就给出第二个不等式，因为该常数小于 $11$。关于 $G(k)$ 的断言由定理 A.31(i) 推出，因为 $c_\star>0.9856$。$\square$

系数 $c_\star$ 对应于选择 $\Theta=(1+o(1))\sqrt{k}$：依赖于 $\Theta$ 的三项分别约为来自级数尾部的 $-4k/\Theta$、来自取整的 $4\log\Theta$，以及 $(2k/\Theta)\log(9.027901k/(2\Theta^2))$；其中第二项约为 $2\log k$。区间 $Q_{D,\iota}$ 与 $N_{D,\iota}$（$D\leqslant D_Q$）的取整损失比帐篷的更大，它们附加约 $\frac43\log k$，而项 $-\log(z_k/\tau_k)$ 去掉 $\log k$。在定理 2.3 中，当 $\Theta$ 为 $\sqrt{k}$ 阶时项 $2R_k(\Theta)$ 是 $k^{-1/2}$ 阶的，且当 $\Theta(\Theta+4)\to k$ 时变为无穷；这里它的位置由一个 $k^{-1}\log k$ 阶的项代替。更大的步在注记 A.40 中考虑。

#### A.6. 势函数各步的递推（The steps of the potential as a recursion）

引理 A.30 的条件 (G3) 要求：势函数在一步的两端之间，即在 $z$ 与 $z/(1-\theta(z)/k)$ 之间，降低 $\frac2k$（不计参数 $\delta_0$ 与 $\varepsilon_2$ 的影响）。§8 与定理 A.31 的势函数通过一个微分不等式来实现这一点：它们在点 $v$ 处的对数导数由 $\theta(v)$ 控制，而由于 $\theta(\cdot)$ 沿一步递减，它们在大多数步上降低得比 $\frac2k$ 更多。本节则照字面施加该要求。势函数在 $z$ 处的值定义为 $\frac2k$ 加上从 $z$ 开始的一步的终点处的值；更确切地说，加上从任一点 $v\geqslant z$ 开始的所有步的终点中最小的那个处的值，因为势函数必须是单调的。此时 $z\mathcal{G}(z)$ 不再是凹的，引理 8.1(iv) 与推论 8.5 的第二个断言随之失效。它们在 §9 中只用于引理 9.1，而引理 9.1 用 $f$ 的一个矩与 Weyl 型界给出剪去高度 $Q\geqslant P^{1/2}$ 的弧所需的容许指数（比较注记 11.5）。我们以另一种方式剪去这些弧。经过 [7, Lemma 3.4] 的变量替换后，Weyl 型界 [7, (5.6)] 对每个较短的求和成立，于是只需考虑这些求和在该界以下的值，而这样的和取大值的集合的测度由命题 8.3 本身（引理 A.34 与命题 A.35）控制。这样，$f$ 节省因子 $Y^\tau$ 的弧就可以用超过 $k\mathcal{G}(z_\ast)$（对某个 $z_\ast<\tau$）的任意变量个数剪去，无论 $z\mathcal{G}(z)$ 是否凹。结果便是定理 A.36：它用单个步序列来界定 $G(k)$，该序列从略低于 Weyl 型界的指数处开始，止于 $\frac{1}{10}$ 以下，且不需要估计任何积分。该定理对一切 $k\geqslant6$ 成立；其数值推论在 §A.7 中给出。

**按大值剪枝。** 我们转向高度 $Q\geqslant P^{1/2}$ 的弧。下面的结果代替引理 9.1 与命题 9.2；(9.1) 中的数 $b$、$r$ 与 $t$ 在其中不出现。设 $k\geqslant6$，并设 $(\Psi^\circ,\tau^\circ)$ 是 §A.4 的两对之一；两种情形下都有 $\tau^\circ<\frac{1}{40}$，因为 $\tau_k\leqslant\tau_6<\frac{1}{54}$ 且 $T_k\geqslant T_7>48$。[7] 的容许指数为

