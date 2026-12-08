### 8. 势函数与主要归纳（The potential and the main induction）

我们将用 $P^{\Phi(x,\lambda)}$（至多相差一个因子 $P^{4k\gamma+2\varepsilon}$）来界定 $D(P^x,P^{\lambda})$，其中 $\Phi$ 是形如 $k\lambda\,\mathcal{G}(\lambda/x)$ 的函数，按 §2.2 的思路构造。参数 $k$、$\Theta$、$\gamma$、$\delta_0$、$\varepsilon_2$ 与 $\varepsilon$ 取 §3 中的那些。

#### 8.1. 定义（Definitions）

对 $1\leqslant\theta\leqslant\Theta$ 令
$$M(\theta):=\tfrac12\big(1-\delta_0-\eta_k(\theta)\big)\sigma(\theta).$$
由 (2.2) 与 (3.1)，有 $1-\delta_0-\eta_k(\theta)\geqslant 1-\delta_0-\eta_k(\Theta)>0$。由于 $\eta_k$ 递增且左连续，而 $\sigma$ 连续且非增，函数 $M$ 是正的、严格递减且左连续的；它唯一的不连续点是 $\tfrac94$ 与 $\tfrac{25}{8}$ 中落在 $[1,\Theta)$ 内的那些点处的向下跳跃。于是
$$\theta(z):=\max\{\theta\in[1,\Theta]:M(\theta)\geqslant z\}\quad(0\leqslant z\leqslant M(1)),\qquad u_{\Theta}:=M(\Theta),$$
是良定义且非增的，有 $M(\theta(z))\geqslant z$，并且 $\theta(z)=\Theta$ 恰好当 $z\leqslant u_{\Theta}$ 时成立。由于 $\sigma(\theta(z))\geqslant\sigma(\Theta)$，我们有
$$\big(1-\eta_k(\theta)\big)\sigma(\theta)\geqslant 2z+\delta_0\sigma(\Theta)\qquad(\theta=\theta(z)).\tag{8.1}$$
其次令
$$h_c:=2\delta_0+\frac{36}{5(k-1)},\qquad w_c:=\frac1{10}-\frac{h_c}{50}-\frac{\varepsilon_2}4,\qquad z_c:=(1-h_c)w_c,$$
$$\theta_0:=3-12w_c=\frac95+\frac{6h_c}{25}+3\varepsilon_2.$$
则 $h_c<\tfrac14$，因为 $\delta_0<\tfrac1{40}$ 且 $k\geqslant37$，并且 $\tfrac95<\theta_0<2$。于是 $\sigma(\theta_0)=(3-\theta_0)/6=2w_c$ 且 $\eta_k(\theta_0)=4\theta_0/k$。现在
$$\frac{4\theta_0}{k}=\frac{36}{5k}+\frac{24h_c}{25k}+\frac{12\varepsilon_2}{k}\leqslant\delta_0+\frac{36}{5(k-1)}=h_c-\delta_0,$$
因为 $\frac{36}{5(k-1)}-\frac{36}{5k}=\frac{36}{5k(k-1)}\geqslant\frac{24}{25k}\cdot\frac{36}{5(k-1)}$ 且 $\frac{48\delta_0}{25k}+\frac{12\varepsilon_2}{k}\leqslant\delta_0$。于是 $M(\theta_0)$ 至少为 $\tfrac12(1-h_c)\cdot2w_c=z_c$，即 $\theta(z_c)\geqslant\theta_0$。此外 $1-z_c\leqslant 1-w_c+\frac{h_c}{10}=\frac9{10}+\frac{3h_c}{25}+\frac{\varepsilon_2}4$，因此
$$2(1+\varepsilon_2)(1-z_c)\leqslant\frac95+\frac{6h_c}{25}+\varepsilon_2\Big(\frac12+\frac95+\frac{6h_c}{25}+\frac{\varepsilon_2}2\Big)\leqslant\theta_0.$$
从而
$$\theta(z)\geqslant\theta(z_c)\geqslant\theta_0\geqslant 2(1+\varepsilon_2)(1-z_c)\qquad(0\leqslant z\leqslant z_c).\tag{8.2}$$
另注意
$$u_{\Theta}\leqslant M\big(\tfrac94\big)<\tfrac1{16}<z_c<\tfrac1{10},\tag{8.3}$$
因为 $\sigma(\tfrac94)=\tfrac18$ 且 $z_c\geqslant\tfrac34\big(\tfrac1{10}-\tfrac1{200}-\tfrac1{400}\big)$。以 §7 的 $\Psi$ 定义
$$\mathcal{G}(z):=\begin{cases}1/z, & z\geqslant\tfrac12,\\ \Psi(z), & z_c\leqslant z\leqslant\tfrac12,\\ \mathcal{G}(z_c)+2(1+\varepsilon_2)\displaystyle\int_z^{z_c}\frac{\mathrm{d}u}{u\,\theta(u)}, & 0<z\leqslant z_c.\end{cases}$$
由于当 $u\leqslant u_{\Theta}$ 时 $\theta(u)=\Theta$，我们有
$$\mathcal{G}(z)=\mathcal{G}(u_{\Theta})+c_{\Theta}\log\frac{u_{\Theta}}{z}\qquad(0<z\leqslant u_{\Theta}),\qquad\text{其中 } c_{\Theta}:=\frac{2(1+\varepsilon_2)}{\Theta}.\tag{8.4}$$
对 $\gamma\leqslant x\leqslant1$ 与 $\lambda>0$ 令
$$\Phi(x,\lambda):=k\lambda\,\mathcal{G}\Big(\frac{\max\{\lambda,\gamma u_{\Theta}\}}{x}\Big),\qquad\Phi(x,0):=0,$$
$$\mathcal{G}_{\gamma}:=\mathcal{G}(\gamma u_{\Theta})=\mathcal{G}(u_{\Theta})+c_{\Theta}\log(1/\gamma).$$
于是除非 $\lambda<\gamma u_{\Theta}$，有 $\Phi(x,\lambda)=k\lambda\,\mathcal{G}(\lambda/x)$；取下界 $\gamma u_{\Theta}$ 只是为了保持 $\Phi$ Lipschitz 连续。注意当 $\lambda/x\geqslant\tfrac12$ 时 $\Phi(x,\lambda)=kx$，而当 $z_c\leqslant\lambda/x\leqslant\tfrac12$ 时 $\Phi(x,\lambda)=k\lambda\Psi(\lambda/x)$；这两者正是平凡界与引理 7.1 的界。

**引理 8.1.** (i) 函数 $\mathcal{G}$ 连续且非增，并且
$$\mathcal{G}(u_{\Theta})\leqslant\Psi(z_c)+2(1+\varepsilon_2)\Big(I(2w_c)-T(\Theta)+\int_{9/5}^{\Theta}\frac{\mathrm{d}\big(-\log(1-\delta_0-\eta_k(\theta))\big)}{\theta}\Big).$$
(ii) 函数 $\Phi$ 在 $[\gamma,1]\times[0,\infty)$ 上局部 Lipschitz 连续，并且在直线 $\lambda=\gamma u_{\Theta}$ 与射线 $\lambda=z_cx$ 之外连续可微。那里 $0\leqslant\partial_{\lambda}\Phi\leqslant\mathcal{G}_{\gamma}k$ 且 $\partial_x\Phi\geqslant0$，并且若 $\lambda/x\leqslant\tfrac15$ 则 $\partial_{\lambda}\Phi\geqslant2k$。于是，对 $\gamma\leqslant x\leqslant1$ 与 $0\leqslant\lambda_1\leqslant\lambda_2$，有
$$\Phi(x,\lambda_2)-\Phi(x,\lambda_1)\leqslant\mathcal{G}_{\gamma}k(\lambda_2-\lambda_1),$$
并且若 $\lambda_2\leqslant\tfrac15x$，则 $\Phi(x,\lambda_2)-\Phi(x,\lambda_1)\geqslant2k(\lambda_2-\lambda_1)$。此外，对几乎所有的 $z\in(0,\tfrac15]$ 有 $\mathcal{G}(z)+z\mathcal{G}'(z)>2$。

(iii) 设 $\gamma\leqslant x\leqslant1$ 与 $\lambda\geqslant0$，设 $z:=\lambda/x<z_c$，置 $\theta:=\theta(z)$，并设 $(1+\varepsilon_2)^{-1}\theta x/k\leqslant y\leqslant\min\{\theta x/k,x-\gamma\}$。则 $\Phi(x,\lambda)-\Phi(x-y,\lambda)\geqslant2\lambda$。

(iv) 对 $0<z\leqslant1$ 有 $\mathcal{G}(z)\leqslant\mathcal{G}(u_{\Theta})+c_{\Theta}\log(u_{\Theta}/z)$，其中 $c_{\Theta}$ 如 (8.4)。此外函数 $z\mapsto z\mathcal{G}(z)$ 在 $(0,1]$ 上是凹的。

**证明.** (i) 连续性与单调性由定义显然，因为 $\Psi$ 递减且 $\Psi(\tfrac12)=2$。令 $\theta_c:=\theta(z_c)$，并设 $\theta_c=t_0<t_1<\cdots<t_n=\Theta$ 是 $[\theta_c,\Theta]$ 的一个分划。若 $M(t_{i+1})<u\leqslant M(t_i)$，则 $\theta(u)\geqslant t_i$；又因 $M(\theta_c)\geqslant z_c$，这些区间覆盖 $(u_{\Theta},z_c]$。于是，对非减函数 $\psi_1:=-\log\sigma$ 与 $\psi_2:=-\log(1-\delta_0-\eta_k)$，有
$$\int_{u_{\Theta}}^{z_c}\frac{\mathrm{d}u}{u\,\theta(u)}\leqslant\sum_{i<n}\frac1{t_i}\log\frac{M(t_i)}{M(t_{i+1})}=\sum_{i<n}\frac{\psi_1(t_{i+1})-\psi_1(t_i)}{t_i}+\sum_{i<n}\frac{\psi_2(t_{i+1})-\psi_2(t_i)}{t_i}.$$
当分划的网格趋于 $0$ 时，这两个和趋于 $1/\theta$ 关于 $\psi_1$ 与 $\psi_2$ 在 $[\theta_c,\Theta]$ 上的 Riemann–Stieltjes 积分；被积函数连续且 $\psi_1,\psi_2$ 单调，故这些和收敛。$\psi_2$ 在 $\theta_c$ 处没有跳跃，因为 $M(\theta_c)\geqslant z_c>\tfrac1{16}>M(\tfrac94)$ 给出 $\theta_c<\tfrac94$；而由于 $\eta_k$ 左连续，位于 $\Theta$ 本身的跳跃不被计入，这与 $R_k$ 的定义相符。所得的积分与 $R_k(\Theta)$ 中的积分只相差 $\delta_0$；极限 $\delta_0\to0$ 在 §9.2 中取。第二个积分至多是陈述中的那个积分，因为由 (8.2) 有 $\theta_c\geqslant\tfrac95$。对第一个积分，注意 $\sigma(t_{i+1})<s\leqslant\sigma(t_i)$ 蕴含 $\theta^*(s)<t_{i+1}$，因此
$$\frac{\psi_1(t_{i+1})-\psi_1(t_i)}{t_{i+1}}\leqslant\int_{\sigma(t_{i+1})}^{\sigma(t_i)}\frac{\mathrm{d}s}{s\,\theta^*(s)}.$$
在第一个和中把 $1/t_i$ 换成 $1/t_{i+1}$ 不改变其极限，因此
$$\int_{\theta_c}^{\Theta}\frac{\mathrm{d}\psi_1(\theta)}{\theta}\leqslant\int_{\sigma(\Theta)}^{\sigma(\theta_c)}\frac{\mathrm{d}s}{s\,\theta^*(s)}=I(\sigma(\theta_c))-T(\Theta)\leqslant I(2w_c)-T(\Theta),$$
因为 $\sigma(\theta_c)\leqslant\sigma(\theta_0)=2w_c$。

(ii) 函数 $\mathcal{G}$ 在 $(0,\infty)$ 上局部 Lipschitz 连续，故 $\Phi$ 在所述区域上也是，因为 $\mathcal{G}$ 的变量至少为 $\gamma u_{\Theta}$。令 $g(z):=-z\mathcal{G}'(z)$；于是在可微点处有
$$g(z)=\begin{cases}2(1+\varepsilon_2)/\theta(z), & z<z_c,\\ 1/(1-z), & z_c<z<\tfrac12,\\ 1/z, & z>\tfrac12,\end{cases}\tag{8.5}$$
由于 $M$ 严格递减，函数 $\theta(\cdot)$ 连续；因此 $\mathcal{G}$ 在 $(0,\infty)\setminus\{z_c\}$ 上连续可微（在 $z=\tfrac12$ 处两个单侧导数都等于 $-4$），而 $\Phi$ 在直线 $\lambda=\gamma u_{\Theta}$ 与射线 $\lambda=z_cx$ 之外连续可微。$x$ 为常数的直线与这两个集合中的每一个至多交于一点，因此 $\Phi$ 沿这些直线是其导数的积分；所以关于 $\Phi(x,\lambda_2)-\Phi(x,\lambda_1)$ 的两个不等式由 $\partial_{\lambda}\Phi$ 的界推出，而后者我们即将建立。置 $z^{\flat}:=\max\{\lambda,\gamma u_{\Theta}\}/x$。若 $\lambda>\gamma u_{\Theta}$，则 $z^{\flat}=\lambda/x$，于是 $\partial_{\lambda}\Phi=k(\mathcal{G}(z^{\flat})-g(z^{\flat}))$ 且 $\partial_x\Phi=k\lambda g(z^{\flat})/x$；若 $\lambda<\gamma u_{\Theta}$，则 $\partial_{\lambda}\Phi=k\mathcal{G}(z^{\flat})$ 且 $\partial_x\Phi=k\lambda g(z^{\flat})/x$。因此 $\partial_x\Phi\geqslant0$，且 $\partial_{\lambda}\Phi\leqslant k\mathcal{G}(z^{\flat})\leqslant k\mathcal{G}(\gamma u_{\Theta})$，因为 $z^{\flat}\geqslant\gamma u_{\Theta}$。其次，差 $\mathcal{G}(z)-g(z)$ 在 $z>\tfrac12$ 时为零。对 $z_c<z<\tfrac12$，它等于 $\Psi(z)-\frac1{1-z}$，后者关于 $z$ 递减、在 $z=\tfrac12$ 处为零，并且对 $z\leqslant\tfrac15$ 至少为 $2+\log4-\tfrac54>2$。对 $z<z_c$，有 $g(z)\leqslant2(1+\varepsilon_2)/\theta(z_c)\leqslant2.02/1.8$（由 (8.2)），且 $\mathcal{G}(z)\geqslant\mathcal{G}(z_c)\geqslant\Psi(\tfrac1{10})>4.19$，所以 $\mathcal{G}-g>3$。于是 $\mathcal{G}-g>2$ 在 $(0,\tfrac15]$ 上几乎处处成立，这正是 (ii) 的最后一个断言。最后，若 $\lambda<\gamma u_{\Theta}$，则 $z^{\flat}\leqslant u_{\Theta}<z_c$ 且 $\mathcal{G}(z^{\flat})>4.19$。

(iii) 令 $z_1:=\max\{\lambda,\gamma u_{\Theta}\}/x$ 与 $z_1':=\max\{\lambda,\gamma u_{\Theta}\}/(x-y)$。则由 (8.3) 有 $z\leqslant z_1<z_c$，而 $\log(z_1'/z_1)=\log\frac{x}{x-y}\geqslant y/x\geqslant(1+\varepsilon_2)^{-1}\theta/k$，并且由于 $\theta\leqslant k/2$ 有 $z_1'\leqslant2z_1<\tfrac15$。取 $g$ 如 (8.5)，我们有
$$\Phi(x,\lambda)-\Phi(x-y,\lambda)=k\lambda\big(\mathcal{G}(z_1)-\mathcal{G}(z_1')\big)=k\lambda\int_{z_1}^{z_1'}\frac{g(u)\,\mathrm{d}u}{u}.$$
设 $z_1<u<z_1'$。若 $u<z_c$，则 $g(u)=2(1+\varepsilon_2)/\theta(u)\geqslant2(1+\varepsilon_2)/\theta$，因为 $u\geqslant z$ 且 $\theta(\cdot)$ 非增。若 $z_c<u<\tfrac15$，则由 (8.2) 有 $g(u)=\frac1{1-u}\geqslant\frac1{1-z_c}\geqslant2(1+\varepsilon_2)/\theta(z_c)\geqslant2(1+\varepsilon_2)/\theta$。因此该积分至少为 $\frac{2(1+\varepsilon_2)}{\theta}\cdot\frac{\theta}{(1+\varepsilon_2)k}=\frac2k$。对 $\lambda=0$，断言是平凡的。

(iv) 对 $z\leqslant u_{\Theta}$，由 (8.4) 取等号。取 $g$ 如 (8.5)。对几乎所有的 $u\in(u_{\Theta},1)$ 有 $g(u)\geqslant c_{\Theta}$：若 $u<z_c$，则 $g(u)=2(1+\varepsilon_2)/\theta(u)$ 且 $\theta(u)\leqslant\Theta$；若 $z_c<u<\tfrac12$，则由 (8.2) 有 $g(u)=1/(1-u)\geqslant1/(1-z_c)\geqslant2(1+\varepsilon_2)/\theta(z_c)\geqslant c_{\Theta}$；若 $u>\tfrac12$，则 $g(u)=1/u\geqslant1>c_{\Theta}$，因为 $\Theta\geqslant\tfrac94$ 且 $\varepsilon_2\leqslant\tfrac1{100}$。由于 $\mathcal{G}$ 局部 Lipschitz 连续，推出对 $u_{\Theta}\leqslant z\leqslant1$ 有 $\mathcal{G}(u_{\Theta})-\mathcal{G}(z)=\int_z^{u_{\Theta}}g(u)\frac{\mathrm{d}u}{u}\geqslant c_{\Theta}\log(z/u_{\Theta})$。这就是第一个断言。$z\mathcal{G}(z)$ 的导数是 $\mathcal{G}(z)-g(z)$。函数 $g$ 在 $(0,\tfrac12)$ 上非减，因为 $\theta(\cdot)$ 非增、函数 $1/(1-z)$ 递增，并且由 (8.2) $g$ 在 $z_c$ 处向上跳跃。因此 $\mathcal{G}-g$ 在 $(0,\tfrac12)$ 上非增，而在那里它非负（见 (ii) 的证明），并且在 $(\tfrac12,1)$ 上为零。所以 $z\mathcal{G}(z)$ 是凹的。□

#### 8.2. 浅路径（Shallow paths）

(6.1) 中的第二项要求势函数沿这样的路径下降：沿这些路径，和的长度与大值的水平以可比的速率下降。我们为一个包含附录 A 中那些势函数的类陈述该估计。

**引理 8.2（浅路径）.** 设 $\mathcal{G}:(0,\infty)\to[0,\infty)$ 非增且局部 Lipschitz 连续，并置 $g(z):=-z\mathcal{G}'(z)$。假设在 $(0,\tfrac15]$ 上 $\mathcal{G}\geqslant2$，且 $\mathcal{G}-g\geqslant2$ 在 $(0,\tfrac15]$ 上几乎处处成立。设 $0<u\leqslant\tfrac15$。对 $\gamma\leqslant x\leqslant1$ 置 $\Phi(x,0):=0$ 与
$$\Phi(x,\lambda):=k\lambda\,\mathcal{G}\Big(\frac{\max\{\lambda,\gamma u\}}{x}\Big)\qquad(\lambda>0).$$
设 $\gamma\leqslant x\leqslant1$ 且 $0\leqslant\lambda\leqslant\tfrac15x$，设 $0\leqslant\delta\leqslant\tfrac12$，并设 $0\leqslant t\leqslant\min\{\lambda/(1-\delta),x-\gamma\}$。则
$$\Phi\big(x-t,\lambda-(1-\delta)t\big)\leqslant\Phi(x,\lambda)-2(1-\delta)kt.$$
特别地，这对 §8.1 的势函数以 $u=u_{\Theta}$ 成立。

**证明.** 对 $0\leqslant\tau\leqslant t$ 令 $x(\tau):=x-\tau$ 与 $\lambda(\tau):=\lambda-(1-\delta)\tau$；于是 $x(\tau)\geqslant\gamma$ 且 $\lambda(\tau)\geqslant0$。置 $\varphi(\tau):=\Phi(x(\tau),\lambda(\tau))$。函数 $\Phi$ 连续，故 $\varphi$ 连续。由于 $\lambda(\cdot)$ 严格递减，存在 $\tau_1\in[0,t]$，使得当 $\tau\leqslant\tau_1$ 时 $\lambda(\tau)\geqslant\gamma u$，而当 $\tau>\tau_1$ 时 $\lambda(\tau)<\gamma u$（若 $\lambda<\gamma u$，第一个范围是 $\{0\}$，那里没有要断言的东西）。我们证明 $\varphi$ 在这两个范围中的每一个上 Lipschitz 连续，且 $\varphi'\leqslant-2(1-\delta)k$ 几乎处处成立。这就蕴含该引理。

*范围 $\tau\leqslant\tau_1$。* 在这个范围上 $\varphi(\tau)=kx(\tau)h(\rho(\tau))$，其中 $h(v):=v\mathcal{G}(v)$、$\rho(\tau):=\lambda(\tau)/x(\tau)>0$。这里
$$\rho(\tau)-\rho(0)=\frac{\tau(\lambda-(1-\delta)x)}{x(x-\tau)}\leqslant0,\qquad \rho'(\tau)=\frac{\lambda-(1-\delta)x}{(x-\tau)^2}<0,$$
因为 $\lambda\leqslant\tfrac15x<(1-\delta)x$。于是 $\rho$ 是一个递减的 $C^1$ 微分同胚，其像含于 $(0,\tfrac15]$ 中的某个区间。函数 $h$ 在 $(0,\infty)$ 上局部 Lipschitz 连续，且几乎处处 $h'=\mathcal{G}-g$，而 $\rho$ 下零集的原像仍是零集。因此 $\varphi$ 是 Lipschitz 连续的；并且对几乎所有的 $\tau$，利用 $x(\tau)\rho'(\tau)=\rho(\tau)-(1-\delta)$，有
$$\varphi'(\tau)=-k\big(h(\rho)+h'(\rho)\rho-(1-\delta)\big)=-k\big(\rho g(\rho)+(1-\delta)(\mathcal{G}(\rho)-g(\rho))\big)\leqslant-2(1-\delta)k,$$
因为 $g\geqslant0$，且 $\mathcal{G}-g\geqslant2$ 在 $(0,\tfrac15]$ 上几乎处处成立。

*范围 $\tau\geqslant\tau_1$。* 这里 $\varphi(\tau)=k\lambda(\tau)\mathcal{G}(w(\tau))$，其中 $w(\tau):=\gamma u/x(\tau)\in(0,u]\subseteq(0,\tfrac15]$，是递增的 $C^1$ 函数且 $w'(\tau)=w(\tau)/x(\tau)$。如前，$\varphi$ 是 Lipschitz 连续的，并且对几乎所有的 $\tau$ 有
$$\varphi'(\tau)=-(1-\delta)k\mathcal{G}(w)-k\lambda(\tau)\frac{g(w)}{x(\tau)}\leqslant-(1-\delta)k\mathcal{G}(w)\leqslant-2(1-\delta)k.$$

对 §8.1 的势函数，这些假设以 $u=u_{\Theta}$ 成立：函数 $\mathcal{G}$ 非增且局部 Lipschitz 连续，由引理 8.1(ii) 在 $(0,\tfrac15]$ 上有 $\mathcal{G}\geqslant\Psi(\tfrac15)>2$ 且 $\mathcal{G}-g>2$ 几乎处处成立，并且由 (8.3) 有 $u_{\Theta}<\tfrac1{16}$。□

#### 8.3. 归纳（The induction）

下述命题是本节的要结果。它借助势函数 $\Phi$ 来界定 §3 中的量 $D(X,W)$。

**命题 8.3.** 设 $\eta$ 相对于 $k$、$\Theta$、$\delta_0$、$\varepsilon_2$、$\gamma$ 与 $\varepsilon$ 足够小。则对所有充分大的 $P$ 有
$$D(P^x,P^{\lambda})\leqslant P^{4k\gamma+2\varepsilon+\Phi(x,\lambda)}\qquad(\gamma\leqslant x\leqslant1,\ \lambda\geqslant0).$$

证明是对和的长度 $X=P^x$ 的归纳；更确切地说，是对下面定义的整数 $n(x)$ 的归纳，它计算把 $x$ 降到 $4\gamma$ 以下所需的因子 $1-\frac1k$ 的个数。引理 6.1 的每次应用都把它第一项中的和缩短至少一个因子 $X^{-1/k}$，而它第二项中的和可能只比 $X$ 略短；后者的贡献通过一个两边都出现待估量的界来吸收。设 $C_3\geqslant1$ 使得引理 7.1 的界在 $z_*:=z_c$ 时取形式 $D(P^x,P^{\lambda})\leqslant C_3P^{k\lambda\Psi(z)+\varepsilon}$，并设 $\eta$ 小到使该引理成立。置
$$\Upsilon:=1152\,L^3(3k^2)^{\omega_1}(16L)^{k\mathcal{G}_{\gamma}}.$$
对 $x>0$ 令 $n(x):=1+\max\big\{0,\lceil\log(x/(4\gamma))/c_k\rceil\big\}$，其中 $c_k:=-\log(1-\tfrac1k)$。则 $n$ 非减，$x\leqslant4\gamma$ 时 $n(x)=1$，且 $n(1)\leqslant H_1:=2+\lfloor k\log\frac1{4\gamma}\rfloor$，并且
$$n(x')\leqslant n(x)-1\qquad\text{只要 }4\gamma<x\leqslant1\text{ 且 }0<x'\leqslant(1-\tfrac1k)x.\tag{8.6}$$
事实上 $n(x)\geqslant2$，且若 $x'>4\gamma$，则 $\log(x'/(4\gamma))/c_k\leqslant\log(x/(4\gamma))/c_k-1$。对 $m\geqslant1$ 令
$$B_m:=\sup\big\{D(P^x,P^{\lambda})P^{-4k\gamma-\varepsilon-\Phi(x,\lambda)}:\gamma\leqslant x\leqslant1,\ n(x)\leqslant m,\ \lambda\geqslant0\big\}.$$
由于 $D(P^x,P^{\lambda})\leqslant P^{kx}$ 且 $\Phi\geqslant0$，有 $B_m\leqslant P^k<\infty$；且 $B_m$ 关于 $m$ 非减。

**引理 8.4.** 对所有充分大的 $P$ 有 $B_1\leqslant1$，并且对 $m\geqslant2$ 一致地有
$$B_m\leqslant\max\big\{C_3,\ \Upsilon B_{m-1}+\tfrac12B_m\big\}.$$
证明中对 $P$ 的要求只依赖于 §3.1 的参数，而不依赖于 $m$、$x$ 或 $\lambda$；正是这种一致性使命题 8.3 推导中的迭代合法。常数 $C_3$ 可以依赖于 $\eta$，但不依赖于 $P$。

**命题 8.3 的推导.** 由于 $B_m<\infty$，引理 8.4 给出 $B_m\leqslant\max\{C_3,2\Upsilon B_{m-1}\}$，从而 $B_{H_1}\leqslant C_3(2\Upsilon)^{H_1}$，因为 $C_3,\Upsilon\geqslant1$。这里 $H_1$ 只依赖于 $k$ 与 $\gamma$，而
$$\log\Upsilon\leqslant\log1152+3\log L+\frac{L\log(3k^2)}{6\log L}+k\mathcal{G}_{\gamma}\log(16L)=o(L).$$
于是对大的 $P$ 有 $B_{H_1}\leqslant P^{\varepsilon}$，且对 $\gamma\leqslant x\leqslant1$ 有 $D(P^x,P^{\lambda})\leqslant B_{H_1}P^{4k\gamma+\varepsilon+\Phi(x,\lambda)}$。□

**引理 8.4 的证明.** 设 $\gamma\leqslant x\leqslant1$ 与 $\lambda\geqslant0$，设 $m\geqslant n(x)$，并置 $X:=P^x$、$W:=P^{\lambda}$、$z:=\lambda/x$ 与 $j:=n(x)$。我们要证明 $D(X,W)P^{-4k\gamma-\varepsilon-\Phi(x,\lambda)}$ 在 $j=1$ 时至多为 $1$，而在 $j\geqslant2$ 时至多为 $\max\{C_3,\Upsilon B_{j-1}+\tfrac12B_j\}$。

*情形 1：$x\leqslant4\gamma$。* 则 $D(X,W)\leqslant X^k\leqslant P^{4k\gamma}$。这覆盖 $j=1$。

*情形 2：$x>4\gamma$ 且 $z\geqslant z_c$。* 则由 (8.3) 有 $\lambda\geqslant z_c\gamma>\gamma u_{\Theta}$，于是 $\Phi(x,\lambda)=k\lambda\mathcal{G}(z)$；当 $z\geqslant\tfrac12$ 时它是 $kx$，否则是 $k\lambda\Psi(z)$。因此当 $z\leqslant\tfrac12$ 时由引理 7.1、当 $z>\tfrac12$ 时由平凡界，得 $D(X,W)\leqslant C_3P^{\Phi(x,\lambda)+\varepsilon}$。

*情形 3：$x>4\gamma$ 且 $z<z_c$。* 则 $j\geqslant2$。令 $\theta:=\theta(z)$，由 (8.2) 有 $\theta_0\leqslant\theta\leqslant\Theta$，特别地 $\theta\geqslant\tfrac32$。由 (8.1)，并因为 $2\varepsilon\leqslant\delta_0\sigma(\Theta)$，有
$$W^2=X^{2z}\leqslant X^{(1-\eta_k(\theta))\sigma(\theta)-2\varepsilon},$$
而由于 $z<z_c<\tfrac1{10}$ 有 $W\leqslant X^{1/10}\leqslant X^{1/9}$。于是引理 6.1 适用；设 $\mathcal{D}$、$\mathcal{E}$、$S_D$ 与 $N_W$ 如那里，并对 $d\in\mathcal{D}$ 置 $y_d:=\log d/L$。则
$$\frac{\theta x}{(1+\varepsilon_2)k}\leqslant y_d\leqslant\frac{\theta x}{k}\leqslant\frac x2.\tag{8.7}$$

*(6.1) 的第二项。* 设 $e\in\mathcal{E}$ 且 $W_e:=2We^{-2/3}$。关于 $e$ 的项除非 $W_e\geqslant1$ 否则为零。设 $W_e\geqslant1$，并置 $y_e:=\log e/L$、$\lambda':=\lambda+\log2/L$ 与 $\lambda_e:=\log W_e/L=\lambda'-\tfrac23y_e\geqslant0$。则 $y_e\leqslant\tfrac32\lambda'$，且 $\lambda'\leqslant z_cx+\log2/L\leqslant\tfrac15x$，于是 $x-y_e\geqslant\tfrac7{10}x>\gamma$ 且 $n(x-y_e)\leqslant j$。由 $B_j$ 的定义，并利用引理 8.2 取 $\delta=\tfrac13$、$t=y_e$，有
$$D\Big(\frac Xe,W_e\Big)\leqslant B_jP^{4k\gamma+\varepsilon+\Phi(x-y_e,\lambda'-\frac23y_e)}\leqslant B_jP^{4k\gamma+\varepsilon+\Phi(x,\lambda')}e^{-4k/3}.$$
由引理 8.1(ii)，有 $\Phi(x,\lambda')\leqslant\Phi(x,\lambda)+k\mathcal{G}_{\gamma}\log2/L$。每个 $e\in\mathcal{E}$ 都超过 $p_0=L^3$，且 $k\geqslant37>3$，因此
$$\sum_{e\in\mathcal{E}}e^kD\Big(\frac Xe,W_e\Big)\leqslant2^{k\mathcal{G}_{\gamma}}B_jP^{4k\gamma+\varepsilon+\Phi(x,\lambda)}\sum_{l>L^3}l^{-k/3}\leqslant\tfrac12B_jP^{4k\gamma+\varepsilon+\Phi(x,\lambda)}\tag{8.8}$$
对大的 $P$ 成立。

*(6.1) 的第一项。* 固定 $l<N_W$ 与 $d\in\mathcal{D}$。由 (8.7) 有 $x-y_d\geqslant\tfrac x2>2\gamma$，且 $x-y_d\leqslant(1-\tfrac1k)x$，因为 $\theta/(1+\varepsilon_2)\geqslant\tfrac{1.5}{1.01}>1$；故由 (8.6) 有 $n(x-y_d)\leqslant j-1$。取 $\mu:=\log2^{l+1}/L$，这给出
$$D\Big(\frac Xd,2^{l+1}\Big)\leqslant B_{j-1}P^{4k\gamma+\varepsilon+\Phi(x-y_d,\mu)}.$$
由于 $2^{l+1}\leqslant2N_W\leqslant\max\{2,8WS_D\}$ 且 $S_D\leqslant1+\log A_2\leqslant2L$，我们有
$$\mu\leqslant\lambda^+:=\lambda+\frac{\log(16L)}{L},\qquad \frac{\lambda^+}{x-y_d}\leqslant2z+\frac{2\log(16L)}{4\gamma L}\leqslant\frac15$$
对大的 $P$ 成立，因为由 $z_c$ 的定义有 $2z<2z_c<\tfrac15-\tfrac12\varepsilon_2$。于是由引理 8.1(ii)，函数 $\mu\mapsto\Phi(x-y_d,\mu)-\mu$ 在 $[0,\lambda^+]$ 上非减。因此，再次利用引理 8.1(ii)，然后利用由 (8.7) 可应用的引理 8.1(iii)，有
$$3\lambda-\mu+\Phi(x-y_d,\mu)\leqslant2\lambda+\Phi(x-y_d,\lambda^+)\leqslant2\lambda+\Phi(x-y_d,\lambda)+\frac{k\mathcal{G}_{\gamma}\log(16L)}{L}\leqslant\Phi(x,\lambda)+\frac{k\mathcal{G}_{\gamma}\log(16L)}{L}.$$
由于 $W^3/2^l=2P^{3\lambda-\mu}$，(6.1) 第一项中的被加项至多为 $2(16L)^{k\mathcal{G}_{\gamma}}B_{j-1}P^{4k\gamma+\varepsilon+\Phi(x,\lambda)}/d$。现在 $N_W\leqslant3L$ 且 $S_D\leqslant2L$，而 $C_1(\omega_1)=16k^{\omega_1}(2k+1)^{\omega_1}\leqslant16(3k^2)^{\omega_1}$，于是 (6.1) 的第一项至多为
$$2\cdot3L\cdot16(3k^2)^{\omega_1}\cdot3L\cdot2L\cdot2(16L)^{k\mathcal{G}_{\gamma}}B_{j-1}P^{4k\gamma+\varepsilon+\Phi(x,\lambda)}=\Upsilon B_{j-1}P^{4k\gamma+\varepsilon+\Phi(x,\lambda)}.\tag{8.9}$$
由 (6.1)、(8.8) 与 (8.9)，在情形 3 中有 $D(X,W)\leqslant(\Upsilon B_{j-1}+\tfrac12B_j)P^{4k\gamma+\varepsilon+\Phi(x,\lambda)}$。这就证明了该引理。□

**推论 8.5.** 设 $\eta$ 如命题 8.3。设 $r>0$ 与 $\Delta\geqslant0$ 为实数，满足
$$kz\mathcal{G}(z)\leqslant rz+\Delta\qquad(0<z\leqslant1).\tag{8.10}$$
则对 $1\leqslant X\leqslant P$ 与 $a\in\mathcal{W}(X)$ 一致地有
$$\int_{\mathbb{T}}|F_a(\alpha)|^r\mathrm{d}\alpha\ll X^{r-k+\Delta}P^{4k\gamma+3\varepsilon},$$
其中隐含常数还依赖于 $r$；特别地
$$\int_{\mathbb{T}}|f(\alpha)|^r\mathrm{d}\alpha\ll P^{r-k+\Delta+4k\gamma+3\varepsilon}.$$
当数 $b>0$ 与 $r>0$ 满足 $r\geqslant k(\mathcal{G}(u_{\Theta})+a_*)$ 时，(8.10) 以 $\Delta=b$ 成立，其中
$$a_*:=c_{\Theta}\log\frac{kc_{\Theta}u_{\Theta}}{eb},\tag{8.11}$$
且 $c_{\Theta}$ 如 (8.4)。

**证明.** 由于 $\mathcal{G}(1)=1$，假设 (8.10) 蕴含 $\Delta\geqslant k-r$，于是 $X^{r-k+\Delta}\geqslant1$。设 $X=P^x\leqslant P$ 且 $a\in\mathcal{W}(X)$。若 $x<\gamma$，则
$$\int|F_a|^r\leqslant X^r=X^{r-k+\Delta}X^{k-\Delta}\leqslant X^{r-k+\Delta}P^{k\gamma}.$$
设 $x\geqslant\gamma$，并设 $0<\lambda\leqslant x$、$z:=\lambda/x$。由于 $\mathcal{G}$ 非增，假设 (8.10) 给出
$$\Phi(x,\lambda)\leqslant k\lambda\mathcal{G}(z)=x\cdot kz\mathcal{G}(z)\leqslant r\lambda+\Delta x.$$
于是由命题 8.3，有
$$\mathrm{meas}\{\alpha:|F_a(\alpha)|\geqslant XP^{-\lambda}\}\leqslant X^{-k}P^{4k\gamma+2\varepsilon+r\lambda+\Delta x}\qquad(0\leqslant\lambda\leqslant x).$$
对 $\lambda<0$，左端的集合为空，因为 $|F_a|\leqslant X$；而对 $\lambda>x$，其测度至多为 $1$。因此
$$\int_{\mathbb{T}}|F_a|^r\mathrm{d}\alpha=rL\int_{-\infty}^{\infty}(XP^{-\lambda})^r\mathrm{meas}\{\alpha:|F_a(\alpha)|\geqslant XP^{-\lambda}\}\,\mathrm{d}\lambda\leqslant rLX^{r-k+\Delta}P^{4k\gamma+2\varepsilon}+1,$$
并且 $1\leqslant X^{r-k+\Delta}$。对第二个断言，设 $b>0$ 且 $r\geqslant k(\mathcal{G}(u_{\Theta})+a_*)$。由引理 8.1(iv)，对 $0<z\leqslant1$ 有
$$kz\mathcal{G}(z)-rz\leqslant kz\big(\mathcal{G}(z)-\mathcal{G}(u_{\Theta})-a_*\big)\leqslant kz\Big(c_{\Theta}\log\frac{u_{\Theta}}{z}-a_*\Big)\leqslant\frac{kc_{\Theta}u_{\Theta}}{e}e^{-a_*/c_{\Theta}}=b,$$
第三个表达式在 $z>0$ 上的最大值在 $z=u_{\Theta}e^{-1-a_*/c_{\Theta}}$ 处取到。□

推论 8.5 的要点是：$r$ 不必超过 $k\sup\mathcal{G}$（它是无穷大）；$\Phi(x,\lambda)$ 超过 $r\lambda$ 的部分至多为 $bx$，而因子 $P^b$ 将在劣弧上从光滑 Weyl 和的 Weyl 型界中收回（§9）。当 $b>kc_{\Theta}u_{\Theta}/e$ 时数 $a_*$ 为负，此时 $r$ 可以小于 $k\mathcal{G}(u_{\Theta})$；这之所以可能，是因为由引理 8.1(iv)，函数 $\mathcal{G}$ 在 $z>u_{\Theta}$ 时也位于其尾部 (8.4) 之下。对系数的一致性是 §§9 与 11 所需的：在 §9 中用于和 $f(\cdot;P,R')$（$R'<R$），在 §11 中则因为 [11] 的大筛法估计要求容许指数对系数一致成立（引理 9.1）。与光滑 Weyl 和已知的矩（即 (7.1)）相比，当 $k$ 大时增益很大：对接近 $C_0k$ 的 $r$，(7.1) 中的指数是 $k\mathfrak{d}(C_0k)=0.0049k$，而推论 8.5 对每个 $r\geqslant k(\mathcal{G}(u_{\Theta})+a_*(b))$ 给出指数 $b+4k\gamma+3\varepsilon$。对给定的阶 $r$，该推论允许
$$b=b(r)=\frac{kc_{\Theta}u_{\Theta}}{e}\exp\Big(-\frac{r/k-\mathcal{G}(u_{\Theta})}{c_{\Theta}}\Big),$$
它随 $r$ 增大而趋于 $0$，但当 $\Theta$ 小时趋于 $0$ 很慢。例如，在 $r=C_0k$ 且 $\Theta=\Theta^{\sharp}(k)$ 时，在极限 $\delta_0,\varepsilon_2\to0$ 下，$k=37$ 时 $b(C_0k)=0.118$，而 $k\mathfrak{d}(C_0k)=0.181$；$k=1000$ 时 $b(C_0k)=0.0083$，而后者为 $4.90$。