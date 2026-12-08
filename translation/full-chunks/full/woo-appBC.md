### 附录 B　容许指数表

在本附录中，我们列出三个关于 $v$ 的函数，它们描述 $vk$ 阶光滑 Weyl 和的矩的容许指数，并解释表中各项的含义。第一个是 (7.1) 中的经典指数。第二个是当 $k\to\infty$ 时，推论 8.5 借助 §8 的势函数所给出的指数的极限，并且它对每个 $k$ 都是这些指数的一个下界（引理 B.2）。第三个是附录 A 的精细构造所对应的函数。其数值列于表 12 与表 13，并绘于图 1。

#### B.1　表中的数值（The tabulated numbers）

容许指数按 §9.1 的意义理解，并用 $k$ 归一化：对 $v\geqslant0$，若 $kd$ 是 $vk$ 阶矩的容许指数，即
$$\int_{\mathbb{T}}|f(\alpha;P,R')|^{vk}\,\mathrm{d}\alpha\ll P^{(v-1+d)k+\varepsilon'}\qquad(1\leqslant R'\leqslant P^{\eta'})$$
对每个 $\varepsilon'>0$ 成立，其中 $\eta'$ 如 §9.1，则称 $d$ 为 $v$ 的一个归一化指数。于是 $d$ 以 $k$ 为单位，度量该矩可以超过 $P^{vk-k}$ 的量，而 $P^{vk-k}$ 是原点附近优弧的贡献。

**经典指数。** 对每个 $k$ 与每个 $v\geqslant0$，§7 中的数 $d(vk)$ 都是 $v$ 的归一化指数（由 (7.1)）。它是方程 $d+\log d=1-v$ 在 $d\in(0,1]$ 中的解，因此不依赖于 $k$。由 $d=e^{1-v-d}$，对 $v>1$ 有 $e^{1-v}(1-e^{1-v})<d(vk)<e^{1-v}$；故 $d(vk)$ 按指数衰减，但对每个 $v$ 都是正的。

**推论 8.5 的指数。** 固定 $k,\Theta,\delta_0$ 与 $\varepsilon_2$，并令 $G$ 为 §8 的势函数。对 $v>0$，推论 8.5 的假设 (8.10) 在 $r=vk$ 与 $\Delta=k\sup_{0<z\leqslant1}z(G(z)-v)$ 下成立，且引理 9.1 的证明表明这个数 $\Delta$ 是 $vk$ 阶矩的一个容许指数，并且确实是权一致的。因此 $\sup_{0<z\leqslant1}z(G(z)-v)$ 是 $v$ 的一个归一化指数。由下文引理 B.2，它从不小于 §11.2 中的数 $d_\infty(v)$，并且当 $k\to\infty$ 且 $\Theta,\delta_0,\varepsilon_2$ 取合适值时一致地趋于 $d_\infty(v)$（关于 $v\geqslant0$）；回忆
$$d_\infty(v)=\sup_{0<z\leqslant1}z\big(G_\infty(z)-v\big),\qquad
G_\infty(z)=\begin{cases}1/z,&\frac12\leqslant z\leqslant1,\\ \Psi(z),&\frac1{10}\leqslant z\leqslant\frac12,\\ C_0-2I(2z),&0<z\leqslant\frac1{10}.\end{cases}$$

对附录 A 的精细构造，我们列表
$$d_\infty^\star(v):=\sup_{0<z\leqslant1}z\big(G_\infty^\star(z)-v\big),$$
其中
$$G_\infty^\star(z)=\begin{cases}1/z,&\frac12\leqslant z\leqslant1,\\ \Psi(z),&\frac{41}{382}\leqslant z\leqslant\frac12,\\ C_0^\star-2I^\star(2z),&0<z\leqslant\frac{41}{382},\end{cases}\qquad
I^\star(t):=\int_0^t\frac{\mathrm{d}s}{s\theta^\star(s)}\quad(0<t\leqslant\tfrac12),$$
而 $\theta^\star(s)$ 是满足 $\varsigma^\star(U)\geqslant s$ 的最大 $U$。于是 $G_\infty^\star$ 的构成与 $G_\infty$ 相同，只是以 $C_0^\star$ 与 $I^\star$ 代替 $C_0$ 与 $I$，但把区制切换点改在 $\frac{41}{382}$，这对 $\theta^\star$ 是最优的（见引理 A.26 之后的注记）。函数 $\theta^\star$ 在引理 A.26 之后对 $s\leqslant\frac{41}{191}$ 有显式给出；对 $\frac{41}{191}\leqslant s\leqslant\frac9{20}$，它是 $\varsigma^\star(U)=s$ 的解 $U\in[\frac{11}{10},\frac{341}{191}]$，其中 $\varsigma^\star$ 由表 6 中 B-主导字的线给出；而对 $\frac9{20}\leqslant s\leqslant\frac12$，$\theta^\star(s)=2-2s$。因此 $I^\star(\frac{41}{191})=\Lambda^\star$，且 $G_\infty^\star$ 连续。函数 $d_\infty^\star$ 正是把 §2.2 的启发式中的 $\varsigma$ 换成 $\varsigma^\star$ 时所得，它也是 $d_\infty$ 对 §A.5 的势函数的类似物（比较 §A.8 末尾）。我们不证明它是该势函数所给指数的极限：那将需要定义 A.25 中的函数 $\theta_k$ 收敛到 $\theta^\star$，而我们没有建立这一点。下面的引理汇总这三个函数之间的关系。

**引理 B.1（Lemma B.1）.** 令 $v_c=1+\log 9-\frac19=3.0861\ldots$ 如命题 11.6，并令 $v_c^\star:=1+\log\frac{341}{41}-\frac{41}{341}=2.9980\ldots$。
(i) 对所有 $v\geqslant0$ 有 $\max\{0,1-\frac v2\}\leqslant d_\infty^\star(v)\leqslant d_\infty(v)\leqslant d(vk)$。
(ii) 当 $0\leqslant v\leqslant v_c$ 时 $d_\infty(v)=d(vk)$；当 $0\leqslant v\leqslant v_c^\star$ 时 $d_\infty^\star(v)=d(vk)$。
(iii) 当 $v>v_c$ 时 $d_\infty(v)<d(vk)$；当 $v_c^\star<v<C_0$ 时 $d_\infty^\star(v)<d_\infty(v)$。
(iv) 当 $v<C_0$ 时 $d_\infty(v)>0$，当 $v\geqslant C_0$ 时 $d_\infty(v)=0$；当 $v<C_0^\star$ 时 $d_\infty^\star(v)>0$，当 $v\geqslant C_0^\star$ 时 $d_\infty^\star(v)=0$。

**证明。** 对 $v\geqslant0$ 与 $0<z\leqslant1$，置 $h(z):=z(G_\infty(z)-v)$ 与 $h^\star(z):=z(G_\infty^\star(z)-v)$。由于 $\varsigma\leqslant\varsigma^\star$（引理 A.26），有 $\theta\leqslant\theta^\star$。此外，对 $u<\frac{41}{382}$，由引理 A.26 之后的注记有 $2/\theta^\star(2u)<1/(1-u)$。因此对 $\frac1{10}\leqslant z<\frac{41}{382}$ 有
$$G_\infty^\star(z)=\Psi\Big(\frac{41}{382}\Big)+2\int_z^{41/382}\frac{\mathrm{d}u}{u\theta^\star(2u)}<\Psi\Big(\frac{41}{382}\Big)+\int_z^{41/382}\frac{\mathrm{d}u}{u(1-u)}=\Psi(z)=G_\infty(z),$$
而对 $0<z<\frac1{10}$ 有
$$G_\infty^\star(z)=G_\infty^\star\Big(\frac1{10}\Big)+2\int_z^{1/10}\frac{\mathrm{d}u}{u\theta^\star(2u)}<\Psi\Big(\frac1{10}\Big)+2\int_z^{1/10}\frac{\mathrm{d}u}{u\theta^*(2u)}=G_\infty(z).$$
所以 $G_\infty^\star<G_\infty$ 于 $(0,\frac{41}{382})$，而两函数在 $[\frac{41}{382},1]$ 上相等。因此 $d_\infty^\star\leqslant d_\infty$，而由命题 11.6(i) 有 $d_\infty\leqslant d(vk)$。又 $d_\infty(v)\geqslant h^\star(\frac12)=1-\frac v2$，且因 $h^\star(z)\to0$（$z\to0$）而有 $d_\infty^\star(v)\geqslant0$。这证明了 (i)。

(ii) 的第一个断言是命题 11.6(i) 的一部分。令 $z:=d(vk)/(1+d(vk))$。这个数随 $v$ 增大而减小，且当 $v=v_c^\star$ 时 $z=\frac{41}{382}$，因为当 $\delta=\frac{41}{341}$ 时 $\delta+\log\delta=1-v_c^\star$。于是当 $0\leqslant v\leqslant v_c^\star$ 时，$z$ 落在 $[\frac{41}{382},\frac12]$ 内，而在那里 $G_\infty^\star=\Psi$，命题 11.6(i) 的证明表明 $h^\star(z)=d(vk)$。结合 (i) 即得 (ii)。

(iii) 的第一个断言是命题 11.6(i) 的一部分。设 $v_c^\star<v<C_0$，于是由 (iv) 有 $d_\infty(v)>0$。如同命题 11.6(i) 的证明，函数 $h^\star$ 是凹的，当 $z<\frac{41}{382}$ 时其右导数为 $G_\infty^\star(z)-2/\theta^\star(2z+)-v$。由于 $\theta^\star$ 在 $\frac{41}{191}$ 处连续，且 $\theta^\star(\frac{41}{191})=\frac{341}{191}$，函数 $h^\star$ 在 $\frac{41}{382}$ 处可微，其导数为 $\Psi(\frac{41}{382})-\frac{382}{341}-v=v_c^\star-v<0$。因此存在 $z_1<\frac{41}{382}$，使 $h^\star$ 在 $[z_1,1]$ 上递减，且由 (i) 的证明有 $h^\star\leqslant h^\star(z_1)<h(z_1)\leqslant d_\infty(v)$。在 $(0,z_1]$ 上有 $h^\star<h\leqslant d_\infty(v)$，且 $h^\star(z)\to0$（$z\to0$）。由于 $h$ 与 $h^\star$ 连续，$h^\star$ 在 $(0,1]$ 上的上确界因此小于 $d_\infty(v)$。这证明了 (iii) 的第二个断言。

(iv) 中关于 $d_\infty$ 的断言是命题 11.6(i) 的一部分。由于 $I^\star$ 为正，在 $(0,\frac{41}{382}]$ 上有 $G_\infty^\star<C_0^\star$，在 $[\frac{41}{382},1]$ 上有 $G_\infty^\star\leqslant\Psi(\frac{41}{382})<C_0^\star$；故当 $v\geqslant C_0^\star$ 时 $h^\star\leqslant0$。当 $v<C_0^\star$ 时，对小的 $z$ 有 $h^\star(z)>0$，因为 $G_\infty^\star(z)\to C_0^\star$（$z\to0$）。$\square$

下一个引理为第二列的说明提供依据。

**引理 B.2（Lemma B.2）.** 设 $k\geqslant37$，$\Theta$ 为容许数，$\delta_0$ 与 $\varepsilon_2$ 如 (3.1)。令 $G$ 为 §8.1 的势函数，并对 $v\geqslant0$ 置 $d(v):=\sup_{0<z\leqslant1}z(G(z)-v)$。
(i) 在 $(0,1]$ 上有 $G\geqslant G_\infty$，故对所有 $v\geqslant0$ 有 $d(v)\geqslant d_\infty(v)$。
(ii) 令 $k\to\infty$，并令 $\Theta,\delta_0,\varepsilon_2$ 随 $k$ 变化，使得 $\Theta\to\infty$、$\Theta/\sqrt{k}\to0$、$\delta_0\to0$ 且 $\varepsilon_2\to0$。则 $\sup_{0<z\leqslant1}z|G(z)-G_\infty(z)|\to0$，从而 $d(v)\to d_\infty(v)$ 关于 $v\geqslant0$ 一致。

**证明。** (i) 两函数在 $z\geqslant\frac12$ 时都等于 $1/z$，在 $[\frac1{10},\frac12]$ 上都等于 $\Psi$；回忆由 (8.3) 有 $z_c<\frac1{10}$。对 $z_c\leqslant z<\frac1{10}$ 有 $G(z)=\Psi(z)$，而
$$G_\infty(z)=\Psi\Big(\frac1{10}\Big)+2\int_z^{1/10}\frac{\mathrm{d}u}{u\theta^*(2u)}\leqslant\Psi\Big(\frac1{10}\Big)+\int_z^{1/10}\frac{\mathrm{d}u}{u(1-u)}=\Psi(z),$$
因为对 $u<\frac1{10}$ 有 $2/\theta^*(2u)<1/(1-u)$（§2.2）。令 $0<u\leqslant z_c$。则数 $\theta(u)$ 满足 $\sigma(\theta(u))\geqslant2M(\theta(u))\geqslant2u$，故 $\theta(u)\leqslant\theta^*(2u)$。因此对 $0<z<z_c$ 有
$$G(z)\geqslant G(z_c)+2\int_z^{z_c}\frac{\mathrm{d}u}{u\theta^*(2u)}\geqslant G_\infty(z_c)+2\int_z^{z_c}\frac{\mathrm{d}u}{u\theta^*(2u)}=G_\infty(z).$$
这证明了 (i)。

(ii) 置 $\epsilon_k:=\delta_0+\eta_k(\Theta)$。则 $\epsilon_k\to0$，且对 $1\leqslant\theta\leqslant\Theta$ 有 $M(\theta)\geqslant\frac12(1-\epsilon_k)\sigma(\theta)$。于是对 $0<u\leqslant z_c$，数 $\theta':=\min\{\Theta,\theta^*(2u/(1-\epsilon_k))\}$ 满足 $M(\theta')\geqslant u$，从而 $\theta'\leqslant\theta(u)\leqslant\theta^*(2u)$。由于 $\theta^*$ 单调，它在一个可数集之外连续，且对几乎所有 $u\in(0,\frac1{10})$ 有 $\theta(u)\to\theta^*(2u)$。此外 $h_c\to0$，故 $z_c\to\frac1{10}$。令 $0<z_0<\frac1{10}$；对大的 $k$ 有 $z_0<z_c$。对 $z_c\leqslant z\leqslant1$，部分 (i) 与上面的显示式给出 $0\leqslant G(z)-G_\infty(z)\leqslant\Psi(z_c)-G_\infty(z_c)$，而右端趋于 0。对 $z_0\leqslant z<z_c$ 有
$$0\leqslant G(z)-G_\infty(z)\leqslant\Psi(z_c)-G_\infty(z_c)+\int_{z_0}^{z_c}\Big(\frac{2(1+\varepsilon_2)}{\theta(u)}-\frac{2}{\theta^*(2u)}\Big)\frac{\mathrm{d}u}{u}.$$
被积函数非负，由 (8.2) 至多为 $2(1+\varepsilon_2)/\theta_0<1.13$，且对几乎所有 $u$ 趋于 0；故由控制收敛定理，该积分趋于 0。于是 $\sup_{z_0\leqslant z\leqslant1}|G(z)-G_\infty(z)|\to0$。最后，对 $0<z<z_0$，由 (8.2) 有 $G(z)\leqslant G(z_0)+1.13\log(z_0/z)$，且 $0\leqslant G_\infty\leqslant G$；因此
$$z|G(z)-G_\infty(z)|\leqslant zG(z)\leqslant z_0G(z_0)+\frac{1.13z_0}{e}.$$
由于 $G(z_0)\to G_\infty(z_0)<C_0$，对每个 $z_0\in(0,\frac1{10})$，$\sup_{0<z\leqslant1}z|G(z)-G_\infty(z)|$ 的上极限至多为 $(C_0+0.42)z_0$。这证明了 (ii) 的第一个断言；第二个断言随之成立，因为对每个 $v\geqslant0$ 有 $|d(v)-d_\infty(v)|\leqslant\sup_{0<z\leqslant1}z|G(z)-G_\infty(z)|$。$\square$

#### B.2　各项的含义（What the entries mean）

**(a) 读表。** 对每个 $v$，表中给出 $d(vk)$、$d_\infty(v)$ 与 $d_\infty^\star(v)$ 的上界，它们是在第六位小数处向上舍入得到的。条目 $0$ 是精确的：它恰好出现在 $v\geqslant C_0$ 与 $v\geqslant C_0^\star$ 时（分别地）（引理 B.1(iv)）。像 $0.000001$ 这样的条目表示指数为正但至多为 $10^{-6}$。第一列的条目对每个 $k$ 都是归一化指数。第二列的条目是引理 B.2 意义下的极限：若 $d$ 是这样一个条目且 $\varepsilon>0$，则对所有充分大的 $k$，$k(d+\varepsilon)$ 都是 $vk$ 阶矩的容许指数。它们同时也是一个下界：没有任何 $k$ 能使推论 8.5 借助 §8 的势函数给出小于 $d_\infty(v)$ 的归一化指数（引理 B.2(i)）。在条目很小的地方，即在其消失点附近，收敛很慢：那里有限 $k$、最大步长 $\Theta$ 与模的舍入的影响都是 $k^{-1/2}$ 阶（§2.2），并且它们决定定理中 $k^{1/2}$ 阶的项（条目 (f)）。第三列是第二列对于附录 A 的类似物，已在 §B.1 中描述。粗略地说，条目 $d$ 表示 $vk$ 阶矩超过 $P^{vk-k}$ 至多一个因子 $P^{dk}$，在后两列中至多差一个因子 $P^{o(k)}$。

**(b) 下界。** 没有归一化指数小于 $\max\{0,1-\frac v2\}$，至少在 $vk\geqslant2$ 时如此。确实，$\#\mathcal{A}(P,R)\gg P$，故 Hölder 不等式给出
$$\int_{\mathbb{T}}|f|^s\,\mathrm{d}\alpha\geqslant\Big(\int_{\mathbb{T}}|f|^2\,\mathrm{d}\alpha\Big)^{s/2}\gg P^{s/2}\qquad(s\geqslant2),$$
而原点附近的优弧给出 $\int_{\mathbb{T}}|f|^s\,\mathrm{d}\alpha\gg P^{s-k}$，如同定理 2.5(i) 的证明。人们预期 $\max\{0,1-\frac v2\}$ 对每个 $v$ 都是归一化指数。表中所有条目至少是这个数，且等号只在 $v=0$ 与条目 $0$ 处成立；对 $v\geqslant2$，这些条目度量的是与这一预期之间的距离。

**(c) $v\leqslant v_c$ 的阶 $vk$。** 这里前两列一致，第三列在 $v\leqslant v_c^\star=2.9980\ldots$ 时与它们一致（引理 B.1(ii)）；在表 13 中 $v=3$ 的三个条目一致（未舍入值相差 $4.5\cdot10^{-8}$），而从 $v=3.05$ 起第三列更小。其原因可从推论 8.5 的证明方式看出。由命题 8.3，使 $|F_a|\geqslant X^{1-z}$ 的集合测度至多为 $X^{kzG(z)-k+o(1)}$。因此它对 $vk$ 阶矩的贡献至多为 $X^{vk-k+kz(G(z)-v)+o(1)}$，而归一化指数是数 $z(G(z)-v)$ 的最大值；达到该最大值的点 $z_v$ 表明哪些 $|f|$ 的值主导该矩。对 $v\leqslant v_c$ 有 $z_v=d(vk)/(1+d(vk))\geqslant\frac1{10}$，而对 $z\geqslant\frac1{10}$，势函数就是引理 7.1 的先验界 $\Psi$，它由 (7.1) 经 Chebyshev 不等式得到。§6 的纤维步骤在这些水平上不节省，因为对 $z\geqslant\frac1{10}$ 有 $2/\theta^*(2z)\geqslant1/(1-z)$（§2.2）。对 $\theta^\star$，这个不等式只在 $z\geqslant\frac{41}{382}$ 时成立（见引理 A.26 之后的注记），而 $G_\infty^\star$ 只在那里使用先验界；附录 A 的势函数在 §A.5 的种子 $z_k$ 处改变区制，而当 $k\geqslant5000$ 时该种子为 $\frac{41}{382}$。所以本文的方法不改进阶至多 $v_ck=3.0861\ldots k$ 的矩，而附录 A 的精细构造不改进阶至多 $v_c^\star k=2.9980\ldots k$ 的矩。特别地，两者都不改进指数 $\tau_k$ 所依赖的约 $2k$ 阶的矩（下文条目 (h)）。

**(d) $v_c^\star<v<C_0^\star$ 的阶 $vk$。** 这里 $|f|$ 的主导值满足：对 $G_\infty^\star$ 有 $z_v<\frac{41}{382}$，而对 $G_\infty$ 当 $v>v_c$ 时有 $z_v<\frac1{10}$；纤维步骤起作用，且各列从左到右递减（引理 B.1(iii)）。函数 $zG_\infty^\star(z)$ 在 $\frac{41}{382}$ 处连续可微，因为 $\theta^\star(\frac{41}{191})=2(1-\frac{41}{382})$，故当 $v$ 越过 $v_c^\star$ 增大时 $z_v$ 连续地移到 $\frac{41}{382}$ 以下。对 $v=4,5,6,6.2$，比值 $d_\infty^\star(v)/d(vk)$ 分别为 $0.87,0.41,0.0072,0.000006$，且主导水平移向最大值：对 $G_\infty^\star$，点 $z_v$ 分别约为 $0.053,0.018,0.00065,0.000005$，而对 $G_\infty$ 约为 $0.053,0.018,0.0013,0.00017$。在这些条目消失的点附近它们非常小。确实，由引理 10.2(i)，当 $s\to0$ 时 $I(s)=(2+o(1))s^{1/2}$，故 $G_\infty(z)=C_0-(4\sqrt2+o(1))z^{1/2}$，而对 $z(G_\infty(z)-v)$ 求最大值给出
$$d_\infty(v)=(1+o(1))\frac{(C_0-v)^3}{216},\qquad z_v=(1+o(1))\frac{(C_0-v)^2}{72}\qquad(v\to C_0^-);$$
对 $d_\infty^\star$，以 $C_0^\star$ 代替 $C_0$ 后同样成立。这就是表 13 在 $6\leqslant v<C_0$ 时的条目如此之小的原因。第三列在整个范围内都小于第二列（在表 13 中从 $v=3.05$ 起）：由于在 $(\frac{10}{11},\infty)$ 上 $\varsigma^\star>\varsigma$，故在 $(0,\frac9{20})$ 上 $\theta^\star>\theta^*$，于是每个水平 $z<\frac1{10}$ 处的步骤都不同；而对 $\frac1{10}\leqslant z<\frac{41}{382}$，采用 $\theta^\star$ 的步骤优于先验界。例如 $d_\infty(6)$ 与 $d_\infty^\star(6)$ 分别约为 $1.4\cdot10^{-4}$ 与 $4.8\cdot10^{-5}$。

**(e) $v\geqslant C_0^\star$ 的阶 $vk$。** 这里第三列为零，而第二列在 $v\geqslant C_0$ 时为零。对有限的 $k$ 有更精确的结论。由定理 A.4，当 $k\geqslant6$ 时对每个 $s\geqslant C_0^\star k-0.54\sqrt{k}$，以及当 $471\leqslant k\leqslant5000$ 时对每个 $s\geqslant C_0^\star k-\sqrt{k}$，$s$ 阶矩的阶为 $P^{s-k}$。所以对这些 $k$，最后两列的所有条目 $0$ 都被达到，且在这个意义下矩甚至对某些 $v<C_0^\star$ 也消失，而那里第三列仍为正；因此对有限 $k$，第三列并不是已知结果的下界。定理 1.4 只对 $v\geqslant C_0+7/\sqrt{k}$，或当 $k\geqslant215$ 时 $v\geqslant C_0+3/\sqrt{k}$，给出同样的结论；在 $v=6.35$，即表 13 第二列的第一个条目 $0$ 处，这要求 $k\geqslant6659$。这些定理是对固定的 $\eta$、取 $R=P^\eta$ 陈述的，这比归一化指数定义所要求的 $1\leqslant R'\leqslant P^{\eta'}$ 的一致略弱。经典指数对每个 $v$ 都为正；在 $v=C_0$ 时第一列给出 $d(C_0k)=0.00490\ldots$，即该矩超过一个因子 $P^{0.0049k}$。

**(f) 对 $G(k)$ 要紧的是什么。** 在 §9 的圆法中，$r$ 阶矩中的一个超出 $P^b$ 由 $t>b/\tau_k=9.027901kb$ 个额外变量补偿（命题 9.2）。当 $b=kd$ 且 $d>0$ 固定时，这大约花费 $9.03dk^2$ 个变量。所以对固定的 $v<C_0$，正的条目对形如 $k$ 的线性界毫无用处，而主常数是条目消失的最小 $v$。用经典指数时，把 $vk$ 与 $9.03k^2d(vk)\approx9.03k^2e^{1-v}$ 平衡：$vk+9.027901k^2e^{1-v}$ 的最小值在 $v=1+\log(9.027901k)$ 处达到，其值为 $k(\log k+2+\log9.027901)=k(\log k+4.20032)$。这就是 [7] 的界 $G(k)\leqslant\lceil k(\log k+4.20032)\rceil$，它来自 [7, (6.11)] 中数 $G_0(k)$ 的上界。用推论 8.5 的指数，从 $C_0$ 起的消失给出 $G(k)\leqslant(C_0+o(1))k$（定理 1.1）；用附录 A 的指数，从 $C_0^\star$ 起的消失给出 $G(k)\leqslant(C_0^\star+o(1))k$（定理 A.1）。

然而，在条目消失的点附近，它们非常小（条目 (d)），所以这种平衡并不平凡。函数 $zG_\infty(z)$ 是凹的，而 $d_\infty(v)=\sup_z\{zG_\infty(z)-vz\}$ 是它的 Legendre 变换；由对偶性有
$$\min_{v\geqslant0}\big\{vk+9.027901k^2d_\infty(v)\big\}=kG_\infty(\tau_k)=C_0k-(1.8827\ldots+o(1))\sqrt{k};$$
最小值在 $v=C_0-(2.82+o(1))/\sqrt{k}$ 处达到，那里条目为正。数值上，该最小值减去 $C_0k$ 对 $k=10^2,10^3,10^4$ 分别为 $-19.28,-59.98,-188.71$；以 $d_\infty^\star$ 与 $C_0^\star$ 代替时分别为 $-19.10,-59.80,-188.53$。这就是 §2.2 与 (9.1) 的机制：$r$ 阶矩带着正指数 $b$ 使用，且 $t>b/\tau_k$。所以所列表的极限确实包含一个 $\sqrt{k}$ 阶的项。对有限的 $k$，最大步长 $\Theta$ 与模的舍入会改变它（§2.2）；定理 1.1 中的项 $1.572\sqrt{k}$ 与定理 A.1 中的 $-0.9856\sqrt{k}$ 就属于这种类型。

**(g) 对小数部分要紧的是什么。** 同样地，设 $\sigma$ 为引理 11.4 中形成的指数，所用的是 $u=vk$ 阶矩，其中 $v\geqslant4$，以及一个权一致的容许指数 $\Delta_u=kd$。则
$$\frac{1}{\sigma k}=v+4.5139505(1+kd).$$
用经典指数时，$v+4.5139505(1+ke^{1-v})$ 的最小值在 $v=1+\log(4.5139505k)$ 处达到，其值为 $\log k+2+\log4.5139505+4.5139505=\log k+8.02112\ldots$；这就是 [11] 的、展示于 §1.1 的指数。用推论 8.5 的指数，可取 $v$ 接近 $C_0$ 且 $kd\to0$，这给出 $1/\sigma=(C_0+4.51395\ldots+o(1))k$ 与定理 1.5；用附录 A 的指数则得到以 $C_0^\star$ 代替 $C_0$ 的结果与定理 A.5。在第二阶处 Legendre 变换再次出现：
$$\min_{v\geqslant4}\big\{v+4.5139505(1+kd_\infty(v))\big\}k=kG_\infty(2\tau_k)+4.5139505=(C_0+4.5139505)k-(2.66+o(1))\sqrt{k};$$
数值上，该最小值减去 $(C_0+4.5139505)k$ 对 $k=10^2,10^3,10^4$ 分别为 $-27.56,-85.09,-267.14$。在定理 2.7 中，选择 $b=4/(9.027901\Theta)$ 意味着 $2s_0$ 阶矩通过在同一个点 $z=2\tau_k$ 处的 $kzG(z)$ 的支撑线被使用，取极限 $\delta_0,\varepsilon_2\to0$（推论 8.5 与 (8.11)）。

**(h) Weyl 型指数。** 剪枝所依赖的指数 $\tau_k$ 使用 $v=2$ 附近的表：在 (B1) 中数 $\tau(k)$ 里属于 $w$ 的项是 $(1-2d)/(kv^2)$，其中 $v=2w/k$，$d$ 是 $v$ 的归一化指数（§11.2）。它关于实 $v$ 的最大值为 $1/(9.026725\ldots k)$，在 $v=1.98464\ldots$ 处达到，而那里三列一致；对 $v\geqslant v_c$，无论 $d\geqslant0$ 如何它都至多 $1/(v_c^2k)<1/(9.52k)$（命题 11.6(ii)）；而对 $v_c^\star\leqslant v\leqslant v_c$，第三列可能与其他列不同，所有条目至少为 $0.109$，故该项小于 $1/(11.4k)$。所以表中的任何改进都不改进 $\tau_k$。

总之，$v\leqslant v_c$ 的条目表明本文的方法对阶至多 $3.0861\ldots k$ 的矩没有给出新东西，$v\leqslant v_c^\star$ 的条目表明附录 A 的精细构造对阶至多 $2.9980\ldots k$ 的矩同样如此；而更大的 $v<C_0^\star$ 的条目表明均值有改进，这不影响本文的主常数，只在第二阶处通过刚好在消失点下方的小条目起作用（条目 (f) 与 (g)）；条目消失的点，即 $C_0$ 或 $C_0^\star$，是定理 1.1、1.4、A.1、A.4 中的主常数，并且加上 $\frac12\cdot9.027901$ 后，也是定理 1.5 与 A.5 中的主常数。

#### B.3　计算（Computation）

函数 $\theta^*$ 与 $\theta^\star$ 是分段线性的（引理 10.1(ii) 与引理 A.26 之后的公式），所以 $I$ 与 $I^\star$ 在每一段上都由引理 10.2(ii) 的公式以闭式给出，该公式对任何分段线性函数代替 $\theta^*$ 都成立。所用的 $2\cdot10^6$ 段以下，引理 10.2(i) 与 (A.1) 的级数被求到该长度的二十倍，并估计了余项。数值 $I(\frac15)=1.058004862\ldots$ 与 $I^\star(\frac{41}{191})=1.050658533\ldots$ 与由 (1.2) 和 (A.1) 算出的 $\Lambda$ 与 $\Lambda^\star$ 相符。对 $v_c<v<C_0$，$h$ 的上确界在某个 $z<\frac1{10}$ 处达到，那里凹函数 $h$ 的右导数变号（引理 B.1 的证明）；对凹函数 $h^\star$ 同样如此，当 $v_c^\star<v<C_0^\star$ 时点 $z<\frac{41}{382}$；这个点用二分法定位，各条目依赖于这一计算。作为检验，每个值都与 $h$（分别地 $h^\star$）在 60000 个 $z$ 值上的最大值比较：它从不更小，且至多超过该最大值 $7\cdot10^{-8}$，因为上确界是在其中两点之间达到的。数 $d(vk)$ 用 40 位算术下的 Newton 法计算。除 $v=0$ 处的精确值 1 之外，没有未舍入值落在舍入边界 $4\cdot10^{-10}$ 的范围内，这远大于计算误差；最近的是 $d(6k)=0.00669300049\ldots$，而在 $d_\infty$ 与 $d_\infty^\star$ 的值中最近的是 $d_\infty(6.3)=1.07\cdot10^{-8}$ 与 $d_\infty^\star(5.45)=0.00195499243\ldots$；对后者用 40 位算术作的独立计算与之相符到十二位数字。



**表 12. §B.1 的函数，$0\leqslant v\leqslant7$：经典归一化指数 $d(vk)$、推论 8.5 借助 §8 的势函数所给指数的极限 $d_\infty(v)$（引理 B.2），以及它对附录 A 的类似物 $d_\infty^\star(v)$。条目在第六位小数处向上舍入，条目 $0$ 是精确的。**

| $v$ | $d(vk)$ | $d_\infty(v)$ | $d_\infty^{\star}(v)$ |
|---|---|---|---|
| 0.0 | 1.000000 | 1.000000 | 1.000000 |
| 0.1 | 0.950631 | 0.950631 | 0.950631 |
| 0.2 | 0.902542 | 0.902542 | 0.902542 |
| 0.3 | 0.855763 | 0.855763 | 0.855763 |
| 0.4 | 0.810323 | 0.810323 | 0.810323 |
| 0.5 | 0.766249 | 0.766249 | 0.766249 |
| 0.6 | 0.723565 | 0.723565 | 0.723565 |
| 0.7 | 0.682295 | 0.682295 | 0.682295 |
| 0.8 | 0.642457 | 0.642457 | 0.642457 |
| 0.9 | 0.604069 | 0.604069 | 0.604069 |
| 1.0 | 0.567144 | 0.567144 | 0.567144 |
| 1.1 | 0.531692 | 0.531692 | 0.531692 |
| 1.2 | 0.497720 | 0.497720 | 0.497720 |
| 1.3 | 0.465228 | 0.465228 | 0.465228 |
| 1.4 | 0.434216 | 0.434216 | 0.434216 |
| 1.5 | 0.404674 | 0.404674 | 0.404674 |
| 1.6 | 0.376593 | 0.376593 | 0.376593 |
| 1.7 | 0.349954 | 0.349954 | 0.349954 |
| 1.8 | 0.324738 | 0.324738 | 0.324738 |
| 1.9 | 0.300918 | 0.300918 | 0.300918 |
| 2.0 | 0.278465 | 0.278465 | 0.278465 |
| 2.1 | 0.257344 | 0.257344 | 0.257344 |
| 2.2 | 0.237517 | 0.237517 | 0.237517 |
| 2.3 | 0.218944 | 0.218944 | 0.218944 |
| 2.4 | 0.201579 | 0.201579 | 0.201579 |
| 2.5 | 0.185375 | 0.185375 | 0.185375 |
| 2.6 | 0.170285 | 0.170285 | 0.170285 |
| 2.7 | 0.156257 | 0.156257 | 0.156257 |
| 2.8 | 0.143240 | 0.143240 | 0.143240 |
| 2.9 | 0.131181 | 0.131181 | 0.131181 |
| 3.0 | 0.120029 | 0.120029 | 0.120029 |
| 3.1 | 0.109731 | 0.109728 | 0.109615 |
| 3.2 | 0.100236 | 0.100075 | 0.099812 |
| 3.3 | 0.091493 | 0.090972 | 0.090614 |
| 3.4 | 0.083455 | 0.082422 | 0.082009 |
| 3.5 | 0.076073 | 0.074427 | 0.073939 |
| 3.6 | 0.069301 | 0.066985 | 0.066390 |
| 3.7 | 0.063097 | 0.060090 | 0.059357 |
| 3.8 | 0.057417 | 0.053726 | 0.052826 |
| 3.9 | 0.052224 | 0.047795 | 0.046785 |
| 4.0 | 0.047479 | 0.042275 | 0.041227 |
| 4.1 | 0.043147 | 0.037174 | 0.036139 |
| 4.2 | 0.039196 | 0.032496 | 0.031508 |
| 4.3 | 0.035594 | 0.028239 | 0.027216 |
| 4.4 | 0.032313 | 0.024398 | 0.023300 |
| 4.5 | 0.029325 | 0.020960 | 0.019828 |
| 4.6 | 0.026607 | 0.017892 | 0.016778 |
| 4.7 | 0.024134 | 0.015136 | 0.014020 |
| 4.8 | 0.021887 | 0.012633 | 0.011492 |
| 4.9 | 0.019845 | 0.010403 | 0.009313 |
| 5.0 | 0.017990 | 0.008497 | 0.007451 |
| 5.1 | 0.016305 | 0.006819 | 0.005799 |
| 5.2 | 0.014776 | 0.005330 | 0.004437 |
| 5.3 | 0.013389 | 0.004098 | 0.003280 |
| 5.4 | 0.012130 | 0.003042 | 0.002346 |
| 5.5 | 0.010988 | 0.002180 | 0.001604 |
| 5.6 | 0.009953 | 0.001495 | 0.001036 |
| 5.7 | 0.009014 | 0.000968 | 0.000617 |
| 5.8 | 0.008163 | 0.000576 | 0.000328 |
| 5.9 | 0.007392 | 0.000306 | 0.000147 |
| 6.0 | 0.006694 | 0.000136 | 0.000048 |
| 6.1 | 0.006060 | 0.000044 | 0.000008 |
| 6.2 | 0.005487 | 0.000007 | 0.000001 |
| 6.3 | 0.004967 | 0.000001 | 0 |
| 6.4 | 0.004497 | 0 | 0 |
| 6.5 | 0.004071 | 0 | 0 |
| 6.6 | 0.003685 | 0 | 0 |
| 6.7 | 0.003335 | 0 | 0 |
| 6.8 | 0.003019 | 0 | 0 |
| 6.9 | 0.002732 | 0 | 0 |
| 7.0 | 0.002473 | 0 | 0 |

**表 13. 同表 12，但 $3\leqslant v\leqslant6.4$，步长 $0.05$。前两列在 $v\leqslant v_c=3.0861\ldots$ 时一致，第三列在 $v\leqslant v_c^\star=2.9980\ldots$ 时与它们一致；当 $v_c^\star<v<C_0$ 时第三列小于第二列，最后两列分别在 $v\geqslant C_0=6.313234\ldots$ 与 $v\geqslant C_0^\star=6.219627\ldots$ 时消失。**

| $v$ | $d(vk)$ | $d_\infty(v)$ | $d_\infty^{\star}(v)$ |
|---|---|---|---|
| 3.00 | 0.120029 | 0.120029 | 0.120029 |
| 3.05 | 0.114776 | 0.114776 | 0.114745 |
| 3.10 | 0.109731 | 0.109728 | 0.109615 |
| 3.15 | 0.104886 | 0.104834 | 0.104637 |
| 3.20 | 0.100236 | 0.100075 | 0.099812 |
| 3.25 | 0.095774 | 0.095454 | 0.095138 |
| 3.30 | 0.091493 | 0.090972 | 0.090614 |
| 3.35 | 0.087389 | 0.086627 | 0.086240 |
| 3.40 | 0.083455 | 0.082422 | 0.082009 |
| 3.45 | 0.079685 | 0.078355 | 0.077909 |
| 3.50 | 0.076073 | 0.074427 | 0.073939 |
| 3.55 | 0.072613 | 0.070637 | 0.070100 |
| 3.60 | 0.069301 | 0.066985 | 0.066390 |
| 3.65 | 0.066131 | 0.063470 | 0.062809 |
| 3.70 | 0.063097 | 0.060090 | 0.059357 |
| 3.75 | 0.060194 | 0.056844 | 0.056030 |
| 3.80 | 0.057417 | 0.053726 | 0.052826 |
| 3.85 | 0.054762 | 0.050709 | 0.049745 |
| 3.90 | 0.052224 | 0.047795 | 0.046785 |
| 3.95 | 0.049798 | 0.044983 | 0.043946 |
| 4.00 | 0.047479 | 0.042275 | 0.041227 |
| 4.05 | 0.045264 | 0.039672 | 0.038625 |
| 4.10 | 0.043147 | 0.037174 | 0.036139 |
| 4.15 | 0.041126 | 0.034782 | 0.033768 |
| 4.20 | 0.039196 | 0.032496 | 0.031508 |
| 4.25 | 0.037353 | 0.030315 | 0.029328 |
| 4.30 | 0.035594 | 0.028239 | 0.027216 |
| 4.35 | 0.033915 | 0.026267 | 0.025201 |
| 4.40 | 0.032313 | 0.024398 | 0.023300 |
| 4.45 | 0.030784 | 0.022629 | 0.021510 |
| 4.50 | 0.029325 | 0.020960 | 0.019828 |
| 4.55 | 0.027934 | 0.019386 | 0.018252 |
| 4.60 | 0.026607 | 0.017892 | 0.016778 |
| 4.65 | 0.025341 | 0.016476 | 0.015372 |
| 4.70 | 0.024134 | 0.015136 | 0.014020 |
| 4.75 | 0.022984 | 0.013869 | 0.012722 |
| 4.80 | 0.021887 | 0.012633 | 0.011492 |
| 4.85 | 0.020841 | 0.011476 | 0.010356 |
| 4.90 | 0.019845 | 0.010403 | 0.009313 |
| 4.95 | 0.018895 | 0.009411 | 0.008356 |
| 5.00 | 0.017990 | 0.008497 | 0.007451 |
| 5.05 | 0.017127 | 0.007652 | 0.006592 |
| 5.10 | 0.016305 | 0.006819 | 0.005799 |
| 5.15 | 0.015522 | 0.006037 | 0.005088 |
| 5.20 | 0.014776 | 0.005330 | 0.004437 |
| 5.25 | 0.014066 | 0.004694 | 0.003828 |
| 5.30 | 0.013389 | 0.004098 | 0.003280 |
| 5.35 | 0.012744 | 0.003537 | 0.002794 |
| 5.40 | 0.012130 | 0.003042 | 0.002346 |
| 5.45 | 0.011545 | 0.002593 | 0.001955 |
| 5.50 | 0.010988 | 0.002180 | 0.001604 |
| 5.55 | 0.010458 | 0.001822 | 0.001301 |
| 5.60 | 0.009953 | 0.001495 | 0.001036 |
| 5.65 | 0.009472 | 0.001213 | 0.000808 |
| 5.70 | 0.009014 | 0.000968 | 0.000617 |
| 5.75 | 0.008578 | 0.000755 | 0.000458 |
| 5.80 | 0.008163 | 0.000576 | 0.000328 |
| 5.85 | 0.007768 | 0.000427 | 0.000226 |
| 5.90 | 0.007392 | 0.000306 | 0.000147 |
| 5.95 | 0.007034 | 0.000209 | 0.000089 |
| 6.00 | 0.006694 | 0.000136 | 0.000048 |
| 6.05 | 0.006369 | 0.000081 | 0.000023 |
| 6.10 | 0.006060 | 0.000044 | 0.000008 |
| 6.15 | 0.005767 | 0.000020 | 0.000002 |
| 6.20 | 0.005487 | 0.000007 | 0.000001 |
| 6.25 | 0.005221 | 0.000002 | 0 |
| 6.30 | 0.004967 | 0.000001 | 0 |
| 6.35 | 0.004726 | 0 | 0 |
| 6.40 | 0.004497 | 0 | 0 |

**图 1. §B.1 的函数以及 §B.2(b) 的下界 $\max\{0,1-\frac v2\}$：(a) 线性尺度，$0\leqslant v\leqslant7$；(b) 对数尺度，$2\leqslant v\leqslant7$，其中 $d_\infty$ 与 $d_\infty^\star$ 的曲线画到值 $10^{-7}$。三条曲线在 $v\leqslant v_c^\star=2.9980\ldots$ 时重合，前两条在 $v\leqslant v_c$ 时重合，且当 $v_c^\star<v<C_0$ 时 $d_\infty^\star<d_\infty$；$d_\infty$ 在 $v\geqslant C_0$ 时消失，$d_\infty^\star$ 在 $v\geqslant C_0^\star$ 时消失。【图略：原图见原文第 173 页】**
### 附录 C　劣弧上的经典 Weyl 和

在定理 A.36 的第二种情形中，变量个数是在高度至少为 $P^{1/2}$ 的弧上决定的，那里 $f$ 的矩由势函数与 Weyl 型界控制（引理 A.34 与命题 A.35）。对经典 Weyl 和，那里有精细得多的估计可用：由 [48, 引理 3.1]——它依赖于 [47, 定理 2.1] 以及 Vinogradov 中值定理 [5] 中的主猜想——经典 Weyl 和在劣弧上的 $k(k+1)$ 阶矩比它在 $\mathbb{T}$ 上的矩小一个因子 $P^{1-\varepsilon}$。在本附录中，我们按 [48, 引理 3.2] 的方式用 Hölder 不等式把这两个估计结合起来，以经典变量代替一部分光滑变量。为此，定理 A.36 证明中的势函数被从序列 $c_0<c_1<\cdots<c_n$ 中解放出来（§C.2），而引理 A.34 与命题 A.35 被推广到阶低于阈值 $kG(z_*)$ 的矩（§§C.3 与 C.4）。所得的估计适用于所有大的自然数，并由 Bessel 不等式适用于几乎所有自然数（§C.6）。我们还记录两张许可指数表，分别对应 $k=7$ 与 $k=13$，它们改进了 [38] 的表（§C.8）。

#### C.1　结果（Results）

**定理 C.1（Theorem C.1）.** 有 $G(8)\leqslant37$，$G(9)\leqslant44$，$G(10)\leqslant50$，$G(13)\leqslant69$。此外 $G^+(7)\leqslant16$，$G^+(9)\leqslant22$，$G^+(10)\leqslant25$，且对 $k=8$，定理 2.4(ii) 的结论在 $\ell=19$ 时成立。

$G(8)$、$G(9)$ 与 $G(10)$ 的界来自下文定理 C.12，而其余断言（$G(13)$ 的界除外）来自定理 C.13，两者都使用 [38] 的表（推论 C.14）。$G(13)$ 的界来自定理 A.36，所用许可指数表对 $3\leqslant s\leqslant29$ 改进了 [38] 的表（命题 C.17）。该表依赖于一个在精确有理算术中进行的认证，其描述见 §C.8；其证书随程序提供，并附有独立的检查器。$G(13)$ 的界依赖于这些证书，而定理 C.1 的其他断言只依赖于 [38] 的表与程序。表 14 把这些界与定理 A.2、A.3 的界，以及 [48, 7] 的界与 Davidson [13, 表 1] 的界作比较。对 $k=7$，定理 C.12 给出 $G(7)\leqslant31$，这正是 [48] 的界；对 $k=11,12,14,15$，以及 $k=13$ 在命题 C.17 之外，经典变量给不出任何东西（注 C.20）。

定理 C.12 把大整数 $N$ 表为 $[1,P]$ 中整数的 $t$ 个 $k$ 次幂与 $\mathcal{A}(P,R)$ 中元素的 $s$ 个 $k$ 次幂之和。在高度至少为 $P^{1/2}$ 的弧上，Hölder 不等式把两类变量分离开来。经典和的 $k(k+1)$ 阶矩在高度大于 $P$ 的弧上节省一个因子 $P^{1-\varepsilon}$。置 $\omega:=t/(k(k+1))$，则 $f$ 的 $v:=s/(1-\omega)$ 阶矩在这些弧上超过 $P^{v-k}$ 至多 $P^{E+\varepsilon}$，其中 $E=\sup_{\lambda\geqslant z_*}\lambda(kG(\lambda)-v)$。所得条件是 $(1-\omega)E<\omega$；对 $t=0$ 它将是定理 A.36 的证明中的条件 $kG(z_*)<s$。

在本附录中始终有 $k\geqslant6$，而 $(\Psi^\circ,\tau^\circ)$ 是 §A.4 的第二对，由一个许可指数表 $\lambda_0,\dots,\lambda_S$ 构成，该表以 $S$ 代替 $S_k$ 满足 (V1)–(V3)，并带有一个如引理 C.16 中的数 $T_k$；引理 C.16 容许 [38] 以外的表，且在所有情形下 $\tau^\circ<\frac1{40}$ 与 $\zeta^\circ=\frac15$。我们固定 $c_0\in(0,\tau^\circ)$ 并置 $\Theta:=\theta_k(2c_0)$。由于 $2c_0<\frac18$，引理 A.27(iii) 给出 $\Theta\geqslant\frac49$，且 $\sigma_k(\Theta)\geqslant2c_0>0$，因为 $\sigma_k$ 是左连续的。于是 §A.4 中关于参数的段落适用于这个 $\Theta$：参数 $\delta_0,\varepsilon_2,\gamma,\varepsilon,\eta$、函数 $M(\cdot)$ 与 $\theta(\cdot)$ 以及数 $u_\Theta$ 都与那里一样。

**表 14. $7\leqslant k\leqslant15$ 时 $G(k)$ 与 $G^+(k)$ 的上界。标 “A” 的列包含定理 A.2 与 A.3 的界（表 9）；“before” 包含 [48, 定理 1.1]（$k\leqslant13$）与 [7, 定理 1.3]（$k=14,15$）的界；“D” 包含 [13, 表 1] 的界；“C” 包含本附录的界。对 $k=8$，$G^+(k)$ 的条目是在定理 2.4(ii) 中可容许的数 $\ell$，或对一组相关剩余类在 [13] 的结果中可容许的数。**

| $k$ | $G(k)$：A | $G(k)$：before | $G(k)$：D | $G(k)$：C | $G^+(k)$：A | $G^+(k)$：D | $G^+(k)$：C |
|---|---|---|---|---|---|---|---|
| 7 | 33 | 31 | – | 31 | 17 | – | 16 |
| 8 | 39 | 39 | 38 | 37 | 20 | 20 | 19 |
| 9 | 45 | 47 | 44 | 44 | 23 | 23 | 22 |
| 10 | 51 | 55 | 51 | 50 | 26 | 26 | 25 |
| 11 | 57 | 63 | 57 | 57 | 29 | 29 | 29 |
| 12 | 63 | 72 | 64 | 63 | 32 | 33 | 32 |
| 13 | 70 | 81 | 70 | 69 | 35 | 36 | 35 |
| 14 | 76 | 89 | 77 | 76 | 38 | 39 | 38 |
| 15 | 82 | 97 | 83 | 82 | 41 | 42 | 41 |

#### C.2　带自由切换点的势函数（Potentials with a free switch point）

如同定理 A.36 的证明，对 $0<v\leqslant\frac15$ 与 $0<z\leqslant\frac15$，置
$$S(v):=\frac{v}{1-\theta(v)/((1+\varepsilon_2)k)},\qquad S(z):=\inf\{S(v):z\leqslant v\leqslant\tfrac15\}.$$
那里给出的 (A.63) 的证明只用到这些定义。因此 (A.63) 对 $0<z<z'\leqslant\frac15$ 成立；特别地，$S$ 在 $(0,\frac15]$ 上非减且连续。

**定义 C.2（Definition C.2）.** 设 $z_0\in[c_0,\frac1{10})$。带切换点 $z_0$ 的势函数是 $(0,\infty)$ 上的函数 $G=G_{z_0}$，定义为：当 $z\geqslant z_0$ 时 $G(z):=\Psi^\circ(z)$，而当 $0<z<z_0$ 时
$$G(z):=\max\Big\{\Psi^\circ(z_0),\ \frac2k+G\big(S(z)\big)\Big\}.\tag{C.1}$$
由 (A.63) 有 $S(z)\geqslant z/(1-\frac1{2k})$，故 (C.1) 依次在区间 $[z_0(1-\frac1{2k})^m,\infty)$（$m=1,2,\ldots$）上定义 $G$。当 $z_0$ 是定理 A.36 的证明中的那个数 $z_0$ 时，函数 $G_{z_0}$ 就是那里构造的势函数。

**引理 C.3（Lemma C.3）.** 设 $z_0\in[c_0,\frac1{10})$，并假设
$$\Psi^\circ(z_0)-\Psi^\circ\big(S(z_0)\big)\geqslant\frac2k.\tag{C.2}$$
则 $G=G_{z_0}$ 在 $(0,\infty)$ 上连续且非增，且置 $L_0:=\Psi^\circ(z_0)-2$，有
$$0\leqslant G(z)-G(z')\leqslant L_0\log\frac{z'}{z}\qquad(0<z<z'\leqslant\tfrac15).\tag{C.3}$$
此外 $\theta(z_0)\geqslant\frac23$，且 $G$ 以 $u:=c_0$ 与此 $z_0$ 满足引理 A.30 的 (G1)–(G3)。于是引理 A.30 适用于 $G$。

**证明。** 由引理 A.27(iii) 有 $\sigma_k(\frac32)\geqslant\frac14$；故对 $0<t\leqslant\frac14$ 有 $\theta_k(t)\geqslant\frac23$。由于 $2z_0/(1-\delta_0)<\frac14$ 且 $\Theta\geqslant\frac49$，由 (A.53) 推出 $\theta(z_0)\geqslant\frac23$。

在 $[z_0,\infty)$ 上，由引理 A.29(i)，函数 $G=\Psi^\circ$ 连续且递减，且 $L_0\geqslant0$，因为 $\Psi^\circ\geqslant2$ 于 $(0,\frac15]$。对 $z_0\leqslant z<z'\leqslant\frac15$ 有
$$\Psi^\circ(z)-\Psi^\circ(z')=\int_z^{z'}g^\circ(v)\,\frac{\mathrm{d}v}{v}\leqslant L_0\log\frac{z'}{z},$$
因为由 (A.55)，对几乎所有 $v\in(z_0,\frac15)$ 有 $g^\circ(v)\leqslant\Psi^\circ(v)-2\leqslant L_0$。其次，函数 $S$ 连续且 $S(z_0)>z_0$，故对所有接近 $z_0$ 的 $z<z_0$ 有 $S(z)>z_0$。对这些 $z$，定义 (C.1) 给出 $G(z)=\max\{\Psi^\circ(z_0),\frac2k+\Psi^\circ(S(z))\}$，而由 (C.2) 它当 $z\to z_0$ 时趋于 $\Psi^\circ(z_0)$。故 $G$ 在 $z_0$ 处连续。

现在设 $z_1\leqslant z_0$，并假设 $G$ 在 $[z_1,\infty)$ 上连续非增，且对 $z_1\leqslant z<z'\leqslant\frac15$ 满足 (C.3)。对 $z_1(1-\frac1{2k})\leqslant z<z_0$，关系 (A.63) 给出 $z_1\leqslant S(z)\leqslant2z<\frac25$。因此 $z\mapsto G(S(z))$ 在此范围上连续非增；且对其中 $z<z'$，由 (A.63) 又有
$$G\big(S(z)\big)-G\big(S(z')\big)\leqslant L_0\log\frac{S(z')}{S(z)}\leqslant L_0\log\frac{z'}{z}.$$
加上 $\frac2k$ 并与常数 $\Psi^\circ(z_0)$ 取最大值后，这些性质仍保持。连同 $z_0$ 处的连续性，并在 $z<z_0<z'$ 时把 (C.3) 对 $z,z_0$ 与 $z_0,z'$ 的界相加，便得到在 $[z_1(1-\frac1{2k}),\infty)$ 上的同样性质。从 $z_1=z_0$ 出发作归纳，便得 $(0,\infty)$ 上的这些性质。

还需验证引理 A.30 的假设。有 $0<c_0\leqslant z_0<\frac1{10}=\frac12\zeta^\circ$ 且 $\theta(z_0)\geqslant\frac23$，而 (G1) 由定义成立。由 (C.3) 与引理 A.29(i)，函数 $G$ 局部 Lipschitz 连续，且 (C.3) 对几乎所有 $z\in(0,z_0)$ 给出 $-zG'(z)\leqslant L_0=\Psi^\circ(z_0)-2\leqslant G(z)-2$，因为 $G\geqslant\Psi^\circ(z_0)$ 于 $(0,z_0)$。这就是 (G2)。若 $0<z<z_0$ 且 $z'\geqslant z/(1-\theta(z)/((1+\varepsilon_2)k))=S(z)$，则 $z'\geqslant S(z)$，且因 $G$ 非增，定义 (C.1) 给出 $G(z')\leqslant G(S(z))\leqslant G(z)-\frac2k$。这就是 (G3)。$\square$

这就是定理 A.36 的证明中以「势函数」与「归纳」为标题的那些段落中的论证，其中 (R3) 与 (A.64) 提供 (C.2)。

**引理 C.4（Lemma C.4）.** 设 $0<z<z_0$。置 $x_0:=z$、$x_{j+1}:=S(x_j)$，并令 $m$ 为使 $x_j\geqslant z_0$ 的最小 $j\geqslant1$；它存在，因为只要 $x_{j-1}<z_0$ 就有 $x_j\geqslant z(1-\frac1{2k})^{-j}$。则
$$G_{z_0}(z)=\frac{2(m-1)}{k}+\max\Big\{\Psi^\circ(z_0),\ \frac2k+\Psi^\circ(x_m)\Big\}.$$

**证明。** 对 $m=1$ 这就是 (C.1)。对 $m\geqslant2$ 有 $x_1<z_0$，故由 (C.1) 有 $G_{z_0}(x_1)\geqslant\Psi^\circ(z_0)$，因此 $G_{z_0}(z)=\frac2k+G_{z_0}(x_1)$。对 $m$ 作归纳即得该公式。$\square$
**推论 C.5（Corollary C.5）.** 设 $s\geqslant4k+1$ 为整数。假设对某对如 (A.52) 中的 $\delta_0,\varepsilon_2$，存在满足 (C.2) 的 $z_0\in[c_0,\frac1{10})$，以及满足 $kG_{z_0}(z_*)<s$ 的 $z_*\in(c_0,\tau^\circ)$。则 $G(k)\leqslant s$。

**证明。** 在定理 A.36 的证明中，势函数只通过引理 A.30（由引理 C.3，它以 $u=c_0$ 适用于 $G_{z_0}$）以及不等式 $kG(z_*)<s$ 进入，后者在那里由 (A.67) 推出。有了这些，该证明中以「圆法」为标题的部分便适用；它只通过不等式 $s\geqslant4k+1$ 使用假设 $Y\geqslant4.19k$，并证明 $G(k)\leqslant s$。$\square$

**注 C.6（Remark C.6）.** 在定理 A.36 的证明中，有 $z_0\in[c_{n-1},c_n)$ 与 $\Psi^\circ(z_0)=\Psi^\circ(c_n)+\frac2k$。那里 (R3) 与 (A.64) 给出 (C.2)，(R1) 中的条件 $c_n<\frac12\zeta^\circ$ 给出 $z_0<\frac1{10}$，而 (A.67) 给出 $kG(c_0)\leqslant Y$。在推论 C.5 中只要求 $z_0<\frac1{10}$，故最后一步可能结束于 $\frac1{10}$ 之后。这把阈值略微降低：对 $k=8$ 与 [38] 的表，取 $z_0=0.0804$ 时有 $kG_{z_0}(c_0)<38.104$，而 $Y^{VW}(8)=38.1574\ldots$（表 9）。对 $7\leqslant k\leqslant15$，表 9 中没有整数因此改变：在 $[0.05,\frac1{10})$ 中相对步长 $0.004$ 的切换点网格上，$k\widehat{G}_0$（见 §C.7）的最小值介于 $Y^{VW}(k)-0.11$ 与 $Y^{VW}(k)-0.05$ 之间；例如 $k=7$ 时它为 $32.016\ldots$，$k=13$ 时为 $69.043\ldots$。

#### C.3　带超出量的截断矩（Truncated moments with an excess）

无论 $s-kG(z_*)$ 的符号如何，只要把节省 $\xi_{z_*}$ 换成一个超出量 $E$，引理 A.34 仍然成立；只损失一个因子 $L$。

**引理 C.7（Lemma C.7）.** 在 §9 的情形中，参数如 §A.4，设 $G$ 是从 $(0,\infty)$ 到 $[0,\infty)$ 的非增函数，满足当 $z\geqslant\frac12$ 时 $G(z)=1/z$，设 $0<u\leqslant\frac12$，并置
$$\Phi(x,\lambda):=k\lambda G\big(\max\{\lambda,\gamma u\}/x\big)\quad(\lambda>0),\qquad \Phi(x,0):=0.$$
假设命题 8.3 的断言对这个函数 $\Phi$ 成立，且对 $\gamma\leqslant x\leqslant1$，函数 $\lambda\mapsto\Phi(x,\lambda)-2k\lambda$ 在 $[0,\frac15x]$ 上非减。设 $s>2k$ 与 $0<z_*\leqslant\frac15$ 为实数，并置
$$E:=\sup_{\lambda\geqslant z_*}\lambda\big(kG(\lambda)-s\big).\tag{C.4}$$
设 $P^\gamma\leqslant Y\leqslant P$ 且 $a\in W(Y)$，设 $V>0$，并置 $w:=\max\{1,VY^{z_*-1}\}$。则对大的 $P$ 有
$$\int_{\mathbb{T}}|F_a(\alpha)|^s\mathbf{1}\big[|F_a(\alpha)|\leqslant V\big]\,\mathrm{d}\alpha\leqslant\Big(sL+1+\frac{s\,w^{s-2k}}{s-2k}\Big)Y^{s-k+E}P^{4k\gamma+2\varepsilon}.$$
数 $E$ 是有限的，因为 $G$ 非增且对 $\lambda\geqslant\frac12$ 有 $\lambda(kG(\lambda)-s)=k-s\lambda$；并且 $E\geqslant k-\frac12s$，取 $\lambda=\frac12$ 即见。当 $s>kG(z_*)$ 时，(C.4) 中每一项至多 $z_*(kG(z_*)-s)$，故 $E=-\xi_{z_*}$，其中 $\xi:=s-kG(z_*)$，而该界就是引理 A.34 的界，以 $sL+1$ 代替 $s w^{s-2k}/\xi$。对满足引理 A.30 假设（$u=c_0$）的每个函数 $G$，关于 $G$ 的假设都成立：这样的函数非增，且在 $[z_0,\infty)$ 上与 $\Psi^\circ$ 一致，又对 $z\geqslant\frac12$ 有 $\Psi^\circ(z)=1/z$，而引理 A.30 的 (i) 与 (iii) 提供另外两个假设。

**证明。** 令 $I$ 为该积分，并写 $Y=P^y$，故 $\gamma\leqslant y\leqslant1$。如引理 A.34 的证明，以 $V=YP^{-\lambda_V}$ 定义 $\lambda_V$，并置 $\lambda_0:=\max\{\lambda_V,0\}$，有
$$I\leqslant sLY^{s-k}P^{4k\gamma+2\varepsilon}\int_{\lambda_0}^{\infty}P^{\Phi(y,\lambda)-s\lambda}\,\mathrm{d}\lambda.$$
置 $\lambda_1:=z_*y$，故 $\lambda_1\leqslant\frac15y$。若 $\lambda\geqslant\frac12y$，则 $\lambda\geqslant\frac12\gamma\geqslant\gamma u$ 且 $\lambda/y\geqslant\frac12$，故 $\Phi(y,\lambda)=ky$；又因 $E\geqslant k-\frac12s$，有
$$\int_{y/2}^{\infty}P^{\Phi(y,\lambda)-s\lambda}\,\mathrm{d}\lambda\leqslant\frac{P^{y(k-s/2)}}{sL}\leqslant\frac{P^{yE}}{sL}.$$
若 $\lambda_1\leqslant\lambda\leqslant\frac12y$，则因 $G$ 非增且 $\max\{\lambda,\gamma u\}\geqslant\lambda$，有 $\Phi(y,\lambda)\leqslant k\lambda G(\lambda/y)$。以 $\lambda':=\lambda/y\geqslant z_*$ 代入得 $\Phi(y,\lambda)-s\lambda\leqslant y\lambda'(kG(\lambda')-s)\leqslant yE$，故该范围上的积分至多 $\frac12yP^{yE}\leqslant P^{yE}$。若 $\lambda_0\leqslant\lambda\leqslant\lambda_1$，单调性假设给出 $\Phi(y,\lambda)\leqslant\Phi(y,\lambda_1)-2k(\lambda_1-\lambda)$，而前一个范围在 $\lambda=\lambda_1$ 处给出 $\Phi(y,\lambda)-s\lambda\leqslant yE+(s-2k)(\lambda_1-\lambda)$。故 $[\lambda_0,\lambda_1]$ 上的积分至多 $P^{yE}P^{(s-2k)(\lambda_1-\lambda_0)}/((s-2k)L)$。最后 $P^{\lambda_1-\lambda_0}\leqslant w$：确实，若 $\lambda_0=\lambda_V$，则 $P^{\lambda_1-\lambda_V}=Y^{z_*}V/Y=VY^{z_*-1}$；若 $\lambda_0=0\geqslant\lambda_V$，则 $P^{\lambda_1}\leqslant P^{\lambda_1-\lambda_V}$。把三个范围相加，得 $[\lambda_0,\infty)$ 上的积分至多 $P^{yE}\big(1+1/(sL)+w^{s-2k}/((s-2k)L)\big)$，而 $P^{yE}=Y^E$。引理得证。$\square$

#### C.4　光滑 Weyl 和的劣弧（The minor arcs for the smooth Weyl sum）

在高度至少为 $P^{1/2}$ 的弧上，$f$ 的 $s$ 阶矩超过 $P^{s-k}$ 至多 $P^{E^++2\kappa}$，无论实数 $s>2k$ 如何。其证明就是命题 A.35 的证明，只是以引理 C.7 代替引理 A.34。我们使用 §A.6 的 (C1)–(C4)，其中容许指数如引理 A.29(iii) 选取，使得 $\tau(k)\geqslant\tau^\circ$。

**命题 C.8（Proposition C.8）.** 设 $G$ 对某个 $z_0$ 满足引理 A.30 的假设（$u=c_0$），并设 $\Phi$ 如该引理。设 $s>2k$ 与 $c_0<z_*<\tau^\circ$ 为实数，$E$ 由 (C.4) 给出，并置 $E^+:=\max\{E,0\}$。设 $\kappa>0$，假设 $(4k+s)\gamma+2\varepsilon\leqslant\frac14\kappa$，并令 $\eta$ 充分小。置 $Q_1:=\frac12P^{k/2}R^{-k}$。则
$$\int_{\mathbb{T}\setminus\mathfrak{M}(Q_1;P)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll P^{s-k+E^++\kappa}\quad\text{与}\quad\int_{\mathcal{N}(Q';P)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll P^{s-k+E^++\kappa}\tag{C.5}$$
对 $P^{1/2}\leqslant Q'\leqslant Q_1$ 成立；从而
$$\int_{\mathfrak{m}(Q)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll P^{s-k+E^++2\kappa}\qquad(P^{1/2}\leqslant Q\leqslant P^{k/2}).$$

当 $s>kG(z_*)$，从而 $E<0$ 时，命题 A.35 的更强界可用；命题 C.8 只在阈值以下才需要。

**证明。** 置 $\varepsilon_3:=\min\{\frac14\kappa,(\tau^\circ-z_*)/(2(k+2))\}$，并令 $\eta$ 小到使 $\eta s\leqslant\frac14\kappa$、$k\eta<\tau^\circ-z_*$，且 (C1)–(C4) 对此 $\varepsilon_3$ 成立。置 $\kappa_1:=\varepsilon_3+\eta s+(4k+s)\gamma+2\varepsilon$，则 $\kappa_1\leqslant\frac34\kappa$。注意 $E\leqslant k$：由引理 A.30(i) 取 $x=1$，函数 $\lambda\mapsto k\lambda G(\lambda)$ 对 $\lambda\geqslant\gamma c_0$ 非减，且对 $\lambda\geqslant\frac12$ 等于 $k$；由于 $z_*>c_0$，(C.4) 中每一项至多 $k$。

**极端弧。** 设 $\alpha\in\mathbb{T}\setminus\mathfrak{M}(Q_1;P)$。如命题 A.35 的证明，(C4) 给出
$$f(\alpha)\ll P^{1-\tau^\circ+(k/2+1)\varepsilon_3+k\eta/2}+P^{1/2+\varepsilon_3}.$$
这里 $(\frac12k+1)\varepsilon_3+\frac12k\eta<\frac34(\tau^\circ-z_*)$ 且 $z_*+\varepsilon_3<\frac12$。故当 $P$ 大时 $|f(\alpha)|\leqslant P^{1-z_*}$，而引理 C.7 取 $Y=P$、$V=P^{1-z_*}$ 与 $\mathcal{A}(P,R)$ 的指示函数（故 $w=1$）给出
$$\int_{\mathbb{T}\setminus\mathfrak{M}(Q_1;P)}|f(\alpha)|^s\,\mathrm{d}\alpha\leqslant\int_{\mathbb{T}}|f(\alpha)|^s\mathbf{1}\big[|f(\alpha)|\leqslant P^{1-z_*}\big]\,\mathrm{d}\alpha\ll LP^{s-k+E+4k\gamma+2\varepsilon}\ll P^{s-k+E^++\kappa}.$$

**中等高度的弧。** 设 $P^{1/2}\leqslant Q'\leqslant Q_1$，并设 $M:=P(2Q')^{-2/k}R^{-1}$；又令 $\pi,m,z$、$Y:=P/(mz)$、$V:=C_4P^{\varepsilon_3}(P/m)^{1-\tau(k)}R^{-1/2}z^{-1}$ 以及函数 $h$ 如命题 A.35 的证明，于是 $V^s(\pi,m,z)\leqslant\int_{\mathbb{T}}h(\beta)\,\mathrm{d}\beta$。先假设 $Y\geqslant P^\gamma$。如那里所示，由于 $\varepsilon_3<(\tau^\circ-z_*)/k$，对大的 $P$ 有 $VY^{z_*-1}R\leqslant z^{1/2}$；而引理 C.7 以 $w\leqslant z^{1/2}$ 给出 $\int_{\mathbb{T}}h\ll Lz^{(s-2k)/2}Y^{s-k+E}P^{4k\gamma+2\varepsilon}$。若 $1\leqslant Y<P^\gamma$，则平凡地 $\int_{\mathbb{T}}h\leqslant Y^s\leqslant Y^{s-k+E^+}P^{k\gamma}$，因为 $0\leqslant E^+\leqslant k$；而若 $Y<1$，则和为空。每种情形下，由于和不为空时 $Y\geqslant1$，且 $E\leqslant E^+$、$s-k\geqslant\frac12s$，有
$$V^s(\pi,m,z)\ll L\Big(\frac{P}{m}\Big)^{s-k+E^+}z^{-s/2-E^+}P^{(4k+s)\gamma+2\varepsilon}.$$
把它代入 (C2)。关于 $z$ 的和 $\sum_zz^{-s/2-E^+}$ 小于 2，因为 $\frac12s>k\geqslant2$；素数 $\pi\leqslant R$ 至多 $R=P^\eta$ 个；且 $B'(M,\pi,R)\subseteq(M,MR]$。因此
$$\sum_{q\leqslant Q'}I_q(M;N)\ll LP^{\varepsilon_3+\eta+(4k+s)\gamma+2\varepsilon}P^{s-k+E^+}\sum_{m>M}m^{-s-E^+}\ll LP^{\varepsilon_3+\eta+(4k+s)\gamma+2\varepsilon}P^{s-k+E^+}M^{1-s-E^+}.$$
现在把 (C1) 对 $q\leqslant Q'$ 求和。由于 $\mathcal{N}(Q';P)\subseteq\bigcup_{q\leqslant Q'}\mathcal{N}_q(Q';P)$ 且 $R^{s-1}=P^{\eta(s-1)}$，有
$$\int_{\mathcal{N}(Q';P)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll LP^{\kappa_1}P^{s-k+E^+}M^{-E^+}+Q'^2M^sP^{\varepsilon_3-k}\ll P^{s-k+E^++\kappa},$$
因为 $M\geqslant1$，且由 $M\leqslant P(2Q')^{-2/k}$ 得 $Q'^2M^s\leqslant P^sQ'^{2-2s/k}\leqslant P^s$（因 $s>k$）。

**结论。** 设 $P^{1/2}\leqslant Q\leqslant P^{k/2}$。若 $Q\geqslant Q_1$，则 $\mathfrak{m}(Q)\subseteq\mathbb{T}\setminus\mathfrak{M}(Q_1;P)$。若 $Q<Q_1$，令 $J_0\geqslant0$ 为使 $2^{-J_0-1}Q_1\leqslant Q$ 的最小整数。则 $\mathfrak{m}(Q)$ 包含于 $\mathbb{T}\setminus\mathfrak{M}(Q_1;P)$ 与集合 $\mathcal{N}(2^{-j}Q_1;P)$（$0\leqslant j\leqslant J_0$）之并，且对这些 $j$ 有 $2^{-j}Q_1>Q\geqslant P^{1/2}$。由于 $J_0\ll L$，界 (C.5) 给出 $\int_{\mathfrak{m}(Q)}|f|^s\,\mathrm{d}\alpha\ll LP^{s-k+E^++\kappa}\ll P^{s-k+E^++2\kappa}$。$\square$

#### C.5　经典 Weyl 和（The classical Weyl sum）

令
$$F(\alpha):=\sum_{1\leqslant x\leqslant P}e(\alpha x^k).$$
由 [48, 引理 3.1]，它的 $k(k+1)$ 阶矩在 $\mathfrak{m}(P)$ 上节省一个因子 $P^{1-\varepsilon}$；而当 $P^{1/2}\leqslant Q\leqslant P$ 时，由优弧上的经典逼近，它在 $\mathcal{N}(Q;P)$ 上节省一个因子 $Q^{k-1}$。

**引理 C.9（Lemma C.9）.** 设 $\mathfrak{m}^*$ 为具有下述性质的 $\alpha\in[0,1)$ 的集合：只要 $a\in\mathbb{Z}$ 与 $q\in\mathbb{N}$ 互素且 $|q\alpha-a|\leqslant(2k)^{-1}P^{1-k}$，就有 $q>P$。则对每个 $\varepsilon'>0$ 有
$$\int_{\mathfrak{m}^*}|F(\alpha)|^{k(k+1)}\,\mathrm{d}\alpha\ll P^{k(k+1)-k-1+\varepsilon'}.$$
此外 $\mathfrak{m}(P)\subseteq\mathfrak{m}^*$，故对 $\mathfrak{m}(P)$ 上的积分也有同样的界。

**证明。** 该界就是 [48, 引理 3.1]。它来自 [47, 定理 2.1]，据此 $|F|^{2u}$ 在 $\mathfrak{m}^*$ 上的积分为 $\ll P^{k(k-1)/2-1}(\log P)^{2u+1}J_{u,k}(P)$，其中 $J_{u,k}(P)$ 表示 Vinogradov 方程组（$k$ 次、$2u$ 个变量取自 $[1,P]$）的解数；再配合 $2u\geqslant k(k+1)$ 时的界 $J_{u,k}(P)\ll P^{2u-k(k+1)/2+\varepsilon'}$，即 [5, 定理 1.1]。若 $\alpha\notin\mathfrak{m}^*$，则存在互素的 $a,q$ 使 $q\leqslant P$ 且 $|q\alpha-a|\leqslant(2k)^{-1}P^{1-k}\leqslant P\cdot P^{-k}$，于是 $\alpha\in\mathfrak{M}_q(P;P)\subseteq\mathfrak{M}(P;P)$。故 $\mathfrak{m}(P)\subseteq\mathfrak{m}^*$。$\square$

**引理 C.10（Lemma C.10）.** 设 $P^{1/2}\leqslant Q\leqslant P$。则对 $\alpha\in\mathcal{N}(Q;P)$ 有 $F(\alpha)\ll PQ^{-1/k}$，且
$$\int_{\mathcal{N}(Q;P)}|F(\alpha)|^{k(k+1)}\,\mathrm{d}\alpha\ll P^{k(k+1)-k}Q^{1-k}.$$

**证明。** 设 $\alpha\in\mathcal{N}(Q;P)$，取互素的 $a,q$ 使 $q\leqslant Q$ 且 $|q\alpha-a|\leqslant QP^{-k}$，并置 $\beta:=\alpha-a/q$。由 §9.1 的 (A3) 有
$$\tfrac12Q<q(1+P^k|\beta|)=q+P^k|q\alpha-a|\leqslant2Q.$$
以 $S(q,a)$ 与 $v(\beta)$ 如 (V)，[35, 定理 4.1、4.2 与引理 2.8] 给出
$$F(\alpha)-q^{-1}S(q,a)v(\beta)\ll q^{1/2+\varepsilon}(1+P^k|\beta|)^{1/2}\ll Q^{1/2+\varepsilon},$$
$$q^{-1}S(q,a)v(\beta)\ll q^{-1/k}\min\{P,|\beta|^{-1/k}\}\ll P\big(q(1+P^k|\beta|)\big)^{-1/k}\ll PQ^{-1/k},$$
且 $Q^{1/2+\varepsilon}\leqslant PQ^{-1/k}$，因为 $Q\leqslant P$ 且 $k\geqslant3$。最后由 (A1) 有 $\mathrm{meas}\,\mathcal{N}(Q;P)\leqslant2Q^2P^{-k}$，积分的界随之得出。$\square$

在这些弧上，引理 C.10 是更强的估计，因为 $Q^{1-k}\leqslant P^{-(k-1)/2}\leqslant P^{-1}$。
#### C.6　组合界（The combined bound）

**命题 C.11（Proposition C.11）.** 设 $t,s$ 为整数，$1\leqslant t<k(k+1)$，$s\geqslant1$。置 $\omega:=t/(k(k+1))$ 与 $v:=s/(1-\omega)$，并假设 $v>2k$。假设对某对如 (A.52) 中的 $\delta_0,\varepsilon_2$，存在满足 (C.2) 的 $z_0\in[c_0,\frac1{10})$ 与 $z_*\in(c_0,\tau^\circ)$，使得以 $G=G_{z_0}$ 有
$$(1-\omega)E<\omega,\qquad E:=\sup_{\lambda\geqslant z_*}\lambda\big(kG(\lambda)-v\big).\tag{C.6}$$
置 $\delta:=\omega-(1-\omega)\max\{E,0\}$。若 $\gamma$ 与 $\varepsilon$ 满足 (A.52) 且 $(4k+v)\gamma+2\varepsilon\leqslant\frac1{32}\delta$，并令 $\eta$ 充分小，则
$$\int_{\mathfrak{m}(P^{1/2})}|F(\alpha)|^t|f(\alpha)|^s\,\mathrm{d}\alpha\ll P^{t+s-k-\delta/2}.$$

**证明。** 由引理 C.3，引理 A.30 以 $u=c_0$ 适用于 $G$。置 $E^+:=\max\{E,0\}$；则由 (C.6) 且因 $\omega>0$ 有 $\delta>0$。置 $\kappa:=\frac18\delta$，使 $(4k+v)\gamma+2\varepsilon\leqslant\frac14\kappa$，并令 $\eta$ 小到使引理 A.30(iii) 与命题 C.8（以 $v$ 代替 $s$，并带此 $\kappa$）成立。

**高度大于 $P$ 的弧。** 由以指数 $1/\omega$ 与 $1/(1-\omega)$ 的 Hölder 不等式，有
$$\int_{\mathfrak{m}(P)}|F^tf^s|\,\mathrm{d}\alpha\leqslant\Big(\int_{\mathfrak{m}(P)}|F|^{k(k+1)}\,\mathrm{d}\alpha\Big)^\omega\Big(\int_{\mathfrak{m}(P)}|f|^v\,\mathrm{d}\alpha\Big)^{1-\omega}.$$
引理 C.9（取 $\varepsilon'=\kappa$）把第一个因子界定为 $P^{\omega(k(k+1)-k-1)+\kappa}$，而命题 C.8（取 $Q=P$）把第二个因子界定为 $P^{(1-\omega)(v-k+E^++2\kappa)}$。由于 $\omega k(k+1)=t$ 且 $(1-\omega)v=s$，有
$$\omega(k(k+1)-k-1)+(1-\omega)(v-k)=t+s-k-\omega,$$
故该积分 $\ll P^{t+s-k-\omega+(1-\omega)E^++3\kappa}=P^{t+s-k-\delta+3\kappa}$。

**高度在 $P^{1/2}$ 与 $P$ 之间的弧。** 令 $J$ 为使 $2^{-J-1}P\leqslant P^{1/2}$ 的最小整数。则 $\mathfrak{M}(P;P)\setminus\mathfrak{M}(P^{1/2};P)$ 包含于集合 $\mathcal{N}(2^{-j}P;P)$（$0\leqslant j\leqslant J$）之并，且对这些 $j$ 有 $P^{1/2}<2^{-j}P\leqslant P$。令 $Q=2^{-j}P$ 为其中一个高度。对大的 $P$ 有 $Q\leqslant P\leqslant Q_1$，而 Hölder 不等式、引理 C.10 与命题 C.8 给出
$$\int_{\mathcal{N}(Q;P)}|F^tf^s|\,\mathrm{d}\alpha\ll P^{\omega(k(k+1)-k)}Q^{(1-k)\omega}P^{(1-\omega)(v-k+E^++\kappa)}=P^{t+s-k+(1-\omega)(E^++\kappa)}Q^{-(k-1)\omega}.$$
由于 $Q>P^{1/2}$ 且 $\frac12(k-1)\geqslant1$，它至多 $P^{t+s-k-\delta+\kappa}$。因 $J\ll L$，$\mathfrak{M}(P;P)\setminus\mathfrak{M}(P^{1/2};P)$ 上的积分 $\ll P^{t+s-k-\delta+2\kappa}$。

由于 $\mathfrak{m}(P^{1/2})$ 是 $\mathfrak{m}(P)$ 与 $\mathfrak{M}(P;P)\setminus\mathfrak{M}(P^{1/2};P)$ 之并，且 $3\kappa<\frac12\delta$，命题得证。$\square$

**定理 C.12（Theorem C.12）.** 设 $t,s$ 为整数，$1\leqslant t<k(k+1)$，$s>2\lfloor k/2\rfloor+4$，且 $t+s\geqslant4k+1$；并假设命题 C.11 关于 $z_0$ 与 $z_*$ 的假设成立。对大自然数 $N$，令 $P:=N^{1/k}$，并令 $r(N)$ 为方程
$$N=x_1^k+\cdots+x_t^k+y_1^k+\cdots+y_s^k$$
在整数 $x_i\in[1,P]$ 与 $y_j\in\mathcal{A}(P,R)$ 中的解数。则当 $\eta$ 充分小时，
$$r(N)=c(\eta)S_{t+s}(N)\frac{\Gamma(1+\frac1k)^{t+s}}{\Gamma(\frac{t+s}{k})}N^{(t+s)/k-1}+o\big(N^{(t+s)/k-1}\big),$$
且 $S_{t+s}(N)\gg1$。特别地 $G(k)\leqslant t+s$。

对 $t=0$，相应的陈述是推论 C.5。这些证明只通过引理 A.30 使用 $G_{z_0}$，故任何满足该引理假设（$u=c_0$）的函数都可以代替它。

**证明。** 由正交性，$r(N)=\int_{\mathbb{T}}F(\alpha)^tf(\alpha)^se(-N\alpha)\,\mathrm{d}\alpha$。按假设固定 $\delta_0,\varepsilon_2,z_0,z_*$，令 $\delta$ 如命题 C.11，选取那里的 $\gamma$ 与 $\varepsilon$，并置 $\varrho:=\min\{1,(s-2\lfloor k/2\rfloor-4)/(4k)\}$。令 $\eta$ 小到使命题 C.11、(B3)（取 $u=s$ 与此 $\varrho$）以及 (V) 成立。由命题 C.11，$|F^tf^s|$ 在 $\mathfrak{m}(P^{1/2})$ 上的积分 $\ll P^{t+s-k-\delta/2}$。

**$Q_0$ 与 $P^{1/2}$ 之间的高度。** 有 $\mathfrak{m}(Q_0)\setminus\mathfrak{m}(P^{1/2})=\mathfrak{M}(P^{1/2};P)\setminus\mathfrak{M}(Q_0;P)$。由平凡界 $|F|\leqslant P$ 与 (B3)（因 $s>2\lfloor k/2\rfloor+4$ 而适用），$|F^tf^s|$ 在该集合上的积分 $\ll P^{t+s-k}Q_0^{-\varrho}$。

**弧 $\mathcal{K}$。** 设 $\alpha\in\mathcal{K}(q,a)$，$\beta:=\alpha-a/q$，故 $q\leqslant Q_0$ 且 $|\beta|\leqslant Q_0P^{-k}$。由 [35, 定理 4.1] 与 (V) 有
$$F(\alpha)=q^{-1}S(q,a)v(\beta)+O\big(Q_0^{1+\varepsilon}\big),\qquad f(\alpha)=c(\eta)q^{-1}S(q,a)v(\beta)+O\big(PL_*^{-1/4}\big).$$
和 $F$、$f$ 以及这些主项都是 $O(P)$，且 $Q_0^{1+\varepsilon}\leqslant PL_*^{-1/4}$；故
$$F(\alpha)^tf(\alpha)^s=c(\eta)^s\big(q^{-1}S(q,a)v(\beta)\big)^{t+s}+O\big(P^{t+s}L_*^{-1/4}\big)\qquad(\alpha\in\mathcal{K}(q,a)).$$
对大的 $P$，集合 $\mathcal{K}(q,a)$ 两两不交，且 $\mathrm{meas}\,\mathcal{K}\leqslant4Q_0^3P^{-k}$。积分并利用 $Q_0^3L_*^{-1/4}=L_*^{-1/20}$，在 §9.2 的记号下得到
$$\int_{\mathcal{K}}F(\alpha)^tf(\alpha)^se(-N\alpha)\,\mathrm{d}\alpha=c(\eta)^sS_{t+s}(N;Q_0)J_{t+s}(N;Q_0)+O\big(P^{t+s-k}L_*^{-1/20}\big).$$
由于 $t+s>4k$，§9.2 的估计以 $t+s$ 代替 $s$ 适用，给出
$$S_{t+s}(N;Q_0)=S_{t+s}(N)+O\big(Q_0^{2-(t+s)/k}\big),$$
$$J_{t+s}(N;Q_0)=\frac{\Gamma(1+\frac1k)^{t+s}}{\Gamma(\frac{t+s}{k})}N^{(t+s)/k-1}+O\big(N^{(t+s)/k-1}(Q_0^{1-(t+s)/k}+N^{-1/k})\big);$$
此外由 [35, 定理 4.6]，因为 $t+s\geqslant4k$，有 $1\ll S_{t+s}(N)\ll1$。

**结论。** 有 $\mathbb{T}\setminus\mathcal{K}\subseteq\mathfrak{m}(Q_0)$，而 $\mathfrak{m}(Q_0)$ 是 $\mathfrak{m}(Q_0)\setminus\mathfrak{m}(P^{1/2})$ 与 $\mathfrak{m}(P^{1/2})$ 之并。由上面的估计，$\mathbb{T}\setminus\mathcal{K}$ 上的积分 $\ll P^{t+s-k}(P^{-\delta/2}+Q_0^{-\varrho})$。连同 $\mathcal{K}$ 的贡献，便得渐近公式，因为 $P^{t+s-k}=N^{(t+s)/k-1}$，且 $Q_0$ 与 $L_*$ 随 $N$ 趋于无穷。$r(N)$ 所计数的每个解都把 $N$ 表为 $t+s$ 个正 $k$ 次幂之和，故 $G(k)\leqslant t+s$。$\square$

**定理 C.13（Theorem C.13）.** 设 $t'$ 与 $s'$ 为自然数，$s'>2\lfloor k/2\rfloor+4$，$\ell:=t'+s'>2k$，并假设命题 C.11 的假设对 $t:=2t'$ 与 $s:=2s'$ 成立。则存在数 $\delta'>0$，具有如下性质。
(i) 设 $k$ 不是 $2$ 的幂。则至多 $O(N^{1-\delta'})$ 个例外之外，所有自然数 $n\leqslant N$ 都是 $\ell$ 个自然数的 $k$ 次幂之和。特别地 $G^+(k)\leqslant\ell$。
(ii) 设 $k$ 是 $2$ 的幂，$j$ 为整数，$1\leqslant j\leqslant\min\{\ell,4k\}$。则至多 $O(N^{1-\delta'})$ 个例外之外，所有满足 $n\equiv j\pmod{4k}$ 的自然数 $n\leqslant N$ 都是 $\ell$ 个自然数的 $k$ 次幂之和。

**证明。** 我们依照 §9.3，把 $r_\ell(n)$ 换成方程
$$n=x_1^k+\cdots+x_{t'}^k+y_1^k+\cdots+y_{s'}^k\qquad(x_i\in[1,P],\ y_j\in\mathcal{A}(P,R))$$
的解数 $r(n)$，即 $F(\alpha)^{t'}f(\alpha)^{s'}e(-n\alpha)$ 在 $\mathbb{T}$ 上的积分。令 $\delta$ 如命题 C.11 中取 $t=2t'$、$s=2s'$ 时的值，选取那里的 $\gamma$ 与 $\varepsilon$，固定 $\varrho'$ 使 $0<\varrho'<(s'-2\lfloor k/2\rfloor-4)/(2k)$，并令 $\eta$ 小到使命题 C.11、(B3)（取 $u=s'$ 与 $\varrho=\varrho'$）以及 (V) 成立。对 $\frac12N<n\leqslant N$，写 $r(n)=I_1(n)+I_2(n)+I_3(n)$，其中 $I_1,I_2,I_3$ 分别是 $\mathcal{K}$、$\mathfrak{M}(P^{1/2};P)\setminus\mathcal{K}$ 与 $\mathfrak{m}(P^{1/2})$ 上的积分。定理 C.12 的证明中关于弧 $\mathcal{K}$ 的论证（以 $n$ 代替 $N$，以 $\ell$ 代替 $t+s$）以及命题 9.5 的证明中关于 $J$ 的注记给出
$$I_1(n)=c(\eta)^sS_\ell(n)\frac{\Gamma(1+\frac1k)^\ell}{\Gamma(\frac\ell k)}n^{\ell/k-1}+O\big(N^{\ell/k-1}L_*^{-1/20}+Q_0^{2-\ell/k}+N^{-1/k}\big)$$
关于 $\frac12N<n\leqslant N$ 一致；这里用到 $\ell>2k$。平凡界 $|F|\leqslant P$ 与 (B3) 给出 $|I_2(n)|\ll P^{\ell-k}Q_0^{-\varrho'}$，关于 $n$ 一致。由 Bessel 不等式与命题 C.11 有
$$\sum_{n\in\mathbb{Z}}|I_3(n)|^2\leqslant\int_{\mathfrak{m}(P^{1/2})}|F(\alpha)|^{2t'}|f(\alpha)|^{2s'}\,\mathrm{d}\alpha\ll P^{2\ell-k-\delta/2},$$
故对至多 $O(P^{k-\delta/4})$ 个例外之外的所有整数 $n$，有 $|I_3(n)|\leqslant P^{\ell-k-\delta/8}$。最后，(9.5) 对 $S_\ell(n)$ 成立，由定理 2.4 证明中的论证（当 $k$ 是 $2$ 的幂时只用不等式 $\ell\geqslant2k+1$，否则用 $\ell\geqslant\frac32k$）。其余论证就是定理 2.4 的证明，取 $\delta':=\delta/(4k)$。$\square$

**推论 C.14（Corollary C.14）.** 用 [38] 的表构成 $(\Psi^\circ,\tau^\circ)$。则定理 C.12 的假设对 $(k,t,s)=(7,8,23),(8,6,31),(9,8,36),(10,6,44)$ 成立，而定理 C.13 的假设对 $(k,t',s')=(7,4,12),(8,3,16),(9,4,18),(10,3,22)$ 成立。于是 $G(7)\leqslant31$，$G(8)\leqslant37$，$G(9)\leqslant44$，$G(10)\leqslant50$；$G^+(7)\leqslant16$，$G^+(9)\leqslant22$，$G^+(10)\leqslant25$；且对 $k=8$，定理 C.13(ii) 的结论在 $\ell=19$ 时成立。

**证明。** 在定理 C.12 的四种情形中有 $s>2\lfloor k/2\rfloor+4$ 与 $t+s\geqslant4k+1$。在定理 C.13 的四种情形中有 $s'>2\lfloor k/2\rfloor+4$ 且 $\ell=t'+s'>2k$（因为 $\ell=16,19,22,25$）；这里 $(t,s)=(2t',2s')$ 为 $(8,24),(6,32),(8,36),(6,44)$。所有情形下 $v>2k$；例如对 $(k,t,s)=(8,6,31)$ 有 $v=31/(1-\frac{6}{72})=33.81\ldots$。条件 (C.2) 与 (C.6) 在 §C.7 中用表 15 的数 $z_0$ 对所有满足 (A.52) 与 (C.7) 的 $\delta_0,\varepsilon_2$ 加以验证。$\square$
#### C.7　数值（Numerical values）

条件 (C.2) 与 (C.6) 只通过函数 $S$ 涉及势函数，而递推 (C.1) 关于 $S$ 是单调的：若把 $S$ 换成一个更小的函数，函数 $G$ 只会增大。因此只需对小的 $\delta_0$ 与 $\varepsilon_2$ 一致地从下方界定 $S$，然后以所有舍入都取安全方向的方式计算 (C.1) 与 $E$。

**计算。** 令 $\sigma:=10^{-6}$，$H:=4\cdot10^{-6}$。令 $c_0$ 为 $(1-10^{-7})\tau^\circ$ 向下舍入到浮点数所得之数，并令 $z_*\in(c_0,\tau^\circ)$。置 $\zeta_0:=c_0$，并令 $\zeta_1<\zeta_2<\cdots$ 为满足 $\zeta_{i+1}/\zeta_i\approx1+H$ 的浮点数，一直到第一个超过 $\frac15$ 的点 $\zeta_{\mathrm{end}}$；对 $7\leqslant k\leqslant10$，这样的点有 $5.6\cdot10^5$ 到 $6.9\cdot10^5$ 个。对 $0<t\leqslant\frac14$，令 $\check{\theta}(t)$ 为 1 与 §10.4 的程序在最小分点 $b\geqslant t$ 处所用引理 A.28(iv) 的链在 $t$ 处的值（见 §A.11）中的较大者，向下舍入；对 $t>\frac14$ 令 $\check{\theta}(t):=1$。由引理 A.28(iv)，对 $0<t\leqslant\frac12$ 有 $\check{\theta}(t)\leqslant\theta_k(t)$。对每个单元 $[\zeta_i,\zeta_{i+1})$ 置
$$\widehat{\theta}_i:=(1-10^{-9})(1-\sigma)\check{\theta}\big(2\zeta_{i+1}(1+\sigma)\big),\qquad \widehat{S}_i:=\frac{\zeta_i}{1-\widehat{\theta}_i/k},\qquad \widehat{S}^{\,i}:=\min_{j\geqslant i}\widehat{S}_j,$$
其中 $\check{\theta}$ 的自变量向上舍入，$\widehat{\theta}_i$ 与 $\widehat{S}_i$ 向下舍入。对切换点 $z_0=\zeta_{i_0}$，对 $i\geqslant i_0$ 置 $\widehat{G}_i:=\Psi^\circ(\zeta_i)$（向上舍入）；对 $i<i_0$，令 $\widehat{G}_i$ 为引理 C.4 的表达式，其中以 $\hat{x}_0:=\zeta_i$ 与 $\hat{x}_{j+1}:=\widehat{S}^{\,\iota(\hat{x}_j)}$ 代替 $x_0$ 与 $x_{j+1}$，这里 $\iota(x)$ 是使 $\zeta_l\leqslant x$ 的最大 $l$，并向上舍入。最后令 $\widehat{E}$ 为以下各数中的最大者（向上舍入）：对满足 $\zeta_{i+1}\leqslant\zeta_{\mathrm{end}}$ 的单元，取
$$\zeta_{i+1}\big(k\widehat{G}_i-v\big)\ \text{若}\ k\widehat{G}_i>v,\qquad \zeta_i\big(k\widehat{G}_i-v\big)\ \text{若}\ k\widehat{G}_i\leqslant v,$$
以及凹函数 $\lambda\mapsto\min_{0\leqslant s''\leqslant S}\big((2s''-v)\lambda+\Delta_{s''}\big)$（它等于 $\lambda(k\Psi^\circ(\lambda)-v)$）在 $\lambda=\zeta_{\mathrm{end}}$ 处及其断点 $\frac12(\Delta_{s''}-\Delta_{s''+1})\geqslant\zeta_{\mathrm{end}}$ 处的值。

**引理 C.15（Lemma C.15）.** 假设
$$0<\delta_0\leqslant\frac{\sigma}{1+\sigma},\qquad 0<\varepsilon_2\leqslant\sigma.\tag{C.7}$$
则对 $z\in[\zeta_i,\zeta_{i+1})$ 且 $z\leqslant\frac15$ 有 $S(z)\geqslant\widehat{S}^{\,i}$，且对 $z\in[\zeta_i,\zeta_{i+1})$ 有 $G_{z_0}(z)\leqslant\widehat{G}_i$。于是 $E\leqslant\widehat{E}$，且若 $\Psi^\circ(z_0)-\Psi^\circ(\widehat{S}^{\,i_0})\geqslant\frac2k$，则 (C.2) 成立。

**证明。** 设 $v\in[\zeta_j,\zeta_{j+1})$ 且 $v\leqslant\frac15$，并置 $t_j:=2\zeta_{j+1}(1+\sigma)$。则 $2v/(1-\delta_0)\leqslant t_j$ 且 $2c_0\leqslant t_j$，又 $t_j<\frac12$。故由 (A.53) 且因 $\theta_k$ 非增，有 $\theta(v)\geqslant\theta_k(t_j)\geqslant\check{\theta}(t_j)$。由于 $1/(1+\varepsilon_2)\geqslant1-\sigma$，推出 $S(v)\geqslant\widehat{S}_j$。对 $v\in[z,\frac15]$（其中 $z\geqslant\zeta_i$）取下确界，得 $S(z)\geqslant\widehat{S}^{\,i}$。特别地，对 $c_0\leqslant x\leqslant\frac15$ 有 $S(x)\geqslant\widehat{S}^{\,\iota(x)}$，故由归纳与 $S$ 的非减性，点 $\hat{x}_j$ 不超过引理 C.4 中属于 $z=\zeta_i$ 的点 $x_j$。引理 C.4 的表达式在把点 $x_j$ 换成更小的点时不会减小：数 $m$ 只会增大；若它不变，则值不减小，因为 $\Psi^\circ$ 递减；若它增大，则新值至少为 $\frac{2m}{k}+\Psi^\circ(z_0)$，而由于 $\Psi^\circ(x_m)\leqslant\Psi^\circ(z_0)$，它至少是旧值。因此对 $i<i_0$ 有 $G_{z_0}(\zeta_i)\leqslant\widehat{G}_i$，对 $i\geqslant i_0$ 同样成立。由于 $G_{z_0}$ 非增，对 $z\in[\zeta_i,\zeta_{i+1})$ 有 $G_{z_0}(z)\leqslant\widehat{G}_i$。$E$ 的界随之得出，因为 $z_*>c_0=\zeta_0$，因为 $\lambda(kG_{z_0}(\lambda)-v)$ 在每个单元上被用于 $\widehat{E}$ 的数所界定，且因为 $G_{z_0}=\Psi^\circ$ 于 $[\zeta_{\mathrm{end}},\infty)$。最后一个断言成立，因为 $\Psi^\circ$ 递减且 $S(z_0)\geqslant\widehat{S}^{\,i_0}$。$\square$

计算在双精度算术中进行，带定向舍入，如 §A.11；引理 C.15 中蕴含 (C.2) 的条件在精确有理算术中判定，其中 $\Psi^\circ$ 在浮点数 $z_0$ 与 $\widehat{S}^{\,i_0}$ 处被精确求值；不等式 $(1-\omega)\widehat{E}<\omega$ 以及 $[\zeta_{\mathrm{end}},\infty)$ 对 $\widehat{E}$ 的贡献也如此。表 15 列出推论 C.14 各情形的结果；$k=9$ 与 $k=10$ 的行同时服务于两个定理。数 $k\widehat{G}_0$ 界定推论 C.5 在所选 $z_0$ 处的阈值 $kG_{z_0}(c_0)$，而余量为 $\omega-(1-\omega)\widehat{E}$。切换点通过在 $[0.05,\frac1{10})$ 中相对步长 $0.004$ 的几何网格上搜索得到。这些界在整段 $t$ 上被达到：用 [38] 的表，当 $k=7$ 时界 31 对 $3\leqslant t\leqslant11$ 成立，$k=8$ 时界 37 对 $4\leqslant t\leqslant9$ 成立，$k=9$ 时界 44 对 $2\leqslant t\leqslant11$ 成立，$k=10$ 时界 50 对 $3\leqslant t\leqslant9$ 成立（在 $t\leqslant14$ 中）。

**表 15. 对推论 C.14 用 [38] 的表验证 (C.2) 与 (C.6)。这些 $(t,s)$ 是定理 C.12 中的对，$(2t',2s')$ 是定理 C.13 中的对。标 “margin” 的列给出 $\omega-(1-\omega)\widehat{E}$，最后一列给出 $\Psi^\circ(z_0)-\Psi^\circ(\widehat{S}^{\,i_0})-\frac2k$；数字向下舍入，但 $k\widehat{G}_0$ 与 $\widehat{E}$ 两列中的数字向上舍入。**

| $k$ | $t$ | $s$ | $z_0$ | $k\widehat{G}_0$ | $\widehat{E}$ | $\omega$ | margin | (C.2) |
|---|---|---|---|---|---|---|---|---|
| 7 | 8 | 23 | 0.07104 | 32.0165 | 0.133624 | 0.142857 | 0.028322 | 0.00905 |
| 7 | 8 | 24 | 0.07104 | 32.0165 | 0.092595 | 0.142857 | 0.063490 | 0.00905 |
| 8 | 6 | 31 | 0.07819 | 38.1574 | 0.081238 | 0.083333 | 0.008865 | 0.00528 |
| 8 | 6 | 32 | 0.07819 | 38.1574 | 0.057051 | 0.083333 | 0.031036 | 0.00528 |
| 9 | 8 | 36 | 0.08507 | 44.2944 | 0.077981 | 0.088888 | 0.017840 | 0.00871 |
| 10 | 6 | 44 | 0.08248 | 50.5028 | 0.052455 | 0.054545 | 0.004952 | 0.01261 |

#### C.8　许可指数表（Tables of permissible exponents）

**引理 C.16（Lemma C.16）.** 设 $S\geqslant k$ 为整数，并设 $\lambda_0,\dots,\lambda_S$ 为 [38, §2] 意义下的许可指数，$\lambda_0=0$，$\lambda_1=1$，$\lambda_2=2$，且以 $S$ 代替 $S_k$ 满足 (V1)–(V3)。令 $T_k$ 为 $4u^2/(k-2\Delta_u)$ 的向上舍入值，其中 $u=k-1$；假设 $T_k>40$，并如 §A.4 那样由这些数构成 $\Psi^\circ$ 与 $\tau^\circ$。则引理 A.29 对这一对成立，且 $\tau^\circ<\frac1{40}$。从而定理 A.36 的第二种情形、推论 C.5 以及定理 C.12 与 C.13 对这一对成立。

**证明。** 引理 A.29 的证明只通过数 $\lambda_s$ 的许可性（在部分 (ii) 中，以及在部分 (iii) 中取 $u=k-1$）以及 (V1)–(V3) 使用 [38] 的表；而 (V2) 要求 $S\geqslant k$。除引理 A.29 之外，定理 A.36、推论 C.5 与定理 C.12、C.13 的证明只通过不等式 $\tau^\circ<\frac1{40}$ 使用这些表，该不等式在 §A.6 中 (C1) 之前指出，并用于命题 A.35 的证明。$\square$

**$k=13$ 的表。** 表 16 列出 $3\leqslant s\leqslant29$ 时改进 [38] 的那些指数 $\lambda_s$；对 $30\leqslant s\leqslant36$ 我们保留 [38] 的数。它们由 [38] 的迭代格式在实矩阶 $u\in[0,58]$（步长 $\frac14$）上的不动点得到，其中每个格式由四类步骤组成：
(a) 第一差分步骤是 [46, 引理 2.3 与 3.3] 中的步骤，带实矩阶与实参数 $t\leqslant1$；对 $t=1$ 它就是 [38, 引理 2.1]；
(b) 在第二层，Hölder 不等式归约为形如 $\int|F_1|^2|f_1|^{b_1}$（$b_1$ 为偶）的均值，再对其应用基本引理 [43, 引理 2.2]；对 $t=1$ 这就是 [38, 引理 2.2]；
(c) 更高层使用 [38, 引理 2.2]；
(d) 最后一步是 [38, (2.11)]，在 $I_m$ 与 $I_{m+1}$ 之间使用 Hölder 不等式，并取 [38, 定理 3.4] 某一情形中的 $(\tau,\chi)$，须满足该情形对参数 $\phi_i$ 的线性条件。

$u>58$ 的值取 [38] 的值，并在迭代的每一步之后用 Hölder 不等式取下凸包。最终凸包在 $(4,58]$ 中的 152 个顶点每一个都在精确有理算术中得到认证：其格式的参数 $\phi_i$ 化为有理数，条件 $0\leqslant\phi_{i+1}\leqslant\phi_i\leqslant1/k$ 以及 [38, 定理 3.4] 相应情形的条件被精确检验，界也被精确求值，其中进入界的指数取自计算值、加上 $6\cdot10^{-7}$、向上舍入到 $10^{-7}$ 的倍数、并在网格点之间线性插值（由 Hölder 不等式）。每个被认证的界都小于其顶点处的舍入值至少 $8\cdot10^{-8}$。由于步骤 (d)，顶点处的界可能涉及更大阶处的舍入值，故这是不动点性质而非对阶的归纳；但这已足够。确实，每个界都是进入其中的值的非减函数，而其系数之和至多 1。令 $d$ 为在未被认证的阶处、舍入值低于两个已认证阶之间最低弦的最大量；有 $d\leqslant7.5\cdot10^{-8}$。若 $M>0$ 是最小许可指数在某个已认证阶处超过舍入值的最大量，则由最小许可指数的凸性，每个阶处的超出至多 $M+d$，而在达到 $M$ 的已认证阶处，余量将给出 $M\leqslant M+d-8\cdot10^{-8}<M$。所以已认证阶处的舍入值是许可指数，其他阶处的舍入值加上其亏量也是。表 16 的数是 $u=2s$ 处的舍入值，只是在 $s=10,11,12,16,18,23$ 处（亏量为正，至多 $5\cdot10^{-8}$）把它们加上 $10^{-7}$。证书，即对 152 个顶点以及另外三个阶的格式、其参数 $\phi_i$ 的精确分数形式以及 [38, 定理 3.4] 的情形，随程序以文件 k13_certificates.json 提供，并附检查器 check_k13_certificates.py。检查器不使用程序，也不使用线性规划：它在精确有理算术中验证证书，计算余量与亏量，并显式陈述步骤 (a)–(d) 的界。§10.4 的程序把表 16 与 17 的数作为给定值；故界 $G(13)\leqslant69$ 既依赖于证书，也依赖于程序。

**表 16. $k=13$ 的许可指数；$30\leqslant s\leqslant36$ 时保留 [38] 的数。**

| $s$ | [38] 的 $\lambda_s$ | $\lambda_s$，新值 | 差 |
|---|---|---|---|
| 3 | 3.0139128 | 3.0138372 | 0.0000756 |
| 4 | 4.0980713 | 4.0975313 | 0.0005400 |
| 5 | 5.2480334 | 5.2456738 | 0.0023596 |
| 6 | 6.4550068 | 6.4531257 | 0.0018811 |
| 7 | 7.7136017 | 7.7113553 | 0.0022464 |
| 8 | 9.0257224 | 9.0229313 | 0.0027911 |
| 9 | 10.3855801 | 10.3818683 | 0.0037118 |
| 10 | 11.7953083 | 11.7900148 | 0.0052935 |
| 11 | 13.2521623 | 13.2456964 | 0.0064659 |
| 12 | 14.7557170 | 14.7478586 | 0.0078584 |
| 13 | 16.3039366 | 16.2949559 | 0.0089807 |
| 14 | 17.8953488 | 17.8853235 | 0.0100253 |
| 15 | 19.5276970 | 19.5168810 | 0.0108160 |
| 16 | 21.1988910 | 21.1874102 | 0.0114808 |
| 17 | 22.9062626 | 22.8944072 | 0.0118554 |
| 18 | 24.6473038 | 24.6352157 | 0.0120881 |
| 19 | 26.4190897 | 26.4070578 | 0.0120319 |
| 20 | 28.2190701 | 28.2072765 | 0.0117936 |
| 21 | 30.0445818 | 30.0331387 | 0.0114431 |
| 22 | 31.8929000 | 31.8819665 | 0.0109335 |
| 23 | 33.7616279 | 33.7512815 | 0.0103464 |
| 24 | 35.6483904 | 35.6386952 | 0.0096952 |
| 25 | 37.5510006 | 37.5420136 | 0.0089870 |
| 26 | 39.4675269 | 39.4592631 | 0.0082638 |
| 27 | 41.3961543 | 41.3886270 | 0.0075273 |
| 28 | 43.3352806 | 43.3284769 | 0.0068037 |
| 29 | 45.2834077 | 45.2781827 | 0.0052250 |

**命题 C.17（Proposition C.17）.** 设 $k=13$，并用表 16 的数以及 $30\leqslant s\leqslant36$ 时 [38] 的数构成 $(\Psi^\circ,\tau^\circ)$。则 (V1)–(V3) 成立，其中 $\Delta_{12}=3.7478586$ 与 $T_{13}=104.65$。§A.7 的序列有 $n=8$ 与 $c_8=0.093116\ldots$，(R3) 成立，且
$$Y=13\Psi^\circ(c_8)+16=68.96516\ldots\geqslant4.19\cdot13.$$
故定理 A.36 给出 $G(13)\leqslant69$；定理 A.36(ii) 的数 $\ell$ 仍为 35。

**证明。** 由刚才描述的认证，这些数是许可指数，故引理 C.16 适用。§10.4 的程序在精确有理算术中验证 (V1)–(V3)、数 $T_{13}$、(R1)、(R3) 与 $Y$ 的值，并如命题 A.38 那样构造点 $c_j$，使 (R2) 成立。$\square$

**其它表。** 对 $k=7$，在 [37] 的框架中为七次幂（其 §§8–10 与 13–14）计算了一张表，采用 [46, 引理 2.3 与 3.3] 的实阶第一差分步骤与第二层的基本引理 [43, 引理 2.2]，每个条目都在显式参数下、用 40 位十进算术、并把结果向上舍入到 $10^{-7}$ 的倍数后得到认证。其条目列于表 17。

**表 17. $k=7$ 的许可指数。**

| $s$ | [38] 的 $\lambda_s$ | $\lambda_s$，新值 |
|---|---|---|
| 3 | 3.0639191 | 3.0639191 |
| 4 | 4.2641175 | 4.2641175 |
| 5 | 5.5891167 | 5.5883714 |
| 6 | 7.0143820 | 7.0112877 |
| 7 | 8.5410894 | 8.5354945 |
| 8 | 10.1526323 | 10.1452619 |
| 9 | 11.8469485 | 11.8378097 |
| 10 | 13.6055676 | 13.5967835 |
| 11 | 15.4242973 | 15.4160566 |
| 12 | 17.2932208 | 17.2838314 |
| 13 | 19.1925374 | 19.1816084 |
| 14 | 21.1139297 | 21.1034170 |
| 15 | 23.0528848 | 23.0452117 |
| 16 | 25.0105382 | 25.0034270 |

**命题 C.18（Proposition C.18）.** 设 $k=7$，并用表 17 的数构成 $(\Psi^\circ,\tau^\circ)$。则 (V1)–(V3) 成立，其中 $T_7=48.37$，§A.7 的序列有 $n=2$ 与 $c_2=0.069613\ldots$，(R3) 成立，且
$$Y=7\Psi^\circ(c_2)+4=31.97665\ldots\geqslant4.19\cdot7.$$
故定理 A.36 给出 $G(7)\leqslant32$，且定理 2.4 的结论对 $k=7$ 与每个整数 $\ell\geqslant16$ 成立。

**证明。** 证明与命题 C.17 的相同。由于 $2\cdot16>Y$，定理 A.36(ii) 以 $\ell=16$ 适用。$\square$

界 $G(7)\leqslant32$ 弱于 [48] 与推论 C.14 的界 $G(7)\leqslant31$，而命题 C.18 给出的界 $G^+(7)\leqslant16$ 就是推论 C.14 的界，后者依赖于 [38] 的表。用表 17 的数，推论 C.5 在网格上的最小阈值为 $31.92\ldots$，而定理 C.12 再次给出 31，现在对 $3\leqslant t\leqslant12$；对总和 30，我们找到的最大余量约为 $-0.007$，对应 $(t,s)=(7,23)$。对 $k=8,\ldots,12,14,15$，按 $k=13$ 的同样方式计算了表，但未获认证；它们把表 9 中的数 $Y^{VW}(k)$ 降低 $0.11$ 到 $0.15$，且在定理 A.36 或定理 C.12 中不改变任何整数。

#### C.9　注记（Remarks）

**注 C.19（Remark C.19）.** §10.4 程序的第 15 部分执行 §C.7 的计算以及命题 C.17 与 C.18 的递推；它约需两分钟。程序包含表 16 与 17，把它所含的 [38] 的表与「[38] 的 $\lambda_s$」列比较，并计算表 15 的三元组、注 C.6 中所述切换点处的阈值，以及命题 C.17 与 C.18 的数。用来发现 §C.7 与注 C.20 中切换点和 $t$ 的范围的搜索不属于它；那些结果是数值观察，证明中并不使用。

**注 C.20（Remark C.20）.** 对 $k=6$，该方法失败：对 [37, 附录] 的表（因 $\Delta_{12}=0$ 而截断于 $S=11$），在 $[c_0,\frac1{10})$ 中相对步长 $5\cdot10^{-4}$ 的网格的切换点处，$k(\Psi^\circ(z_0)-\Psi^\circ(\widehat{S}^{\,i_0}))$ 的最大值为 $1.854$，而 (C.2) 要求 2。这就是注 A.44 的障碍，那里沿 §A.7 序列一步 $k\Psi^\circ$ 的最大下降为 $1.73$。

对 $k=7$ 与 [38] 的表，定理 C.12 对 $3\leqslant t\leqslant11$ 给出 31，即 [48] 的界；在 $(t,31-t)$ 各对中最大余量为 $0.0283$，对应 $(t,s)=(8,23)$；而对总和为 30 的 $(t,s)=(8,22)$，网格上的最大余量为 $-0.0146$。

对 $k\geqslant11$，经典变量没有帮助。启发式地，只要 (C.6) 中的上确界在 $\lambda=z_*\approx\tau^\circ$ 处达到，就有 $E=z_*(kG(z_*)-v)$，而 (C.6) 要求 $v>kG(z_*)-\omega T_k/(1-\omega)$；于是每个经典变量使变量个数改变约 $1-(kG(z_*)+T_k)/(k(k+1))$。以 $kG(z_*)\approx Y^{VW}(k)$ 代入，对 $7\leqslant k\leqslant10$ 这为 $-0.44,-0.34,-0.24,-0.16$，对 $k=11,12$ 仅为 $-0.08,-0.02$，而对 $13\leqslant k\leqslant15$ 为正。对更大的 $t$，上确界移向更大的 $\lambda$，节省变小。对 $k=11,12$ 在 $t\leqslant3k$ 上、对 $13\leqslant k\leqslant15$ 在 $t\leqslant k$ 上作搜索，切换点取在 $[0.07,\frac1{10})$ 中相对步长 $0.01$ 的网格上，未发现满足 $t+s=G^{VW}(k)-1$ 的对 $(t,s)$。$k=11$ 的情形最接近：最大余量为 $-0.0029$，对应 $(t,s)=(5,51)$，且在 $[0.085,\frac1{10})$ 中相对步长 $0.0005$ 的更细网格上仍为负。用表 16 的数，推论 C.5 在注 C.6 的网格上的最小阈值为 $68.92\ldots$，而在 $t\leqslant20$、切换点位于 $[0.08,\frac1{10})$ 的搜索中，未发现满足 $t+s=68$ 的对 $(t,s)$。
