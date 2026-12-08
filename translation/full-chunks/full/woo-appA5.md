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

#### A.7. 数值. 计算（Numerical values. The computation）

定理 A.36 的序列由 §10.4 的程序以定向舍入构造如下。令
$$D_k:=\min\big\{\lceil1.45\sqrt k\rceil+7,\ k-1\big\},$$
并把数 $p_D:=1/(D(D+1))$（$3\leqslant D\leqslant D_k$）与数 $2^{-J-1}$（$1\leqslant J\leqslant40$）称为分点。对分点 $b$，令 $J(b)$ 为使 $0\leqslant J\leqslant\min\{k-2,40\}$ 且 $2^{J+1}b\leqslant1$ 的最大整数 $J$，并令 $D(b)$ 为使 $3\leqslant D\leqslant D_k$ 且 $b\leqslant p_D$ 的最大整数 $D$（若存在）。在层级 $t\leqslant b$ 处，我们使用引理 A.28(iii) 意义下的链，其中区间 $(1,R_{J'}(t)]$ 满足 $J'\leqslant J(b)$，帐篷 $T_D$ 满足 $D\leqslant D(b)$；其类型对每个 $t\in(0,b]$ 都在引理 A.28(iv) 的意义下容许。程序使用如下这些链。第一，仅用区间 $(1,R_{J(b)}(t)]$。第二，区间 $(1,R_{J'}(t)]$ 后接帐篷 $T_{D_1},\ldots,T_{D_2}$，其中 $D_2\leqslant D(b)$，对每个 $D_1$ 取 $J'=\min\{J(b),J_c(D_1)\}$ 与 $J'=\min\{J(b),J_c(D_1)+1\}$ 两种，其中 $J_c(D):=\lfloor\frac12(D^2-5)\rfloor$ 是使条件 $l_D\leqslant R_J(t)$ 中的数 $a_1=2(J+2)/(D^2-1)$ 至多为 1 的最大 $J$。第三，对 $k$ 容许的词 $w\in W$ 及其指标 $\nu$，用区间 $P_{w,\nu}$；若 $c_w>0$ 则前面接 $(1,R_{J(b)}(t)]$，后面不接帐篷，或接帐篷 $T_{D_1},\ldots,T_{D_2}$（$D_1\leqslant8$、$D_2\leqslant D(b)$）。在带帐篷的链中，每对相邻帐篷 $T_{D-1},T_D$ 可以用 $M_D$ 桥接，即换成 $T_{D-1},M_D,T_D$；链可以在 $T_{D_2}$ 之后以 $M_{D_2+1}$ 结尾（若 $D_2+1\leqslant k-1$），以 $Q_{D_2,1}$ 或 $Q_{D_2,2}$ 结尾（若 $D_2\leqslant k-2$），或以 $N_{D_2+1,1}$ 或 $N_{D_2+1,2}$ 结尾（若 $D_2+1\leqslant k-2$）。最后，还有链 $(1,R_{J(b)}(t)],M_D$（$3\leqslant D\leqslant\min\{8,k-1\}$）与 $(1,R_{J(b)}(t)],N_{D,\iota}$（$3\leqslant D\leqslant\min\{8,k-2\}$，$\iota\in\{1,2\}$）。对 $0<t\leqslant b$，令 $\hat\theta_b(t)$ 为这些链所对应的引理 A.28(iv) 中的数 $\hat\theta(t)$ 中的最大者。则 $\theta_k\geqslant\hat\theta_b$ 在 $(0,b]$ 上成立，且 $t\mapsto t/(1-\hat\theta_b(t)/k)$ 在该处非减，因为它是有限多个非减函数中的最大者。

起点 $c_0$ 是一个低于 $\tau^\circ$ 的浮点数，与它相差不超过末位两位。设已求得 $c=c_{j-1}$，并令 $b$ 为使 $b>2c$ 的最小分点。把引理 A.28(v) 施于每条链，得到
$$\frac{v}{1-\theta_k(2v)/k}\geqslant\frac{c}{1-\hat\theta_b(2c)/k}\qquad(c\leqslant v\leqslant\tfrac12b).$$
若右端超过 $\frac12b$，则借助下一个分点 $b'$（其链用在 $b$ 处的值）把 $v$ 的范围延续到 $\frac12b$ 之外：同样地，有
$$\frac{v}{1-\theta_k(2v)/k}\geqslant\frac{\frac12b}{1-\hat\theta_{b'}(b)/k}\qquad(\tfrac12b\leqslant v\leqslant\tfrac12b'),$$
依此类推。数 $c_j$ 是一个低于如此所得各下界之最小者的浮点数，于是 (R2) 对 $j$ 成立。第二个界之所以要紧，是因为 $\theta_k$ 可能在点 $p_D$ 处向下跳跃（(A.48) 的函数 $\theta_\star^\circ$ 当 $D\geqslant8$ 时在那里跳跃 $(D-3)/(2(3D+1))$；极限函数 $\theta_\star$ 对 $D\geqslant8$ 在那里连续，但 $p_D$ 两侧的链不同）：否则，一个在 $\frac12p_D$ 前不久开始的步骤会终止于在其之后开始的各步骤的终点之外。在点 $2^{-J-1}$ 处，$I_0\cup\cdots\cup I_J$ 的右端点不跳跃，因为 $R_J(2^{-J-1})=R_{J-1}(2^{-J-1})$；这些点之所以需要，是因为在一个范围上所用的链必须在该范围上处处容许。序列在 $c_j<\frac12\zeta^\circ$ 时继续，即在第一种情形中 $c_j<\frac{13}{120}$、在第二种情形中 $c_j<\frac1{10}$ 时继续。在满足 (R3) 的指标 $n\geqslant1$ 中，程序取使其对 $k\Psi^\circ(c_n)+2n$ 的上界最小者。我们把这个上界记为
$$Y^\flat(k)\ (6\leqslant k\leqslant5000)\qquad\text{与}\qquad Y^{\mathrm{VW}}(k)\ (7\leqslant k\leqslant20),$$
分别对应第一种与第二种情形，并置
$$G^\flat(k):=\lfloor Y^\flat(k)\rfloor+1,\qquad \ell^\flat(k):=\lfloor\tfrac12Y^\flat(k)\rfloor+1,$$
$$G^{\mathrm{VW}}(k):=\lfloor Y^{\mathrm{VW}}(k)\rfloor+1,\qquad \ell^{\mathrm{VW}}(k):=\lfloor\tfrac12Y^{\mathrm{VW}}(k)\rfloor+1.$$
在第二种情形中，数 $\Psi_k^{\mathrm{VW}}(c_j)$ 以分数形式精确计算，而点 $c_j$ 是浮点数。在第一种情形中，(R3) 与 $\Psi(c_n)$ 中的对数以定向舍入求值，并且两者都用 40 位十进制算术再次认证；见 §A.11。

**命题 A.37.** （i）设 $6\leqslant k\leqslant5000$。则 $G(k)\leqslant G^\flat(k)$。若 $k$ 不是 2 的幂，则 $G^+(k)\leqslant\ell^\flat(k)$。定理 2.5 的结论对每个实数 $s_1>Y^\flat(k)$ 成立。
（ii）设 $6\leqslant k\leqslant5000$。则 $G^\flat(k)<C_0^\star k-0.46\sqrt k$ 且 $Y^\flat(k)<C_0^\star k-0.59\sqrt k$。此外，当 $k\geqslant639$ 时 $G^\flat(k)<C_0^\star k-\sqrt k$；当 $k\geqslant471$ 时 $Y^\flat(k)<C_0^\star k-\sqrt k$。
（iii）设 $6\leqslant k\leqslant5000$。则 $\ell^\flat(k)<\frac12C_0^\star k-0.16\sqrt k$，且当 $k\geqslant873$ 时 $\ell^\flat(k)<\frac12C_0^\star k-\frac12\sqrt k$。

**证明.** （i）由构造，存在满足 (R1)–(R3)（对 $(\Psi,\tau_k)$）且使 $k\Psi(c_n)+2n\leqslant Y^\flat(k)$ 的序列。于是由定理 A.36 即得诸断言，因为 $2\ell^\flat(k)>Y^\flat(k)$。
（ii）、（iii）我们对每个 $k$ 计算了 $Y^\flat(k)$。这些断言是诸有理数之间的不等式与 $C_0^\star$ 的严格界，它们已在所述范围内对每个 $k$ 用精确算术核验；带 $-\sqrt k$ 与 $-\frac12\sqrt k$ 的三个不等式分别在 $k=638,470,872$ 处失效，其次序与陈述的次序一致。$(G^\flat(k)-C_0^\star k)/\sqrt k$、$(Y^\flat(k)-C_0^\star k)/\sqrt k$ 与 $(\ell^\flat(k)-\frac12C_0^\star k)/\sqrt k$ 的最大值分别为 $-0.4660\ldots,-0.5942\ldots$ 与 $-0.1668\ldots$，都在 $k=57$ 处取到，那里 $G^\flat(57)=351$、$\ell^\flat(57)=176$；$G^\flat(k)/k$ 的最大值为 $30921/4985=6.2028\ldots$，在 $k=4985$ 处取到，那里 $G^\flat(k)=30921$。 □

例如，有 $G(21)\leqslant122$、$G(37)\leqslant224$、$G(50)\leqslant307$、$G(100)\leqslant615$、$G(1000)\leqslant6186$ 与 $G(5000)\leqslant31014$（表 8），而对 $k=37,50,100,1000$ 有 $\ell^\flat(k)=112,154,308,3093$。对 $21\leqslant k\leqslant36$，数 $G^\flat(k)$ 比 (1.1) 的界小 31 到 64，该范围内 $G^\flat(k)/k$ 的最大值为 $205/34=6.0294\ldots$，在 $k=34$ 处取到。对 $k=6$ 有 $Y^\flat(6)=31.2470\ldots$，故 $G^\flat(6)=32$、$\ell^\flat(6)=16$（见 Remark A.44）。对 $37\leqslant k\leqslant5000$，步骤数 $n$ 介于 $0.94k$ 与 $1.05k$ 之间，端点 $c_n$ 介于 $0.1036$ 与 $\frac{13}{120}$ 之间；对 $6\leqslant k\leqslant36$，它们介于 $0.0730$ 与 $0.1083$ 之间。没有任何细分会影响结果，而舍入对 $Y^\flat(k)$ 的影响至多是 $10^{-8}$ 量级；因此整数 $G^\flat(k)$ 就是这些链所给出的那些。在少数情形中 $Y^\flat(k)$ 恰在某个整数之下或之上：对 $37\leqslant k\leqslant5000$，它的分数部分对三个 $k$ 超过 $0.999$，最大者为 $k=917$ 时的 $0.99989\ldots$，而对五个 $k$ 小于 $0.001$，最小者为 $k=3227$ 时的 $0.00024\ldots$；对 $6\leqslant k\leqslant36$，数 $Y^\flat(k)$ 比下一个整数至少小 $0.048$。我们没有把递推推到 $k=5000$ 之外；对更大的 $k$，本附录的界依赖定理 A.31 与命题 A.33。

表 8. 命题 A.37 的数 $Y^\flat(k)$、$G^\flat(k)$ 与 $\ell^\flat(k)$，以及所用序列的步骤数 $n$：有 $G(k)\leqslant G^\flat(k)$，且当 $k$ 不是 2 的幂时 $G^+(k)\leqslant\ell^\flat(k)$。最后一列给出此前已知的 $G(k)$ 的界：对 $k\leqslant36$ 是 (1.1) 的界，对 $k\geqslant37$ 是表 3 的界。

| $k$ | $n$ | $Y^\flat(k)$ | $G^\flat$ | $\ell^\flat$ | 此前 |
|---|---|---|---|---|---|
| 21 | 17 | 121.6761 | 122 | 61 | 153 |
| 22 | 18 | 128.0010 | 129 | 65 | 161 |
| 23 | 19 | 134.3320 | 135 | 68 | 169 |
| 24 | 21 | 140.6089 | 141 | 71 | 178 |
| 25 | 22 | 146.9290 | 147 | 74 | 186 |
| 26 | 23 | 153.2301 | 154 | 77 | 194 |
| 27 | 24 | 159.5223 | 160 | 80 | 203 |
| 28 | 25 | 165.7901 | 166 | 83 | 211 |
| 29 | 26 | 172.1266 | 173 | 87 | 220 |
| 30 | 27 | 178.4739 | 179 | 90 | 229 |
| 31 | 28 | 184.8712 | 185 | 93 | 237 |
| 32 | 29 | 191.2973 | 192 | 96 | 246 |
| 33 | 31 | 197.6174 | 198 | 99 | 254 |
| 34 | 32 | 204.0533 | 205 | 103 | 263 |
| 35 | 33 | 210.5121 | 211 | 106 | 272 |
| 36 | 34 | 216.9282 | 217 | 109 | 281 |
| 37 | 35 | 223.3367 | 224 | 112 | 273 |
| 38 | 36 | 229.7112 | 230 | 115 | 279 |
| 39 | 37 | 236.1359 | 237 | 119 | 285 |
| 40 | 39 | 242.4291 | 243 | 122 | 291 |
| 41 | 40 | 248.8133 | 249 | 125 | 297 |
| 50 | 50 | 306.0160 | 307 | 154 | 353 |
| 57 | 57 | 350.0322 | 351 | 176 | 405 |
| 64 | 65 | 393.1624 | 394 | 197 | 456 |
| 100 | 101 | 614.7822 | 615 | 308 | 680 |
| 128 | 130 | 787.0870 | 788 | 394 | 854 |
| 200 | 204 | 1231.2630 | 1232 | 616 | 1306 |
| 256 | 262 | 1577.3910 | 1578 | 789 | 1662 |
| 470 | 485 | 2901.5824 | 2902 | 1451 | 3024 |
| 471 | 486 | 2907.6987 | 2908 | 1454 | 3030 |
| 500 | 516 | 3087.3875 | 3088 | 1544 | 3215 |
| 638 | 659 | 3942.0152 | 3943 | 1972 | 4091 |
| 639 | 660 | 3948.1574 | 3949 | 1975 | 4098 |
| 872 | 902 | 5392.0269 | 5393 | 2697 | 5577 |
| 873 | 903 | 5398.2360 | 5399 | 2700 | 5583 |
| 1000 | 1036 | 6185.5549 | 6186 | 3093 | 6389 |
| 2000 | 2078 | 12388.2484 | 12389 | 6195 | 12725 |
| 3000 | 3122 | 18594.7947 | 18595 | 9298 | 19056 |
| 4985 | 5197 | 30920.0283 | 30921 | 15461 | 31614 |
| 5000 | 5213 | 31013.1898 | 31014 | 15507 | 31709 |

**命题 A.38.** 对 $7\leqslant k\leqslant20$ 有 $G(k)\leqslant G^{\mathrm{VW}}(k)$，其中数 $G^{\mathrm{VW}}(k)$ 取表 9 之值；即
$$G(7)\leqslant33,\ G(8)\leqslant39,\ G(9)\leqslant45,\ G(10)\leqslant51,\ G(11)\leqslant57,$$
$$G(12)\leqslant63,\ G(13)\leqslant70,\ G(14)\leqslant76,\ G(15)\leqslant82,\ G(16)\leqslant88,$$
$$G(17)\leqslant95,\ G(18)\leqslant101,\ G(19)\leqslant107,\ G(20)\leqslant113.$$
此外，定理 2.4 的结论对每个整数 $\ell\geqslant\ell^{\mathrm{VW}}(k)$ 成立，定理 2.5 的结论对每个实数 $s_1>Y^{\mathrm{VW}}(k)$ 成立。特别地，当 $k\ne8,16$ 时 $G^+(k)\leqslant\ell^{\mathrm{VW}}(k)$；数 $\ell^{\mathrm{VW}}(k)$ 见表 9。

**证明.** 这是第二种情形下的定理 A.36。程序精确验证 (V1)–(V3) 与 (R3)；它验证 (R1)；点 $c_j$ 的构造方式保证 (R2) 成立；且数 $Y^{\mathrm{VW}}(k)$ 超过 $4.19k$。最后 $2\ell^{\mathrm{VW}}(k)>Y^{\mathrm{VW}}(k)$。 □

[38] 的表格在两处进入：通过函数 $\Psi_k^{\mathrm{VW}}$（它在关键范围内小于 $\Psi$），以及通过指数 $\tau_k^{\mathrm{VW}}$（它大于 $\tau_k$）；两者中前者更重要。数 $Y^{\mathrm{VW}}(k)$ 比下一个整数至少小 $0.09$。对 $k=17$，数 $Y^{\mathrm{VW}}(17)=94.0387\ldots$ 仅略微超过 94，故界 $G(17)\leqslant94$ 只是差一点而未达到。不用这些表格（即第一种情形），递推对 $7\leqslant k\leqslant20$ 给出 $G^\flat(k)=37,42,48,54,60,67,73,79,85,91,97,104,110,116$，比前者大 2 到 4，而数 $\ell^\flat(k)$ 比 $\ell^{\mathrm{VW}}(k)$ 大 1 或 2。

表 9. 命题 A.38 的界 $G(k)\leqslant G^{\mathrm{VW}}(k)$ 与 $G^+(k)\leqslant\ell^{\mathrm{VW}}(k)$，以及 §A.4 的数 $T_k$、所用序列的步骤数 $n$ 与端点 $c_n$；对 $k=8$ 与 $k=16$，数 $\ell^{\mathrm{VW}}(k)$ 在定理 2.4(ii) 中是容许的。标为“此前”的各列包含此前已知的界：对 $G(k)$，$k\leqslant13$ 取 [48, Theorem 1.1]，$k\geqslant14$ 取 [7, Theorem 1.3]；对 $G^+(k)$，取 [7, Theorem 9.1]，$k=16$ 时取 [7, Theorem 9.2] 中的数；对 $k=8$（此时 $G^+(8)=32$）没有条目。[13] 的界在定理 A.2 与定理 A.3 之后作比较。

| $k$ | $T_k$ | $n$ | $c_n$ | $Y^{\mathrm{VW}}(k)$ | $G^{\mathrm{VW}}(k)$ | 此前 | $\ell^{\mathrm{VW}}(k)$ | 此前 |
|---|---|---|---|---|---|---|---|---|
| 7 | 48.47 | 2 | 0.0695 | 32.1041 | 33 | 31 | 17 | 22 |
| 8 | 58.01 | 3 | 0.0796 | 38.1574 | 39 | 39 | 20 | – |
| 9 | 67.51 | 4 | 0.0844 | 44.3605 | 45 | 47 | 23 | 29 |
| 10 | 76.95 | 5 | 0.0886 | 50.5027 | 51 | 55 | 26 | 33 |
| 11 | 86.40 | 6 | 0.0906 | 56.6732 | 57 | 63 | 29 | 37 |
| 12 | 95.66 | 7 | 0.0922 | 62.9089 | 63 | 72 | 32 | 41 |
| 13 | 104.95 | 8 | 0.0930 | 69.1032 | 70 | 81 | 35 | 44 |
| 14 | 114.19 | 9 | 0.0941 | 75.2936 | 76 | 89 | 38 | 45 |
| 15 | 123.40 | 10 | 0.0944 | 81.5382 | 82 | 97 | 41 | 49 |
| 16 | 132.60 | 11 | 0.0946 | 87.8039 | 88 | 105 | 44 | 53 |
| 17 | 141.78 | 12 | 0.0949 | 94.0387 | 95 | 113 | 48 | 57 |
| 18 | 150.95 | 13 | 0.0950 | 100.2900 | 101 | 121 | 51 | 61 |
| 19 | 160.07 | 14 | 0.0949 | 106.6127 | 107 | 129 | 54 | 65 |
| 20 | 169.18 | 15 | 0.0948 | 112.8939 | 113 | 137 | 57 | 69 |

#### A.8. 小数部分（Fractional parts）

定理 A.5 依赖定理 A.31(iii)，而不依赖 §A.6 的递推。原因在于定理 2.7 的证明通过推论 8.5 用到势函数，其中的数 $r=2s_0$ 小于 $k\mathcal{G}(\tau_k)$：它需要 $kz\mathcal{G}(z)-rz$ 对一切 $z\in(0,1]$ 的上界，从而需要势函数在所有点处的界，而定理 A.36 只沿单个步骤序列控制它。对定理 A.31 的势函数，这些界由引理 8.1(iv) 提供。递归势函数可以用若干序列在所有点处界定；人们预期这会在 $2s_0$ 中赢得几个单位（如同对 $G(k)$ 那样），但我们没有这样做。

**数 $B^\natural(k)$ 与 $\Theta^\natural(k)$.** 设 $k\geqslant37$。我们借助 §A.7 开头所述的那些链，用合适的 $\Theta$ 从上方界定 $\mathcal{Y}_k(\Theta)$；对 $k\geqslant37$ 有 $D_k=\lceil1.45\sqrt k\rceil+7$。回顾每条这样的链在配以分点 $b$ 时都在 $(0,b]$ 上满足 $\hat\theta\leqslant\theta_k$，且 $\hat\theta$ 在该处凹。设 $0<t'<t''\leqslant b$，并设 $\hat\theta(t'')>1$。在 $t'$ 与 $t''$ 处与 $\hat\theta$ 相合的线性函数 $c-c't$ 是 $\hat\theta$（从而也是 $\theta_k$）在 $[t',t'']$ 上的正下控制函数，且
$$\int_{t'}^{t''}\frac{\mathrm{d}t}{t\,\theta_k(t)}\leqslant\int_{t'}^{t''}\frac{\mathrm{d}t}{t(c-c't)}=\frac1c\log\frac{t''\hat\theta(t')}{t'\hat\theta(t'')}.$$
§10.4 的程序把 $[2\tau_k,2z_k]$ 分成子区间 $[t',t'']$，并在每个子区间上以这种方式使用一条链，选取时使右端较小。该细分包含 §A.7 中介于 $2\tau_k$ 与 $2z_k$ 之间的分点；范围 $(\frac12,2z_k]$ 进一步分成约 64 份，每两个相邻数 $p_D$ 之间的范围分成约 32 份，而余下的范围（从 $2\tau_k$ 到这些数中最小的一个）分成约 256 份，每种情形都按几何级数划分（点 $2^{-J-1}$ 把其中一些范围切成两段，各份按对数长度成比例分布）。最后把下列各数加入细分：引理 A.32 的数 $\check t_3$ 与数 $(7k+408)/(110k+1936)$，它们由这些公式对所有 $k$ 定义（在后一个数处，词 AABABABAA 的链与链 $(1,R_2(t)],T_3$ 当 $k$ 大时给出相同的值）；数 $\frac{17}{190},\frac{3}{34},\frac{3}{55}$ 以及 $\theta_\star$ 在 $(p_{D+1},p_D]$（$4\leqslant D<D_k$）上的各分片的内端点（表 7 与 (A.51)），即 $\theta_\star$ 的各分片相接处；数 $\frac3{52},\frac9{560}$ 与 $t_D^{(\iota)}$（$4\leqslant D<D_k$，其中 $D\leqslant6$ 时 $\iota=2$、$D\geqslant7$ 时 $\iota=1$），即 $\theta_\star^\circ$ 的各分片相接处（见 (A.48)）；以及数 $\frac{37}{638}$ 与 $1/(D^2+2D+2)$（$4\leqslant D<D_k$），即若无定义 A.25 中的数 (f) 与 (g) 它们将相接之处。当所涉次数的数 (g) 不可用时，$\theta_\star^\circ$ 的分片起作用；而在两者都不可用的层级，则是不含 (f) 与 (g) 的那些分片起作用。在这些点附近最佳链会改变，例如在 $\frac3{52}$ 附近，从以 $M_4$ 结尾的链变为以 $Q_{3,2}$ 结尾的链；那里各函数 $\hat\theta$ 的最大者有一个凸角，单条链的弦无法跟随。在一个子区间上，令 $b$ 为不小于其右端点的最小分点；那里所考虑的链是：不含帐篷且 $J'=J(b)$ 的那条；对每个 $D_1\leqslant\min\{8,D(b)\}$，满足 $J'=\min\{J(b),J_c(D_1)\}$ 与 $D_1\leqslant D_2\leqslant D(b)$ 的那些链，一次取直接连接，一次取每个连接处都用区间 $M_D$ 桥接，每条都以 $T_{D_2}$ 结尾，或以 $M_{D_2+1}$ 结尾，或在 $T_{D_2}$ 之后以区间 $Q_{D_2,1},Q_{D_2,2},N_{D_2+1,1},N_{D_2+1,2}$ 之一结尾；链 $(1,R_{J(b)}(t)],M_D$ 与 $(1,R_{J(b)}(t)],N_{D,\iota}$（$3\leqslant D\leqslant8$）；以及 §A.7 中含有区间 $P_{w,\nu}$ 的链（只取直接连接，不含区间 $M_D$）。在始于 $2\tau_k$ 的第一个子区间上，程序用 §A.7 中属于 $b$ 的所有链，计算 $\hat\theta_b(t_+)$ 的一个下界 $\Theta^\natural(k)$，其中 $t_+$ 为紧接 $2\tau_k$ 之上的浮点数。于是 $\Theta^\natural(k)\leqslant\theta_k(2\tau_k)=\Theta_k$。弦用以 $\min\{\Theta^\natural(k),\tilde\theta(t)\}$ 代替 $\tilde\theta(t)$ 的数形成；由于两个凹函数的最小值仍为凹，它们是 $\min\{\Theta^\natural(k),\theta_k\}$ 的下控制函数，而程序得到下式的一个上界 $B^\natural(k)-\frac1k$：
$$\Psi(z_k)+2\int_{2\tau_k}^{2z_k}\frac{\mathrm{d}t}{t\min\{\Theta^\natural(k),\theta_k(t)\}}-\frac1k\log\frac{z_k}{\tau_k}=\frac1k\mathcal{Y}_k\big(\Theta^\natural(k)\big).$$
因此
$$\tfrac94\leqslant\Theta^\natural(k)\leqslant\Theta_k\qquad\text{且}\qquad \mathcal{Y}_k\big(\Theta^\natural(k)\big)\leqslant Y^\natural(k):=k\big(B^\natural(k)-1\big)\qquad(37\leqslant k\leqslant5000); \tag{A.68}$$
不等式 $\Theta^\natural(k)\geqslant\frac94$ 由所计算的值看出，其中最小者为 $\Theta^\natural(37)=6.4791\ldots$。任何细分与任何链的选择都给出有效的界。当 $kB^\natural(k)$ 的分数部分小于 $0.01$（这在 53 个 $k$ 处发生）时，计算以细分八倍加细重复进行，而 $B^\natural(k)$ 取所得两数中的较小者。同样的构造适用于每个 $k\geqslant37$，且 (A.68) 对表 10 中较大的 $k$ 也成立。计算以定向舍入进行，故所得到的数都是严格的界，只要计算机库中的对数精确到末位四位以内；见 §A.11。

**指数.** 令 $\chi_0=1+\log2$，如 §11.3。对 $37\leqslant k\leqslant5000$，令 $\Theta:=\Theta^\natural(k)$ 与 $\Theta':=\Theta/(1-\Theta/(2k))$，如定理 A.31(iii) 那样，于是 $k/\Theta'=k/\Theta-\frac12$；并置
$$b^\natural(k):=\frac4{9.027901\,\Theta'},\qquad E^\natural(k):=2s_0^\natural(k)+\big(1+b^\natural(k)\big)\cdot4.5139505\,k,$$
于是 $E^\natural(k)=2s_0^\natural(k)+4.5139505\,k+2k/\Theta'$。这里 $s_0^\natural(k)$ 是一个自然数 $s_0\geqslant\frac52k$，满足 $2s_0>Y^\natural(k)-2\chi_0k/\Theta'$，即程序为右端所算上界的一半再加一的最小整数；在所有情形中这个整数都超过 $\frac52k$。注意 $9.027901\,\Theta' b^\natural(k)/2$ 等于 2。因此由 (A.68) 与定理 A.31(iii)（取 $\Theta=\Theta^\natural(k)$、$b=b^\natural(k)$），界 (11.3) 对每个实数 $\rho<1/E^\natural(k)$ 成立。

**命题 A.39.** （i）设 $37\leqslant k\leqslant5000$。则 $E^\natural(k)<10.7336k-1.51\sqrt k$、$E^\natural(k)<10.8k$，且 $E^\natural(k)<k(\log k+8.02113)-44$。此外，当 $k\geqslant699$ 时 $E^\natural(k)<10.7336k-1.97\sqrt k$。
（ii）设 $k\geqslant5000$，并令 $\Theta$ 如引理 A.32。置 $\Theta':=\Theta/(1-\Theta/(2k))$、$b:=4/(9.027901\Theta')$，并令 $s_0$ 为满足 $s_0\geqslant\frac52k$ 与 $2s_0>\mathcal{Y}_k(\Theta)-2\chi_0k/\Theta'$ 的最小整数。则
$$2s_0+(1+b)\cdot4.5139505\,k<10.7336k-2.37\sqrt k+37\log k+8.2.$$

**证明.** （i）我们对每个这样的 $k$ 由数 $B^\natural(k)$ 与 $\Theta^\natural(k)$ 计算了 $E^\natural(k)$ 的一个上界，并对这些界核验了诸不等式。所有情形中都有 $s_0^\natural(k)>\frac52k$，如上所述。$(E^\natural(k)-10.7336k)/\sqrt k$ 的最大值为 $-1.5105\ldots$，在 $k=85$ 处取到；对 $699\leqslant k\leqslant5000$ 有 $E^\natural(k)<10.7336k-1.97\sqrt k$，而 $E^\natural(698)$ 的计算值超过 $10.7336\cdot698-1.97\sqrt{698}$。$E^\natural(k)/k$ 的最大值为 $10.7032\ldots$，在 $k=4982$ 处取到；且对所有 $k$ 都有 $k(\log k+8.02113)-E^\natural(k)>44.9$。
（ii）写 $n:=D_\star$。则 $\Theta=n/(1+n/k)$，故 $k/\Theta=k/n+1$、$k/\Theta'=k/n+\frac12$。在命题 A.33 的证明中我们看到 $n\geqslant67$、$k/n<n+8+\frac{39}{n}$，且 $\sqrt k-4.164<n<\sqrt k-3$。因此
$$\sqrt k+3.5<\frac{k}{\Theta'}<\frac{k}{\Theta}<\sqrt k+6.59,$$
其中第一个不等式是因为 $k/n>k/(\sqrt k-3)>\sqrt k+3$。由于 $b\cdot4.5139505\,k=2k/\Theta'$，断言左端的数为 $2s_0+4.5139505\,k+2k/\Theta'$。若 $2s_0\leqslant5k+1$，它至多为 $9.52k+2\sqrt k+15$，小于断言右端，因为 $1.2k>4.37\sqrt k+7$。否则
$$2s_0\leqslant \mathcal{Y}_k(\Theta)+2-2\chi_0\frac{k}{\Theta'}.$$
由命题 A.33 以及 $C_0^\star+4.5139505<10.7336$、$\chi_0-1=\log2$，可得
$$2s_0+4.5139505\,k+\frac{2k}{\Theta'}<10.7336k-c_\star\sqrt k+37\log k+13-2\log2\cdot\frac{k}{\Theta'}.$$
最后，$2\log2\cdot k/\Theta'>1.3862(\sqrt k+3.5)>1.3862\sqrt k+4.85$，而 $c_\star+1.3862>2.37$ 且 $13-4.85<8.2$。这证明了 (ii)。 □

表 10. §A.8 的数 $E^\natural(k)$：对 $\rho<1/E^\natural(k)$ 与大 $N$ 有 $\min_{n\leqslant N}\|\alpha n^k\|<N^{-\rho}$。最后一列包含表 4 的数 $E^\sharp(k)$。对 $k>5000$，这些数以与 $k\leqslant5000$ 相同的方式、用定向舍入定义并计算，且在这些情形中 (11.3) 对 $\rho<1/E^\natural(k)$ 同样成立。

| $k$ | $\Theta^\natural(k)$ | $b^\natural(k)$ | $2s_0^\natural(k)$ | $E^\natural(k)$ | $E^\sharp(k)$ |
|---|---|---|---|---|---|
| 37 | 6.479 | 0.0624 | 208 | 385.44 | 419.02 |
| 46 | 6.777 | 0.0606 | 262 | 482.22 | 513.64 |
| 50 | 6.875 | 0.0600 | 286 | 525.24 | 555.70 |
| 100 | 10.560 | 0.0397 | 588 | 1057.33 | 1103.40 |
| 200 | 15.614 | 0.0273 | 1194 | 2121.41 | 2180.79 |
| 500 | 26.006 | 0.0166 | 3028 | 5322.43 | 5435.31 |
| 1000 | 37.615 | 0.0116 | 6102 | 10668.12 | 10850.81 |
| 2000 | 54.460 | 0.0080 | 12272 | 21372.35 | 21681.83 |
| 5000 | 87.573 | 0.0050 | 30826 | 53508.94 | 54167.39 |
| $10^4$ | 125.397 | 0.0035 | 61810 | 107108.00 | 108306.22 |
| $10^5$ | 401.897 | 0.0011 | 620710 | 1072601.69 | 1082770.24 |
| $10^6$ | 1276.717 | 0.0003 | 6215630 | 10731146.02 | 10827267.17 |

[11] 的指数为 $1/(k(\log k+8.02113))$。由命题 A.39(i)，对 $37\leqslant k\leqslant5000$ 它小于 $1/E^\natural(k)$，而对 $k>5000$ 它小于 $1/(10.7336k)$。§11.1 末尾关于极限 $k\to\infty$ 的注记以 $C_0^\star$ 代替 $C_0$ 后仍适用。事实上，令 $\Theta$ 如引理 A.32、$b_0=1/\log k$。命题 A.33 的证明表明，在极限 $\delta_0,\varepsilon_2\to0$ 下，有 $\mathcal{G}(u_\Theta)\leqslant C_0^\star+O(k^{-1}\log k)$，而 $a^*(b_0)=O(k^{-1/2}\log k)$；于是引理 11.4 以 $u=2s_0=(C_0^\star+o(1))k$ 与 $\Delta u=b_0$ 适用。例如，数 $\xi_1$ 现在趋于 $1/(1+2C_0^\star/9.027901)=0.4205\ldots$。§11.2 的结论也仍然成立。(11.2) 中的第二个条件变为 $t/(kb)>2C_0^\star\xi/(1-\xi)$，而它恰好当 $\xi>0.4205\ldots$ 时强于第一个条件；因此大筛法估计并不减少变量个数。在命题 11.6(i) 的证明中，不等式 $2/\theta^*(2u)<1/(1-u)$（$u<\frac1{10}$）被替换为 $2/\theta_\star(2u)<1/(1-u)$（$u<\frac{41}{382}$，见引理 A.26 之后的注记），而 $v_c$ 换成 $v_c^\star=1+\log\frac{341}{41}-\frac{41}{341}=2.9980\ldots$。在 (ii) 部分，仅靠界 $v^{-2}\leqslant(v_c^\star)^{-2}$ 已不再足够，但 $v_c^\star\leqslant v\leqslant v_c$ 的指数至少为 $0.109$（§B.2(h)），故 $(1-2d)/v^2$ 的最大值仍为 $1/9.026725\ldots$，且首项常数不受指数 $\tau_k$ 的影响。§11.2 中引用的数值系针对 $C_0$，并相应改变。属于 $C_0^\star$ 的指数列于附录 B。

#### A.9. 定理的证明（Proofs of the theorems）

**定理 A.1 与 A.2 的证明.** 对 $6\leqslant k\leqslant5000$，由命题 A.37(i) 有 $G(k)\leqslant G^\flat(k)$。该命题的 (ii) 表明 $G^\flat(k)$ 小于 $C_0^\star k-0.46\sqrt k$，且当 $k\geqslant639$ 时小于 $C_0^\star k-\sqrt k$。设 $k\geqslant5000$。由命题 A.33 有
$$G(k)\leqslant C_0^\star k-0.9856\sqrt k+73\log k+12.$$
由于 $0.5256\sqrt k>73\log k+12$（此式对 $k=5000$ 成立，且 $0.5256\sqrt k-73\log k$ 随 $k$ 递增），故 $G(k)<C_0^\star k-0.46\sqrt k$。这证明了定理 A.1，以及对 $k\geqslant6$ 的定理 A.2；回忆 $C_0^\star<6.219628$。最后，对 $k\leqslant5$，界 (1.1) 给出 $G(k)\leqslant\lceil k(\log k+4.20032)\rceil\leqslant6k$，而 $6k<C_0^\star k$。 □

**定理 A.3 的证明.** （i）对 $6\leqslant k\leqslant5000$，这是命题 A.37(i) 与 (iii)。设 $k\geqslant5000$，令 $\Theta$ 如引理 A.32，并令 $\ell:=\lfloor\frac12\mathcal{Y}_k(\Theta)\rfloor+1$。由定理 A.31(ii) 与定理 2.4(i)，当 $k$ 不是 2 的幂时有 $G^+(k)\leqslant\ell$；而由命题 A.33，
$$\ell\leqslant\tfrac12\mathcal{Y}_k(\Theta)+1<\tfrac12C_0^\star k-0.4928\sqrt k+\tfrac76\log k+7<\tfrac12C_0^\star k-0.16\sqrt k;$$
最后一步成立，因为对 $k\geqslant5000$ 有 $0.3328\sqrt k>\frac76\log k+7$。
（ii）对 $7\leqslant k\leqslant20$ 这是命题 A.38，对 $21\leqslant k\leqslant36$ 这是命题 A.37(i)。 □

定理 A.3 之后提到的数 $197,394,\ldots,12700$ 是 §A.7 中数 $\ell^\flat(k)$ 在 $k=64,128,\ldots,4096$ 处的值，而那里提到的数 $20,44,96$ 分别是 $\ell^{\mathrm{VW}}(8)$、$\ell^{\mathrm{VW}}(16)$ 与 $\ell^\flat(32)$；由定理 A.36(ii) 与命题 A.38，它们在定理 2.4(ii) 中是容许的。对 $k=37,50,100,1000$，求得 $\ell^\flat(k)=112,154,308,3093$，于是 $G^+(37)\leqslant112$、$G^+(50)\leqslant154$、$G^+(100)\leqslant308$、$G^+(1000)\leqslant3093$；定理 1.3 之后记录的界是 $137,177,340,3195$。

**定理 A.4 的证明.** 设 $6\leqslant k\leqslant5000$。由命题 A.37(i)，定理 2.5 的结论对每个实数 $s_1>Y^\flat(k)$ 成立；而由该命题的 (ii)，$Y^\flat(k)$ 小于 $C_0^\star k-0.59\sqrt k$，且当 $k\geqslant471$ 时小于 $C_0^\star k-\sqrt k$。设 $k\geqslant5000$。由定理 A.31(ii)，定理 2.5 的结论对每个实数 $s_1>\mathcal{Y}_k(\Theta)$、$\frac49\leqslant\Theta\leqslant\Theta_k$ 成立。取 $\Theta$ 如引理 A.32；则由命题 A.33 与不等式 $0.4456\sqrt k>73\log k+11$（它对 $k=5000$ 成立，从而对 $k\geqslant5000$ 成立），有 $\mathcal{Y}_k(\Theta)<C_0^\star k-0.54\sqrt k$。定理 1.4 在 §10.3 末尾由定理 2.5 推出，而该推导无需改动即可适用。 □

同样地，可得到推论 2.6 的类似结论：定理 2.5 的结论对 $k\geqslant6$、$s_1=C_0^\star k-0.54\sqrt k$ 成立，对 $471\leqslant k\leqslant5000$、$s_1=C_0^\star k-\sqrt k$ 成立，对 $7\leqslant k\leqslant20$、每个 $s_1>Y^{\mathrm{VW}}(k)$ 成立，并对 $k\geqslant5000$、$s_1=C_0^\star k-0.9856\sqrt k+73\log k+11$ 成立。

**定理 A.5 的证明.** 由定理 A.31(iii)，只需给出该定理中的数 $\Theta,b,s_0$，使 $2s_0+(1+b)\cdot4.5139505k$ 小于所论指数的倒数。对 $37\leqslant k\leqslant5000$，这就是命题 A.39(i)。对 $k\geqslant5000$，我们使用命题 A.39(ii)（其中 $9.027901\,\Theta'b/2=2$），并注意对 $k\geqslant5000$ 有 $0.40\sqrt k>\frac73\log k+8.2$，因为此式对 $k=5000$ 成立且 $0.40\sqrt k-\frac73\log k$ 递增；于是
$$10.7336k-2.37\sqrt k+\tfrac73\log k+8.2<10.7336k-1.97\sqrt k<10.8k.$$
□

#### A.10. 注记（Remarks）

**注 A.40（$\sqrt k$ 阶项）. ** 在命题 A.33 中最大的步 $\Theta$ 略小于 $\sqrt k$。更大的步是有用的，而 §A.7 的链能达到它们：对 §A.8 的数 $\Theta^\natural(k)$ 与 $B^\natural(k)$，比值 $\Theta^\natural(k)/\sqrt k$ 在 $37\leqslant k\leqslant5000$ 时介于 $0.94$ 与 $1.25$ 之间，而对 $k=100,1000,5000$ 分别为 $1.06,1.19,1.24$。相应地，数 $(kB^\natural(k)-C_0^\star k)/\sqrt k$ 从 $k=37$ 处的 $-0.70$ 增到 $k=57$ 处的 $-0.25$，然后（除小于 $0.0015$ 的小幅回升外）递减到 $k=4999$ 处的 $-1.05$。对 $k<5000$，种子为 $\frac1{10}$，这大约花费 $(6.220804-C_0^\star)k=0.00118k$（比较引理 A.26 之后的注记）；在 $k=5000$ 处种子为 $\frac{41}{382}$，该数为 $-1.13$；而对 $k=10^4,10^5,10^6$，同样的计算给出 $-1.19,-1.30,-1.35$。由定理 A.31(i) 与对这些 $k$ 也成立的 (A.68)，数 $\lfloor kB^\natural(k)\rfloor$ 是 $G(k)$ 的上界；因此 $G(10^4)\leqslant62077$、$G(10^5)\leqslant621551$、$G(10^6)\leqslant6218281$。这三个界只是示例，我们的定理并不使用它们；它们说明定理 A.1 中的系数 $0.9856$ 不是该方法的极限。在命题 A.33 中，损失主要由 $\Theta$ 的选取造成，只有一小部分来自引理 A.32 的估计：在我们作过比较的点 $t>1/(D_\star(D_\star+1))$ 中，有 88% 的点上该引理的下界与 $\theta_k(t)$ 一致；而对 $k=5000$，命题 A.33 的第一个界为 $31055.33\ldots$，它比用求积法算得的同一 $\Theta$ 下的 $\mathcal{Y}_{5000}(\Theta)$ 值大 $1.48$，而 $\mathcal{Y}_{5000}(\Theta_{5000})\leqslant Y^\natural(5000)=31017.15\ldots$。对 $\theta>k$，推论 A.10 中的有效次数不再是紧邻 $U$ 的整数，$E_1$ 项取而代之；一个启发式计算表明，对 $k<\theta<\sqrt{2k}$，$\sigma_k(\theta)$ 约为 $(2-\theta^2/k)\sqrt\theta$。若果真如此，则 $\Theta_k\sim1.28\sqrt k$，而定理 A.31 的界为 $C_0^\star k-(c_\infty+o(1))\sqrt k$，其中
$$c_\infty=4-2\int_{2/9.027901}^{1}\sqrt{\frac{1+x}{x}}\,\mathrm{d}x=1.3819\ldots.$$
我们未曾试图证明这一点。

**注 A.41（改进的来源）. ** 与定理 2.3 相比，若干处已有改变：推论 A.10、引理 A.14、命题 A.15、推论 A.13、推论 A.18 与推论 A.24 的估计被加入节省函数；舍入损失的处理方式不同；步的范围不再受定义 2.2 限制；势函数计及步骤的精确长度；并且对 $k\leqslant5000$，使用了 §A.6 中带有不同剪枝的递推。推论 A.10、命题 A.15 以及推论 A.13、A.18、A.24（连同 $\frac{41}{382}$ 处的区制改变）共同决定了该常数。其余改变即使没有它们也会改进 §10 的界。假定定义 A.25 只用 §4 的估计形成，即用引理 4.3(ii) 中的数 $\varrho_j(U)-\frac12\vartheta$ 代替 (b)、用引理 4.4 代替 (c)；定理 A.31 对这一变体同样适用。对 $k=37,100,1000$，此时最大步约为 $4.03,8.09,28.00$，而用定向舍入、并以注 A.42 中的二分法计算 $\theta_k$ 所得的 Riemann 和给出界 $246,643,6358$，这是定理 A.31(i) 在此情形下所能提供的最好者；表 3 给出 $273,680,6389$，带当前节省函数的定理 A.31(i) 给出 $225,617,6190$（注 A.42），而递推给出 $224,615,6186$。去掉 (d) 中的数，递推给出 $224,618,6208$；去掉 (g) 中的数，给出 $224,615,6187$，即本附录先前版本的界；去掉 (f) 与 (g) 中的数，给出 $224,615,6196$；去掉 (e)、(f)、(g) 中的数，并把条件 $c_n<\frac{13}{120}$ 换成 $c_n<\frac1{10}$，给出 $224,616,6219$；而若只把 (b) 换成数 $\varrho_j(U)-\frac12\vartheta$，则给出 $228,615,6186$（全都在双精度下计算，$\theta_k$ 由二分法得到）。因此对这些 $k$，命题 A.15 贡献了改进中的 $0,3,22$，带区制改变的推论 A.13 贡献 $0,1,23$，推论 A.18 贡献 $0,0,9$，推论 A.24 贡献 $0,0,1$，引理 A.14 贡献 $4,0,0$：对较大的 $k$，指数对使后者变得多余。例如对 $k=37$，命题 10.5 中最大步为 $\Theta^\sharp=\frac{16}{37}$，这是由条件 $\Theta\leqslant\varpi(\Theta)k$ 所致，而项 $W_k(\Theta^\sharp)=1.997$ 占界的四分之一以上；如今 $\Theta^\natural(37)=6.48$，不再出现这样的项。于是对小 $k$，节省函数带来的改进与其余各项之和大致相当；而对大 $k$，节省函数是决定性的。

**注 A.42（两种势函数的比较）. ** 对 $37\leqslant k\leqslant5000$，§A.8 的数 $Y^\natural(k)$ 也可用于定理 A.31(i) 与 (ii)。取 $G^\natural(k):=\lfloor kB^\natural(k)\rfloor$ 与 $\ell^\natural(k):=\lfloor\frac12Y^\natural(k)\rfloor+1$，它们给出 $G(k)\leqslant G^\natural(k)$，且当 $k$ 不是 2 的幂时 $G^+(k)\leqslant\ell^\natural(k)$；例如对 $k=37,50,100,1000,5000$ 有 $G^\natural(k)=225,308,617,6190,31018$。递推在此范围内对每个 $k$ 都更好：有 $1.49<Y^\natural(k)-Y^\flat(k)<9.93$，差值在 $k=45$ 处最小、在 $k=4974$ 处最大；整数 $G^\natural(k)-G^\flat(k)$ 介于 $1$ 与 $10$ 之间，而 $\ell^\natural(k)-\ell^\flat(k)$ 介于 $0$ 与 $5$ 之间。对 $k<5000$，差值的一部分来自区制改变：定理 A.31 的势函数在 $\frac1{10}$ 处改变，而递推在 $\frac{13}{120}$ 以下某点改变。该差值不是 $\mathcal{Y}_k$ 数值求值的结果。事实上，由引理 A.28(i)，数 $\theta_k(t)$ 是使该引理中以 $\vartheta=\theta/k$ 形成的区间覆盖 $(1,\theta]$ 的最大 $\theta\leqslant\frac12k$；故 $\theta_k$ 可由定义 A.25 直接经二分法算出，无需使用链。如此可得，对 $k=37,100,1000,3109,5000,10^4,10^5,10^6$，$\Theta^\natural(k)=\Theta_k$（至舍入误差）。由于 $\theta_k$ 非增，二分法也通过下 Riemann 和给出 $\mathcal{Y}_k(\Theta_k)$ 的下界：在子区间 $[t',t'']$ 上，对每个使引理 A.28 的区间在层级 $t'$ 处不覆盖 $(1,\theta]$ 的 $\theta$，有 $\theta_k(t)\leqslant\theta_k(t')<\theta$。用定向舍入求值，这样的和表明 $\mathcal{Y}_k(\Theta_k)+1$ 分别超过 $225.84,617.79,6190.80,31017.89$（对 $k=37,100,1000,5000$）。因此对 $k=37,100,1000$ 有 $G^\natural(k)=\lfloor\mathcal{Y}_k(\Theta_k)\rfloor+1$，即 $G^\natural(k)$ 是定理 A.31(i) 对它们所能给出的最好界；对 $k=5000$，该下和比 $kB^\natural(k)=31018.15\ldots$ 低 $0.25$，故 $G^\natural(5000)$ 至多比该最好界大一。本注中的陈述都不在证明中使用。

**注 A.43（进一步的改进）. ** 古典情形下这类估计的一个更近的结果属于 Heath-Brown，见于 Demeter、Guth 与 Wang 关于小帽解耦的工作 [15] 的附录；当四阶导数的大小介于 $N^{-2}$ 与 $N^{-1}$ 之间时，它改进了 [25] 中关于长度 $N$ 的和的四阶导数估计。其证明利用所有短和的三次 Taylor 系数都落在一个短区间内。在 $D=3$ 的引理 A.9 中，相应的系数 $\alpha_3(n)$ 是分数 $b_1n^u/q_3$，然而无论 $n$ 如何被限制在一个区间内，这些分数都散布在整个 $\mathbb{T}$ 上，至少当 $q_3$ 大时（即当 $\vartheta$ 小时的）如此，我们尚未找到这一步的替代。另一方面，命题 A.15 的词长至多为 10。更长的词会进一步降低极限常数，但很慢：取长度至多 $7,10,11,12$ 的词（在同样的限制下），导致 $C_0^\star$ 的计算（包括区制改变点 $z_0$ 的选取）分别给出 $6.22058\ldots,6.21962\ldots,6.21957\ldots,6.21954\ldots$，且对最后两个长度，极限函数中出现 $61$ 与 $86$ 个词。命题 A.15 的证明适用于具有更大阶 $N_i$ 与更大界 $p_1$ 的这类词。我们没有继续追究，也没有追究损失 $\frac12\vartheta^\flat$ 能否进一步减小。

引理 A.17 的估计也可以加强。在其证明中，沿频率直线的和用引理 A.16 估计，即作一两次差分再补全；它们是指数对 $(\frac16,\frac32)$ 与 $(\frac1{14},\frac{11}{14})$。引理 A.23 所依赖的引理 A.21 同样使用一两次差分步骤（情形 $\iota=1$ 与 $\iota=2$）。若在两处都只用一步差分，常数将为 $6.2234\ldots$ 而非 $C_0^\star$。在 [14, §7] 中，和 $S$ 被限制在模 $m$ 的素因子的一个剩余类中，沿直线的和便可用任何已有的受限和界来估计，特别是用 $p$ 进指数对以及该论证自身的结果；其损失写成 $m^{O_D(1)}$ 的形式。若命题 A.15 的全部指数对都能用于引理 A.17 中的直线，则按一次双精度计算，不用推论 A.24 所得的常数约为 $6.2215$ 而非 $6.2224\ldots$。[14] 中宣布的值 $6.219680\ldots$（它略大于 $C_0^\star$）还依赖于：用差分步骤与 Poisson 求和变换推论 A.10 与 A.13 的估计 [14, §§5, 6]、更长的词，以及一个对配对计数的迭代。我们没有进行这些步骤。在我们的情形中，它们需要沿直线各和的指数对（其损失像命题 A.15 那样显式），以及引理 A.17 对单个剩余类的版本（其中对角项 $1/X$ 不被 $m$ 的幂相乘）；在引理 A.17 中，这一点是通过在引理 A.6 的类内计数配对来避免的，配对的两个成员允许落在不同的剩余类中。

**注 A.44（五次与六次幂）. ** 对 $k=5$ 与 $k=6$，该方法没有给出新结果。定理 A.36 的第一种情形要求 $k\geqslant6$，因为 [11, Theorem 2.2] 是对 $k\geqslant6$ 陈述的。对 $k=6$ 它给出 $Y^\flat(6)=31.2470\ldots$，从而 $G(6)\leqslant32$，这比 $G(6)\leqslant24$ [36] 弱，以及 $G^+(6)\leqslant16$；[7, Theorem 9.1] 的公式对 $k=6$ 给出 18，但六次幂的估计 $S_{12}(P,R)\ll P^{18+\varepsilon}$ [36, (1.1)]（即指数 $\Delta_{12}=0$）在此可用，我们未把 16 与它直接给出的结果作比较。在第二种情形中，人们会用 [37, Appendix] 对 $k=5$ 与 $k=6$ 的表格（分别是 $3\leqslant s\leqslant8$ 与 $3\leqslant s\leqslant12$ 的数 $\lambda_s$，而 $T_5=30.16$、$T_6=39.21$ 按 §A.4 形成）。对 $k=6$，最后一项给出 $\Delta_{12}=0$，故 (V1) 失效；对 $k=5$，由 [37] 的估计 $S_9(P,R)\ll P^{13+\varepsilon}$ 还可得 $\Delta_9=0$。用表列的数，§A.7 的递推找不到使 (R3) 成立的指标 $n$：$k\Psi_k^{\mathrm{VW}}$ 沿一个步骤的最大下降对 $k=5$ 为 $1.17$、对 $k=6$ 为 $1.73$，而 (R3) 要求 $2$。程序以与 [38] 那些表格相同的方式验证这些表格。

#### A.11. 数值验证（Numerical verification）

§10.4 的程序含有专为本附录服务的一部分（第 14 部分，约需八小时）。表 11 列出证明所依赖的计算；该部分其他内容都是保险措施，或复现某条注记中引用的数。

表 11. 本附录证明所依赖的计算。

| 计算 | 用于 | 算术 |
|---|---|---|
| $W$ 的词的各项数据，以及引理 A.26(ii) 证明中的比较 | 引理 A.26、命题 A.37、A.39 | 精确有理算术 |
| 表 7 中 $\theta_\star$ 的分片，以及 (A.51)、引理 A.32 与命题 A.33 中 $D$ 的有理函数之间的不等式；引理 A.32 在 $D'\leqslant15$ 的各分片端点处的条件 | (A.1)、引理 A.32、命题 A.33 | 精确有理算术 |
| $\Lambda^\star$ 与 $C_0^\star$ 的界 | 命题 A.37、A.39 | 定向舍入；以 30 位小数确认 |
| 定理 A.36 第一种情形中的序列，$6\leqslant k\leqslant5000$ | 命题 A.37 | 定向舍入；对数以 40 位小数确认 |
| 第二种情形中的同样内容，$7\leqslant k\leqslant20$，以及 (V1)–(V3) | 命题 A.38 | 链用定向舍入，其余用精确有理算术 |
| 命题 A.37(ii)、(iii) 的不等式 | 定理 A.1–A.4 | 精确有理算术 |
| $B^\natural(k)$ 与 $\Theta^\natural(k)$，$37\leqslant k\leqslant5000$ | 命题 A.39(i) | 定向舍入，并对库函数对数留出余量 |
| 命题 A.39(i) 的不等式 | 定理 A.5 | 精确有理算术 |

**定向舍入.** 用链进行的计算在双精度算术中进行。每个结果进入某个界的运算之后，都朝安全方向走到相邻浮点数；链的条件中的常数由精确分数舍入而来。在 IEEE 754 标准下、采用就近舍入时，四种基本运算的结果于是都是严格的界。一条链的值才是 $\theta_k$ 的下界，仅当 $J'$ 以及（若有）帐篷的选取在所论层级处容许，即 $J'\leqslant k-2$ 且 $2^{J'+1}t\leqslant1$，若帐篷在 $t$ 处有定义则 $D_2\leqslant k-1$，若链以区间 $Q_{D_2,\iota}$ 结尾则 $D_2\leqslant k-2$，若以区间 $N_{D_2+1,\iota}$ 结尾则 $D_2+1\leqslant k-2$，并且引理 A.28(iii) 中第三类链的词对 $k$ 容许；这些条件都在求值链的函数内部检验，一旦其中之一或另一同类假设失效，程序便停止。条件 $\vartheta\leqslant\vartheta_w$ 与 $1+c_w\vartheta\leqslant R_J(t)$ 属于引理 A.28(iv) 的条件 $\vartheta\leqslant a_1-a_2t$；数 $\kappa_w,\lambda_w,c_w,\vartheta_w$ 以精确分数按安全方向舍入后进入其中。链的值被截断在 $\frac12k$。点 $p_D$ 用安全侧的浮点数代替；点 $2^{-J-1}$ 本身是浮点数。

**常数.** 对 $\Lambda^\star$，(A.1) 中的级数求到 $D=10^6$，其余项用不等式 $2/D^2-13/(3D^3)\leqslant\Lambda_D^\dagger\leqslant2/D^2$ 界定；这些不等式成立，因为由 (A.50)，当 $p_{D+1}<t\leqslant p_D$ 时有 $D\leqslant\theta_\star(t)<D+\frac67$，故 $\Lambda_D^\dagger$ 介于 $\log(1+D^2)/(D+\frac76)$ 与 $\frac1D\log(1+D^2)$ 之间。在双精度算术中得到的 $\Lambda^\star$ 与 $C_0^\star$ 的区间，通过在 30 位小数算术中作第二次求和来确认，其中对数正确舍入，其他运算按安全方向舍入。命题 A.37(ii) 与 (iii) 的不等式涉及 $G^\flat(k)$、$Y^\flat(k)$ 或 $\ell^\flat(k)$、$C_0^\star$ 区间的端点以及 $k$；这些在精确有理算术中判定。

**递推.** 对定理 A.36，链的值向下舍入，而每个数 $c_j$ 是把引理 A.28(v) 的界向下舍入、再在末位向下多降一个单位得到的。至此只用到四种基本运算。在第一种情形中，对数在两处出现：(R3) 中向下舍入，$\Psi(c_n)$ 中向上舍入，库函数对数允许末位四单位的误差。随后对每个 $6\leqslant k\leqslant5000$，在 40 位小数算术中（对数正确舍入）把两者再验证一次，其间浮点数 $c_{n-1}$、$c_n$ 与 $Y^\flat(k)$ 被精确使用：(R3) 的左端超过 $\frac2k$ 至少 $10^{-11}$，而 $Y^\flat(k)$ 超过 $k\Psi(c_n)+2n$ 至多 $3\cdot10^{-11}$。第一个余量很小，是因为对大多数 $k$，最后一步终止在 $\frac{41}{382}$ 附近，而在那里一步几乎恰好把 $\Psi$ 降低 $\frac2k$（见引理 A.26 之后的注记）；十进制计算的误差低于 $10^{-36}$。因此命题 A.37 不依赖库函数对数的精度。在第二种情形中，函数 $\Psi_k^{\mathrm{VW}}$ 在浮点数 $c_j$ 处被精确地作为分数求值，而 (R3)、(V1)–(V3) 与数 $Y^{\mathrm{VW}}(k)$ 都是精确的。

**Vaughan 与 Wooley 的表格.** 对 $7\leqslant k\leqslant20$，[38, §§9–22] 的表格是程序的一部分。每张表在 $\lambda_s$ 旁边记录得到 $\lambda_s$ 的迭代参数 $\varphi_1$，两列由
$$\lambda_s=\lambda_{s-1}(1-\varphi_1)+1+(2s-2)\varphi_1$$
相联系（比较 [38, (4.10)]）。程序中含两列，并对带有参数 $\varphi_1$ 的全部 506 行验证这一关系（$k=8$ 的条目 $\lambda_{20}$ 来自过程 $D_s$，没有参数）；其成立精度在 $3\cdot10^{-7}$ 之内，而这正是各条目 7 至 8 位小数所允许的。因此，单个条目中超过第七位小数几个单位的抄写错误会被发现。此外，表中下方印出的数也被复现；它们涉及条目 $\lambda_{k-1}$。[37] 对 $k=5$ 与 $k=6$ 的表格（只进入注 A.44）以同样的方式检查。选项 --list-appendix 按程序所用之原样打印这些表，连同 §§A.7 与 A.8 的数；其输出随程序以文件 verify_list_appendix.log 提供。

**数 $B^\natural(k)$.** 在 §A.8 中，分点是位于数 $p_D$ 安全侧的浮点数，细分覆盖一个略大于 $[2\tau_k,2z_k]$ 的范围，而 $\Theta^\natural(k)$ 是某条链在紧接 $2\tau_k$ 之上的浮点数处取值的下界。弦对每个子区间含一个对数，此处库函数对数允许末位四单位的误差；对来自所出现范围的 60 000 个样本自变量，其精度在 0.6 单位以内。因此，在 IEEE 754 标准下，且在库函数对数对所出现的自变量精确到末位四单位以内的假设下，数 $B^\natural(k)$ 与 $\Theta^\natural(k)$ 满足 (A.68)。整数 $s_0^\natural(k)$ 与 $E^\natural(k)$ 的界由它们导出，所有舍入都朝安全方向；随后命题 A.39(i) 的不等式在精确有理算术中判定。表 10 的各条目、数 $G^\natural(k)$ 与 $\ell^\natural(k)$、注 A.42 中的下界、以及注 A.40 与 A.41 中用链或 Riemann 和得到的界，也适用同样的说明。“……的最大值为……”形式的陈述、§A.7 中引用的分数部分、以及命题 A.39 证明中关于 $k=698$ 的断言，都是双精度算术中作出的数值观察；证明只使用其中的不等式。

**保险措施.** 对递推：引理 A.28(iv) 证明中各系数之间的不等式对 $D\leqslant3000$ 的帐篷得到确认；对 $D\leqslant1600$，程序的常数与由引理 A.28 端点导出的精确分数相比较（包括区间 $Q_{D,\iota}$ 与 $N_{D,\iota}$ 的端点），条件 $l_D\leqslant R_J(t)$（$J\leqslant40$、$D\leqslant600$）中的常数亦然，并另外在随机有理点处与端点作比较。链与由定义 A.25 经二分法直接算出的 $\theta_k$ 在 240 个随机点 $(k,t)$（$6\leqslant k\leqslant5000$）处比较。(R2) 中的不等式对 126 个单步作了检验，其中 82 个跨过一个分点：在每个步的 201 个点处以及紧邻每个分点之外求 $v/(1-\theta_k(2v)/k)$ 的值，其中 $\theta_k$ 由定义 A.25 直接计算。递推在纯双精度下、以这样算出的 $\theta_k$ 且不用链，对 $k=6,7,13,21,37,100,577,1000,5000$ 重做，并对 $7\leqslant k\leqslant20$ 用 [38] 的表格重做：它给出相同的数 $n$，且对 $k\leqslant37$ 与第二种情形给出相同的 $k\Psi^\circ(c_n)+2n$（精确到 $10^{-8}$）；对 $k=100,577,1000,5000$，链给出的值至多大 $2\cdot10^{-3}$，因为在 $0.205$ 与 $0.215$ 之间的某些 $t$（序列最后几步所达到的层级）处，链略低于 $\theta_k(t)$。定理 A.36 证明中的势函数对 $k=6,21,37,100$ 在 40 000 个点的网格上、在极限情形 $\delta_0=\varepsilon_2=0$ 下计算：它非增，满足 (G3) 以及 $(0,\frac15]$ 上的界 $-z\mathcal{G}'(z)\leqslant\mathcal{G}(z)-2$，且 $k\mathcal{G}(c_0)$ 与 $Y^\flat(k)$ 一致到 $0.013$ 以内。对 §A.8：程序含有 40 位小数算术中的第二套实现，其中链的条件不是取自手算公式，而是由引理 A.28 的端点机械导出；对 $k=37,577,1201$，它在同一细分上与定向舍入计算一致到 $10^{-9}$ 以内，对 $k=614$ 与 $k=1253$，在加细的细分上一致到 $5\cdot10^{-9}$ 以内。对 $k\geqslant5000$：引理 A.32 以及命题 A.33 与 A.39(ii) 证明中的初等数值不等式可手工检验，程序也予以确认；此外这两个命题的最终界在 $k$ 介于 $5000$ 与 $10^{12}$ 之间的 55 019 个值处与其所估计的量作比较，那里左端超过 $C_0^\star k-c_\star\sqrt k+73\log k$ 与 $10.7336k-2.37\sqrt k+73\log k$ 分别至多 $8.61$ 与 $3.48$。

**证明并不需要的进一步检验.** 引理 A.7 与 A.8 用精确计数检验：在引理 A.9 证明中出现的那种类型的七个例子上，以及对引理 A.8（连同其证明中的中间不等式）在 200 个随机构形上（其中 $r_1=1$ 与 $r_1=r_2$ 的情形都出现，整数可以为负，$\delta_1$ 与 $\delta_2$ 有若干大小），计数与界之比的最大值为 $0.35$。引理 A.9 证明的最后一步对相关量的随机值以精确算术确认。引理 A.17 的证明在 $m$ 为素数 $p\leqslant23$ 的七个构形上检验：模 $A^2$ 的 Fourier 变换由定义计算，$\psi_c$ 的变换的支集、(A.24) 的断言、核心素数处的界 $|\widehat\Omega_p(\ell)|\leqslant p^{\gamma_p}$，以及沿频率直线的完全和中相互抵消，都得到确认。引理 A.27(i) 的界（去掉因子 $X^{\omega+\varepsilon}$）与 60 个显式和（$2.4<U<4$）比较；那里节省 $\varsigma^\star(U,\vartheta)$ 为正、至多 $0.115$，来自引理 A.14，而 $|S|$ 与 $X^{1-\varsigma^\star(U,\vartheta)}$ 之比的最大值为 $0.052$。这只是一致性检验；推论 A.10 只在 $m$ 为 $X$ 的小幂时给出实质节省，而那超出直接求和的范围。引理 A.26 与 $C_0^\star$ 的值也在网格上与定义 A.25 作比较；函数 (A.45) 与 (a),(b),(c),(e),(f),(g) 各直线及 133 个词的确切上包络作比较；引理 A.26 之后注记中所用的 $\theta_\star$ 的连续性与斜率被精确检验；由定义 A.25 直接算出的 $\theta_k$ 与数 $\Theta^\natural(k)$ 作比较，并在 4950 个点处与引理 A.32 作比较。最后，表 8–10 中的数、定理 A.2 与 A.3 之后的比较中的数、定理 A.31 证明之后的注记中的数，以及注 A.40–A.42 与 A.44 中的数都被复现；其中引用的 [7, Theorem 9.1] 的界用十进制算术确认。对 $6\leqslant k\leqslant5000$ 的数 $n,c_n,Y^\flat(k),G^\flat(k),\ell^\flat(k)$ 的完整列表、对 $7\leqslant k\leqslant20$ 的相应数，以及对 $37\leqslant k\leqslant5000$ 的数 $\Theta^\natural(k),kB^\natural(k),2s_0^\natural(k),E^\natural(k)$，都由选项 --list-appendix 打印。
