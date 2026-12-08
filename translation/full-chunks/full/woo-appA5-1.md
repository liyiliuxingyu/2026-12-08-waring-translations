（承接上文）……[7] 的容许指数如引理 A.29(iii) 所取，于是 $\tau(k)\geqslant\tau^\circ$。对 $1\leqslant Y\leqslant P$ 与 $1\leqslant\pi\leqslant R$，记
$$f(\alpha;Y,\pi):=\sum_{n\in\mathcal{A}(Y,\pi)}e(\alpha n^k),$$
并对 $q\in\mathbb{N}$ 置 $\mathfrak{N}_q(Q;P):=\mathfrak{M}_q(Q;P)\setminus\mathfrak{M}_q(Q/2;P)$，使得 $\mathfrak{N}(Q;P)\subseteq\bigcup_{q\leqslant Q}\mathfrak{N}_q(Q;P)$。我们用到 [7] 的如下结果。在 (C1)–(C4) 中，数 $\varepsilon_3>0$ 任意，数 $s>1$ 为实数，参数 $\eta$ 相对 $\varepsilon_3$、$k$、$s$ 与各容许指数足够小，且隐含常数可依赖于这些数。在 (C2) 与 (C3) 中我们沿用 [7] 的记号：$\pi$ 为素数，$z$ 为自然数。

**（C1）** [7, Lemma 3.4]：若 $1\leqslant Q\leqslant P^{k/2}$ 且 $M\geqslant R$，又 $1\leqslant q\leqslant Q$，则
$$\int_{\mathfrak{N}_q(Q;P)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll(MR)^{s-1}I_q(M;\mathfrak{N})+QM^sP^{\varepsilon_3-k},$$
其中 $I_q(M;\mathfrak{N})$ 是 [7, (3.4)] 中的积分。

**（C2）** [7, (5.4)]：若 $1\leqslant Q\leqslant\frac12P^{k/2}R^{-k}$ 且 $M:=P(2Q)^{-2/k}R^{-1}$，于是 $M\geqslant R$，则
$$\sum_{q\leqslant Q}I_q(M;\mathfrak{N})\ll P^{\varepsilon_3}\sum_{\pi\leqslant R}\ \sum_{m\in\mathcal{B}'(M,\pi,R)}m^{-k}\sum_{z\in\mathcal{A}(P/m,R)}V_s(\pi,m,z),$$
其中 $\mathcal{B}'(M,\pi,R)$ 是那些 $v\in\mathcal{A}(M\pi,R)$ 的集合：$v>M$、被 $\pi$ 整除且没有小于 $\pi$ 的素因子；它在 [7, Lemma 3.3] 中记作 $\mathcal{B}(M,\pi,R)$，且 $\mathcal{B}'(M,\pi,R)\subseteq(M,MR]$。此外
$$V_s(\pi,m,z):=\int_{\mathfrak{N}(Q;P/m)}\left|f\left(\alpha z^k;\frac{P}{mz},\pi\right)\right|^s\,\mathrm{d}\alpha.$$

**（C3）** [7, (5.6)]：在 (C2) 的情形下，存在与 $Q$、$\pi$、$m$、$z$ 及 $\alpha$ 无关的数 $C_4$，使得
$$\left|f\left(\alpha z^k;\frac{P}{mz},\pi\right)\right|\leqslant C_4P^{\varepsilon_3}\left(\frac{P}{m}\right)^{1-\tau(k)}z^{-1/2}\qquad(\alpha\in\mathfrak{N}(Q;P/m)).$$

**（C4）** [7, Lemma 5.1]：设 $t'$ 为偶整数，$\Delta_{t'}$ 为容许指数；若 $a'\in\mathbb{Z}$ 与 $q'\in\mathbb{N}$ 互素且 $\Theta_1:=q'+P^k|q'\alpha-a'|$，则
$$f(\alpha)\ll q'^{\varepsilon_3}P^{1+\varepsilon_3}\left(P^{\Delta_{t'}}(\Theta_1^{-1}+P^{-k/2}+P^{-k}\Theta_1)\right)^{2/t'^2}+P^{1/2+\varepsilon_3}.$$
这些展示式 [7, (5.4)–(5.6)] 是 [7, Theorem 5.2] 证明中的步骤；它们不使用该定理关于指数 $\Delta_s^*$ 的假设，该假设只在之后才进入；而界 (5.6) 对 $\pi$、$m$、$z$ 与 $\alpha$ 一致成立，正如 (C3) 所述。

**引理 A.34（截断矩）.** 在 §9 的情形下，参数如 §A.4 所取，设 $\mathcal{G}$ 为 $(0,\infty)$ 到 $[0,\infty)$ 的非增函数，$0<u\leqslant1$，并置
$$\Phi(x,\lambda):=k\lambda\mathcal{G}\big(\max\{\lambda,\gamma u\}/x\big)\quad(\lambda>0),\qquad\Phi(x,0):=0.$$
假定命题 8.3 的断言对此函数 $\Phi$ 成立，且对 $\gamma\leqslant x\leqslant1$，函数 $\lambda\mapsto\Phi(x,\lambda)-2k\lambda$ 在 $[0,\frac13x]$ 上非减。设 $s>2k$ 与 $0<z_*\leqslant\frac15$ 为实数且 $\xi:=s-k\mathcal{G}(z_*)>0$。设 $P^\gamma\leqslant Y\leqslant P$、$a\in\mathcal{W}(Y)$，$V>0$，并置 $w:=\max\{1,VY^{z_*-1}\}$。则对大 $P$ 有
$$\int_{\mathbb{T}}|F_a(\alpha)|^s\mathbf{1}\big[|F_a(\alpha)|\leqslant V\big]\,\mathrm{d}\alpha\leqslant s\left(\frac1\xi+\frac1{s-2k}\right)w^{s-2k}Y^{s-k-\xi z_*}P^{4k\gamma+2\varepsilon}.$$

**证明.** 记该积分为 $I$，并写 $Y=P^y$，于是 $\gamma\leqslant y\leqslant1$。由于 $|F_a|\leqslant Y$，有
$$I=\int_0^\infty sU^{s-1}\,\mathrm{meas}\{\alpha:U\leqslant|F_a(\alpha)|\leqslant V\}\,\mathrm{d}U\leqslant\int_0^{\min\{V,Y\}}sU^{s-1}\,\mathrm{meas}\{\alpha:|F_a(\alpha)|\geqslant U\}\,\mathrm{d}U.$$
由 $V=YP^{-\lambda_V}$ 定义 $\lambda_V$，并令 $\lambda_0:=\max\{\lambda_V,0\}$。代入 $U=YP^{-\lambda}$，并利用假设，得到
$$\mathrm{meas}\{\alpha:|F_a(\alpha)|\geqslant YP^{-\lambda}\}\leqslant Y^{-k}D(Y,P^\lambda)\leqslant Y^{-k}P^{4k\gamma+2\varepsilon+\Phi(y,\lambda)}\qquad(\lambda\geqslant0).$$
于是
$$I\leqslant sLY^{s-k}P^{4k\gamma+2\varepsilon}\int_{\lambda_0}^\infty P^{\Phi(y,\lambda)-s\lambda}\,\mathrm{d}\lambda.$$
令 $\lambda_1:=z_*y$，于是 $\lambda_1\leqslant\frac15y$。若 $\lambda\geqslant\lambda_1$，则 $\max\{\lambda,\gamma u\}/y\geqslant z_*$；由于 $\mathcal{G}$ 非增，这给出 $\Phi(y,\lambda)\leqslant k\lambda\mathcal{G}(z_*)=(s-\xi)\lambda$。若 $0\leqslant\lambda\leqslant\lambda_1$，则由假设 $\Phi(y,\lambda)\leqslant\Phi(y,\lambda_1)-2k(\lambda_1-\lambda)$，因此 $\Phi(y,\lambda)-s\lambda\leqslant-\xi\lambda_1+(s-2k)(\lambda_1-\lambda)$。从而
$$\int_{\lambda_0}^\infty P^{\Phi(y,\lambda)-s\lambda}\,\mathrm{d}\lambda\leqslant\frac{P^{-\xi\lambda_1}}{L}\left(\frac1\xi+\frac{P^{(s-2k)\max\{\lambda_1-\lambda_0,0\}}}{s-2k}\right).$$
最后，$P^{-\xi\lambda_1}=Y^{-\xi z_*}$，且 $P^{\lambda_1-\lambda_0}\leqslant P^{\lambda_1-\lambda_V}=VY^{z_*-1}\leqslant w$。由于 $w\geqslant1$，引理成立。 □

关于整个 $\mathbb{T}$ 上 $s$ 阶矩的结论依赖于 $\mathcal{G}$ 在全部 $(0,1]$ 上的值（推论 8.5）。截断矩除因子 $w^{s-2k}$ 之外只依赖于它在 $[z_*,\infty)$ 上的值。

**命题 A.35.** 设 $\mathcal{G}$、$u$ 与 $\Phi$ 如引理 A.34，并假设该引理关于 $\Phi$ 的假设成立。设 $s>2k$ 与 $0<z_*<\tau^\circ$ 为实数且 $\xi:=s-k\mathcal{G}(z_*)>0$，并假定 $(4k+s)\gamma+2\varepsilon\leqslant\xi z_*/(8k)$。若 $\eta$ 充分小，则
$$\int_{\mathfrak{m}(Q)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll P^{s-k}Q^{-\xi z_*/k}\qquad(P^{1/2}\leqslant Q\leqslant P^{k/2}).$$

这是 [7, Theorem 5.3] 的类比，其中假设 $\Delta_s^*<0$ 被替换为对某个 $z_*<\tau^\circ$ 有 $k\mathcal{G}(z_*)<s$。证明仿照 [7, Theorems 5.2 and 5.3]。唯一的变化是：较短和式的矩在 [7, §5] 中借助其上确界的界与容许指数来估计，这里则用截断矩代替。

**证明.** 令
$$\varepsilon_3:=\frac12\min\left\{\frac{\xi z_*}{8k},\frac{\tau^\circ-z_*}{k+2}\right\},$$
并取 $\eta$ 充分小，使得 $\eta s\leqslant\xi z_*/(8k)$、$k\eta<\tau^\circ-z_*$，且 (C1)–(C4) 对此 $\varepsilon_3$ 成立。置 $\kappa:=\varepsilon_3+\eta s+(4k+s)\gamma+2\varepsilon$；则 $\kappa\leqslant3\xi z_*/(8k)$。由于 $0<\xi\leqslant s$ 且 $z_*<\tau^\circ<\frac1{40}$（如在 (C1) 之前所指出的），又 $s>2k\geqslant12$，我们有
$$\tfrac12s-\xi z_*\geqslant2\qquad\text{and}\qquad s-k-\xi z_*\geqslant2. \tag{A.58}$$
令 $Q_1:=\frac12P^{k/2}R^{-k}$，并设 $P^{1/2}\leqslant Q\leqslant P^{k/2}$。

**极端弧.** 设 $\alpha\in\mathbb{T}\setminus\mathfrak{M}(Q_1;P)$。由 Dirichlet 定理，存在互素整数 $a'$ 与 $q'$，满足 $1\leqslant q'\leqslant P^{k/2}$ 且 $|q'\alpha-a'|\leqslant P^{-k/2}$。数 $\Theta_1:=q'+P^k|q'\alpha-a'|$ 满足 $\Theta_1\leqslant2P^{k/2}$，且 $\Theta_1>Q_1$，因为否则 $\alpha$ 将落在 $\mathfrak{M}(Q_1;P)$ 中。于是 $\Theta_1^{-1}+P^{-k/2}+P^{-k}\Theta_1\leqslant5R^kP^{-k/2}$。设 $w_0\in\mathbb{N}$ 为使 $\tau(k)$ 的定义中最大值达到的数；它存在，因为 $\tau(k)\geqslant\tau^\circ>0$，而属于 $w$ 的项至多为 $k/(4w^2)$。取 $t'=2w_0$ 应用 (C4)，于是 $(k-2\Delta_{t'})/t'^2=\tau(k)\geqslant\tau^\circ$。由于 $t'\geqslant2$，有 $R^{2k/t'^2}\leqslant P^{k\eta/2}$，从而得到
$$f(\alpha)\ll P^{1-\tau^\circ+(k/2+1)\varepsilon_3+k\eta/2}+P^{1/2+\varepsilon_3}.$$
这里 $(k/2+1)\varepsilon_3+k\eta/2<\frac34(\tau^\circ-z_*)$，且 $z_*+\varepsilon_3<\frac12$。所以当 $P$ 大时 $|f(\alpha)|\leqslant P^{1-z_*}$，而取 $Y=P$、$V=P^{1-z_*}$ 与 $\mathcal{A}(P,R)$ 的示性函数（于是 $w=1$）应用引理 A.34，给出
$$\int_{\mathbb{T}\setminus\mathfrak{M}(Q_1;P)}|f(\alpha)|^s\,\mathrm{d}\alpha\leqslant\int_{\mathbb{T}}|f(\alpha)|^s\mathbf{1}\big[|f(\alpha)|\leqslant P^{1-z_*}\big]\,\mathrm{d}\alpha\notag$$
$$\ll P^{s-k-\xi z_*+4k\gamma+2\varepsilon}\leqslant P^{s-k+\kappa}Q^{-2\xi z_*/k}. \tag{A.59}$$
**中等高度的弧.** 设 $P^{1/2}\leqslant Q'\leqslant Q_1$，并令 $M:=P(2Q')^{-2/k}R^{-1}$，如 (C2) 中以 $Q'$ 代替 $Q$。设 $\pi\leqslant R$、$m\in\mathcal{B}'(M,\pi,R)$、$z\in\mathcal{A}(P/m,R)$，并置 $Y:=P/(mz)$、$V:=C_4P^{\varepsilon_3}(P/m)^{1-\tau(k)}z^{-1/2}$。由 (C3)，对 $\alpha\in\mathfrak{N}(Q';P/m)$ 有 $|f(\alpha z^k;Y,\pi)|\leqslant V$。令 $h(\beta):=|f(\beta;Y,\pi)|^s\mathbf{1}[|f(\beta;Y,\pi)|\leqslant V]$。由于 $h$ 非负且以 1 为周期，
$$V_s(\pi,m,z)\leqslant\int_0^1h(\alpha z^k)\,\mathrm{d}\alpha=\int_{\mathbb{T}}h(\beta)\,\mathrm{d}\beta.$$
这里 $f(\cdot;Y,\pi)=F_a$，其中 $a$ 是 $\mathcal{A}(Y,\pi)$ 的示性函数；因 $\pi\leqslant R$，$a\in\mathcal{W}(Y)$。先设 $Y\geqslant P^\gamma$。由于 $m\leqslant MR$，有 $P/m\geqslant(2Q')^{2/k}\geqslant P^{1/k}$；又 $\tau(k)\geqslant\tau^\circ>z_*$ 且 $\varepsilon_3<(\tau^\circ-z_*)/k$，可见对大 $P$ 有
$$VY^{z_*-1}=C_4P^{\varepsilon_3}\left(\frac Pm\right)^{z_*-\tau(k)}z^{1/2-z_*}\leqslant C_4P^{\varepsilon_3-(\tau^\circ-z_*)/k}z^{1/2}\leqslant z^{1/2}.$$
由 $w\leqslant z^{1/2}$ 应用引理 A.34，得到
$$\int_{\mathbb{T}}h(\beta)\,\mathrm{d}\beta\ll z^{(s-2k)/2}\left(\frac{P}{mz}\right)^{s-k-\xi z_*}P^{4k\gamma+2\varepsilon}=\left(\frac Pm\right)^{s-k-\xi z_*}z^{\xi z_*-s/2}P^{4k\gamma+2\varepsilon}.$$
若 $Y<P^\gamma$，则平凡地（当 $Y<1$ 时和式可为空）
$$\int_{\mathbb{T}}h(\beta)\,\mathrm{d}\beta\leqslant Y^s\leqslant Y^{s-k-\xi z_*}P^{\gamma(k+\xi z_*)}\leqslant\left(\frac Pm\right)^{s-k-\xi z_*}z^{-(s-k-\xi z_*)}P^{(k+s)\gamma}.$$
由 (A.58)，在两种情形下都有
$$V_s(\pi,m,z)\ll\left(\frac Pm\right)^{s-k-\xi z_*}z^{-2}P^{(4k+s)\gamma+2\varepsilon}.$$
把它代入 (C2)。关于 $z$ 的求和至多贡献 $\sum_zz^{-2}<2$；素数 $\pi\leqslant R$ 至多有 $R=P^\eta$ 个；且由 $\mathcal{B}'(M,\pi,R)\subseteq(M,MR]$ 与 $s-\xi z_*>2$，有
$$\sum_{M<m\leqslant MR}m^{-k}\left(\frac Pm\right)^{s-k-\xi z_*}\leqslant P^{s-k-\xi z_*}\sum_{m>M}m^{-(s-\xi z_*)}\ll P^{s-k}M^{1-s}\left(\frac PM\right)^{-\xi z_*}.$$
于是 $\sum_{q\leqslant Q'}I_q(M;\mathfrak{N})\ll P^{\varepsilon_3+\eta+(4k+s)\gamma+2\varepsilon}P^{s-k}M^{1-s}(P/M)^{-\xi z_*}$。现在把 (C1) 对 $q\leqslant Q'$ 求和。由于 $\mathfrak{N}(Q';P)\subseteq\bigcup_{q\leqslant Q'}\mathfrak{N}_q(Q';P)$ 且 $R^{s-1}=P^{\eta(s-1)}$，我们有
$$\int_{\mathfrak{N}(Q';P)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll P^{s-k+\kappa}\left(\frac PM\right)^{-\xi z_*}+Q'^2M^sP^{\varepsilon_3-k}.$$
这里 $P/M=(2Q')^{2/k}R\geqslant Q'^{2/k}$，且 $Q'^2M^s\leqslant P^sQ'^{2-2s/k}\leqslant P^sQ'^{-2\xi z_*/k}$，因为 $s-k\geqslant\xi z_*$。因此
$$\int_{\mathfrak{N}(Q';P)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll P^{s-k+\kappa}Q'^{-2\xi z_*/k}\qquad(P^{1/2}\leqslant Q'\leqslant Q_1). \tag{A.60}$$

**结论.** 若 $Q\geqslant Q_1$，则 $\mathfrak{m}(Q)\subseteq\mathbb{T}\setminus\mathfrak{M}(Q_1;P)$，(A.59) 适用。若 $Q<Q_1$，取 $J_0\geqslant0$ 为使 $2^{-J_0-1}Q_1\leqslant Q$ 的最小整数。则
$$\mathfrak{m}(Q)\subseteq\left(\mathbb{T}\setminus\mathfrak{M}(Q_1;P)\right)\cup\bigcup_{j=0}^{J_0}\mathfrak{N}(2^{-j}Q_1;P),$$
且由 $J_0$ 的选取，对 $0\leqslant j\leqslant J_0$ 有 $2^{-j}Q_1\geqslant2^{-J_0}Q_1>Q\geqslant P^{1/2}$。由 (A.59) 与 (A.60) 得
$$\int_{\mathfrak{m}(Q)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll P^{s-k+\kappa}Q^{-2\xi z_*/k}\left(1+\sum_{i\geqslant0}2^{-2i\xi z_*/k}\right)\ll P^{s-k+\kappa}Q^{-2\xi z_*/k}.$$
最后，因 $Q\geqslant P^{1/2}$ 且 $2\kappa\leqslant\frac43\xi z_*/k$，有 $P^\kappa\leqslant Q^{2\kappa}\leqslant Q^{\xi z_*/k}$。 □

当 $z\mathcal{G}(z)$ 为凹函数时，结论即 Remark 11.5 中所述者；本命题的要点在于并不需要凹性。

**该定理.** 如前，记 $(\Psi^\circ,\tau^\circ)$ 为 §A.4 中的两对之一。

**定理 A.36.** 设 $k\geqslant6$。设 $n\geqslant1$ 为整数，$c_0<c_1<\cdots<c_n$ 为实数，且具有以下性质：
（R1）$0<c_0<\tau^\circ$ 且 $c_n<\frac12\zeta^\circ$；
（R2）$\inf\big\{v/(1-\theta_k(2v)/k):c_{j-1}\leqslant v<c_j\big\}>c_j$（$1\leqslant j\leqslant n$）；
（R3）$\Psi^\circ(c_{n-1})-\Psi^\circ(c_n)\geqslant\frac2k$。
置 $Y:=k\Psi^\circ(c_n)+2n$，并假定 $Y\geqslant4.19k$。
（i）有 $G(k)\leqslant\lfloor Y\rfloor+1$。
（ii）定理 2.5 的结论（其中 $\varrho^\dagger$ 按该处定义）对 $k$ 与每个实数 $s_1>Y$ 成立，定理 2.4 的结论对 $k$ 与每个整数 $\ell>\frac12Y$ 成立。参数按 $k$、$s_1$ 或 $\ell$、数 $c_0,\ldots,c_n$ 以及情形来选取。

定理 2.4 与 2.5 是对 $k\geqslant37$ 与一个容许数 $\Theta$ 陈述的；第 (ii) 部分对二者皆无要求。条件 (R2) 说明：每个始于 $[c_{j-1},c_j)$ 的步骤都终止于 $c_j$ 之外。这可以借助引理 A.28(v) 验证：若 $\tilde\theta$ 如该引理所述、定义在包含 $[2c_{j-1},2c_j]$ 的一个区间上，则只要 $c_j<c_{j-1}/(1-\tilde\theta(2c_{j-1})/k)$，对 $j$ 的 (R2) 便成立。于是点 $c_j$ 可递归地定义，且每一步都尽其起点处最佳链所允许地长。条件 (R3) 说明最后一步不增加 $Y$：它等价于 $k\Psi^\circ(c_n)+2n\leqslant k\Psi^\circ(c_{n-1})+2(n-1)$。

**证明. 参数.** 由 (R2) 存在数 $\epsilon\in(0,\frac1k]$ 使
$$\frac{v}{1-\theta_k(2v)/k}\geqslant\frac{c_j}{1-\epsilon}\qquad(c_{j-1}\leqslant v<c_j,\ 1\leqslant j\leqslant n). \tag{A.61}$$
由引理 A.29(i)，函数 $\Psi^\circ$ 连续且递减，故由 (R3) 存在唯一的数 $z_0$ 使
$$c_{n-1}\leqslant z_0<c_n\qquad\text{且}\qquad\Psi^\circ(z_0)=\Psi^\circ(c_n)+\frac2k.$$
令 $\Theta:=\theta_k(2c_0)$。则 $\frac23\leqslant\theta_k(2c_n)\leqslant\Theta\leqslant\frac12k$；这里第一个不等式成立，因为引理 A.27(iii) 给出 $\sigma_k(\frac23)\geqslant\frac14$，而 $2c_n<\zeta^\circ<\frac14$。又因 $\sigma_k$ 左连续，有 $\sigma_k(\Theta)\geqslant2c_0>0$。于是 §A.4 中关于参数的段落适用于此 $\Theta$：参数 $\delta_0,\varepsilon_2,\gamma,\varepsilon$ 满足 (A.52)，而 $\theta(\cdot)$ 如该处定义。我们假设 $\delta_0$ 与 $\varepsilon_2$ 小到
$$\delta_0+\varepsilon_2\leqslant\epsilon\qquad\text{且}\qquad z_0\leqslant(1-\delta_0)c_n. \tag{A.62}$$
由 (A.53) 便有 $\theta(z_0)\geqslant\theta_k(2c_n)\geqslant\frac23$。

**步骤.** 对 $0<v\leqslant\zeta^\circ$ 令 $S(v):=v/(1-\theta(v)/((1+\varepsilon_2)k))$，即引理 A.30(ii) 在 $v$ 处所允许的最短步骤的终点；并令
$$\underline{S}(z):=\inf\{S(v):z\leqslant v\leqslant\zeta^\circ\}\qquad(0<z\leqslant\zeta^\circ).$$
我们需要两个事实。第一，有
$$\frac{z}{1-1/(2k)}\leqslant\underline{S}(z)\leqslant S(z)\leqslant2z,\qquad\underline{S}(z)\leqslant\underline{S}(z')\leqslant\frac{z'}{z}\underline{S}(z)\qquad(0<z<z'\leqslant\zeta^\circ). \tag{A.63}$$
事实上，$1\leqslant\theta(v)\leqslant\frac12k$ 且 $1+\varepsilon_2\leqslant2$，这给出第一串不等式；而 $\underline{S}$ 按其定义为非减。若 $\underline{S}(z)<\underline{S}(z')$，则 $\underline{S}(z)$ 是 $S(v)$ 在 $z\leqslant v<z'$ 上的下确界；对这些 $v$ 有 $\theta(v)\geqslant\theta(z')$，因此 $S(v)\geqslant(z/z')S(z')\geqslant(z/z')\underline{S}(z')$。特别地，$\underline{S}$ 连续。第二，有
$$\underline{S}(z)\geqslant c_j\qquad\text{当 } c_{j-1}\leqslant z\leqslant\zeta^\circ \text{ 且 } 1\leqslant j\leqslant n. \tag{A.64}$$
为看清这一点，设 $z\leqslant v\leqslant\zeta^\circ$ 且 $v':=v/(1-\delta_0)$。则 $v'>c_{j-1}\geqslant c_0$，故 $\theta_k(2v')\leqslant\Theta$，且由 (A.53) 有 $\theta(v)=\theta_k(2v')$。对 $0\leqslant a\leqslant\frac12$ 有
$$\frac{1-a}{1-a/(1+\varepsilon_2)}=1-\frac{a\varepsilon_2}{1+\varepsilon_2-a}\geqslant1-\varepsilon_2;$$
取 $a=\theta(v)/k$，这说明
$$S(v)\geqslant(1-\delta_0)(1-\varepsilon_2)\frac{v'}{1-\theta_k(2v')/k}.$$
若 $v'<c_j$，则最后一个分式由 (A.61) 至少为 $c_j/(1-\epsilon)$；若 $v'\geqslant c_j$，则它至少为 $c_j/(1-\frac1k)\geqslant c_j/(1-\epsilon)$。由于由 (A.62) 有 $(1-\delta_0)(1-\varepsilon_2)\geqslant1-\epsilon$，便得到 $S(v)\geqslant c_j$，即 (A.64)。

**势函数.** 我们置
$$\mathcal{G}(z):=\Psi^\circ(z)\ (z\geqslant z_0),\qquad\mathcal{G}(z):=\max\left\{\Psi^\circ(z_0),\ \frac2k+\mathcal{G}\big(\underline{S}(z)\big)\right\}\ (0<z<z_0).$$
由 (A.63) 中第一个不等式，这依次在区间 $[z_0(1-\frac1{2k})^m,\infty)$（$m=1,2,\ldots$）上定义 $\mathcal{G}$，从而在 $(0,\infty)$ 上定义。令 $L:=\Psi^\circ(z_0)-2$。我们断言 $\mathcal{G}$ 连续且非增，且
$$0\leqslant\mathcal{G}(z)-\mathcal{G}(z')\leqslant L\log\frac{z'}{z}\qquad(0<z<z'\leqslant\zeta^\circ), \tag{A.65}$$
并且
$$\mathcal{G}(z)\leqslant\Psi^\circ(c_n)+\frac{2(n-j+1)}{k}\qquad(z\geqslant c_{j-1},\ 1\leqslant j\leqslant n+1). \tag{A.66}$$
在 $[z_0,\infty)$ 上函数 $\mathcal{G}$ 连续且递减。对几乎所有的 $v\in(z_0,\zeta^\circ)$，不等式 (A.55) 给出 $\mathcal{G}'(v)\leqslant\Psi^\circ(v)-2\leqslant L$，故当 $z\geqslant z_0$ 时 (A.65) 成立。现设 $z_1\leqslant z_0$，且 $\mathcal{G}$ 在 $[z_1,\infty)$ 上连续非增，并对 $z_1\leqslant z<z'\leqslant\zeta^\circ$ 满足 (A.65)；我们证明以 $z_1(1-\frac1{2k})$ 代替 $z_1$ 后同样成立。对 $z_1(1-\frac1{2k})\leqslant z<z_0$ 有 $z_1\leqslant\underline{S}(z)\leqslant2z<\zeta^\circ$。于是由 (A.63)，函数 $z\mapsto\mathcal{G}(\underline{S}(z))$ 在该范围上连续非增，且对其中 $z<z'$ 有
$$\mathcal{G}(\underline{S}(z))-\mathcal{G}(\underline{S}(z'))\leqslant L\log\frac{\underline{S}(z')}{\underline{S}(z)}\leqslant L\log\frac{z'}{z}.$$
加上 $\frac2k$ 并与常数取最大值后，这些性质保持不变。当 $z$ 从下方趋于 $z_0$ 时，$\mathcal{G}(z)$ 趋于 $\max\{\Psi^\circ(z_0),\frac2k+\Psi^\circ(\underline{S}(z_0))\}$；而它就是 $\Psi^\circ(z_0)=\mathcal{G}(z_0)$，因为由 (A.64) 有 $\underline{S}(z_0)\geqslant c_n$ 且 $\frac2k+\Psi^\circ(c_n)=\Psi^\circ(z_0)$。故 $\mathcal{G}$ 在 $z_0$ 处连续，断言对 $[z_1(1-\frac1{2k}),\infty)$ 成立；对 $z<z_0<z'$，把关于 $z,z_0$ 与 $z_0,z'$ 的两条 (A.65) 相加即可。由归纳，$\mathcal{G}$ 在 $(0,\infty)$ 上连续非增，且 (A.65) 成立。最后，(A.66) 对 $n+1-j$ 归纳证明。对 $j=n+1$ 它成立，因为 $c_n>z_0$。设 $j\leqslant n$ 且 $z\geqslant c_{j-1}$。若 $z\geqslant z_0$，则 $\mathcal{G}(z)\leqslant\Psi^\circ(z_0)=\Psi^\circ(c_n)+\frac2k$。若 $z<z_0$，则由 (A.64) 有 $\underline{S}(z)\geqslant c_j$，故由 $j+1$ 的情形 $\mathcal{G}(\underline{S}(z))\leqslant\Psi^\circ(c_n)+\frac{2(n-j)}{k}$，而 (A.66) 由 $\mathcal{G}(z)$ 的定义得出。对 $j=1$ 与 $z=c_0$ 我们得到
$$k\mathcal{G}(c_0)\leqslant k\Psi^\circ(c_n)+2n=Y. \tag{A.67}$$

**归纳.** 我们以 $u:=c_0$ 与数 $z_0$ 应用引理 A.30。有 $c_0\leqslant c_{n-1}\leqslant z_0<c_n<\frac12\zeta^\circ$ 且 $\theta(z_0)\geqslant\frac23$，而 (G1) 由 $\mathcal{G}$ 的定义成立。由已证之事，$\mathcal{G}$ 非增，且它局部 Lipschitz 连续（因为 (A.65) 以及它在 $[z_0,\infty)$ 上与 $\Psi^\circ$ 一致）。此外，由 (A.65) 且因在 $(0,z_0]$ 上 $\mathcal{G}\geqslant\Psi^\circ(z_0)$，对几乎所有 $z\in(0,z_0)$ 有
$$-z\mathcal{G}'(z)\leqslant L=\Psi^\circ(z_0)-2\leqslant\mathcal{G}(z)-2;$$
这就是 (G2)。对 (G3)，设 $0<z<z_0$ 且 $z'\geqslant\underline{S}(z)$。则 $z'\geqslant\underline{S}(z)$，且因 $\mathcal{G}$ 非增，$\mathcal{G}(z)$ 的定义给出
$$\mathcal{G}(z')\leqslant\mathcal{G}(\underline{S}(z))\leqslant\mathcal{G}(z)-\frac2k.$$
于是引理 A.30 适用。取 $\Phi(x,\lambda):=k\lambda\mathcal{G}(\max\{\lambda,\gamma c_0\}/x)$，则命题 8.3 的断言成立，且对 $\gamma\leqslant x\leqslant1$，函数 $\lambda\mapsto\Phi(x,\lambda)-2k\lambda$ 在 $[0,\zeta^\circ x]$ 上非减。

**圆法.** 设 $s>Y$ 为实数。由假设 $s>4.19k\geqslant4k+1$。取定 $z_*$ 使 $c_0<z_*<\tau^\circ$。由 (A.67) 有 $k\mathcal{G}(z_*)\leqslant k\mathcal{G}(c_0)\leqslant Y<s$。因此引理 A.34 与命题 A.35 关于 $\mathcal{G},s,z_*$ 的假设成立，其中 $u=c_0$、$\xi=s-k\mathcal{G}(z_*)\geqslant s-Y$。势函数依赖于 $\delta_0$ 与 $\varepsilon_2$，但不依赖于仍待选取的参数。我们选取满足 (A.52) 且 $(4k+s)\gamma+2\varepsilon\leqslant\xi z_*/(8k)$ 的 $\gamma,\varepsilon$，然后取 $\eta$ 小到除 §3 与引理 A.29、A.30 的要求之外，命题 A.35 适用、§9.1 的 (B3) 对 $u=s$ 与 $\varrho=1$ 成立、且 (V) 成立；这是可能的，因为 $(s-2\lfloor k/2\rfloor-4)/(2k)>(3k-3)/(2k)>1$。置 $\nu_0:=\min\{\xi z_*/k,1/(6k)\}$。对 $P^{1/2}\leqslant Q\leqslant P^{k/2}$，命题 A.35 给出
$$\int_{\mathfrak{m}(Q)}|f|^s\,\mathrm{d}\alpha\ll P^{s-k}Q^{-\xi z_*/k}\leqslant P^{s-k}Q^{-\nu_0}.$$
对 $1\leqslant Q<P^{1/2}$ 有 $\mathfrak{m}(Q)\subseteq\mathfrak{m}(P^{1/2})\cup\big(\mathfrak{M}(P^{1/2};P)\setminus\mathfrak{M}(Q;P)\big)$，而 (B3) 把第二个集合上的积分界为 $P^{s-k}Q^{-1}$；由于 $P^{-\nu_0/2}\leqslant Q^{-\nu_0}$ 且 $Q^{-1}\leqslant Q^{-\nu_0}$，我们得到对 $1\leqslant Q\leqslant P^{k/2}$ 的 (9.2)，其中 $\nu_0$ 如此。定理 2.3 证明中 §9.2 标题为“圆法”的那一部分只用到 (9.2)、(V)、不等式 $s\geqslant4k+1$ 与不等式 $\nu_0<1/(6k)$，它表明当 $s$ 为整数时 $G(k)\leqslant s$。这证明了 (i)。§§9.3 与 9.4 中定理 2.4 与 2.5 的证明对参数的选择与势函数的依赖，只通过 (9.2)（对 $s=2\ell$ 与 $s=s_1$）体现，而在定理 2.4 的情形还通过不等式 $2\ell>4.19k$（它成立是因为 $2\ell>Y\geqslant4.19k$）。定理 2.5 的证明中不等式 $s_1>4.19k$ 只用于说明 $\varrho^\dagger>1.5$，而这并不需要：该证明用到的是 $0<\varrho^\dagger\leqslant(s_1-k-5)/(2k)<(s_1-2\lfloor k/2\rfloor-4)/(2k)$，它因 $s_1>4k+1$ 而成立。这些证明不使用假设 $k\geqslant37$，且两种情形下相同。由于 $2\ell>Y$ 与 $s_1>Y$，刚才所证适用于 $s=2\ell$ 与 $s=s_1$。这给出 (ii)。 □

此证明中的数 $k\mathcal{G}(c_0)$ 不能通过另选势函数而降低，只要势函数要非增、要自某点 $z_0$ 起与 $\Psi^\circ$ 一致、且要在 $z_0$ 之下满足 (G3)：函数 $\mathcal{G}$ 是具有这些性质的最小者。与定理 A.31 相比有两项收益。该定理的势函数沿始于 $v$ 的步骤下降的量是用 $\theta(\cdot)$ 在整个步骤上的值形成的，而这些值小于 $\theta(v)$；对 $\tau_k$ 与 $z_k$ 之间的各步骤求和，这在 $\mathcal{Y}_k(\Theta_k)$ 中大致花费 $\log(\Theta_k/\theta_k(2z_k))$。其次，序列可以终止于 $\frac12\zeta^\circ$ 以下的任意点，而种子 $z_k$ 是预先给定的（对 $k=37$ 有 $z_{37}=\frac1{10}$，而下文所用的序列终止于 $c_n=0.1048\ldots$）。
