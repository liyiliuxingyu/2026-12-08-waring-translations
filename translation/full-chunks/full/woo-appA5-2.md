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
