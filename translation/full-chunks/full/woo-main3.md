### 10. 界的求值（Evaluation of the bound）

本节把定义 2.1 中的函数显式化，由定理 2.3 推出定理 1.1 与 1.2，由定理 2.4 推出定理 1.3，并由定理 2.5 推出定理 1.4 与推论 2.6。

#### 10.1. 函数 $\sigma$、$\theta^*$ 与 $I$（The functions $\sigma$, $\theta^*$ and $I$）

我们首先给出 $\varsigma$ 的单调性以及 $\theta^*$ 的封闭公式。

**引理 10.1.** (i) 函数 $\varsigma$ 在 $[1,\infty)$ 上连续且非增，故 $\sigma=\varsigma$。它在 $[1,\tfrac72]$ 上以及每个区间 $[D-\tfrac1D,\tfrac{(D+1)^2}{D+2}]$（$D\geqslant4$）上严格递减，在 $[\tfrac72,\tfrac{15}{4}]$ 上以及每个区间 $[\tfrac{(D+1)^2}{D+2},D+1-\tfrac1{D+1}]$（$D\geqslant4$）上为常数。

(ii) 有
$$\theta^*(s)=\begin{cases}
2-2s, & \tfrac14\leqslant s\leqslant\tfrac12,\\[2pt]
3-6s, & \tfrac18\leqslant s\leqslant\tfrac14,\\[2pt]
4-14s, & \tfrac1{16}\leqslant s\leqslant\tfrac18,\\[2pt]
5-30s, & \tfrac1{20}<s\leqslant\tfrac1{16},\\[2pt]
D+1-(D+1)^2s, & \tfrac1{(D+1)(D+2)}<s\leqslant\tfrac1{D(D+1)},\quad D\geqslant4.
\end{cases}$$

**证明.** (i) 定义 2.1 中的每一支都是斜率至多为 $0$ 的线性函数，且相邻两支在公共端点处相等。例如 $(5-U)/30=\tfrac1{20}$ 当 $U=\tfrac72$；函数 $(D+1-U)/(D+1)^2$ 在 $U=D-\tfrac1D$ 处等于 $\tfrac1{D(D+1)}$，在 $U=\tfrac{(D+1)^2}{D+2}$ 处等于 $\tfrac1{(D+1)(D+2)}$；而对 $D=4$，它在 $D-\tfrac1D=\tfrac{15}{4}$ 处的值是 $\tfrac1{20}$。最后一支的右端点 $D+1-\tfrac1{D+1}$ 是以 $D+1$ 代替 $D$ 后的倒数第二支的左端点，在公共端点处的值是 $\tfrac1{(D+1)(D+2)}$。于是最后两支的取值范围，当 $D=4,5,\ldots$ 依次取遍时，覆盖 $[\tfrac{15}{4},\infty)$。

(ii) 这可由 (i) 对每个递减支取反函数得到；在取值 $s$ 所落在的常值区间上，$\theta^*(s)$ 取该区间的右端点，当 $s=\tfrac1{20}$ 时它是 $\tfrac{15}{4}$，当 $s=\tfrac1{D(D+1)}$（$D\geqslant5$）时它是 $D-\tfrac1D$。□

**引理 10.2.** (i) 对每个整数 $N\geqslant4$ 有
$$I\Big(\frac1{N(N+1)}\Big)=\sum_{D\geqslant N}\frac1{D+1}\log\frac{D+1}{D-1}\qquad\text{且}\qquad \frac2N\leqslant I\Big(\frac1{N(N+1)}\Big)\leqslant\frac1{N-1}+\frac1N.$$

(ii) 若 $\theta^*(t)=A-Bt$ 对 $s_1<t\leqslant s_2$ 成立，则
$$I(s_2)-I(s_1)=\frac1A\log\frac{s_2(A-Bs_1)}{s_1(A-Bs_2)}.$$
特别地，在 (i) 给出 $I(\tfrac1{20})$ 的情况下，有
$$I\big(\tfrac1{16}\big)-I\big(\tfrac1{20}\big)=\frac15\log\frac75,\qquad I\big(\tfrac18\big)-I\big(\tfrac1{16}\big)=\frac14\log\frac{25}{9},$$
并且 $I(s)-I(\tfrac18)=\frac13\log\frac{18s}{3-6s}$ 对 $\tfrac18\leqslant s\leqslant\tfrac14$ 成立。

(iii) 对 $\tfrac1{16}\leqslant w\leqslant\tfrac1{10}$ 有 $I(2w)=\Lambda-\frac13\log\frac{3-12w}{18w}$，其中 $\Lambda$ 如 (1.2) 中那样。特别地 $I(\tfrac15)=\Lambda$。

**证明.** (ii) 中的第一个公式由 $\int\frac{\mathrm{d}t}{t(A-Bt)}=\frac1A\log\frac{t}{A-Bt}$ 得出，其余公式由引理 10.1(ii) 得出。对 $D\geqslant4$，区间 $\tfrac1{(D+1)(D+2)}<t\leqslant\tfrac1{D(D+1)}$ 上 $A=D+1$、$B=(D+1)^2$，其贡献为
$$\frac1{D+1}\log\Big(\frac{D+2}{D}\cdot\frac{1-\frac1{D+2}}{1-\frac1D}\Big)=\frac1{D+1}\log\frac{D+1}{D-1},$$
对 $D\geqslant N$ 求和便给出 (i) 中的级数。(i) 中的界由不等式 $2x\leqslant\log\frac{1+x}{1-x}\leqslant\frac{2x}{1-x^2}$（$0\leqslant x<1$）取 $x=\tfrac1D$ 得出：一般项介于 $\frac2{D(D+1)}=\frac2D-\frac2{D+1}$ 与 $\frac2{(D-1)(D+1)}=\frac1{D-1}-\frac1{D+1}$ 之间。最后，(iii) 由把 (ii) 中的增量相加得到：对 $s=\tfrac15$，它们给出 (1.2) 中的三个对数，而对 $s=2w$，最后一个对数被换成 $\frac13\log\frac{3-12w}{36w}=\frac13\log2-\frac13\log\frac{3-12w}{18w}$。□

数值上，和 $\sum_{D\geqslant4}\frac1{D+1}\log\frac{D+1}{D-1}$ 等于 $0.504248\ldots$，于是 $\Lambda=1.058004\ldots$，而 $C_0=2+\log9+2\Lambda=6.313234\ldots$。

**引理 10.3.** 对每个实数 $\Theta\geqslant\tfrac72$ 有 $\sigma(\Theta)\leqslant1/(\Theta(\Theta+1))$ 且 $T(\Theta)\geqslant2/(\Theta+\tfrac54)$。

**证明.** 由引理 10.1(i)，存在整数 $D\geqslant4$ 使下列之一成立：或者 $\tfrac{D^2}{D+1}\leqslant\Theta\leqslant D-\tfrac1D$ 且 $\sigma(\Theta)=\tfrac1{D(D+1)}$；或者 $D-\tfrac1D\leqslant\Theta\leqslant\tfrac{(D+1)^2}{D+2}$ 且 $\sigma(\Theta)=(D+1-\Theta)/(D+1)^2\geqslant\tfrac1{(D+1)(D+2)}$。在第一种情形 $\Theta(\Theta+1)<D(D+1)$，且由引理 10.2(i) 有 $T(\Theta)=I(\tfrac1{D(D+1)})\geqslant\tfrac2D\geqslant\tfrac2{\Theta+1}>\tfrac2{\Theta+5/4}$，因为 $D\leqslant\Theta+1$。在第二种情形令 $x:=(D+1-\Theta)/(D+1)$，于是 $\tfrac1{D+2}\leqslant x\leqslant\tfrac1D$ 且 $\Theta=(D+1)(1-x)$。此时
$$\sigma(\Theta)\Theta(\Theta+1)=(1-x)\cdot x\big(D+2-(D+1)x\big)\leqslant\frac{D+1}{D+2}\cdot\frac{D^2+D-1}{D^2}<1,$$
因为函数 $x\mapsto x\big(D+2-(D+1)x\big)$ 在 $[0,\tfrac1D]$ 上递增。此外
$$T(\Theta)\geqslant I\Big(\frac1{(D+1)(D+2)}\Big)\geqslant\frac2{D+1}\geqslant\frac2{\Theta+\frac54},$$
因为 $D+1\leqslant\Theta+1+\tfrac1D\leqslant\Theta+\tfrac54$。□

**引理 10.4.** 设 $k>0$ 与 $\Theta>\tfrac95$ 为实数，且 $\eta_k(\Theta)<1$。令 $t_0=\tfrac95$、$t_1=\tfrac94$、$t_2=\tfrac{25}{8}$、$t_3=6$，$\kappa_1=4$、$\kappa_2=8$、$\kappa_3=10$。若 $\Theta\leqslant6$，则取 $t'_i:=\min\{t_i,\Theta\}$，有
$$R_k(\Theta)=\sum_{\substack{1\leqslant i\leqslant3\\ t_{i-1}<\Theta}}\frac{\kappa_i}{k}\log\frac{t'_i(k-\kappa_it_{i-1})}{t_{i-1}(k-\kappa_it'_i)}+\sum_{\substack{1\leqslant i\leqslant2\\ t_i<\Theta}}\frac1{t_i}\log\frac{k-\kappa_it_i}{k-\kappa_{i+1}t_i}.$$
若 $\Theta>6$，则取 $a_k:=\sqrt{k+4}-2$，有
$$\begin{aligned}R_k(\Theta)&=R_k(6)+\int_6^{\Theta}\frac{(2\theta+4)\,\mathrm{d}\theta}{\theta(k-\theta^2-4\theta)}\\ &=R_k(6)+\frac4k\log\frac{\Theta}{6}+\frac1{a_k}\log\frac{a_k-6}{a_k-\Theta}+\frac1{a_k+4}\log\frac{a_k+4+\Theta}{a_k+10}.\end{aligned}$$
此外，对 $k>60$（即 $\eta_k(6)<1$ 的范围），数 $kR_k(6)$ 是 $k$ 的递减函数，且当 $k\geqslant5000$ 时 $kR_k(6)<16.14$。

**证明.** 在 $(t_{i-1},t_i]$ 上有 $-\log(1-\eta_k(\theta))=-\log(1-\kappa_i\theta/k)$，其微分为 $\tfrac{\kappa_i\,\mathrm{d}\theta}{k-\kappa_i\theta}$，而 $\int\frac{\kappa\,\mathrm{d}\theta}{\theta(k-\kappa\theta)}=\frac{\kappa}{k}\log\frac{\theta}{k-\kappa\theta}$。在 $t_i$（$i\leqslant2$）处函数跳跃 $\log\frac{k-\kappa_it_i}{k-\kappa_{i+1}t_i}$；它在 $t_3=6$ 处连续，那里 $\max\{10,\theta+4\}=10$。数 $a=a_k$ 是 $a(a+4)=k$ 的正根。对 $\theta\geqslant6$ 有 $1-\eta_k(\theta)=(k-\theta^2-4\theta)/k$，它等于 $(a-\theta)(a+4+\theta)/k$，并且
$$\frac{2\theta+4}{\theta(a-\theta)(a+4+\theta)}=\frac4k\cdot\frac1\theta+\frac1a\cdot\frac1{a-\theta}+\frac1{a+4}\cdot\frac1{a+4+\theta},$$
这就给出 $\Theta>6$ 时的公式。$kR_k(6)$ 的每个加项都随 $k$ 增大而减小：这对第一个和是显然的，而对跳跃项则由下述事实得出：当 $b>a>0$ 时，$y\mapsto y\log(1+\tfrac{a}{y-b})$ 对 $y>b$ 递减。最后 $5000R_{5000}(6)=16.136\ldots$。□

#### 10.2. 中等 $k$（Moderate $k$）

对 $k\geqslant37$ 令
$$\Theta_{\max}(k):=\begin{cases}\min\{\tfrac{k}{16},\tfrac{25}{8}\}, & 37\leqslant k\leqslant62,\\[2pt] \tfrac{k}{20}, & k\geqslant63,\end{cases}\qquad \Theta^{\sharp}(k):=\min\big\{\Theta_{\max}(k),\tfrac9{10}a_k\big\},$$
其中 $a_k=\sqrt{k+4}-2$ 是 $a(a+4)=k$ 的正根，如引理 10.4 中那样。于是 $\Theta_{\max}(k)$ 是满足 $\Theta\leqslant\varpi(\Theta)k$ 的最大数 $\Theta$，且每个 $\Theta\in[\tfrac94,\Theta_{\max}(k)]$ 都具有这一性质。此外 $\Theta^{\sharp}(k)\geqslant\tfrac94$，因为 $\Theta_{\max}(k)\geqslant\tfrac{37}{16}$ 且 $\tfrac9{10}a_{37}>\tfrac94$；而对 $\Theta=\Theta^{\sharp}(k)$ 有 $\Theta(\Theta+4)<a_k(a_k+4)=k$。因此 $\Theta^{\sharp}(k)$ 对每个 $k\geqslant37$ 都是容许的。当 $k\leqslant252$ 时 $\Theta^{\sharp}(k)=\Theta_{\max}(k)$，当 $k\geqslant252$ 时 $\Theta^{\sharp}(k)=\tfrac9{10}a_k$：对 $k\leqslant62$ 有 $\Theta_{\max}(k)\leqslant\tfrac{25}{8}<\tfrac9{10}a_{37}$，而函数 $k/20-\tfrac9{10}a_k$ 在 $k=252$ 处为零，在 $k\leqslant77$ 时递减、在 $k\geqslant77$ 时递增。因子 $\tfrac9{10}$ 由下面的命题 10.7 提示。我们记
$$B(k,\Theta):=C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta)+\frac1k,$$
于是定理 2.3 断言：对容许的 $\Theta$ 有 $G(k)\leqslant\lfloor kB(k,\Theta)\rfloor$。

**命题 10.5.** 对 $37\leqslant k\leqslant5000$ 令 $B^{\sharp}(k):=B(k,\Theta^{\sharp}(k))$，$G^{\sharp}(k):=\lfloor kB^{\sharp}(k)\rfloor$。
(i) 有 $B^{\sharp}(37)\leqslant7.3898$ 与 $G^{\sharp}(37)=273$，且对 $k\geqslant38$ 有 $B^{\sharp}(k)\leqslant7.3567$。
(ii) 对 $k\geqslant76$ 有 $B^{\sharp}(k)<7$；而对 $k\geqslant243$ 有 $G^{\sharp}(k)<6.5k$，对 $k\geqslant806$ 有 $G^{\sharp}(k)<6.4k$。
(iii) 对所有 $k$ 有 $G^{\sharp}(k)<C_0k+7\sqrt{k}$；此外对 $k\geqslant132$ 有 $G^{\sharp}(k)<C_0k+4\sqrt{k}$，对 $k\geqslant215$ 有 $G^{\sharp}(k)<C_0k+3\sqrt{k}$。

**证明.** 由引理 10.1–10.4，数 $B^{\sharp}(k)$ 由初等函数给出的封闭表达式确定，唯一的例外是引理 10.2(i) 中的级数，而那里所陈述的不等式控制了它的尾部。我们对 $k$ 的全部 $4964$ 个取值作了计算（见 §10.4）。$B^{\sharp}$ 的最大值是 $7.38976$，在 $k=37$ 处取得；$k\geqslant38$ 时的最大值是 $7.35659$，在 $k=38$ 处取得。$76\leqslant k\leqslant5000$ 上的最大值是 $6.98943$，在 $k=76$ 处取得；此外对 $243\leqslant k\leqslant5000$ 有 $6.5k-G^{\sharp}(k)\geqslant12$，对 $806\leqslant k\leqslant5000$ 有 $6.4k-G^{\sharp}(k)\geqslant15$。$(G^{\sharp}(k)-C_0k)/\sqrt{k}$ 的最大值是 $6.5849$，在 $k=63$ 处取得，那里 $G^{\sharp}(k)=450$ 而 $C_0k+7\sqrt{k}=453.29\ldots$；$132\leqslant k\leqslant5000$ 上的最大值是 $3.9736$，在 $k=132$ 处取得；$215\leqslant k\leqslant5000$ 上的最大值是 $2.9888$，在 $k=217$ 处取得。□

为说明这一计算，取 $k=37$，于是 $\Theta^{\sharp}=\tfrac{37}{16}$，而 $h_k=\tfrac15$、$\eta_k(\Theta^{\sharp})=\tfrac12$。此时 $\sigma(\Theta^{\sharp})=\tfrac{27}{224}$，引理 10.2 与 10.4 给出
$$T=\Lambda-\frac13\log2-\frac14\log\frac{25}{9}+\frac14\log\frac{50\sigma}{4-14\sigma}=0.81101\ldots,$$
$$R_k=\frac4{37}\log\frac{149}{112}+\frac49\log\frac{28}{19}+\frac8{37}\log\frac{19}{18}=0.21488\ldots,$$
且 $C(\tfrac15)=6.55789\ldots$。(2.3) 中的数 $y_k(\Theta^{\sharp})$ 是 $\tfrac14\cdot\tfrac{27}{224}\cdot9.027901\cdot37=10.0657\ldots$，于是 $W_k=\tfrac{32}{37}\log10.0657\ldots=1.99708\ldots$。把每一项舍入到五位小数，合起来得到
$$B=6.55789-1.62203+0.42978+1.99709+0.02703=7.38976,$$

并且 $G(37)\leqslant\lfloor37B\rfloor=273$。对 $37\leqslant k\leqslant62$，引理 4.4 不进入数 $B^{\sharp}(k)$：那里 $\Theta^{\sharp}(k)\leqslant\tfrac{25}{8}$，而 $C(h_k)-2T(\Theta)$ 只依赖于 $\sigma$ 在 $[1,\Theta]$ 上的值。

**表 3.** 定理 2.3 的界 $G(k)\leqslant\lfloor kB(k,\Theta)\rfloor$（取 $\Theta=\Theta^{\sharp}(k)$），与 (1.1) 比较。

| $k$ | $\Theta$ | $B(k,\Theta)$ | $\lfloor kB\rfloor$ | (1.1) | $k$ | $\Theta$ | $B(k,\Theta)$ | $\lfloor kB\rfloor$ | (1.1) |
|---|---|---|---|---|---|---|---|---|---|
| 37 | 2.3125 | 7.3898 | 273 | 290 | 200 | 10.000 | 6.5333 | 1306 | 1900 |
| 38 | 2.3750 | 7.3566 | 279 | 298 | 215 | 10.750 | 6.5192 | 1401 | 2058 |
| 39 | 2.4375 | 7.3249 | 285 | 307 | 243 | 12.150 | 6.4997 | 1579 | 2356 |
| 40 | 2.5000 | 7.2946 | 291 | 316 | 252 | 12.600 | 6.4951 | 1636 | 2452 |
| 41 | 2.5625 | 7.2656 | 297 | 325 | 500 | 18.405 | 6.4304 | 3215 | 5208 |
| 50 | 3.1250 | 7.0622 | 353 | 406 | 806 | 23.814 | 6.4000 | 5158 | 8780 |
| 62 | 3.1250 | 7.1539 | 443 | 517 | 1000 | 26.717 | 6.3891 | 6389 | 11109 |
| 63 | 3.1500 | 7.1502 | 450 | 526 | 2000 | 38.490 | 6.3628 | 12725 | 23603 |
| 76 | 3.8000 | 6.9894 | 531 | 649 | 5000 | 61.865 | 6.3420 | 31709 | 63588 |
| 100 | 5.0000 | 6.8034 | 680 | 881 | $10^4$ | 88.218 | 6.3325 | 63324 | 134107 |
| 132 | 6.6000 | 6.6632 | 879 | 1199 | $10^5$ | 282.81 | 6.3186 | 631864 | 1571325 |
| 150 | 7.5000 | 6.6137 | 992 | 1382 | $10^6$ | 898.20 | 6.3149 | 6314859 | 18015831 |

#### 10.3. 大 $k$（Large $k$）

对 $k\geqslant5000$，定理 2.3 中依赖于 $\Theta$ 的三项都用 $k$ 的初等函数来估计。

**命题 10.6.** 设 $k\geqslant5000$，$\Theta:=\tfrac9{10}a_k$，其中 $a_k$ 如引理 10.4 中那样。则 $\Theta$ 对 $k$ 是容许的，并且
$$G(k)\leqslant C_0k+c_3\sqrt{k}+4\log k+11,$$
其中
$$c_3:=2\log19-\frac{40}{9}+\frac{20}{9}\log\frac{19\cdot9.027901}{162}=1.5714\ldots.$$
特别地 $G(k)<C_0k+2.5\sqrt{k}$。

**证明.** 记 $a:=a_k$，并注意 $\sqrt{k}\geqslant70.71$。由于 $a+2=\sqrt{k}(1+\tfrac4k)^{1/2}$，我们有 $\sqrt{k}-2<a<\sqrt{k}-2+\tfrac2{\sqrt{k}}<\sqrt{k}-1.97$，特别地 $a>68.71$。我们在 §10.2 中已看到 $\Theta=\Theta^{\sharp}(k)$，且这个数是容许的。由于 $\Theta>6$，有 $\kappa(\Theta)=\Theta+4$；又因 $k=a(a+4)$，故
$$1-\eta_k(\Theta)=\frac{(a-\Theta)(a+4+\Theta)}{k}=\frac{19a+40}{100(a+4)}.$$

*项 $T$.* 由引理 10.3 有
$$\begin{aligned}-2kT(\Theta)&\leqslant-\frac{4k}{\Theta+\tfrac54}=-\frac{40}{9}\cdot\frac{a(a+4)}{a+\tfrac{25}{18}}=-\frac{40}{9}a-\frac{1880}{162}+\frac{47000}{2916(a+\tfrac{25}{18})}\\ &<-\frac{40}{9}\sqrt{k}+\frac{80}{9}-\frac{1880}{162}+0.23<-\frac{40}{9}\sqrt{k}-2.48.\end{aligned}$$

*项 $R_k$.* 由引理 10.4，并利用 $k/a=a+4$，有
$$2kR_k(\Theta)=2kR_k(6)+8\log\frac{\Theta}{6}+2(a+4)\log\frac{a-6}{a-\Theta}+2a\log\frac{a+4+\Theta}{a+10}.$$
这里 $2kR_k(6)<32.28$，且 $8\log\frac{\Theta}{6}<8\log\frac{3\sqrt{k}}{20}=4\log k-8\log\frac{20}{3}<4\log k-15.17$。其次，有 $\frac{a-6}{a-\Theta}=10(1-\tfrac6a)$，故第三项小于
$$2(a+4)\Big(\log10-\frac6a\Big)<2a\log10+8\log10-12<2a\log10+6.43.$$
又 $\frac{a+4+\Theta}{a+10}=\frac{19}{10}\big(1-\frac{150/19}{a+10}\big)$，故第四项小于
$$2a\log\frac{19}{10}-\frac{300}{19}\cdot\frac{a}{a+10}<2a\log\frac{19}{10}-13.78,$$
因为 $\frac{a}{a+10}>\frac{68.71}{78.71}$。最后 $2a\log19<2\sqrt{k}\log19-3.94\log19<2\sqrt{k}\log19-11.60$。合起来
$$2kR_k(\Theta)<2\sqrt{k}\log19+4\log k-1.84.$$

*项 $W_k$.* 由引理 10.3 有 $\sigma(\Theta)\leqslant1/(\Theta(\Theta+1))$。因此
$$y_k(\Theta)\leqslant\frac{9.027901\,a(a+4)}{2}\cdot\frac{19a+40}{100(a+4)}\cdot\frac{100}{9a(9a+10)}=\frac{19\cdot9.027901}{162}\Big(1+\frac{170/171}{a+\tfrac{10}{9}}\Big).$$
取 $L_0:=\log\frac{19\cdot9.027901}{162}=0.05716\ldots$，我们得到 $\log y_k(\Theta)\leqslant L_0+\frac{170}{171a}$；又因 $2k/\Theta=\tfrac{20}{9}(a+4)$，故
$$kW_k(\Theta)=\frac{20}{9}(a+4)\log y_k(\Theta)\leqslant\frac{20}{9}\Big(L_0a+4L_0+\frac{170}{171}+\frac{680}{171a}\Big)<\frac{20}{9}L_0\sqrt{k}+2.60;$$
这里我们用到了 $a<\sqrt{k}-1.97$ 与 $a>68.71$。

由定理 2.3 的第二个不等式，我们有
$$G(k)\leqslant C_0k+k\big(-2T(\Theta)+2R_k(\Theta)+W_k(\Theta)\big)+12.$$
现在这三个估计给出命题中的界，因为 $12-2.48-1.84+2.60<11$。最后 $c_3<1.572$，且
$$1.572\sqrt{k}+4\log k+11<2.5\sqrt{k}\qquad(k\geqslant5000),$$
因为这个不等式对 $k=5000$ 成立，而 $0.928\sqrt{k}-4\log k$ 随 $k$ 递增。□

**命题 10.7.** 设 $0<\lambda<1$ 固定，并令
$$\phi(\lambda):=-\frac4\lambda+2\log\frac{1+\lambda}{1-\lambda}+\frac2\lambda\log\frac{9.027901(1-\lambda^2)}{2\lambda^2}.$$
则 $G(k)\leqslant C_0k+\phi(\lambda)\sqrt{k}+4\log k+O_\lambda(1)$。函数 $\phi$ 在
$$\lambda_0:=(9.027901/11.027901)^{1/2}=0.90478\ldots$$
处取得最小值，并且
$$\phi(\lambda_0)=-\frac4{\lambda_0}+2\log\frac{1+\lambda_0}{1-\lambda_0}=1.57112\ldots,\qquad \phi\big(\tfrac9{10}\big)=c_3=1.57146\ldots.$$

**证明.** 设 $k$ 大，并令 $\Theta:=\lambda\sqrt{k}$。则 $\Theta$ 是容许的，且 $\eta_k(\Theta)=\lambda^2+4\lambda/\sqrt{k}$，而 $a_k=\sqrt{k}-2+O(k^{-1/2})$。我们仿照命题 10.6 的证明。首先，
$$-2kT(\Theta)\leqslant-\frac{4k}{\Theta+\tfrac54}=-\frac{4\sqrt{k}}{\lambda}+O_\lambda(1).$$
其次，有
$$\frac{a_k-6}{a_k-\Theta}=\frac1{1-\lambda}\big(1+O_\lambda(k^{-1/2})\big),\qquad \frac{a_k+4+\Theta}{a_k+10}=(1+\lambda)\big(1+O(k^{-1/2})\big),$$
于是 $2kR_k(\Theta)=2\sqrt{k}\log\frac{1+\lambda}{1-\lambda}+4\log k+O_\lambda(1)$。第三，有 $1-\eta_k(\Theta)\leqslant1-\lambda^2$ 与 $\sigma(\Theta)\leqslant\Theta^{-2}$，故 $y_k(\Theta)\leqslant9.027901(1-\lambda^2)/(2\lambda^2)$，从而
$$kW_k(\Theta)=\frac{2\sqrt{k}}{\lambda}\log y_k(\Theta)\leqslant\frac{2\sqrt{k}}{\lambda}\log\frac{9.027901(1-\lambda^2)}{2\lambda^2}.$$
第一个断言现在由定理 2.3 得出。一个简短的计算给出
$$\phi'(\lambda)=-\frac{2}{\lambda^2}\log\frac{9.027901(1-\lambda^2)}{2\lambda^2},$$
它在 $\lambda<\lambda_0$ 时为负、在 $\lambda>\lambda_0$ 时为正，而对数在 $\lambda_0$ 处为零。这就给出其余的断言。□

于是，在这一阶的精度下，当 $\Theta$ 使项 $W_k(\Theta)$ 消失时界最小；这与定理 2.3 之后的注记一致。

**定理 1.1 与 1.2 的证明.** 对 $k>5000$，由命题 10.6 有 $G(k)<C_0k+2.5\sqrt{k}<6.36k$。对 $37\leqslant k\leqslant5000$，定理 2.3 给出 $G(k)\leqslant G^{\sharp}(k)\leqslant kB^{\sharp}(k)$，而命题 10.5 表明：$G(k)<C_0k+7\sqrt{k}$；若 $k\geqslant132$ 则 $G(k)<C_0k+4\sqrt{k}$；若 $k\geqslant215$ 则 $G(k)<C_0k+3\sqrt{k}$；$G(37)\leqslant273<7.38\cdot37$，且若 $k\geqslant38$ 则 $G(k)\leqslant7.3567k$；若 $k\geqslant76$ 则 $G(k)<7k$；若 $k\geqslant243$ 则 $G(k)<6.5k$；若 $k\geqslant806$ 则 $G(k)<6.4k$。定理 1.1 的最后一个界含于命题 10.6，因为 $c_3<1.572$。最后，对 $k\leqslant36$，界 (1.1) 给出 $G(k)\leqslant\lceil k(\log k+4.20032)\rceil\leqslant7.806k$，该比值在 $k=36$ 时最大，为 $\tfrac{281}{36}$。□

**定理 1.3 的证明.** 令 $Y=k\big(C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta)\big)$，如 §9.2 中那样。对 $37\leqslant k\leqslant5000$ 我们取 $\Theta=\Theta^{\sharp}(k)$。此时 $Y=kB^{\sharp}(k)-1$，而满足 $2\ell>Y$ 的最小整数 $\ell$ 是 $\lceil\tfrac12G^{\sharp}(k)\rceil$，因为 $kB^{\sharp}(k)$ 不是整数：它与整数的距离至少为 $2\cdot10^{-5}$（§10.4）。由命题 10.5 及其证明，有 $Y<7.39k$ 与 $G^{\sharp}(k)\leqslant C_0k+6.59\sqrt{k}$，于是
$$\big\lceil\tfrac12G^{\sharp}(k)\big\rceil\leqslant\tfrac12\big(G^{\sharp}(k)+1\big)\leqslant\tfrac12C_0k+3.295\sqrt{k}+\tfrac12<\tfrac12C_0k+3.5\sqrt{k};$$
注意对 $k\geqslant37$ 有 $0.205\sqrt{k}>\tfrac12$。对 $k\geqslant5000$ 我们取 $\Theta=\tfrac9{10}a_k$。于是，由定理 2.3 的不等式 $kC(h_k)\leqslant C_0k+11$ 连同命题 10.6 证明中的三个估计，我们有 $Y\leqslant C_0k+c_3\sqrt{k}+4\log k+10$，因为 $11-2.48-1.84+2.60<10$。因此 $Y<C_0k+2.5\sqrt{k}<8k$，又因 $c_3<1.572$，我们有
$$\big\lfloor\tfrac12Y\big\rfloor+1\leqslant\tfrac12C_0k+0.786\sqrt{k}+2\log k+6<\tfrac12C_0k+3.5\sqrt{k};$$
最后这个不等式成立是因为 $0.786\sqrt{k}+2\log k+6<3.5\sqrt{k}$ 对 $k\geqslant5000$ 成立。第 (ii) 部分现在由定理 2.4(i) 得出。

对第 (i) 部分，设 $k\geqslant8$ 是 $2$ 的幂。下界 $G^+(k)\geqslant4k$ 包含在引理 9.6 中。若 $k\geqslant64$，则由已证结果有 $\tfrac12Y<4k$，于是定理 2.4(ii) 给出 $G^+(k)\leqslant4k$。对 $k=8$，上界属于 Vaughan [33]；对 $k=16$ 与 $k=32$，属于 Wooley [43]。□

对 $k=64,128,256,512,1024,2048$ 与 $4096$，在定理 2.4 中取 $\Theta=\Theta^{\sharp}(k)$ 时容许的最小整数 $\ell$ 分别是 $228,427,831,1646,3271,6515$ 与 $12996$；这些数要与 $4k$ 比较。

由此可知，对每个 $k\in\mathbb{N}$ 有 $G^+(k)\leqslant4k$，且等号成立当且仅当 $k\geqslant8$ 是 $2$ 的幂，正如 §1 所述。事实上，设 $k$ 不是 $2$ 的幂的自然数。若 $37\leqslant k\leqslant5000$，则由刚才的证明有 $G^+(k)\leqslant\lceil\tfrac12G^{\sharp}(k)\rceil\leqslant\tfrac12(7.39k+1)<4k$。若 $k\geqslant5000$，则 $G^+(k)<\tfrac12C_0k+3.5\sqrt{k}<4k$。若 $k\leqslant36$，则 [7, Theorem 9.1] 给出 $G^+(k)\leqslant\lceil\tfrac12k(\log k+4.20032)\rceil<4k$；该比值在 $k=36$ 时最大，为 $\tfrac{47}{12}$。最后，对小于 $8$ 的 $2$ 的幂有 $G^+(1)=1$、$G^+(2)=4$ 与 $G^+(4)=15$。

**推论 2.6 与定理 1.4 的证明.** 令 $Y^{\sharp}(k):=kB(k,\Theta^{\sharp}(k))-1$；这就是 §9.2 中 $\Theta=\Theta^{\sharp}(k)$ 时的数 $Y$。由定理 2.5，只需证明在每种情形下都有 $s_1>Y^{\sharp}(k)$。对 $37\leqslant k\leqslant5000$ 有 $Y^{\sharp}(k)=kB^{\sharp}(k)-1<G^{\sharp}(k)$，而各断言包含在命题 10.5 及其证明中：对所有 $k$ 有 $B^{\sharp}(k)<7.39$，对 $k\geqslant76$ 有 $B^{\sharp}(k)<7$；而 $G^{\sharp}(k)$ 在 $k\geqslant243$ 时小于 $6.5k$，对所有 $k$ 小于 $C_0k+7\sqrt{k}$，在 $k\geqslant132$ 时小于 $C_0k+4\sqrt{k}$，在 $k\geqslant215$ 时小于 $C_0k+3\sqrt{k}$。现在设 $k\geqslant5000$，于是 $\Theta^{\sharp}(k)=\tfrac9{10}a_k$。我们在定理 1.3 的证明中看到
$$Y^{\sharp}(k)\leqslant C_0k+c_3\sqrt{k}+4\log k+10<C_0k+1.572\sqrt{k}+4\log k+10<C_0k+2.5\sqrt{k}<6.36k.$$
这给出关于 $s_1=C_0k+1.572\sqrt{k}+4\log k+10$ 的断言，以及表中除最后一列之外的所有列。最后一列成立是因为 $0.428\sqrt{k}>4\log k+10$ 对 $k\geqslant12500$ 成立。余量很小：在 $k=12500$ 处两边分别是 $47.85\ldots$ 与 $47.73\ldots$，而不等式对 $k\leqslant12426$ 不成立，所以 $k_1=12500$ 已接近这一论证所允许的最小值。推论的最后一个断言由命题 10.7 的证明得出，该证明表明
$$k\big(C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta)\big)\leqslant C_0k+\phi(\lambda)\sqrt{k}+4\log k+O_\lambda(1)$$
对 $\Theta=\lambda\sqrt{k}$ 成立；我们取 $\lambda=0.90478$，此时 $\phi(\lambda)<1.5712$。定理 1.4 是推论中 $s_1=C_0k+7\sqrt{k}$ 的情形，分别是 $s_1=C_0k+3\sqrt{k}$ 的情形；在两种情形下都有 $s_1\geqslant5k+5$，故定理 2.5(ii) 中 $\varrho^{\dagger}=2$。□

**注记 10.8.** 对 $37\leqslant k\leqslant5000$，数 $G^{\sharp}(k)$ 小于界 (1.1)（见表 3）。函数 $B^{\sharp}$ 不单调：例如它在 $51\leqslant k\leqslant62$ 上递增，那里 $\Theta_{\max}(k)=\tfrac{25}{8}$ 为常数；这就是 $(G^{\sharp}(k)-C_0k)/\sqrt{k}$ 的最大值出现在 $k=63$ 的原因。$\Theta^{\sharp}$ 的选取接近最优。事实上，对固定的 $k$，函数 $\Theta\mapsto B(k,\Theta)$ 在容许的 $\Theta$ 区间上连续，并且
$$\frac{\partial B}{\partial\Theta}(k,\Theta)=-\frac2{\Theta^2}\log y_k(\Theta)$$

（上式在导数存在处成立。）这可由定义得出：$dT(\Theta)=\Theta^{-1}d\log\sigma(\Theta)$，因为除非 $\sigma$ 在 $\Theta$ 附近为常数，总有 $\theta^*(\sigma(\Theta))=\Theta$；$dR_k(\Theta)=-\Theta^{-1}d\log(1-\eta_k(\Theta))$；而 $2R_k$ 与 $W_k$ 在 $\eta_k$ 的不连续点处的跳跃相互抵消。由于 $y_k$ 递减，函数 $B(k,\cdot)$ 在 $y_k(\Theta)>1$ 时递减、此后递增。因此对 $k\leqslant257$，它的最小值在最大的容许 $\Theta$ 处取得，当 $k\leqslant252$ 时这就是 $\Theta^{\sharp}(k)$；而对 $k\geqslant258$，则在 $y_k(\Theta)=1$ 的解处取得，当 $k\to\infty$ 时该解为 $(\lambda_0+o(1))\sqrt{k}$。对 $258\leqslant k\leqslant5000$，这个解在 $4743$ 个 $k$ 值中的 $4733$ 个上超过 $\Theta^{\sharp}(k)$，其中包括所有 $k\geqslant391$，这与 $\lambda_0>\tfrac9{10}$ 相符。对 $37\leqslant k\leqslant5000$，$B(k,\cdot)$ 的最小值比 $B^{\sharp}(k)$ 小不到 $10^{-4}$；相应的整数在 $80$ 个 $k$ 值上是 $G^{\sharp}(k)-1$，对其余所有 $k$ 则是 $G^{\sharp}(k)$。对 $k=10^6$，最优选择是 $\Theta=903.00$，它给出的整数与表 3 中 $\Theta^{\sharp}(10^6)$ 给出的相同。小 $k$ 的数没有在其他方面作优化。阶梯函数 $\kappa$ 是舍入损失的一个粗糙的上界控制，而对中等 $k$ 可用的更锐利的光滑 Weyl 和中值估计并未被使用。命题 10.6 与 10.7 中的项 $4\log k$ 是“对大的 $\theta$ 取 $\kappa(\theta)=\theta+4$”这一选择的产物。

#### 10.4. 数值验证（Numerical verification）

本文附有一个 Python 程序（使用 NumPy），作为附件文件 verify_explicit_waring.py 提供。它的作用有两重。

第一，它按引理 10.1–10.4 的公式对 $37\leqslant k\leqslant5000$ 计算 $B^{\sharp}(k)$；这是证明所依赖的唯一计算（命题 10.5；命题 11.7(i) 中的数 $E^{\sharp}(k)$ 由这些值经过若干算术运算得到）。引理 10.2(i) 中的级数求和到 $D=10^6$，其余项由该引理界定，其中 $\Lambda$ 用上界、$T$ 用下界。计算以双精度算术进行。所涉及的量大小适中，因此 $kB^{\sharp}(k)$ 中累积的舍入误差至多为 $10^{-9}$ 阶。命题 10.5 中关于 $B^{\sharp}$ 的界至少有 $4\cdot10^{-5}$ 的余量；数 $kB^{\sharp}(k)$ 与最近整数相差至少 $2\cdot10^{-5}$，因此整数 $G^{\sharp}(k)$ 可被可靠地确定；而 (ii) 与 (iii) 中关于 $G^{\sharp}(k)$ 的不等式至少有 $0.16$ 的余量。为防范编程与舍入错误，程序中还包含引理 10.1–10.4 各公式的第二个、独立编写的实现，用 $40$ 位十进制算术，其中级数截断于 $D=2\cdot10^5$。两组 $B^{\sharp}(k)$ 的值在 $10^{-10}$ 以内一致；差异来自两个截断点，而非舍入。两个实现给出相同的整数 $G^{\sharp}(k)$ 与 $s_0^{\sharp}(k)$。由于两者使用相同的封闭公式，这些公式另行与定义作了比较（见下）。全部数值表由选项 --list 打印，其输出作为文件 verify_list.log 随程序提供。数 $\tfrac12Y^{\sharp}(k)-\chi_0k/\Theta^{\sharp}(k)$（其整数部分进入 §11.3 中 $s_0^{\sharp}(k)$ 的定义）与最近整数相差至少 $4\cdot10^{-5}$，而命题 11.7(i) 的不等式至少有 $0.19$ 的余量。程序还确认了定理 2.3 与 1.3、推论 2.6、命题 10.6、10.7 与 11.7 以及引理 10.4 的证明中所陈述的初等数值不等式，以及定理 1.3 之后与其证明之后、定理 1.5 之后与表 4 中所引的数；特别地，命题 10.6 证明中的三个不等式与三个项在 $5000$ 与 $10^{12}$ 之间 $45001$ 个 $k$ 值处的精确值作了比较。

第二，它进行一些证明并不需要、但可防止记账错误的相容性检验。引理 10.1、10.2 与 10.4 的封闭公式与定义作了比较。引理 4.5 在 $5.4\cdot10^5$ 个参数处作了检验，这些参数是随机选取的，并取自容许区域的边界。引理 4.3 与 4.4 的指数与 $400$ 个显式指数和作了比较，其中 $k\in\{9,11,13\}$，模 $q$ 介于 $10^4$ 与 $10^{16}$ 之间，长度 $X\leqslant6\cdot10^4$；在这些大小下节省量很小，因此这是对指数算术而非对引理本身的检验。引理 3.1、3.2 与 3.3 在 $p_0$ 与 $R$ 取人为数值的小例子上作了检验，引理 3.3 的两个恒等式则在精确算术中逐项检验；引理 6.1 证明中的初等步骤 (6.2)、(6.3) 与 (6.5) 也作了同样的检验。§8 的诸结论（引理 8.1 与 8.2、引理 8.4 证明中的情形 2，以及若干 $b$ 值下的推论 8.5）在十三个配对 $(k,\Theta)$ 的势函数表上作了检验；引理 9.6 的同余式与定理 2.5 之后关于 $\varrho^{\dagger}$ 的结论作了核对；而 §§11.1、11.2、12.1 与 12.3 的数值结论，包括注记 11.5 与命题 11.6（在一张网格上），都得到了重现。这些检验中有一个涉及方法而非算术。势函数所要处理的递推，即
$$\tilde\Phi(x,\lambda)=\min\Big\{kx,\ k\lambda\Psi(\lambda/x),\ \min_\theta\max_{\mu\leqslant\lambda}\big[3\lambda-\mu+\tilde\Phi\big(x(1-\theta/k),\mu\big)\big]\Big\},$$
其中由推论 5.2 所允许的步长为 $\theta\in[\tfrac59,\Theta]$，对 $(k,\Theta)=(40,\tfrac52),(100,5)$ 与 $(250,\tfrac{25}{2})$ 用动态规划求解。取 $b$ 如定理 2.3 的证明中那样，使 $\sup_\lambda(\tilde\Phi(1,\lambda)-r\lambda)\leqslant b$ 的 $r/k$ 的最小值分别为 $6.385$、$6.357$ 与 $6.319$；相比之下，定理 2.3 所依赖的 $G(u_\Theta)+a_*$ 的上界分别是 $6.470$、$6.393$ 与 $6.332$；可见势函数的损失很小。检验的完整清单及其结果属于程序文档的一部分。程序中涉及附录 A、C 与 D 的部分分别在 §A.11、注记 C.19 与 §D.6 中描述。

*算术（Arithmetic）.* 双精度计算使用 IEEE 754 标准的 binary64 格式，采用就近舍入，由 Python 与 NumPy 提供；随程序提供的输出由 Python 3.13 与 NumPy 2.5 产生。对正文而言，上面所述的余量超出可能的舍入误差若干数量级，且各值由第二个十进制算术实现所确认。附录 A 中使用定向舍入与精确有理算术（§A.11）；那里的数 $B^{\natural}(k)$ 与 $\Theta^{\natural}(k)$（定理 A.5 对 $37\leqslant k\leqslant5000$ 依赖于它们）额外依赖如下假设：浮点库的对数在所出现的自变量处精确到最后一位的四个单位以内。

*程序的各部分（The parts of the program）.* 程序分十六部分打印其检验，涉及下述结论。正文中的证明只依赖第 5 部分，附录 A 与 C 中的证明依赖第 14 与 15 部分（表 11 与注记 C.19）；其余部分都是保险措施。

| 部分 | 所涉结论 |
|---|---|
| 1 | 定义 2.1 与引理 10.1 |
| 2 | 引理 10.2 与 10.3 |
| 3 | 引理 4.5 与表 2 |
| 4 | §8：引理 8.1、8.2 与 8.4，以及推论 8.5 |
| 5 | 定理 1.1–1.3、2.3 与 2.4，推论 2.6，命题 10.5–10.7 与 11.7，以及表 3 与表 4 |
| 6 | 上面展示的命题 8.3 背后的递推 |
| 7 | 引理 4.3 与 4.4（关于显式指数和） |
| 8 | §§12.1 与 12.2 |
| 9 | §12.3 |
| 10 | 引理 3.1–3.3 与 6.1 |
| 11 | §§11.1 与 11.2，引理 11.4，注记 11.5 与命题 11.6 |
| 12 | 引理 9.6 |
| 13 | 定理 2.5 与 §9.4 |
| 14 | 附录 A（§A.11） |
| 15 | 附录 C（注记 C.19） |
| 16 | 附录 D（§D.6） |

*程序之外的计算（Computations outside the program）.* 论文中有些数值来自不属于该程序的计算：(i) §C.8 中 $k=13$ 与 $k=7$ 的许可指数表（表 16 与表 17）的证书，程序把这些表视为已知；$k=13$ 的证书连同其自带的检查器一并提供（§C.8）；(ii) 用以确定 §C.7 与注记 C.20 中的开关点与 $t$ 的范围的搜索

（见注记 C.19）；(iii) 注记 A.43 中关于更长的词、关于单次差分步骤、以及关于命题 A.15 沿该线的所有指数对的值，这些值在 §D.3(b) 中重新出现；(iv) 表 20 背后极限函数的模型，它随程序提供（§D.4）。其中只有 (i) 被用于证明，即用于命题 C.17 与 C.18；特别地，定理 C.1 的界 $G(13)\leqslant69$ 依赖于表 16 的证书。(ii)–(iv) 中的数值都是观察值，以双精度算术得到。

### 11. Weyl 型界与小数部分（Bounds of Weyl type, and small fractional parts）

本节中我们回顾关于光滑 Weyl 和的两个 Weyl 型界，它们属于 Brüdern 与 Wooley，并把其中第二个与推论 8.5 结合。第一个界 [10, Lemma 3.3] 对每个高度的弧都成立，其指数依赖于约 $2k$ 阶的矩；它在极端劣弧上给出指数 $\tau_k$。第二个界 [11, Lemma 3.1] 是大筛法型的估计，经由 Sobolev–Gallagher 不等式证明，其中 $f$ 的任何实阶 $u>k+1$ 的矩通过一个对具有任意系数的和一致成立的容许指数进入。在 $C_0k$ 附近的阶上，(7.1) 所提供的指数是 $k\mathfrak{d}(C_0k)=0.0049k$，而推论 8.5 提供的是当 $k\to\infty$ 时趋于 $0$ 的指数 $b$（对给定的 $k$，在略高于 $C_0k$ 的阶上它是小的）。在 [11, Theorem 3.3] 中，这两个界被结合成经典意义上全部劣弧上的一个 Weyl 型界，而 [11, §5] 由它推出 $\alpha n^k$ 的小数部分。用推论 8.5 的矩代替 (7.1) 的矩后，这给出 $1/k$ 阶的指数，以代替 $1/(k\log k)$ 阶的指数，并给出定理 1.5 与 2.7（§11.3）。大筛法估计在高度的弧上弱于第一个界，而正是这些弧决定变量个数（§11.2）；因此本节的结果不用于定理 1.1 与 1.2 的证明。[10, 11] 的结果不加证明地引用，唯一的例外是 [11, §5] 中的推导，它在引理 11.4(ii) 的证明中完整给出。

在 [10, Lemma 3.3] 中，指数是一个数 $\rho(k)$，$0<\rho(k)<2\tau(k)/k$；而 [11, Lemma 3.2] 中有因子 $Q^{\varepsilon-2\tau(k)/k}$；两种形式都给出下面的引理 11.1。

贯穿本节，$k\geqslant37$，数 $\Theta$ 对 $k$ 是容许的，且各参数如 §3 中那样；特别地 $f=f(\cdot;P,R)$，其中 $R=P^\eta$。如 §9.1 中那样，数 $\eta$ 被假定为相对于 $k$ 以及所提到的其他数足够小，而 $P$ 很大。对 $b>0$，我们记 $a_*(b)$ 为 (8.11) 中所定义的数。

#### 11.1. Brüdern 与 Wooley 的两个界（Two bounds of Brüdern and Wooley）

令 $\delta_*:=\mathfrak{d}(2k)$。于是 $\delta_*+\log\delta_*+1=0$，因此 $\delta_*$ 不依赖于 $k$。数值上
$$\delta_*=0.2784645\ldots,\qquad \frac4{1-2\delta_*}=9.0279002\ldots,$$
从而
$$\varepsilon_*:=\frac{1-2\delta_*}{4k}-\tau_k>0.\tag{11.1}$$
由取 $v=2k$ 的 (7.1)，数 $k\delta_*$ 是 $2k$ 阶矩的一个容许指数。于是由 (B1) 定义、以该指数取 $w=k$ 而构成的数 $\tau(k)$ 满足
$$\tau(k)\geqslant\frac{k-2k\delta_*}{4k^2}=\tau_k+\varepsilon_*>\tau_k.$$

**引理 11.1.** 设 $\eta$ 相对于 $k$ 足够小。则对 $1\leqslant Q\leqslant P^{k/2}$ 一致地有
$$\sup_{\alpha\in\mathfrak{m}(Q)}|f(\alpha)|\ll PQ^{-2\tau_k/k}.$$

**证明.** 这就是 [10, Lemma 3.3]，它在 [11, Lemma 3.2] 中被重新陈述，其中以 $2\tau_k/k$ 作为该引理的指数 $\rho(k)$；这一选择是允许的，因为 $\tau_k<\tau(k)$。§9.1 中的集合 $\mathfrak{m}(Q)$ 就是 [10] 的劣弧集。□

由于 $\mathfrak{N}(Q;P)\subseteq\mathfrak{m}(Q/2)$，引理 11.1 给出：对 $\alpha\in\mathfrak{N}(Q;P)$ 与 $2\leqslant Q\leqslant P^{k/2}$ 有 $f(\alpha)\ll PQ^{-2\tau_k/k}$。对 $Q=P^{k/2}$，这是 $\mathfrak{N}(P^{k/2};P)=\mathbb{T}\setminus\mathfrak{M}(\tfrac12P^{k/2};P)$（极端劣弧之集）上的一个 Weyl 型界，即 $f(\alpha)\ll P^{1-\tau_k}$，其指数取自 [7, Lemma 7.1]。对更小的 $Q$，节省量相当于一个长度为 $Q^{2/k}$ 的和的节省量；比较 [7, (5.6)]。

仿照 [11, §2]，若实数 $\Delta$ 满足：只要 $\varepsilon'>0$ 且 $\eta'$ 是相对于 $\varepsilon'$、$k$ 与 $u$ 足够小的正数，就有
$$\int_{\mathbb{T}}\Big|\sum_{n\in\mathcal{A}(P,R')}w(n)e(\alpha n^k)\Big|^u\,\mathrm{d}\alpha\ll\|w\|^uP^{u-k+\Delta+\varepsilon'}\qquad(1\leqslant R'\leqslant P^{\eta'})$$
对所有大的 $P$ 成立，且对一切函数 $w:\mathbb{N}\to\mathbb{C}$ 一致成立（其中 $\|w\|:=\max_{n\leqslant P}|w(n)|$），则称 $\Delta$ 是 $u>0$ 阶矩的一个**权一致的容许指数**（weight-uniform admissible exponent）。这样的指数在 §9.1 的意义下是容许的。由于 $|f(\alpha;P,R')|\leqslant P$，数 $k$ 对每个 $u$ 都是权一致的容许指数，而任何超过同一阶矩的权一致容许指数的数亦然。由 [11, Theorem 2.2]（即 (7.1) 的 $v\geqslant4$ 情形），数 $k\mathfrak{d}(u)$ 是 $u\geqslant4$ 阶矩的权一致容许指数；而由引理 9.1，只要 $b>0$ 且 $r\geqslant\max\{k(\mathcal{G}(u_\Theta)+a_*(b)),2\}$，数 $b$ 就是 $r$ 阶矩的一个权一致容许指数。

**引理 11.2.** 设 $u>k+1$ 为实数，$\Delta_u$ 是 $u$ 阶矩的权一致容许指数。设 $\tfrac12<\lambda<1$、$M:=P^\lambda$，设 $\alpha\in\mathbb{R}$，设 $a\in\mathbb{Z}$ 与 $q\in\mathbb{N}$ 互素，且满足
$$|q\alpha-a|\leqslant\tfrac12(MR)^{-k},\qquad q\leqslant2(MR)^k,\qquad\text{以及}\quad q>MR\ \text{或}\ |q\alpha-a|>MP^{-k}.$$
则对每个 $\varepsilon'>0$，只要 $\eta$ 相对于 $\varepsilon'$、$k$ 与 $u$ 足够小，就有
$$f(\alpha)\ll M^{1+\varepsilon'}+P^{1+\varepsilon'}\Big(M^{-1}\Big(\frac PM\Big)^{\Delta_u}\Big(1+q\Big(\frac PM\Big)^{-k}\Big)\Big)^{1/u}.$$

这是 [11, Lemma 3.1]。我们以下述形式使用它，其中 $\alpha$ 的高度进入。

**推论 11.3.** 设 $u$ 与 $\Delta_u\geqslant0$ 如引理 11.2 中那样，设 $\tfrac1{k+1}\leqslant\xi<\tfrac12$，并设 $\varepsilon'>0$。则只要 $\eta$ 相对于 $\varepsilon'$、$\xi$、$k$、$u$ 与 $\Delta_u$ 足够小，就有
$$f(\alpha)\ll P^{1+\varepsilon'-(1-\xi-\xi\Delta_u)/u}\qquad\big(\alpha\in\mathfrak{N}(P^{k\xi};P)\big).$$

**证明.** 令 $Q:=P^{k\xi}$、$\alpha\in\mathfrak{N}(Q;P)$，并设 $a$ 与 $q$ 互素，满足 $q\leqslant Q$ 与 $|q\alpha-a|\leqslant QP^{-k}$。由 (A3) 有 $q+P^k|q\alpha-a|>\tfrac12Q$。取定 $\delta'>0$ 使 $\xi+2\delta'<\tfrac12$ 且 $2\delta'(1+\Delta_u)\leqslant u\varepsilon'$，设 $\eta\leqslant\delta'$，并令 $M:=P^\lambda$，其中 $\lambda:=1-\xi-2\delta'$。则 $\tfrac12<\lambda<1$，且 $\lambda$ 既不依赖于 $P$ 也不依赖于 $\eta$，因此引理 11.2 以这个固定的指数适用。由于 $\xi\geqslant\tfrac1{k+1}$，我们有 $1-\xi\leqslant k\xi$，于是对大的 $P$ 有 $MR\leqslant P^{1-\xi-\delta'}\leqslant\tfrac14Q$。因此对大的 $P$ 有 $|q\alpha-a|\leqslant P^{-k(1-\xi)}\leqslant\tfrac12(MR)^{-k}$；又因 $\xi\leqslant1-\xi-2\delta'$，有 $q\leqslant Q\leqslant2(MR)^k$。此外 $q>\tfrac14Q\geqslant MR$ 或 $|q\alpha-a|>\tfrac14QP^{-k}\geqslant MP^{-k}$。所以引理 11.2 的假设成立。由于 $P/M=P^{\xi+2\delta'}$，我们有 $q(P/M)^{-k}\leqslant QP^{-k\xi}=1$，并且
$$M^{-1}\Big(\frac PM\Big)^{\Delta_u}=P^{-(1-\xi-\xi\Delta_u)+2\delta'(1+\Delta_u)}\leqslant P^{-(1-\xi-\xi\Delta_u)+u\varepsilon'}.$$
最后 $M^{1+\varepsilon'}\leqslant P^{1+\varepsilon'-\xi}$，而 $\xi\geqslant(1-\xi)/u$，因为 $(u+1)\xi\geqslant1$。于是推论得证，其中以 $2\varepsilon'$ 代替 $\varepsilon'$。□

这两个界在 [11, Theorem 3.3] 中被结合，我们以下述形式使用它；第二个断言由第一个按 [11, §5] 的论证得出，我们把它完整给出。

**引理 11.4.** 设 $u\geqslant4k$ 为实数，$\Delta_u\geqslant0$ 是 $u$ 阶矩的权一致容许指数，并令 $\tilde\sigma>0$ 由
$$\tilde\sigma^{-1}:=u+\frac{1+\Delta_u}{2\tau_k}$$
定义。设 $\tilde\sigma<\tau_k$，并令 $\tilde\lambda:=1-\tilde\sigma/(2\tau_k)$，于是 $\tfrac12<\tilde\lambda<1$。

(i) 对每个 $\varepsilon'>0$，只要 $\eta$ 足够小，就有 $f(\alpha)\ll P^{1-\tilde\sigma+\varepsilon'}$ 对 $\alpha\in\mathfrak{m}(P^{\tilde\lambda}R)$ 一致成立。

(ii) 对每个实数 $\rho<\tilde\sigma$，存在数 $N_0$，使得对所有实数 $\alpha$ 与所有 $N\geqslant N_0$ 有 $\min_{1\leqslant n\leqslant N}\|\alpha n^k\|<N^{-\rho}$。

**证明.** [11, Lemma 3.2] 中的数 $\tau(k)$ 以及 [11, (3.3) 与 (3.4)] 中的数 $\sigma(k)$ 与 $\lambda(k)$ 由一族权一致容许指数 $\Delta_t$ 构成（对偶数阶，每个容许指数都是权一致的，[11, (2.5)]），而任何这样的族都可以用在那里。我们取给定的 $\Delta_u$，令 $\Delta_{2k}:=\tfrac12k(1-4k\tau_k)$，它由 (11.1) 超过 $k\delta_*$，因而是权一致容许指数；再令 $\Delta_t:=k$ 对其余所有 $t$。于是 $\tau(k)$ 的定义中 $w=k$ 的项就是 $\tau_k$；$2w=u$ 的项（若 $u$ 是偶数）至多为 $k/u^2\leqslant1/(16k)<\tau_k$；其余各项为负。故 $\tau(k)=\tau_k$。在定义
$$\sigma(k)^{-1}:=\inf_{t>k+1}\Big(t+\frac{1+\Delta_t}{2\tau(k)}\Big)$$
中，$t=u$ 的项是 $\tilde\sigma^{-1}$，它按假设超过 $1/\tau_k$；$t=2k$ 的项超过 $\tfrac12\delta_*k/\tau_k>1/\tau_k$；其余各项至少为 $(k+1)(1+1/(2\tau_k))>1/\tau_k$。因此 $\tilde\sigma\leqslant\sigma(k)<\tau_k$，而数 $\lambda(k)=1-\sigma(k)/(2\tau_k)$ 满足 $\tfrac12<\lambda(k)\leqslant\tilde\lambda<1$。现在 [11, Theorem 3.3] 给出 $\mathfrak{m}(P^{\lambda(k)}R)$ 上的界 $f(\alpha)\ll P^{1-\sigma(k)+\varepsilon'}$，该集合包含 $\mathfrak{m}(P^{\tilde\lambda}R)$，这就给出 (i)。

(ii) 我们遵循 [11, §5] 中由 [11, Theorem 3.3] 推出 [11, Theorem 1.2] 的论证，该论证基于 [45, §6]，只是以 (i) 代替 [11, Theorem 3.3]。设 $\rho<\tilde\sigma$。由于对一切实数 $x$ 有 $\|x\|\leqslant\tfrac12$，我们可以假定 $\rho>0$；并令 $\nu:=\tfrac12(\tilde\sigma-\rho)$。由于该断言不涉及 $\eta$，我们可以假定 $k\eta<\nu$，且 (i) 在 $\varepsilon':=\tfrac12\nu$ 时成立。设 $\alpha\in\mathbb{R}$，$N$ 大，令 $P:=N$，并令 $H:=\lceil P^{\tilde\sigma-\nu}\rceil$；于是 $H^{-1}\leqslant N^{\nu-\tilde\sigma}=N^{-\rho-\nu}$。

若对某个 $n\in\mathcal{A}(P,R)$ 有 $\|\alpha n^k\|<H^{-1}$，则 $n\leqslant N$ 且 $\|\alpha n^k\|<N^{-\rho}$。于是可设对每个 $n\in\mathcal{A}(P,R)$ 都有 $\|\alpha n^k\|\geqslant H^{-1}$。把 [1, Theorem 2.2] 应用于诸数 $\alpha n^k$（$n\in\mathcal{A}(P,R)$），我们有
$$\sum_{h=1}^H|f(h\alpha)|\geqslant\tfrac16\#\mathcal{A}(P,R)\gg P;$$
这里 $\#\mathcal{A}(P,R)\gg P$ 由定理 2.5 的证明得出。若对每个 $h\leqslant H$，数 $h\alpha$ 模 $1$ 落在 $\mathfrak{m}(P^{\tilde\lambda}R)$ 中，则由 (i)，左端会是 $\ll HP^{1-\tilde\sigma+\nu/2}\ll P^{1-\nu/2}$，这在 $P$ 大时不可能。因此存在 $h\leqslant H$ 使 $h\alpha$ 模 $1$ 落在 $\mathfrak{M}(P^{\tilde\lambda}R;P)$ 中；也就是说，存在 $a\in\mathbb{Z}$ 与 $q\in\mathbb{N}$ 使
$$q\leqslant P^{\tilde\lambda}R\qquad\text{且}\qquad|qh\alpha-a|\leqslant P^{\tilde\lambda-k}R.$$
令 $n:=qh$。则 $n\leqslant2P^{\tilde\sigma-\nu+\tilde\lambda+\eta}$，且当 $N$ 大时这至多为 $N$，因为 $\tilde\lambda=1-\tilde\sigma/(2\tau_k)$ 且 $\tilde\sigma/(2\tau_k)>\tilde\sigma>\tilde\sigma-\nu+\eta$。由于 $an^{k-1}$ 是整数，由此可得
$$\|\alpha n^k\|\leqslant|qh\alpha-a|n^{k-1}\leqslant2^{k-1}P^{(k-1)(\tilde\sigma-\nu)+k\eta-k\tilde\sigma/(2\tau_k)}.$$
这里 $k\eta<\nu$，且 $k/(2\tau_k)>k+1$，因为 $2\tau_k<k/(k+1)$；所以该指数小于 $(k-1)\tilde\sigma+\nu-(k+1)\tilde\sigma<-\tilde\sigma$，而当 $N$ 大时 $\|\alpha n^k\|<N^{-\rho}$。在两种情形下，关于 $N$ 的条件都不依赖于 $\alpha$，这就给出 (ii)。□

取 (7.1) 的指数，即 $\Delta_u=k\mathfrak{d}(u)$ 时，$u$ 的最佳选择约为 $k\log k$，而 §1.1 中所展示的 [11] 的指数正是这样得到的。取推论 8.5 的指数时，可以取 $u=2s_0$ 在 $C_0k$ 附近。当 $k\to\infty$ 时，参数可以选得使 $2s_0=(C_0+o(1))k$ 且 $\Delta_{2s_0}=b=o(1)$。事实上，令 $\Theta=\Theta(k)$

趋于无穷，使得 $\Theta/\log k\to\infty$ 而 $\Theta/\sqrt{k}\to0$，令 $\delta_0,\varepsilon_2\to0$，并令 $b=1/\log k$。则由引理 8.1(i) 与 §10 中的公式有 $\mathcal{G}(u_\Theta)\leqslant C_0+o(1)$，而 $a_*(b)\leqslant c_\Theta\log(k\log k)=o(1)$；于是引理 9.1 以 $r=2s_0=(C_0+o(1))k$ 适用。于是
$$\tilde\sigma^{-1}=2s_0+\frac{1+b}{2\tau_k}=(C_0+4.51395\ldots+o(1))k=(10.8271\ldots+o(1))k.$$
推论 11.3 的指数 $(1-\xi-\xi b)/(2s_0)$ 此时为 $(1-\xi+o(1))/(C_0k)$。它恰好在 $\xi<\xi_1:=\tilde\sigma/(2\tau_k)$ 时超过引理 11.1 在高度为 $P^{k\xi}$ 的弧上的指数 $2\xi\tau_k$，其中
$$\xi_1\to\frac1{1+2C_0/9.027901}=0.4169\ldots;$$
当 $\xi<1-C_0/9.027901=0.3006\ldots$ 时它也超过 $\tau_k$ 本身；在高度为 $P$ 的弧上它约为 $1/(C_0k)$；而当 $\xi\to\tfrac12$ 时它趋于 $1/(2C_0k)=1/(12.626468\ldots k)$，这小于 $\tau_k$。引理 11.4 的指数 $\tilde\sigma$ 是两个指数在 $\xi=\xi_1$ 处的公共值。因此引理 11.4(i) 是一个 Weyl 型界，其指数为 $1/k$ 阶，且成立在一个包含经典意义上所有劣弧的集合上。作为比较，仅引理 11.1 在这个集合上给出 $1/k^2$ 阶的指数，而 [11, Theorem 3.3] 用 (7.1) 的矩给出的指数是 $1/(k\log k)$ 阶的。

#### 11.2. 决定变量个数的弧（The arcs that decide the number of variables）

我们回到 §9 的设定：设 $b$、$r$ 与 $t$ 如 (9.1) 中那样。在高度至多 $P^{1/2}$ 的弧上，(B3) 只要求 $s>2\lfloor k/2\rfloor+4$，而 (9.1) 的条件 $t\tau_k>b$ 涉及高度更大的弧。在这些弧上，命题 9.2（把 $\nu_0$ 略为减小）也可以如下得到。由于 $b$ 是 $r$ 阶矩的容许指数（引理 9.1），[7, Theorem 4.2] 对每个 $\varepsilon''>0$ 给出 $\int_{\mathfrak{M}(Q;P)}|f|^r\,\mathrm{d}\alpha\ll P^{r-k+\varepsilon''}Q^{2b/k}$；再结合引理 11.1，便对 $P^{1/2}\leqslant Q\leqslant P^{k/2}$ 给出
$$\int_{\mathfrak{N}(Q;P)}|f|^{r+t}\,\mathrm{d}\alpha\leqslant\sup_{\mathfrak{N}(Q;P)}|f|^t\int_{\mathfrak{M}(Q;P)}|f|^r\,\mathrm{d}\alpha\ll P^{r+t-k+\varepsilon''}Q^{-2(t\tau_k-b)/k}.$$
若在这里以推论 11.3（带 $u$ 阶矩与权一致容许指数 $\Delta_u$）代替引理 11.1，则对 $Q=P^{k\xi}$（$\tfrac1{k+1}\leqslant\xi<\tfrac12$）改为得到
$$\int_{\mathfrak{N}(Q;P)}|f|^{r+t}\,\mathrm{d}\alpha\ll P^{r+t-k-t(1-\xi-\xi\Delta_u)/u}Q^{2b/k}P^{\varepsilon''+t\varepsilon'}.$$
于是关于 $t$ 的条件（略去小项）变为 $t(1-\xi-\xi\Delta_u)/u>2\xi b$；而在 §11.1 末尾所述极限下，两个条件成为
$$\frac t{kb}>9.027901\quad\text{（引理 11.1）},\qquad \frac t{kb}>\frac{2C_0\xi}{1-\xi}\quad\text{（推论 11.3）}.\tag{11.2}$$
第二个条件的右端在 $\xi=0.05,0.1,0.2,0.3$ 与 $0.414$ 时分别为 $0.66,1.40,3.16,5.41$ 与 $8.92$，并当 $\xi\to\tfrac12$ 时趋于 $12.63$。所以大筛法估计允许以更少的变量对 $\xi<\xi_1$ 的弧作剪枝，但对 $\xi\geqslant\xi_1$ 它弱于引理 11.1，因而定理 2.3 的界并未改进。

**注记 11.5.** 设 $P^{1/2}\leqslant Q\leqslant P^{k/2}$ 且 $Y:=(2Q)^{2/k}$。由 [7, Theorem 4.2]，$f$ 在 $\mathfrak{M}(Q;P)$ 上的矩表现得如同一个长度为 $Y$ 的和的矩：若 $\Delta$ 是 $r$ 阶矩的容许指数，则 $\int_{\mathfrak{M}(Q;P)}|f|^r\,\mathrm{d}\alpha\ll P^{r-k}Y^\Delta P^{\varepsilon''}$，其中 $\varepsilon''$ 可取任意小。设 $|f|\leqslant PY^{-\tilde\tau}$ 在 $\mathfrak{N}(Q;P)$ 上成立，其中 $\tilde\tau\in(0,\tfrac15]$。若 $s>k\mathcal{G}(\tilde\tau)$，则凹函数 $kz\mathcal{G}(z)$（引理 8.1(iv)）在 $z=\tilde\tau$ 处的支撑线给出数 $r$ 与 $\Delta$，满足 $2k<r<s$、$0\leqslant\Delta<(s-r)\tilde\tau$ 且符合 (8.10)；这里 $r>2k$，因为由引理 8.1(ii)，$\mathcal{G}-g>2$ 在 $(0,\tfrac15]$ 上几乎处处成立。由推论 8.5 与引理 9.1 的证明，数 $\Delta$ 是 $r$ 阶矩的容许指数，因此 $\int_{\mathfrak{N}(Q;P)}|f|^s\,\mathrm{d}\alpha\ll P^{s-k}Y^{\Delta-(s-r)\tilde\tau}P^{\varepsilon''}$。反之，当 $s<k\mathcal{G}(\tilde\tau)$ 时，这样选择 $r$ 与 $\Delta$ 都无法得到节省，因为只要 (8.10) 成立就有 $r+\Delta/\tilde\tau\geqslant k\mathcal{G}(\tilde\tau)$。于是，$f$ 在其中节省一个因子 $Y^{\tilde\tau}$ 的弧以 $k\mathcal{G}(\tilde\tau)$ 个变量被剪枝，而按此论证不能更少。

在高度为 $P^h$（$h\geqslant1$ 固定）的弧上，对大的 $k$ 推论 11.3 给出 $\tilde\tau\approx1/(2C_0h)$；而借助势函数的极限 $\mathcal{G}_\infty$（见下），数 $k\mathcal{G}_\infty(1/(2C_0h))$ 对 $h=1,2,5,10,50$ 分别为 $4.44k$、$5.01k$、$5.53k$、$5.77k$、$6.08k$。在 $\xi\geqslant\xi_1$ 的弧上有 $\tilde\tau=\tau_k$，而对合适的 $\Theta$ 有 $k\mathcal{G}(\tau_k)=C_0k+O(\sqrt{k})$。所以超出约 $4.4k$ 的那些变量是为高度大的弧所需的，而定理 1.1 中的二阶项由那里可用的指数决定。若 (B1) 与引理 11.1 以 $1/(Dk)$ 代替 $\tau_k$ 成立，其中 $D$ 是满足 $4\leqslant D\leqslant9.027901$ 的常数，则定理 2.3 与命题 10.7 将在 (2.3) 中以及在 $\phi$ 的定义中以 $D$ 代替 $9.027901$ 而成立，命题 10.7 的常数 $1.57112\ldots$ 将变为
$$c_2(D):=-\frac4{\lambda_0}+2\log\frac{1+\lambda_0}{1-\lambda_0},\qquad \lambda_0=\sqrt{\frac D{D+2}};$$
例如 $c_2(8)=1.302$、$c_2(C_0)=0.766$ 与 $c_2(4)=-0.314$。首项常数 $C_0$ 不受任何 $1/k$ 阶指数的影响。

推论 8.5 的矩并不改进 $\tau_k$ 本身。引理 11.1 所依赖的 (B1) 中的数 $\tau(k)$，是由偶数阶 $2w$ 的矩的容许指数 $\Delta_{2w}$ 构成的。记 $v:=2w/k$、$\Delta_{2w}=kd$；则 $\tau(k)$ 中属于 $w$ 的项是
$$\frac{k-2\Delta_{2w}}{4w^2}=\frac1k\cdot\frac{1-2d}{v^2}.$$
取 (7.1) 的指数，即取 $d=\mathfrak{d}(vk)$ 时，$(1-2\mathfrak{d}(vk))/v^2$ 在实 $v>0$ 上的最大值是 $1/9.026725\ldots$，在 $v=1.98464\ldots$ 处取得；它超过 $v=2$（即 $w=k$）处的值 $1/9.0279002\ldots$，而这一超出在此无关紧要 [7, §7]。令 $\mathcal{G}_\infty$ 为势函数当 $k\to\infty$ 时的极限（§2.2）：当 $z\geqslant\tfrac12$ 时 $\mathcal{G}_\infty(z)=1/z$；当 $\tfrac1{10}\leqslant z\leqslant\tfrac12$ 时 $\mathcal{G}_\infty(z)=\Psi(z)$；而当 $0<z\leqslant\tfrac1{10}$ 时 $\mathcal{G}_\infty(z)=\Psi(\tfrac1{10})+2\int_z^{1/10}\frac{\mathrm{d}u}{u\theta^*(2u)}=C_0-2I(2z)$。由推论 8.5，和 $F_a$ 的 $vk$ 阶矩从命题 8.3 所能得到的指数从不小于 $kd_\infty(v)$，且对合适的 $\Theta$、$\delta_0$ 与 $\varepsilon_2$，当 $k\to\infty$ 时它是 $(d_\infty(v)+o(1))k$（引理 B.2），其中
$$d_\infty(v):=\sup_{0<z\leqslant1}z\big(\mathcal{G}_\infty(z)-v\big)\qquad(v\geqslant0).$$
数 $d_\infty(v)$ 在附录 B 中被列成表，其意义也在那里讨论。注意 $\mathfrak{d}(vk)$ 只依赖于 $v$：它是 $d+\log d=1-v$ 在 $d\in(0,1]$ 中的解。

**命题 11.6.** (i) 令 $v_c:=1-\tfrac19+\log9=3.0861\ldots$。则当 $0\leqslant v\leqslant v_c$ 时 $d_\infty(v)=\mathfrak{d}(vk)$；当 $v_c<v<C_0$ 时 $0<d_\infty(v)<\mathfrak{d}(vk)$；当 $v\geqslant C_0$ 时 $d_\infty(v)=0$。

(ii) 对所有 $v>0$ 有 $(1-2d_\infty(v))/v^2\geqslant(1-2\mathfrak{d}(vk))/v^2$，且当 $v\leqslant v_c$ 时等号成立；而当 $v\geqslant v_c$ 时 $(1-2d_\infty(v))/v^2\leqslant v_c^{-2}<1/9.52$。

因此推论 8.5 只在 $3.09k$ 以上的阶上改进 (7.1)，而这些阶在 (B1) 中没有帮助：以指数 $kd_\infty(v)$ 代替 $k\mathfrak{d}(vk)$ 后，$(1-2d)/v^2$ 的最大值仍是 $1/9.026725\ldots$。沿此路线改进 $\tau_k$ 需要约 $2k$ 阶、指数 $\delta k$ 小于 $\delta_*k$ 的矩；那时指数将是 $(1-2\delta)/(4k)$，而该方法的极限是 $1/(4k)$。纤维方法并不提供这样的矩：在支配 $2k$ 阶矩的水平 $z=\delta_*/(1+\delta_*)=0.218$ 处，允许的步长是 $\theta\leqslant\theta^*(2z)=1.13$，而所得的界弱于 $\Psi$（§2.2）。

**命题 11.6 的证明.** (i) 令 $g_\infty(z):=-z\mathcal{G}_\infty'(z)$；于是当 $z<\tfrac1{10}$ 时 $g_\infty(z)=2/\theta^*(2z)$，当 $\tfrac1{10}<z<\tfrac12$ 时 $g_\infty(z)=1/(1-z)$，而当 $z>\tfrac12$ 时 $g_\infty(z)=1/z$。函数 $\theta^*$ 非增且 $\theta^*(\tfrac15)=\tfrac95$，故 $g_\infty$ 在 $(0,\tfrac12)$ 上非减，而 $\mathcal{G}_\infty-g_\infty$ 在 $(0,1]$ 上非增，并在 $[\tfrac12,1]$ 上取值为 $0$。$z\mapsto z(\mathcal{G}_\infty(z)-v)$ 的导数是 $\mathcal{G}_\infty(z)-g_\infty(z)-v$。因此该函数是凹的，并在 $\mathcal{G}_\infty-g_\infty-v$ 变号处取得最大值。对 $\tfrac1{10}<z<\tfrac12$ 记 $\delta:=z/(1-z)$；则 $\mathcal{G}_\infty(z)-g_\infty(z)=1-\delta-\log\delta$，而当 $v=1-\delta-\log\delta$ 时 $z(\mathcal{G}_\infty(z)-v)=\delta$。所以对 $0\leqslant v\leqslant v_c$，最大值在 $z=\delta/(1+\delta)$ 处取得，其中 $\delta=\mathfrak{d}(vk)\geqslant\tfrac19$，从而 $d_\infty(v)=\mathfrak{d}(vk)$。把 $\mathcal{G}_\infty$ 换成 $\Psi$、在整个 $(0,\tfrac12]$ 上作同样的计算表明：对所有 $v\geqslant0$ 有 $\sup_z z(\Psi(z)-v)=\mathfrak{d}(vk)$。对 $v>v_c$，$z(\mathcal{G}_\infty(z)-v)$ 的最大值在某个 $z<\tfrac1{10}$ 处取得，那里 $\mathcal{G}_\infty(z)<\Psi(z)$，因为当 $u<\tfrac1{10}$ 时 $2/\theta^*(2u)<1/(1-u)$（§2.2）；故 $d_\infty(v)<\mathfrak{d}(vk)$。最后，$\mathcal{G}_\infty<C_0$ 在 $(0,1]$ 上成立，故当 $v\geqslant C_0$ 时 $d_\infty(v)=0$，而当 $v<C_0$ 时 $d_\infty(v)>0$。

(ii) 由 (i)，对所有 $v$ 有 $d_\infty(v)\leqslant\mathfrak{d}(vk)$，且当 $v\leqslant v_c$ 时等号成立；又 $d_\infty(v)\geqslant0$。□

#### 11.3. $\alpha n^k$ 的小数部分（Small fractional parts of $\alpha n^k$）

现在我们由引理 11.4 推出定理 2.7，然后证明定理 1.5。从 Weyl 型界到小数部分的过渡是 [11, §5] 中的过渡，它修改了 [45, §6]；比较 [44, §§4 与 5]。这一过渡在引理 11.4(ii) 的证明中完成。

**定理 2.7 的证明.** *参数的选取.* 设 $\delta_0$ 与 $\varepsilon_2$ 如 (3.1) 中那样，且 $\varepsilon_2\leqslant\delta_0$，并设 $c_\Theta$、$u_\Theta$ 与 $\mathcal{G}$ 如 §8 中那样。我们在定理 2.3 的证明中看到，当 $\delta_0\to0$ 时有 $c_\Theta\to2/\Theta$ 与 $u_\Theta\to y_k(\Theta)\tau_k$，且 $k\mathcal{G}(u_\Theta)$ 的上极限至多为 $k(C(h_k)-2T(\Theta)+2R_k(\Theta))$。于是 (8.11) 中的数 $a_*(b)=c_\Theta\log(kc_\Theta u_\Theta/(eb))$ 趋于
$$\frac2\Theta\Big(\log y_k(\Theta)+\log\frac{2k\tau_k}{\Theta b}-1\Big)=W_k(\Theta)-\frac2\Theta\Big(1+\log\frac{9.027901\,\Theta\,b}{2}\Big),$$
而 $k(\mathcal{G}(u_\Theta)+a_*(b))$ 的上极限至多为定理中第一个不等式的右端。因此我们可以这样固定 $\delta_0$ 与 $\varepsilon_2$，使得 $2s_0\geqslant k(\mathcal{G}(u_\Theta)+a_*(b))$。

*论证.* 由引理 9.1，数 $b$ 是 $u:=2s_0$ 阶矩的权一致容许指数。定义 $\tilde\sigma$ 为
$$\tilde\sigma^{-1}:=2s_0+\frac{1+b}{2\tau_k}=2s_0+(1+b)\cdot4.5139505\,k.$$
由于 $2s_0\geqslant5k$，我们有 $u\geqslant4k$ 且 $\tilde\sigma^{-1}>9.5k>9.027901k=1/\tau_k$；这里任何满足 $2s_0\geqslant4.52k$ 的 $s_0$ 都可以。于是引理 11.4(ii) 以 $\Delta_u=b$ 适用，并给出定理的结论。□

为作求值，我们取 $\Theta=\Theta^{\sharp}(k)$（如 §10.2 中那样），并取 $b=4/(9.027901\Theta)$，即定理 2.7 之后所述的选择。令 $\chi_0:=1+\log2=1.69314\ldots$，并对 $k\geqslant37$ 置
$$b^{\sharp}(k):=\frac4{9.027901\,\Theta^{\sharp}(k)},\qquad E^{\sharp}(k):=2s_0^{\sharp}(k)+\big(1+b^{\sharp}(k)\big)\cdot4.5139505\,k,$$
于是 $E^{\sharp}(k)=2s_0^{\sharp}(k)+4.5139505k+2k/\Theta^{\sharp}(k)$。这里 $s_0^{\sharp}(k)$ 是满足 $s_0\geqslant\tfrac52k$ 与 $2s_0>Y^{\sharp}(k)-2\chi_0k/\Theta^{\sharp}(k)$ 的最小自然数，而 $Y^{\sharp}(k)=kB(k,\Theta^{\sharp}(k))-1$，如 §10.3 中那样。由于当 $b=4/(9.027901\Theta)$ 时 $9.027901\Theta b/2=2$，定理 2.7 表明：对每个实数 $\rho<1/E^{\sharp}(k)$，存在数 $N_0$ 使
$$\min_{1\leqslant n\leqslant N}\|\alpha n^k\|<N^{-\rho}\qquad(\alpha\in\mathbb{R},\ N\geqslant N_0).\tag{11.3}$$

**命题 11.7.** (i) 设 $37\leqslant k\leqslant5000$。则
$$E^{\sharp}(k)<\min\big\{10.8272k+3.5\sqrt{k},\ 11.33k,\ k(\log k+8.02113)-11\big\}.$$
此外对 $k\geqslant112$ 有 $E^{\sharp}(k)<10.8272k+2\sqrt{k}$，对 $k\geqslant116$ 有 $E^{\sharp}(k)<11k$。

(ii) 设 $k\geqslant5000$。则 $E^{\sharp}(k)<10.8272k+0.04\sqrt{k}+4\log k+9$。

**证明.** (i) 我们对这些 $k$ 中的每一个，由为命题 10.5 所计算的值 $B^{\sharp}(k)$ 求出了 $E^{\sharp}(k)$（见 §10.4）。在所有情形下，满足 $2s_0>Y^{\sharp}(k)-2\chi_0k/\Theta^{\sharp}(k)$ 的最小自然数 $s_0$ 都超过 $\tfrac52k$，因此 $s_0^{\sharp}(k)$ 定义中 $s_0\geqslant\tfrac52k$ 的条件并不起限制作用。$(E^{\sharp}(k)-10.8272k)/\sqrt{k}$ 的最大值是 $3.1800\ldots$，在 $k=65$ 处取得；$112\leqslant k\leqslant5000$ 上的最大值是 $1.9763\ldots$，在 $k=112$ 处取得。$E^{\sharp}(k)/k$ 的最大值是 $11.3247\ldots$，在 $k=37$ 处取得。对 $116\leqslant k\leqslant5000$ 有 $11k-E^{\sharp}(k)>0.38$，而 $E^{\sharp}(115)>11\cdot115$；且对这些 $k$ 都有 $k(\log k+8.02113)-11-E^{\sharp}(k)>0.36$，最小值出现在 $k=37$ 处。

(ii) 令 $a:=a_k$，于是 $\Theta:=\Theta^{\sharp}(k)=\tfrac9{10}a$。回顾命题 10.6 的证明有 $\sqrt{k}-2<a<\sqrt{k}-1.97$ 且 $a>68.71$。由于 $k=a(a+4)$，我们有 $k/\Theta=\tfrac{10}9(a+4)$，从而 $\tfrac{10}9(\sqrt{k}+2)<k/\Theta<\tfrac{10}9(\sqrt{k}+2.03)$。由推论 2.6 的证明，有 $Y^{\sharp}(k)\leqslant C_0k+c_3\sqrt{k}+4\log k+10$。由 $s_0^{\sharp}(k)$ 的定义，或者 $2s_0^{\sharp}(k)\leqslant5k+1$，或者 $2s_0^{\sharp}(k)\leqslant Y^{\sharp}(k)+2-2\chi_0k/\Theta$。在两种情形下都有
$$2s_0^{\sharp}(k)\leqslant C_0k+c_3\sqrt{k}+4\log k+12-2\chi_0\frac k\Theta,$$
因为 $C_0-5>1.31$，而数 $2\chi_0k/\Theta$ 小于 $3.77(\sqrt{k}+2.03)<0.06k$。由于 $C_0+4.5139505<10.8272$ 且 $\chi_0-1=\log2$，由此可得
$$E^{\sharp}(k)=2s_0^{\sharp}(k)+4.5139505\,k+\frac{2k}\Theta<10.8272k+c_3\sqrt{k}+4\log k+12-2\log2\cdot\frac k\Theta.$$

最后，$2\log2\cdot k/\Theta>\tfrac{20}9\log2\cdot(\sqrt{k}+2)>1.5403\sqrt{k}+3.08$，且 $c_3-1.5403<0.04$。这就证明了 (ii)。□

**表 4.** (11.3) 中的数 $E^{\sharp}(k)$：当 $\rho<1/E^{\sharp}(k)$ 且 $N$ 大时，有 $\min_{n\leqslant N}\|\alpha n^k\|<N^{-\rho}$。最后两列分别属于 [11] 的局部化界与 [44] 的非局部化界。

| $k$ | $\Theta^{\sharp}(k)$ | $b^{\sharp}(k)$ | $2s_0^{\sharp}(k)$ | $E^{\sharp}(k)$ | $k(\log k+8.02113)$ | $9.028k$ |
|---|---|---|---|---|---|---|
| 37 | 2.3125 | 0.1916 | 220 | 419.02 | 430.39 | 334.0 |
| 46 | 2.8750 | 0.1541 | 274 | 513.64 | 545.09 | 415.3 |
| 50 | 3.1250 | 0.1418 | 298 | 555.70 | 596.66 | 451.4 |
| 100 | 5.0000 | 0.0886 | 612 | 1103.40 | 1262.63 | 902.8 |
| 200 | 10.000 | 0.0443 | 1238 | 2180.79 | 2663.89 | 1805.6 |
| 500 | 18.405 | 0.0241 | 3124 | 5435.31 | 7117.87 | 4514.0 |
| 1000 | 26.717 | 0.0166 | 6262 | 10850.81 | 14928.89 | 9028.0 |
| 2000 | 38.490 | 0.0115 | 12550 | 21681.83 | 31244.06 | 18056.0 |
| 5000 | 61.865 | 0.0072 | 31436 | 54167.39 | 82691.62 | 45140.0 |
| $10^4$ | 88.218 | 0.0050 | 62940 | 108306.22 | 172314.70 | 90280.0 |
| $10^5$ | 282.81 | 0.0016 | 630668 | 1082770.24 | 1953405.55 | 902800.0 |
| $10^6$ | 898.20 | 0.0005 | 6311090 | 10827267.17 | 21836640.56 | 9028000.0 |

**定理 1.5 的证明.** 由 (11.3)，只需证明 $E^{\sharp}(k)$ 小于所论指数的倒数。对 $37\leqslant k\leqslant5000$，这就是命题 11.7(i)。设 $k\geqslant5000$。则由命题 11.7(ii) 有 $E^{\sharp}(k)<10.8272k+0.04\sqrt{k}+4\log k+9$。此外 $0.04\sqrt{k}+4\log k+9<2\sqrt{k}$，因为该式对 $k=5000$ 成立且 $1.96\sqrt{k}-4\log k$ 随 $k$ 递增；而 $10.8272k+2\sqrt{k}<11k$，因为 $0.1728\sqrt{k}>2$。最后，对 $k>5000$ 有 $10.8272k+2\sqrt{k}<16k<k(\log k+8.02113)$，于是由命题 11.7(i)，对每个 $k\geqslant37$ 都有 $E^{\sharp}(k)<k(\log k+8.02113)$。□

**注记 11.8.** 引理 11.4 的指数 $\tilde\sigma$ 是 §11.1 的两个界在高度为 $P^{k\xi}$（$\tfrac1{k+1}\leqslant\xi\leqslant\tfrac12$）的弧上所提供的最小节省量；它在 $\xi=\xi_1$ 处取得，那里推论 11.3 的大筛法指数 $(1-\xi-\xi\Delta_u)/u$ 与引理 11.1 的指数 $2\xi\tau_k$ 相等。对一切 $\alpha$ 作大小为 $P^{1/2}$ 的两因子分解（如 [44, §5] 中那样）对应于推论 11.3 的极限情形 $\xi=\tfrac12$，它本身只给出 $1/\rho=(2C_0+o(1))k=(12.63+o(1))k$。[44] 的非局部化界对应于高度为 $P^{k/2}$ 的弧上的指数 $\tau_k$：若 $a/q$ 是无理数 $\alpha$ 的连分数的一个收敛项，且 $P=N:=q^{2/k}$，则当 $Q<P^{k/2}/(L+1)$ 时，对 $l\leqslant L$ 点 $l\alpha$ 不在 $\mathfrak{M}(Q;P)$ 中；而引理 11.4(ii) 证明中的论证（以引理 11.1 代替该引理的第 (i) 部分）给出自然数 $n\leqslant N$ 使 $\|\alpha n^k\|<N^{-\tau'_k+\varepsilon'}$，其中 $\varepsilon'>0$ 任意固定、$q$ 大，而 $\tau'_k:=\tau_k/(1+2\tau_k/k)=\tau_k-O(k^{-3})$。这一小损失来自高度：对 $l\leqslant L$，引理 11.1 只给出 $f(l\alpha)\ll P^{1-\tau_k}L^{2\tau_k/k}$，而取 $L=H$ 时，$\sum_{l\leqslant H}|f(l\alpha)|$ 为 $o(P)$ 仅当 $H\leqslant P^{\tau'_k-\varepsilon'}$。对具有有界部分商数的数 $\alpha$，每个大的 $N$ 都是这种类型（至多差一个有界因子）。因此接近 $P^{k/2}$ 的弧同时限制了

局部化界与非局部化界；而由 §11.2，推论 8.5 的矩并不改进那里可用的指数 $\tau_k$。

### 12. 结语（Concluding remarks）

#### 12.1. 中间系数（Intermediate coefficients）

设 $A$、$Y$ 与 $\alpha_i(n_0)$ 如引理 4.4 的证明中那样。对 $2\leqslant r\leqslant D$，$\alpha_r(n_0)$ 的分母是 $q_r=\prod_p p^{\max\{e_p-rs_p,0\}}$。忽略模的舍入，我们有 $A=q^{1/(D+1)}=X^u$，其中 $u:=U/(D+1)$，$Y=X^{1-u}$，$q_r=X^{(D+1-r)u}$；特别地 $q_D=A$。利用等差数列 $n_0+Ay$ 有三种方式。

*逐个剩余类.* 可以对模 $A$ 的每个剩余类分别用关于系数 $\alpha_r$ 的 Weyl 型不等式来估计其上的和：由 [35, Theorem 5.2] 连同最优中值 [5, 50]，即由 [3, Theorem 5]，我们有
$$\mathcal{S}\ll X^{1+\varepsilon}\big(q_r^{-1}+Y^{-1}+q_rY^{-r}\big)^{1/(D(D-1))};\tag{12.1}$$
$r=D$ 的情形就是 [12, Lemma 3.1] 的手法。(12.1) 中的节省量是
$$\frac1{D(D-1)}\min\Big\{1-\frac U{D+1},\ \frac{U(D+1-r)}{D+1},\ r-U\Big\}\leqslant\frac{D+1-U}{(D-1)D(D+1)},\tag{12.2}$$
而 $A$ 越大越糟。因此需要 $r>U$；并且无论 $q_r$ 多大，节省量都受项 $Y^{-1}$ 的限制，因为单个剩余类很短。

*每个类用一个等差数列.* 可以对所有剩余类一起应用中值定理，取等差数列 $n_0+Ay$（$1\leqslant n_0\leqslant A$），并只用首项系数 $\alpha_D$ 来界定 $N$。本文第一版就是这样做的。它给出 $\mathcal{S}\ll X^{1+\varepsilon}(Y^{-D}+q_D^{-1})^{1/(D(D+1))}$，其节省量为 $\min\{u,D(1-u)\}/(D(D+1))$：项 $Y^{-1}$ 被换成了 $Y^{-D}$，但由于 $\alpha_D(n_0)$ 只依赖于 $n_0$ 模 $q_D$，节省量不能超过 $q_D^{-1}$ 项所给出的。

*平移.* 在引理 4.4 中，所有等差数列 $n_0+Ay$（$n_0\in\mathcal{R}$）都被使用，因此每个 $n$ 被表示 $Y$ 次。在模 $A$ 的一个剩余类上，系数 $\alpha_D(n_0)$ 为常数，但 $\alpha_{D-1}(n_0)$ 跑过一个步长具有精确分母 $q_D$ 的等差数列；同时计入两个系数的点，就把 $q_D^{-1}$ 换成了 $q_D^{-2}+(q_DY)^{-1}$；见 (4.7)。节省量变为 $\min\{2u,1,D(1-u)\}/(D(D+1))$。由于 $q_DY=X$，中间项就是该方法的极限：(4.6) 不能给出多于 $X^{-1/(D(D+1))}$ 的东西，因为 $N\geqslant1$。

对固定的次数 $D\geqslant3U$，取最佳 $r$ 的节省量 (12.2) 大于同一 $D$ 下引理 4.4 的节省量。但引理 4.4 是在 $D\approx U$ 时应用的，此时比较反过来：(12.2) 在一切 $D$ 与 $r$ 上的最大值从不超过 $\varsigma(U)$。二者在 $U=\tfrac32$ 处一致，那里都给出 $\mathcal{S}\ll X^{3/4+\varepsilon}$；对 $U\geqslant2$ 它们的比至多为 $0.59$，对 $U\geqslant\tfrac72$（即引理 4.4 被使用的范围）至多为 $\tfrac12$，而当 $U\to\infty$ 时趋于 $\tfrac4{27}$，最佳次数为 $D\approx\tfrac23U$。若从 (12.1) 中去掉项 $q_rY^{-r}$，结论相同。这些比较已对 $U\leqslant600$ 作过数值验证。就常数而言：若把引理 4.4 换成 (12.1)，则 $C_0$ 会变成 $6.916$；若还不用引理 4.3(ii)，则会变成 $7.404$；对每个类用一个等差数列时是 $6.3895$，如本文第一版中那样；而用平移时是 $6.313234$。事实上，$\varsigma$ 恰是忽略模的舍入时引理 4.3 与 4.4 所给出的最大节省量。在附录 A 中，计入的是相近的平移对

而非盒中点的最大个数 $\mathcal{N}$；于是节省量 $1/(D(D+1))$ 保持到 $U=D$（引理 A.9）。

#### 12.2. 是什么限制了常数（What limits the constant）

(1) 项 $2\Lambda$ 只通过 $1/\theta^*$ 的平均值而依赖于 $\varsigma$。若对一切 $U$ 都有平方根相消，即恒有 $\varsigma=\tfrac12$，则迭代将给出 $\Psi(\tfrac14)=2+\log3=3.10$ 以代替 $C_0$，而变量个数将受论证的其他部分限制：§9.1 的 (B2) 要求 $s\geqslant2k+3$，并且当 $k$ 是 $2$ 的幂时，奇异级数要求 $s\geqslant4k$。更现实地说，引理 4.3 的一个具有更灵活差分的版本，或引理 4.4 中量 $\mathcal{N}$ 的一个更锐利的界，都会改进 $\varsigma$。忽略模的舍入，界 (4.7) 对 $\tfrac12(D+1)\leqslant U\leqslant D-\tfrac1D$ 给出 $\mathcal{N}\ll1$，而这已无法改进。然而对 $D-\tfrac1D<U<D+1$， (4.7) 中的项 $Y^{-D}$ 占支配地位。它来自模 $A$ 的那些剩余类 $\rho$：对这些 $\rho$，等差数列 $\alpha_{D-1}(\rho+At)$ 可能在 $t$ 跑完一个完整周期 $q_D$ 之前就回到一个长度为 $2Y^{1-D}$ 的盒中；在证明中对每个 $\rho$ 都允许这一点，尽管它只有在等差数列的步长接近于一个分母很小的分数时才可能发生。若能证明 $\mathcal{N}$ 小到鸽巢原理所允许的界，即 $\mathcal{N}\ll X^{\varepsilon}(1+XY^{-D(D+1)/2})$，则 (4.6) 将给出节省量 $\min\{\tfrac1{D(D+1)},\tfrac12(1-\tfrac U{D+1})\}$，$\varsigma$ 在其中为常数的区间将延伸到 $D+1-\tfrac2D$，而 $C_0$ 会降到约 $6.23$；我们不知道如何证明这一点。在附录 A 中，相互作用的平移对的个数是借助两个首项系数来计数的；这条路线给出的常数是 $6.2821\ldots$，连同 $p$ 进指数对给出 $6.2584\ldots$，再加上素数乘子给出 $6.2336\ldots$，计入对计数中的相消后给出 $6.2224\ldots$，而把两者结合起来给出 $6.219627\ldots$，它小于刚才提到的常数，并略小于 [14] 中所宣布的值 $6.219680\ldots$。

(2) 项 $2+\log9$ 反映的是光滑 Weyl 和的容许指数 $k\mathfrak{d}(t)$；对 $t\asymp k$ 的这些指数的任何改进都会直接进入其中。

(3) 劣弧与剪枝花费 $O(\sqrt{k})$ 个变量。在 [12] 中，这项任务交给 $2k$ 个光滑 Weyl 和。若只在 $\mathbb{T}$ 的整体上使用 $f$ 的矩，则由 [8, 11]，$k+O(1)$ 个进一步的光滑 Weyl 和就足够了，而常数将是 $C_0+1$。差别来自 [7] 的理论：在高度为 $Q$ 的弧上，$f$ 的矩本质上是一个长度为 $Q^{2/k}$ 的和的矩 [7, Theorem 4.2]，而 $f$ 在那里满足一个 Weyl 型界，因此 $r$ 阶矩的容许指数 $b$ 只需要 $t>b/\tau_k$ 个额外变量。指数 $\tau_k$ 只影响项 $W_k(\Theta)$；见注记 11.5。

(4) 在定理 2.3 中，和 $-2T(\Theta)+W_k(\Theta)$ 约为 $\tfrac2\Theta(\log y_k(\Theta)-2)$，对大的 $k$ 它仅在 $\Theta$ 超过约 $0.62\sqrt{k}$ 时才为负；而舍入项 $2R_k(\Theta)$ 当 $\Theta(\Theta+4)\to k$ 时趋于无穷。二者之间的平衡就是定理 1.1 中 $\sqrt{k}$ 阶项的来源。若引理 4.5 中对 $\theta\asymp\sqrt{k}$ 的舍入损失更小，这一项就会减小。在附录 A 中损失是更低阶的，限制 $\Theta(\Theta+4)<k$ 消失，而 $\sqrt{k}$ 阶的项变为负的（命题 A.33 与注记 A.40）。

#### 12.3. Chow 与 Dietmann 论文中的常数（The constants in the paper of Chow and Dietmann）

在 [12] 中有 $c=10^{-3}$（引理 3.1）、一个满足 $0<b<\min\{1,c/2\}$ 的数 $b$ 以及一个整数 $A_0\geqslant\max\{100/b,b^{-2}\}$（§5），还有数 $r=3A_0k+1$（推论 5.2）与 $s=2k+r$（§6）。由于 $b<1/2000$ 迫使 $A_0>4\cdot10^6$，最小的容许值是 $A_0=4000001$，取 $b=A_0^{-1/2}$，此时 $s=12000005k+1$。[12] 中“$k$ 大”的要求是显式不等式，我们找到的最严格的一条是那里的 (3.5)，它对 $k\geqslant122878$ 成立；对更小的 $k$，界 (1.1) 要好得多。在这个意义上，[12] 的论证按那里所选的参数给出：对所有 $k$ 有 $G(k)\leqslant12000005k+1$。

[12] 中关于对所有 $k$ 有 $G(k)\leqslant8.4k$ 的断言在那里未加证明地陈述，它包含在定理 1.2 中。我们不知道 $8.4$ 这个数字是如何得到的。两点观察可能有关。首先，界 (1.1) 恰好对 $k\leqslant66$ 给出 $G(k)\leqslant8.4k$，所以该断言需要对每个 $k\geqslant67$ 都有本类型的界。其次，若在本论证中把节省量 $\varsigma$ 换成 (12.1) 所给出的值，并最优地选取次数与系数、对 $U<2$ 使用引理 4.3(i)，则 $C_0$ 变为 $7.404$；若此外对劣弧与剪枝（§12.2）再使用 $k+O(1)$ 个光滑 Weyl 和，则它变为 $8.404$。以 [12, Lemma 3.1] 的节省量 $X^{-10^{-3}/\theta^2}$ 而言，常数 $C_0$ 变为 $4+\log(8\cdot10^3)=12.99$。

