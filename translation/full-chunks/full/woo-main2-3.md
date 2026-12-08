### 9. 圆法（The circle method）

本节我们证明定理 2.3、2.4 与 2.5。和 $f$ 是光滑 Weyl 和；对于这类和，Brüdern 与 Wooley [7, 8] 已把圆法发展到这样的程度：只需要一个中值估计就够了。在 [7] 中，劣弧由容许指数控制，即由 $f$ 的矩的界（超出预期阶一个因子 $P^{\Delta+\varepsilon}$）以及这种指数所蕴含的 Weyl 型界的指数控制；而在 [8] 中证明了 $f$ 在高度不超过 $P^{1/2}$ 的弧上如同经典理论所预言的那样表现。推论 8.5 为接近 $C_0k$ 的阶 $r$ 的矩提供了容许指数 $b$，而 $b$ 很小：由 (7.1)，此前在这个阶上已知的指数是 $k\mathfrak{d}(r)$，当 $r$ 接近 $C_0k$ 时它约为 $0.0049k$。不需要别的东西。在高度为 $\log P$ 的小幂的弧上，由 Vaughan 的一个引理 [34, Lemma 5.4]，和 $f$ 被一个经典 Weyl 和的主项乘以一个正常数所逼近。

#### 9.1. 弧、容许指数与输入（Arcs, admissible exponents, and the inputs）

我们把 $\mathbb{T}$ 与 $[0,1)$ 等同。对实数 $Y\geqslant 1$ 与 $Q>0$、以及 $q\in\mathbb{N}$，设 $\mathfrak M_q(Q;Y)$ 为使存在整数 $a$ 满足 $(a,q)=1$ 且 $|q\alpha-a|\leqslant QY^{-k}$ 的那些 $\alpha\in\mathbb{T}$ 的集合，并置
$$\mathfrak M(Q;Y):=\bigcup_{1\leqslant q\leqslant Q}\mathfrak M_q(Q;Y),\qquad \mathfrak N(Q;Y):=\mathfrak M(Q;Y)\setminus\mathfrak M(Q/2;Y).$$
我们将使用下述简单事实。

(A1) 由 Diophantine 逼近的 Dirichlet 定理，有 $\mathfrak M(Y^{k/2};Y)=\mathbb{T}$，且
$$\mathrm{meas}\,\mathfrak M(Q;Y)\leqslant\sum_{q\leqslant Q}\varphi(q)\cdot\frac{2Q}{qY^k}\leqslant 2Q^2Y^{-k}.$$

(A2) 若 $Q\leqslant\tfrac12Y^{k/2}$，则弧 $\{\alpha\in\mathbb{T}:\|\alpha-a/q\|\leqslant Q/(qY^k)\}$（$1\leqslant a\leqslant q\leqslant Q$，$(a,q)=1$）两两不相交：其中中心为 $a/q\neq a'/q'$ 的两个弧若相交，则必有 $1/(qq')\leqslant Q(q+q')/(qq'Y^k)$，而这蕴含 $Y^k\leqslant2Q^2$。于是 $\mathfrak M_q(Q;Y)$ 由 $\varphi(q)$ 个长度为 $2Q/(qY^k)$ 的弧组成，而 $\mathfrak M(Q;Y)$ 是各集合 $\mathfrak M_q(Q;Y)$（$q\leqslant Q$）的不交并。

(A3) 设 $\alpha\in\mathfrak N(Q;Y)$，并设 $a$ 与 $q$ 互素，$q\leqslant Q$ 且 $|q\alpha-a|\leqslant QY^{-k}$。则 $\tfrac12Q<q+Y^k|q\alpha-a|\leqslant2Q$，因为否则 $\alpha\in\mathfrak M(Q/2;Y)$。

我们记 $\mathfrak m(Q):=\mathbb{T}\setminus\mathfrak M(Q;P)$。若 $\alpha\in[0,1)$ 且 $q\leqslant Q\leqslant P^{k/2}$，并且 $|q\alpha-a|\leqslant QP^{-k}$，则 $0\leqslant a\leqslant q$；因此对 $Q\leqslant P^{k/2}$，集合 $\mathfrak M(Q;P)$ 就是 [7, 8] 的优弧集合 $\mathfrak M(Q,P)$。

对 $1\leqslant R'\leqslant P$ 令 $f(\alpha;P,R'):=\sum_{n\in\mathcal{A}(P,R')}e(\alpha n^k)$，于是 $f=f(\cdot;P,R)$。按照 [7]，若一个实数 $\Delta_u$ 满足：只要 $\varepsilon'>0$、$\eta'$ 是相对于 $\varepsilon'$、$k$ 与 $u$ 足够小的正数，就有
$$\int_{\mathbb{T}}|f(\alpha;P,R')|^u\mathrm{d}\alpha\ll P^{u-k+\Delta_u+\varepsilon'}\qquad(1\leqslant R'\leqslant P^{\eta'})$$
对所有大的 $P$ 成立，则称 $\Delta_u$ 为 $u>0$ 阶矩的**容许指数**（admissible exponent）。由于 $|f(\alpha;P,R')|\leqslant P$，数 $k$ 对每个 $u$ 都是容许指数；而同一矩的两个容许指数中较小者仍是容许指数。

本节中 $b$ 是正数，数 $a_*$ 由 (8.11) 给出，而 $r$ 与 $t$ 是实数，满足
$$r\geqslant\max\{k(\mathcal{G}(u_{\Theta})+a_*),2\},\qquad t>0,\qquad \nu:=t\tau_k-b>0;\qquad s:=r+t.\tag{9.1}$$
这里 $\tau_k=1/(9.027901k)$，如 §2。由下面的引理 9.1，数 $b$ 是 $r$ 阶矩的容许指数。此外
$$s>k\Big(\mathcal{G}(u_{\Theta})+c_{\Theta}\log\frac{u_{\Theta}}{\tau_k}\Big)\geqslant k\mathcal{G}(\tau_k)>4.19k\geqslant4k+1.$$
事实上，取 $v:=b/(kc_{\Theta}\tau_k)$，则 $ka_*+b/\tau_k=kc_{\Theta}\big(\log(u_{\Theta}/\tau_k)+v-1-\log v\big)\geqslant kc_{\Theta}\log(u_{\Theta}/\tau_k)$，且 $t>b/\tau_k$；这给出第一个不等式。第二个是引理 8.1(iv)，而第三个成立是因为由 (8.3) 有 $\tau_k<\tfrac1{16}<z_c<\tfrac1{10}$，于是 $\mathcal{G}(\tau_k)\geqslant\mathcal{G}(z_c)\geqslant\Psi(\tfrac1{10})>4.19$。

本节中 (3.1) 的参数 $\gamma$ 与 $\varepsilon$ 只出现在引理 9.1 的证明中；在命题 9.3 及其后的注记中，字母 $\varepsilon$ 表示任意正数。和 $f$ 是 $f(\cdot;P,R)$，其中 $R=P^{\eta}$，而 $\eta$ 被假定为相对于 $k$、$\Theta$、$\delta_0$、$\varepsilon_2$、$b$、$r$ 与 $t$ 足够小；隐含常数可以依赖于这些数与 $\eta$。

**引理 9.1.** 设 $b>0$、$r\geqslant\max\{k(\mathcal{G}(u_{\Theta})+a_*),2\}$，其中 $a_*$ 如 (8.11)。则 $b$ 是 $r$ 阶矩的容许指数。此外，$b$ 是 [11, §2] 意义下关于 $r$ 阶矩的**对权一致**（weight-uniform）的容许指数，这一点在 §11.1 中回顾。

**证明.** 数 $\Theta$、$\delta_0$ 与 $\varepsilon_2$（$\mathcal{G}$、$u_{\Theta}$ 与 $a_*$ 依赖于它们）与 $k$ 一样是固定的。设 $\varepsilon'>0$。我们选取满足 (3.1) 且 $4k\gamma+3\varepsilon\leqslant\varepsilon'$ 的 $\gamma$ 与 $\varepsilon$，并设 $\eta'>0$ 小到使推论 8.5 在把 §3.1 中的 $\eta$ 换成 $\eta'$ 后成立。设 $1\leqslant R'\leqslant P^{\eta'}$。$\mathcal{A}(P,R')$ 的指示函数属于以 $P^{\eta'}$ 代替 $R$ 所构成的类 $\mathcal{W}(P)$，而相应的和 $F_a$ 就是 $f(\cdot;P,R')$。由推论 8.5 的第二个断言，假设 (8.10) 以 $\Delta=b$ 成立；而取 $X=P$ 应用第一个断言，给出 $\int_{\mathbb{T}}|f(\alpha;P,R')|^r\mathrm{d}\alpha\ll P^{r-k+b+\varepsilon'}$。更一般地，设 $w:\mathbb{N}\to\mathbb{C}$ 满足 $\|w\|:=\max_{n\leqslant P}|w(n)|>0$。在 $n\in\mathcal{A}(P,R')$ 上取 $w(n)/\|w\|$、在别处取 $0$ 的函数属于同一个类，因此推论 8.5 给出
$$\int_{\mathbb{T}}\Big|\sum_{n\in\mathcal{A}(P,R')}w(n)e(\alpha n^k)\Big|^r\mathrm{d}\alpha\ll\|w\|^rP^{r-k+b+\varepsilon'}.$$□

我们使用光滑 Weyl 和理论中的下述结果。在每一个结果中，$\eta$ 被假定为相对于 $k$、所出现的容许指数以及所提到的其他数足够小，而 $P$ 很大。

(B1) [7, (5.1) 与 Lemma 7.1]。对每个 $w\in\mathbb{N}$ 给一个容许指数 $\Delta_{2w}$，令
$$\tau(k):=\max_{w\in\mathbb{N}}\frac{k-2\Delta_{2w}}{4w^2}.$$
当 $k\geqslant4$ 时，这些指数可以选得使 $\tau(k)$ 至少为 §2 中的数 $\tau_k=1/(9.027901k)$。

(B2) [7, (5.3) 与 Theorem 6.1]。设 $s\geqslant2$，设 $\Delta_u$（$2\leqslant u\leqslant s$）为容许指数，设 $\tau(k)$ 由如 (B1) 中的指数 $\Delta_{2w}$ 构成，并置 $\Delta_s^*:=\min_{0\leqslant t'\leqslant s-2}(\Delta_{s-t'}-t'\tau(k))$。假设 $k\geqslant3$、$s\geqslant2k+3$、$\Delta_s^*<0$，并设 $0<\nu_0<\min\{2|\Delta_s^*|/k,1/(6k)\}$。则
$$\int_{\mathfrak m(Q)}|f(\alpha)|^s\mathrm{d}\alpha\ll P^{s-k}Q^{-\nu_0}\qquad(1\leqslant Q\leqslant P^{k/2}).$$

(B3) [8, Theorem 1.3]，取该定理中的整数 $t$ 为 $\lfloor k/2\rfloor$，并取该定理中的 $\omega=\omega'=\tfrac12$；这些数是正数且小于 $k/2$，并满足该定理的条件 $\omega<(2\lfloor k/2\rfloor+4)/(\lfloor k/2\rfloor+10)$ 与 $\omega'<2k/(k+4)$，此时 $\Omega=\tfrac12$。若 $u>2\lfloor k/2\rfloor+4$ 为实数且 $0<\varrho<(u-2\lfloor k/2\rfloor-4)/(2k)$，则
$$\int_{\mathfrak M(P^{1/2};P)\setminus\mathfrak M(Q;P)}|f(\alpha)|^u\mathrm{d}\alpha\ll P^{u-k}Q^{-\varrho}\qquad(1\leqslant Q\leqslant P^{1/2}).$$

(V) [34, Lemma 5.4]，取其在 [7, Theorem 6.2] 证明中所用的形式。令 $L_*:=\lfloor k\log P/(2\log2)\rfloor$ 与 $Q_0:=L_*^{1/15}$。对互素的整数 $a$ 与 $q$ 且 $0\leqslant a\leqslant q\leqslant Q_0$，设 $K(q,a)$ 为使 $|\alpha-a/q|\leqslant Q_0P^{-k}$ 的 $\alpha\in[0,1)$ 的集合，并设 $K$ 为这些集合之并。则
$$f(\alpha)=c(\eta)q^{-1}S(q,a)v(\alpha-a/q)+O(PL_*^{-1/4})\qquad(\alpha\in K(q,a)),$$
其中 $\eta$ 固定，数 $c(\eta)>0$ 是 Dickman 函数在 $1/\eta$ 处的值，并且
$$S(q,a):=\sum_{x=1}^q e\Big(\frac{ax^k}{q}\Big),\qquad v(\beta):=\frac1k\sum_{1\leqslant m\leqslant P^k}m^{1/k-1}e(\beta m).$$

**命题 9.2.** 设 (9.1) 成立，并设 $0<\nu_0<\min\{2\nu/k,1/(6k)\}$。则
$$\int_{\mathfrak m(Q)}|f(\alpha)|^s\mathrm{d}\alpha\ll P^{s-k}Q^{-\nu_0}\qquad(1\leqslant Q\leqslant P^{k/2}).\tag{9.2}$$

**证明.** 设指数 $\Delta_{2w}$ 如 (B1)。由引理 9.1，数 $b$ 是 $r$ 阶矩的容许指数。若 $r$ 是偶整数，我们把 $\Delta_r$ 换成 $\min\{\Delta_r,b\}$；这不会减小 $\tau(k)$。对不是偶整数的实数 $x\in[2,s]$，当 $x=r$ 时置 $\Delta_x:=b$，否则置 $\Delta_x:=k$。则 $\tau(k)\geqslant\tau_k$；又因 $2\leqslant r\leqslant s$，在 $\Delta_s^*$ 的定义中取 $t'=t=s-r$ 给出
$$\Delta_s^*\leqslant b-t\tau(k)\leqslant b-t\tau_k=-\nu<0.$$
由于 $k\geqslant37$ 且 $s>4.19k\geqslant2k+3$，该命题由 (B2) 推出，因为 $|\Delta_s^*|\geqslant\nu$。□

取这些指数时，[7, (6.11)] 中的数 $G_0(k)=\min_{v\geqslant2}(v+\Delta_v/\tau(k))$ 满足 $G_0(k)\leqslant r+b/\tau_k<r+t=s$。因此下一小节中的界 $G(k)\leqslant s$ 也可由 [7, Theorem 6.2] 推出：当 $k$ 不是 $2$ 的幂时它给出 $G(k)\leqslant\max\{\lfloor G_0(k)\rfloor+1,2k+3\}$，而当 $k$ 是 $2$ 的幂时给出 $G(k)\leqslant\max\{\lfloor G_0(k)\rfloor+1,4k\}$；注意 $s>4.19k$。我们给出简短的直接证明，因为它所提供的渐近公式在 §9.3 中被用到。

命题 9.2 是 [7, Theorem 6.1] 关于引理 9.1 的容许指数的类比物。[7, Theorem 5.2] 的类比物（它界定给定高度的弧的贡献）以同样的方式由推论 8.5 对每个阶的矩所提供的容许指数推出；我们把它记录下来，以供圆法的其他应用使用。回顾 $\mathfrak N(Q;P)=\mathfrak M(Q;P)\setminus\mathfrak M(Q/2;P)$。

**命题 9.3.** 设 $u$ 与 $v$ 为实数，$2\leqslant v\leqslant u$；设 $\Delta\geqslant0$ 为实数，满足
$$kz\mathcal{G}(z)\leqslant vz+\Delta\qquad(0<z\leqslant1);$$
并设 $\varepsilon>0$。设 $\eta$ 相对于 $k$、$\Theta$、$\delta_0$、$\varepsilon_2$、$u$、$v$、$\Delta$ 与 $\varepsilon$ 足够小。则只要 $1\leqslant Q\leqslant\tfrac12P^{k/2}R^{-k}$，就有
$$\int_{\mathfrak N(Q;P)}|f(\alpha)|^u\mathrm{d}\alpha\ll P^{u-k+\varepsilon}Q^{2(\Delta-(u-v)\tau_k)/k},$$
其中隐含常数可以依赖于 $k$、$\Theta$、$\delta_0$、$\varepsilon_2$、$u$、$v$、$\Delta$ 与 $\varepsilon$。特别地，若 (9.1) 成立，则只要 $1\leqslant Q\leqslant\tfrac12P^{k/2}R^{-k}$，就有
$$\int_{\mathfrak N(Q;P)}|f(\alpha)|^s\mathrm{d}\alpha\ll P^{s-k+\varepsilon}Q^{-2\nu/k}.$$

**证明.** 关于 $\Delta$ 的假设就是 (8.10) 以 $v$ 代替 $r$ 的形式。因此引理 9.1 的证明（其中现在以 $v$ 与 $\Delta$ 代替 $r$ 与 $b$ 应用推论 8.5 的第一个断言）表明 $\Delta$ 是 $v$ 阶矩的容许指数。我们按命题 9.2 的证明选取 $2\leqslant x\leqslant u$ 的指数 $\Delta_x$（以 $u$、$v$、$\Delta$ 代替 $s$、$r$、$b$），并用它们如 (B1) 与 (B2) 那样构成 $\tau(k)$ 与 $\Delta_u^*$。则 $\tau(k)\geqslant\tau_k$，且取 $t'=u-v$（由于 $2\leqslant v\leqslant u$ 这是允许的）给出
$$\Delta_u^*\leqslant\Delta-(u-v)\tau(k)\leqslant\Delta-(u-v)\tau_k.$$
由 [7, Theorem 5.2]（以 $u$ 代替 $s$），当 $1\leqslant Q\leqslant\tfrac12P^{k/2}R^{-k}$ 时该积分 $\ll P^{u-k+\varepsilon}Q^{2\Delta_u^*/k}$；又因 $Q\geqslant1$，该命题得证。若 (9.1) 成立，则由推论 8.5 的最后一个断言，关于 $\Delta$ 的假设以 $v=r$、$\Delta=b$ 满足；而对 $u=s$，$Q$ 的指数为 $2(b-t\tau_k)/k=-2\nu/k$。□

取 $u=v$ 时，该命题表明：在高度为 $Q$ 的弧上，$v$ 阶矩超出 $P^{v-k}$ 至多一个因子 $Q^{2\Delta/k}P^{\varepsilon}$；而容许指数 $\Delta$ 给出的是 $\mathbb{T}$ 上积分的因子 $P^{\Delta+\varepsilon}$。满足假设的最小 $\Delta$ 是 $k\sup_{0<z\leqslant1}z(\mathcal{G}(z)-v/k)$。除以 $k$，它绝不小于附录 B 中的数 $\mathfrak{d}_{\infty}(v/k)$；而对 $\Theta$、$\delta_0$ 与 $\varepsilon_2$ 的合适选取，当 $k\to\infty$ 时其差趋于 $0$，且关于 $v$ 一致（§B.1）；各 $\mathfrak{d}_{\infty}$ 列于表 12 与 13 中。该证明只用到 $\Delta$ 是 $v$ 阶矩的容许指数，因此该命题对经典指数 $\Delta=k\mathfrak{d}(v)$（见 (7.1)）也成立。用 [7] 的容许指数时，[7, Theorem 5.2] 中 $Q$ 的指数只对至少 $k\log k$ 阶的阶才是负的；而这里它对 $u>v+\Delta/\tau_k$ 就是负的；取引理 9.1 中的 $v=r$ 与 $\Delta=b$，则对每个 $u>r+b/\tau_k$ 都是负的。对 $0<u<2$，Hölder 不等式把积分化归为 $u=2$ 的情形：它至多为 $(2Q^2P^{-k})^{1-u/2}$ 乘以 $|f|^2$ 在 $\mathfrak N(Q;P)$ 上的积分的 $u/2$ 次幂。

#### 9.2. 定理 2.3 的证明（The proof of Theorem 2.3）

**定理 2.3 的证明.** 置 $Y:=k\big(C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta)\big)$，并设 $s$ 为满足 $s>Y$ 的整数。我们将证明 $G(k)\leqslant s$；这给出 $G(k)\leqslant\lfloor Y\rfloor+1$，即定理的第一个断言。

*参数的选取。* 设 $\delta_0$ 与 $\varepsilon_2$ 如 (3.1)，且 $\varepsilon_2\leqslant\delta_0$；设 $c_{\Theta}$、$u_{\Theta}$ 与 $\mathcal{G}$ 如 §8，并置
$$b:=kc_{\Theta}\tau_k,\quad\text{于是由 (8.11) } a_*=c_{\Theta}\log\frac{kc_{\Theta}u_{\Theta}}{eb}=c_{\Theta}\Big(\log\frac{u_{\Theta}}{\tau_k}-1\Big);$$
这是使 $ka_*+b/\tau_k$ 最小的 $b$ 值。于是
$$k\big(\mathcal{G}(u_{\Theta})+a_*\big)+\frac b{\tau_k}=k\Big(\mathcal{G}(u_{\Theta})+c_{\Theta}\log\frac{u_{\Theta}}{\tau_k}\Big).\tag{9.3}$$
我们用引理 8.1(i) 界定 $\mathcal{G}(u_{\Theta})$，并令 $\delta_0\to0$。则 $h_c\to h_k$，而 $w_c\to w:=\frac1{10}-\frac{h_k}{50}$、$z_c\to z:=(1-h_k)w$；此外 $u_{\Theta}\to\frac12(1-\eta_k(\Theta))\sigma(\Theta)=y_k(\Theta)\tau_k$，$c_{\Theta}\to2/\Theta$，于是 $c_{\Theta}\log(u_{\Theta}/\tau_k)\to W_k(\Theta)$。引理 8.1(i) 中的积分趋于 $R_k(\Theta)$：由于 $1-\delta_0-\eta_k(\theta)=(1-\delta_0)\big(1-\theta\kappa(\theta)/((1-\delta_0)k)\big)$，它由引理 10.4 的公式以 $(1-\delta_0)k$ 代替 $k$ 给出，而这些公式关于 $k$ 连续。由于 $\Psi$ 与 $I$ 连续，(9.3) 右端的上极限至多为
$$k\big(\Psi(z)+2I(2w)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta)\big).$$
现在 $\tfrac1{16}\leqslant w\leqslant\tfrac1{10}$，故引理 10.2 给出 $I(2w)=\Lambda-\tfrac13\log\frac{3-12w}{18w}$。取 $h:=h_k$，有 $\frac{3-12w}{18w}=\frac{15+2h}{15-3h}$ 与 $z=\frac1{50}(1-h)(5-h)$，从而 $\frac{1-z}{z}=\frac{45+6h-h^2}{(1-h)(5-h)}$，因此 $\Psi(z)+2I(2w)=C(h_k)$。于是最后一个显示式等于 $Y$。因此我们可以选取 $\delta_0$ 与 $\varepsilon_2$，使 (9.3) 中的数小于 $s$。然后我们选取实数 $t>b/\tau_k$，它充分接近 $b/\tau_k$，使 $r:=s-t$ 超过 $k(\mathcal{G}(u_{\Theta})+a_*)$。由引理 8.1(iv)，如同 §9.1 中那样有 $\mathcal{G}(u_{\Theta})+a_*\geqslant\mathcal{G}(\tau_k)-c_{\Theta}\geqslant\Psi(\tfrac1{10})-1>3$，于是 $r>3k$。取这些选择时 (9.1) 成立。最后我们固定数 $\nu_0$，$0<\nu_0<\min\{2\nu/k,1/(6k)\}$，并让 $\eta$ 小到使命题 9.2 与 (V) 成立。

*圆法。* 设 $N$ 为大的自然数且 $P:=N^{1/k}$。由正交性，积分
$$r_s(N):=\int_{\mathbb{T}}f(\alpha)^se(-N\alpha)\,\mathrm{d}\alpha$$
是 $N$ 表为 $s$ 个自然数 $n\leqslant P$（其素因子都不超过 $P^{\eta}$）的 $k$ 次幂之和的表示个数。设 $S_s(N)$ 为奇异级数。我们将证明
$$r_s(N)=c(\eta)^sS_s(N)\frac{\Gamma(1+\frac1k)^s}{\Gamma(\frac sk)}N^{s/k-1}+O\big(N^{s/k-1}(\log N)^{-\nu_0/15}\big).\tag{9.4}$$
由于 $S_s(N)\gg1$（见下），这蕴含当 $N$ 大时 $r_s(N)>0$，从而 $G(k)\leqslant s$。

设 $Q_0$、$L_*$ 与集合 $K(q,a)$ 如 (V)。对大的 $P$，这些集合两两不相交，有 $\mathfrak M(Q_0;P)\subseteq K$，且 $\mathrm{meas}\,K\leqslant4Q_0^3P^{-k}$。对 $\alpha\in K(q,a)$，(V) 给出
$$f(\alpha)^s=\big(c(\eta)q^{-1}S(q,a)\big)^sv(\alpha-a/q)^s+O\big(P^sL_*^{-1/4}\big),$$
因为 $f(\alpha)$ 与 (V) 中的主项都是 $O(P)$；注意 $|v(\beta)|\leqslant v(0)\leqslant P$。由于 $N=P^k$ 且 $Q_0^3L_*^{-1/4}=L_*^{-1/20}$，积分给出
$$\int_K f(\alpha)^se(-N\alpha)\,\mathrm{d}\alpha=c(\eta)^sS_s(N;Q_0)J_s(N;Q_0)+O\big(P^{s-k}L_*^{-1/20}\big),$$
其中对 $n\in\mathbb{N}$ 与 $X\geqslant1$ 置
$$S_s(n;X):=\sum_{q\leqslant X}\sum_{\substack{a=1\\ (a,q)=1}}^q\big(q^{-1}S(q,a)\big)^se\Big(-\frac{na}{q}\Big),\qquad J_s(n;X):=\int_{-XP^{-k}}^{XP^{-k}}v(\beta)^se(-n\beta)\,\mathrm{d}\beta.$$
（对 $q=1$，两个集合 $K(1,0)$ 与 $K(1,1)$ 合起来构成 $\mathbb{T}$ 的一个弧。）由经典界 $S(q,a)\ll q^{1-1/k}$ 与 $v(\beta)\ll\min\{P,|\beta|^{-1/k}\}$（$|\beta|\leqslant\tfrac12$）[35, Chapters 2 and 4]，并由于 $s>4k$，有 $S_s(N;Q_0)=S_s(N)+O(Q_0^{2-s/k})$，其中 $S_s(N)=\lim_{X\to\infty}S_s(N;X)$；并且
$$J_s(N;Q_0)=\int_{-1/2}^{1/2}v(\beta)^se(-N\beta)\,\mathrm{d}\beta+O\big(P^{s-k}Q_0^{1-s/k}\big)=\frac{\Gamma(1+\frac1k)^s}{\Gamma(\frac sk)}N^{s/k-1}+O\big(N^{s/k-1}(Q_0^{1-s/k}+N^{-1/k})\big);$$
最后一步见 [35, Chapter 2]。此外 $S_s(N)\ll1$，且由于 $s\geqslant4k$，$S_s(N)\gg1$ 关于 $N$ 一致 [35, Theorem 4.6]。在 $K$ 的补集上我们使用命题 9.2：由于 $\mathbb{T}\setminus K\subseteq\mathfrak m(Q_0)$，在 $\mathbb{T}\setminus K$ 上的积分 $\ll P^{s-k}Q_0^{-\nu_0}$。由于 $Q_0=L_*^{1/15}$ 且 $L_*\asymp\log N$，并由于 $\nu_0<\tfrac1{6k}$，这就证明了 (9.4)。

*第二个断言。* 我们逐项微分 $C$。对 $0\leqslant h\leqslant\tfrac15$，有
$$C'(h)=\frac{6-2h}{45+6h-h^2}+\frac1{1-h}+\frac1{5-h}-\frac23\Big(\frac2{15+2h}+\frac3{15-3h}\Big)\leqslant\frac6{45}+\frac54+\frac5{24}-\frac23\Big(\frac2{15.4}+\frac3{15}\Big)<\frac75.$$
由于 $k\geqslant37$ 时 $h_k\leqslant\tfrac15$，我们得到 $kC(h_k)\leqslant C_0k+\tfrac75kh_k=C_0k+\frac{252k}{25(k-1)}\leqslant C_0k+11$。□

由 (9.4)，我们所计数的表示个数满足 $r_s(N)\asymp N^{s/k-1}$；限制到光滑变量只损失因子 $c(\eta)^s$。

**注记 9.4.** 该证明只通过引理 9.1 使用推论 8.5 的矩。在 [12] 中，光滑 Weyl 和的理论被应用于 $2k$ 个额外的光滑变量，它们提供劣弧上的 Weyl 型界，并使剪枝回到优弧成为可能。这里所有变量都是光滑的，而其个数由推论 8.5 决定：超出矩的阶 $r$ 的额外 $t>b/\tau_k$ 个变量，正是 (B2) 为补偿超出量 $P^b$ 所需要的。用于 $\alpha n^k$ 的小数部分的 $f$ 的 Weyl 型界在 §11.1 中回顾。

#### 9.3. 几乎所有自然数（Almost all natural numbers）

我们现在证明定理 2.4。论证是熟悉的：高度至少为 $P^{1/2}$ 的弧的贡献通过 Bessel 不等式按 $n$ 的均方估计，于是 $2\ell$ 阶的中值控制 $\ell$ 个 $k$ 次幂的表示（比较 [7, §9]）；而在高度较小的弧上，(B3) 与 (V) 提供关于 $n$ 一致的估计。

设 $Y$ 为定理 2.3 证明中所定义的数，设 $\ell$ 为满足 $2\ell>Y$ 的整数，并按该证明选取所有参数，取 $s:=2\ell$。则 (9.1) 成立，于是命题 9.2 在 $s=2\ell$ 时可用；此外由 §9.1 有 $2\ell>4.19k$，从而 $\ell>2.09k$，特别地 $\ell\geqslant2k+1$ 且 $\ell>2\lfloor k/2\rfloor+4$。我们固定数 $\varrho'$，$0<\varrho'<(\ell-2\lfloor k/2\rfloor-4)/(2k)$，并假定 $\eta$ 小到使 (B3) 在 $u=\ell$、$\varrho=\varrho'$ 时成立。对大的实数 $N$ 令 $P:=N^{1/k}$，并对 $n\in\mathbb{N}$ 令
$$r_{\ell}(n):=\int_{\mathbb{T}}f(\alpha)^{\ell}e(-n\alpha)\,\mathrm{d}\alpha,$$
它是 $n$ 表为 $\mathcal{A}(P,R)$ 中元素的 $\ell$ 个 $k$ 次幂之和的表示个数。设 $S_{\ell}(n)$ 与 $S_{\ell}(n;X)$ 如 §9.2，以 $\ell$ 代替 $s$。

**命题 9.5.** 在此情形下，所有满足 $\tfrac12N<n\leqslant N$ 的整数 $n$ 中，至多有 $O(N^{1-\nu_0/(3k)})$ 个例外，满足
$$r_{\ell}(n)=c(\eta)^{\ell}S_{\ell}(n)\frac{\Gamma(1+\frac1k)^{\ell}}{\Gamma(\frac{\ell}{k})}n^{\ell/k-1}+O\big(N^{\ell/k-1}(\log N)^{-\delta'}\big),$$
其中 $\delta':=\frac1{15}\min\{\tfrac34,\frac{\ell}{k}-2,\varrho'\}$。

**证明.** 对大的 $P$ 有 $K\subseteq\mathfrak M(P^{1/2};P)$。因此 $r_{\ell}(n)=I_1(n)+I_2(n)+I_3(n)$，其中 $I_1,I_2,I_3$ 分别是 $f(\alpha)^{\ell}e(-n\alpha)$ 在 $K$ 上、在 $\mathfrak M(P^{1/2};P)\setminus K$ 上以及在 $\mathfrak m(P^{1/2})$ 上的积分。§9.2 的论证（以 $\ell$ 与 $n$ 代替 $s$ 与 $N$）表明
$$I_1(n)=c(\eta)^{\ell}S_{\ell}(n)\frac{\Gamma(1+\frac1k)^{\ell}}{\Gamma(\frac{\ell}{k})}n^{\ell/k-1}+O\big(N^{\ell/k-1}\big(L_*^{-1/20}+Q_0^{2-\ell/k}+N^{-1/k}\big)\big)$$
关于 $\tfrac12N<n\leqslant N$ 一致。这里我们用到了 $\ell>2k$，以及 $v(\beta)^{\ell}e(-n\beta)$ 在 $[-\tfrac12,\tfrac12]$ 上的积分等于 $\frac{\Gamma(1+\frac1k)^{\ell}}{\Gamma(\frac{\ell}{k})}n^{\ell/k-1}(1+O(n^{-1/k}))$（即使 $n\leqslant P^k$ 也成立）[35, Chapter 2]，因为此时 $v$ 的定义中的条件 $m\leqslant P^k$ 已由方程蕴含。由于 $\mathfrak M(P^{1/2};P)\setminus K\subseteq\mathfrak M(P^{1/2};P)\setminus\mathfrak M(Q_0;P)$，(B3)（取 $u=\ell$）给出 $|I_2(n)|\ll P^{\ell-k}Q_0^{-\varrho'}$，关于 $n$ 一致。各 $I_3(n)$ 是这样一个函数的 Fourier 系数：它在 $\mathfrak m(P^{1/2})$ 上等于 $f^{\ell}$，在别处为零。由 Bessel 不等式与命题 9.2（取 $s=2\ell$），有
$$\sum_{n\in\mathbb{Z}}|I_3(n)|^2\leqslant\int_{\mathfrak m(P^{1/2})}|f(\alpha)|^{2\ell}\mathrm{d}\alpha\ll P^{2\ell-k-\nu_0/2}.$$
因此对所有整数 $n$，至多有 $O(P^{k-\nu_0/3})=O(N^{1-\nu_0/(3k)})$ 个例外满足 $|I_3(n)|\leqslant P^{\ell-k-\nu_0/12}$。由于 $Q_0=L_*^{1/15}$ 且 $L_*\asymp\log N$，该命题得证。□

当 $k$ 是 $2$ 的幂时，$G^+(k)$ 的下界来自下述初等事实。

**引理 9.6.** 设 $k\geqslant4$ 是 $2$ 的幂，并设 $n=x_1^k+\cdots+x_s^k$，其中 $x_i$ 为整数，且恰有 $j$ 个为奇数。则 $n\equiv j\ (\mathrm{mod}\ 4k)$。若 $k\geqslant8$ 且 $n\equiv4k\ (\mathrm{mod}\ 8k)$，则 $s\geqslant4k$。于是当 $k\geqslant8$ 时 $G^+(k)\geqslant4k$。

**证明.** 若 $x$ 为奇数，则由关于 $i$ 的归纳可得对一切 $i\geqslant1$ 有 $x^{2^i}\equiv1\ (\mathrm{mod}\ 2^{i+2})$；特别地 $x^k\equiv1\ (\mathrm{mod}\ 4k)$。若 $x$ 为偶数，则 $2^k$ 整除 $x^k$，而 $4k$ 整除 $2^k$，因为两者都是 $2$ 的幂且 $4k\leqslant2^k$。这给出第一个断言。现在设 $k\geqslant8$。则 $8k\leqslant2^k$，故 $8k$ 整除 $2^k$。若 $n\equiv4k\ (\mathrm{mod}\ 8k)$，则由第一个断言 $j\equiv0\ (\mathrm{mod}\ 4k)$，且 $j\neq0$，因为否则 $8k$ 将整除 $n$。于是 $s\geqslant j\geqslant4k$。整数 $n\equiv4k\ (\mathrm{mod}\ 8k)$ 的密度为 $1/(8k)$，而它们中没有一个是少于 $4k$ 个 $k$ 次幂之和；所以 $G^+(k)\geqslant4k$。□

对 $k=4$，第二步不成立，因为此时 $2^k=4k$；事实上 $G^+(4)=15$ [21]。由该引理的第一个断言，整数 $n\equiv j\ (\mathrm{mod}\ 4k)$（$1\leqslant j<4k$）不是少于 $j$ 个 $k$ 次幂之和。

**定理 2.4 的证明.** 设 $\ell$ 如定理中。则 $2\ell>Y$，于是命题 9.5 可用，且 $\ell>2.09k$。当 $k$ 不是 $2$ 的幂时，令 $\mathcal{N}$ 为全体自然数；在第 (ii) 部分的情形中，令 $\mathcal{N}$ 为所有满足 $n\equiv j\ (\mathrm{mod}\ 4k)$ 的自然数 $n$ 的集合。我们断言
$$S_{\ell}(n)\gg1\quad\text{关于 } n\in\mathcal{N}\text{ 一致}.\tag{9.5}$$
当 $k$ 不是 $2$ 的幂时，这就是 [35, Theorem 4.6]，因为 $\ell\geqslant\tfrac32k$。当 $k$ 是 $2$ 的幂时，它由奇异级数的经典理论 [35, Lemma 2.13 and Theorem 4.5] 推出，如同 [9, Lemma 3.2] 的证明中那样；我们回顾其所依据的事实。由于 $\ell\geqslant2k+1$ 且 $S(q,a)\ll q^{1-1/k}$，奇异级数是局部密度的一个绝对收敛乘积 $\prod_p\chi_p(n)$，且 $\chi_p(n)=1+O(p^{-1-1/k})$ 关于 $n$ 一致；因此若 $p_1$ 相对于 $k$ 足够大，则对每个 $n$，$p>p_1$ 上的乘积至少为 $\tfrac12$。对每个素数 $p$，密度 $\chi_p(n)$ 有一个只依赖于 $p$、$k$ 与 $\ell$ 的正下界，只要同余式
$$x_1^k+\cdots+x_\ell^k\equiv n$$
有解：当 $p=2$ 时在模 $4k$ 下（要求 $p\nmid x_1$），当 $p$ 为奇数时在模 $p$ 下（要求 $p\nmid x_1$）：模 $4k$ 是 [35, Lemma 2.13] 在 $k$ 为 $2$ 的幂时对 $p=2$ 所规定的模，而对奇 $p$ 有 $p\nmid k$，因此模 $p$ 的、满足 $p\nmid x_1$ 的解是非奇异的。对满足 $n\equiv j\ (\mathrm{mod}\ 4k)$、$1\leqslant j\leqslant\ell$ 的 $n$，模 $4k$ 的一个 $x_1$ 为奇数的解由 $x_1=\cdots=x_j=1$、$x_{j+1}=\cdots=x_\ell=0$ 给出。对奇 $p$，令 $g:=(k,p-1)$。模 $p$ 有 $(p-1)/g$ 个非零的 $k$ 次幂剩余，故由 Cauchy–Davenport 定理，模 $p$ 的每个剩余类都是 $g$ 个 $k$ 次幂之和；由于 $\ell-1\geqslant k\geqslant g$，我们可以取 $x_1=1$ 并以其余变量表示 $n-1$。（当 $\ell\geqslant4k$ 时，可再次引用 [35, Theorem 4.6]。）

设 $N$ 很大。对 $\tfrac12N<n\leqslant N$ 有 $n^{\ell/k-1}\geqslant(\tfrac12N)^{\ell/k-1}$。由命题 9.5 与 (9.5)，所有满足 $\tfrac12N<n\leqslant N$ 的 $n\in\mathcal{N}$ 中，至多有 $O(N^{1-\nu_0/(3k)})$ 个例外满足 $r_{\ell}(n)>0$，从而是 $\ell$ 个自然数的 $k$ 次幂之和。我们对所有使 $2^{-i}N\geqslant N^{1/2}$ 的整数 $i\geqslant0$，以 $2^{-i}N$ 代替 $N$ 应用这一结论，并断定：$\mathcal{N}$ 中不能表为 $\ell$ 个自然数的 $k$ 次幂之和的 $n\leqslant N$ 的个数为 $O(N^{1-\delta})$，其中 $\delta:=\nu_0/(3k)$，即定理中的数 $\delta$。这证明了 (i) 与 (ii) 的第一个断言。(i) 中关于 $G^+(k)$ 的界，在取 $\ell$ 为超过 $\tfrac12Y$ 的最小整数时得到。对 (ii) 的最后一个断言，我们以 $\max\{\ell,4k\}$ 代替 $\ell$、并对 $1\leqslant j\leqslant4k$ 范围内所有 $j$ 应用已证明的结论。□

事实上，所计数的表示只用到没有超过 $(2n)^{\eta/k}$ 的素因子的自然数的 $k$ 次幂。

#### 9.4. $f$ 的中值（The mean value of $f$）

定理 2.5 包含在已证明的结论中，我们现来说明。

**定理 2.5 的证明.** 设 $s_1$ 如定理中。在定理 2.3 的证明中，$s$ 是超过 $Y$ 的整数，但那里所述的参数选取并不依赖于 $s$ 是整数。因此可以按该证明选取参数，以 $s_1$ 代替 $s$，于是 (9.1) 在 $s=s_1$ 时成立。设 $\nu_0$ 如该证明中，并置 $\nu_1:=\tfrac12\nu_0$。回顾 $s_1>4.19k$，故 $1.5<\varrho^{\dagger}<(s_1-2\lfloor k/2\rfloor-4)/(2k)$；下面只用到 $0<\varrho^{\dagger}<(s_1-2\lfloor k/2\rfloor-4)/(2k)$。我们取 $\eta_1>0$ 小到使：对 $0<\eta\leqslant\eta_1$，命题 9.2 在 $s=s_1$ 时成立、(B3) 在 $u=s_1$、$\varrho=\varrho^{\dagger}$ 时成立，且 (V) 成立。设 $0<\eta\leqslant\eta_1$，并设 $P$ 很大。由于 $|f|\leqslant P$，只需对 $s=s_1$ 证明 (ii) 以及 (i) 中的上界；(i) 中的下界将在下面作为对每个 $s>0$ 的结论证明。

(ii) 对 $Q\geqslant P^{k/2}$，由 (A1) 该积分为零。设 $P^{1/2}\leqslant Q\leqslant P^{k/2}$。则 $\mathfrak m(Q)\subseteq\mathfrak m(P^{1/2})$，而由命题 9.2 该积分 $\ll P^{s_1-k}P^{-\nu_0/2}=P^{s_1-k-\nu_1}$。最后设 $1\leqslant Q<P^{1/2}$。则
$$\mathfrak m(Q)\subseteq\mathfrak m(P^{1/2})\cup\big(\mathfrak M(P^{1/2};P)\setminus\mathfrak M(Q;P)\big),$$
而 (B3) 把第二个集合上的积分界定为 $P^{s_1-k}Q^{-\varrho^{\dagger}}$。

(i) 由 (ii)（取 $Q=1$），$\mathfrak m(1)$ 上的积分 $\ll P^{s_1-k}$；而由 (A1)，$\mathfrak M(1;P)$ 的测度至多为 $2P^{-k}$，同时 $|f|\leqslant P$。这给出上界。对下界，我们对 $q=1$、$a=0$、$\alpha=0$ 应用 (V)；它给出
$$\#\mathcal{A}(P,R)=f(0)=c(\eta)v(0)+O\big(PL_*^{-1/4}\big),$$
其中 $v(0)\geqslant(\lfloor P^k\rfloor+1)^{1/k}-1\geqslant P-1$。故 $f(0)\gg P$。由于对 $n\leqslant P$ 有 $|e(\alpha n^k)-1|\leqslant2\pi|\alpha|P^k$，所以当 $|\alpha|\leqslant(4\pi P^k)^{-1}$ 时 $|f(\alpha)|\geqslant\tfrac12f(0)$。因此，对每个 $s>0$，$|f|^s$ 在 $\mathbb{T}$ 上的积分至少为 $(\tfrac12f(0))^s(2\pi P^k)^{-1}\gg P^{s-k}$。□