### 附录 A　带两个系数的均值、指数对、一个递归，以及常数 6.219627

在引理 4.4 的证明中，和 $\mathcal{S}$ 被拆成模 $A$ 的等差数列的平移，而系数向量落在同一个盒子中的那些平移的最大个数 $N$，则借助前两个系数来界定。在指数和的经典理论中，Heath-Brown [25] 用 Vinogradov 中值定理证明了一个 $k$ 阶导数判别法，其中 van der Corput 的指数 $1/(2^k-2)$ 被换成 $1/(k(k-1))$；那里的新要素是对这样的点对的计数：在这些点对上，相邻两阶的 Taylor 系数在模 $1$ 意义下接近相等。对于四阶导数判别法，Robert 与 Sargos [32] 曾把指数 $\frac{1}{14}$ 改进为 $\frac{1}{13}$，而 Robert [31] 达到了 $\frac{1}{12}$ 以下的所有指数。在本附录中，[25] 的想法被移植到 §4 的和 $S$ 上（引理 A.9）。

与引理 4.4 相比，有一处变化：不再是统计盒子中平移的最大个数，而是用前两个系数来计数相互作用的平移对。对每个次数 $D\geqslant 3$，这在整个范围 $\frac12(D+1)\leqslant U\leqslant D$ 内给出节省 $X^{-1/(D(D+1))}$，只差一个因子 $X^{\varepsilon}$ 以及舍入的影响；而引理 4.4 只在 $U\leqslant D-\frac1D$ 时给出这一节省，超过这一点之后，节省要小一个因子 $D/(D+1)$。

这一新的估计取代了引理 4.4 以及引理 4.3(ii) 中 $j\geqslant 4$ 的情形；单凭它，就会把常数 $C_0$ 降到 $6.2821\ldots$。对和 $\mathcal{S}$ 的估计还有四处进一步的变化，归功于 Davidson [13, 14]，第五处则把其中两处结合起来。第一处 [13, 引理 3.2]：若把引理 4.3(ii) 的差分步骤中的平移取为模的适当除数的倍数，则那里由模的舍入造成的损失 $X^{\vartheta/2}$ 消失（引理 A.14）；这降低了对每个 $k$ 的界，而对小的 $k$ 降低最多。第二处 [13, 命题 3.3]：Milićević [28] 的 $p$ 进指数对可用于模 $q\mid m^k$。我们证明一个版本，其中 $m$ 的素因子造成的损失只来自那些 $e_p$ 很小的素数 $p$（命题 A.15）；这把常数降到 $6.2584\ldots$，并把大 $k$ 的界降低约 $0.4\%$（没有它，下面就会得到 $G(1000)\leqslant 6208$ 与 $G(5000)\leqslant 31124$，而不是 $G(1000)\leqslant 6186$ 与 $G(5000)\leqslant 31014$）。第三处 [14, §4]：当平移乘以来自一个二进区间的素数时，新估计的节省 $1/(D(D+1))$——即两系数论证的极限——可以被超过（引理 A.12）。连同在点 $41/382$ 处取代 $1/10$ 的区制变更（见引理 A.26 后的注记），这把常数降到 $6.2336\ldots$，并把大 $k$ 的界再降低 $0.4\%$（从 $G(1000)\leqslant 6219$ 与 $G(5000)\leqslant 31199$ 降到 $G(1000)\leqslant 6196$ 与 $G(5000)\leqslant 31077$）。第四处 [14, §7]：平移对的计数本身就是一个指数和之和，即沿一条频率线求和，而这些和展现出抵消；因此节省 $1/(D(D+1))$ 在超过 $U=D$ 之后仍然保持（引理 A.17）。我们用一两次差分步骤加上完备化来估计沿线之和，从而证明这一点；这把常数降到 $6.2224\ldots$，并把大 $k$ 的界再降低 $0.15\%$（降到 $G(1000)\leqslant 6187$ 与 $G(5000)\leqslant 31025$）。第五处：乘子可以与抵消相结合。引理 A.12 要求两个中心的领头系数精确相等，这限制了乘子的指数为 $(D-U)/D$，使它们在 $U=D$ 处不起作用。我们用引理 A.17 的方法来计数领头系数不同的中心对；对两个乘子而言，沿线之和的相位是两个不同伸缩之差，而这些用只需一个 Taylor 系数精确的导数判别法来估计（引理 A.19–A.23 与推论 A.24）。于是节省超过 $1/(D(D+1))$，直到引理 A.17 的节省开始下降的那一点为止。这把常数降到 $C_0^{\star}=6.219627\ldots$。中等 $k$ 的界只降低一点点，降到 $G(1000)\leqslant 6186$ 与 $G(5000)\leqslant 31014$（当 $k=5000$ 时约 $0.035\%$）；收益随 $k$ 增长，其极限为 $0.045\%$。还有三处变化涉及从和 $S$ 的估计到 $G(k)$ 的界的过渡。第一，模的舍入处理得比引理 4.5 更仔细：每个估计都带着它实际遭受的损失使用，只要它是最优的；而定义 2.2 对最大步长 $\Theta$ 的条件不再需要（§A.3）。因此定理 1.1 中 $\sqrt{k}$ 阶的项变为负的。第二，§8 的势函数用步长的精确长度来构造，这使 $G(k)$ 的界降低约 $\log k$（定理 A.31）。第三，把各步视为一个递归，并用指数和的大值代替各阶矩来剪去高度大的弧，从而不再需要势函数的凹性（定理 A.36）；对 $37\leqslant k\leqslant 5000$，这使界再降低 $1$ 到 $10$。该递归对一切 $k\geqslant 6$ 适用。对 $9\leqslant k\leqslant 36$，它给出 $G(k)$ 的界；对 $7\leqslant k\leqslant 36$，给出 $G^+(k)$ 的界，二者都改进文献中的结果；对 $7\leqslant k\leqslant 20$，我们把它与 Vaughan 和 Wooley [38] 的容许指数表结合起来。

结果陈述于 §A.1，本附录的组织如下。估计在 §A.2 中证明。§A.3 包含由它导出的节省函数、其舍入损失，以及用来从下方界定该函数的估计链。在 §A.4 中，我们分离出 §8 的归纳所依赖的势函数的性质，并记录指数低于 $37$ 时所用到的 §§3–9 的内容。然后构造两个势函数。第一个是 §8 中势函数的类似物，带一个最大步长 $\Theta$（§A.5）；它通过显式计算给出 $k\geqslant 5000$ 的界，以及关于小数部分的结果（§A.8）。第二个是递归的势函数（§A.6）；配合 §A.7 的计算，它给出 $k\leqslant 5000$ 时 $G(k)$、$G^+(k)$ 以及 $F$ 的均值的界。各定理在 §A.9 中证明，§A.10 包含一些注记，§A.11 描述 §10.4 的程序中与本附录有关的部分。§§3–11 按 §A.4 中所述的改动、以及在定理 A.31 与 A.36 的证明中所作的改动来使用。

第四处与第五处变化，即引理 A.16–A.23 以及推论 A.18 与 A.24，它们提供定义 A.25 中的数 (f) 与 (g)，约需二十页，而只把常数降低 $0.0112$ 与 $0.0028$。初读时可以把它们略过，连同后文论证中与这些数有关的部分；附录其余部分于是给出常数 $6.2336\ldots$ 以代替 $C_0^{\star}$。

#### A.1　结果（Results）

对整数 $D\geqslant 4$，令
$$\Lambda_D:=\frac{1}{D+1}\log\Big(1+\frac{2(D+1)}{D^2}\Big),\qquad
\Lambda_D^{\star}:=\frac{1}{2(D+1)}\log\frac{(D^2+D+2)(D+1)(D+2)}{D^4},$$
以及
$$\Lambda_D^{(1)}:=\frac{2(3D+1)}{3(D+1)(2D+1)}\log\frac{2(3D+1)(2D^2+D+2)}{D(6D+1)(2D-1)}+\frac{1}{2(D+1)}\log\frac{(6D+1)(D+2)}{3(2D^2+D+2)},$$
$$\Lambda_D^{(2)}:=\frac{7D+4}{(D+1)(7D+5)}\log\frac{(7D+4)(7D^2+5D+10)}{D(7D+3)(7D-2)}+\frac{1}{2(D+1)}\log\frac{(7D+3)(D+2)}{7D^2+5D+10}.$$
令 $\Lambda_D^{\sharp}:=\Lambda_D^{(2)}$（$4\leqslant D\leqslant 6$），$\Lambda_D^{\sharp}:=\Lambda_D^{(1)}$（$D\geqslant 8$），并令
$$\Lambda_7^{\sharp}:=\frac{53}{432}\log\frac{53}{47}+\frac{11}{90}\log\frac{321}{301}+\frac{1}{16}\log\frac{129}{107},$$
对 $D\geqslant 15$，令
$$\Lambda_D^{\dagger}:=\frac{3D+4}{6(D+1)(D+2)}\log\frac{(D+2)^2(2D+1)(3D+1)P_D}{(3D+4)N_D}+\frac{2(3D+1)}{3(D+1)(2D+1)}\log\frac{N_D}{D(D+1)(2D-1)P_D},$$
其中 $P_D:=6D^2+17D+4$，$N_D:=12D^5+52D^4+97D^3+111D^2+64D+12$。对 $4\leqslant D\leqslant 14$，令 $\Lambda_D^{\dagger}$ 为 $1/(t\theta^{\star}(t))$ 在 $\frac{1}{(D+1)(D+2)}<t\leqslant\frac{1}{D(D+1)}$ 上的积分，其中 $\theta^{\star}$ 是 §A.3 中的函数；它是三到五个形如 $c\log x$ 的数之和（$c$ 与 $x$ 为有理数），这些数由表 7 中 $\theta^{\star}$ 的线性片段确定，而那里也给出了这些值。置
$$\begin{aligned}
\Lambda^{\star}:={}&\frac{52}{145}\log\frac{6232}{5797}+\frac{11}{31}\log\frac{1309}{1216}+\frac{13}{37}\log\frac{5708}{5005}+\frac{104}{301}\log\frac{141440}{132711}+\frac{25}{81}\log\frac{14167}{13600}+\frac{75}{248}\log\frac{5275}{5027}\\
&+\frac{3}{10}\log\frac{231}{211}+\frac{13}{44}\log\frac{51}{49}+\frac{75}{256}\log\frac{1505}{1377}+\frac{57}{196}\log\frac{9207}{8815}+\frac{26}{93}\log\frac{205}{187}+\frac{11}{40}\log\frac{34}{31}\\
&+\frac{13}{48}\log\frac{382}{325}+\frac{52}{197}\log\frac{7085}{6494}+\frac{11}{42}\log\frac{629}{545}+\frac{8}{31}\log\frac{660}{629}+\frac{1}{6}\log\frac{34}{33}+\frac{25}{168}\log\frac{57}{50}\\
&+\frac{25}{104}\log\frac{275}{171}+\frac{1}{8}\log\frac{25}{22}+\frac{4}{35}\log\frac{39}{32}+\sum_{D\geqslant 4}\Lambda_D^{\dagger}=1.050658\ldots,
\end{aligned}$$
$$C_0^{\star}:=2+\log\frac{341}{41}+2\Lambda^{\star}=6.219627\ldots.\tag{A.1}$$
于是 $C_0-C_0^{\star}=0.09360\ldots$，其中 $C_0$ 如 (1.3)。有 $\Lambda_D^{\dagger}<\Lambda_D^{\sharp}<\Lambda_D^{\star}<\Lambda_D$；这四个数是各层 $\frac{1}{(D+1)(D+2)}<t\leqslant\frac{1}{D(D+1)}$ 对常数的贡献，分别对应以下情形：完整使用本附录的估计、不用推论 A.24、不用引理 A.17 与推论 A.24、以及不用引理 A.12 与 A.17 与推论 A.24（见引理 A.26 后的注记）。

**定理 A.1（Theorem A.1）.** 对每个 $k\geqslant 6$ 有 $G(k)<C_0^{\star}k-0.46\sqrt{k}$；对 $639\leqslant k\leqslant 5000$ 有 $G(k)<C_0^{\star}k-\sqrt{k}$。此外
$$G(k)\leqslant C_0^{\star}k-0.9856\sqrt{k}+\tfrac73\log k+12\qquad(k\geqslant 5000).$$
特别地 $\limsup_{k\to\infty}G(k)/k\leqslant C_0^{\star}$。

**定理 A.2（Theorem A.2）.** 对每个 $k\in\mathbb{N}$ 有 $G(k)<C_0^{\star}k$；特别地 $G(k)<6.219628k$。

该方法对较小的指数也适用（定理 A.36）。对 $21\leqslant k\leqslant 36$，它给出表 8 中的界，这些界比 (1.1) 中的界小 $31$ 到 $64$；例如，它给出 $G(21)\leqslant 122$、$G(30)\leqslant 179$ 与 $G(36)\leqslant 217$，以代替 $153$、$229$ 与 $281$。对 $7\leqslant k\leqslant 20$，均值估计 (7.1) 可以换成 Vaughan 与 Wooley [38] 所制成的容许指数表，此时该方法给出
$$G(9)\leqslant 45,\quad G(10)\leqslant 51,\quad G(11)\leqslant 57,\quad G(12)\leqslant 63,\quad G(13)\leqslant 70,\quad G(14)\leqslant 76,$$
$$G(15)\leqslant 82,\quad G(16)\leqslant 88,\quad G(17)\leqslant 95,\quad G(18)\leqslant 101,\quad G(19)\leqslant 107,\quad G(20)\leqslant 113$$
（命题 A.38 与表 9）。文献中的界是：对 $9\leqslant k\leqslant 13$ 为 $47,55,63,72,81$ [48, 定理 1.1]，对 $14\leqslant k\leqslant 20$ 为 $89,97,105,113,121,129,137$ [7, 定理 1.3]。在最近的一篇预印本中，Davidson [13, 表 1] 得到 $G(8)\leqslant 38$ 以及对 $9\leqslant k\leqslant 20$ 的界 $44,51,57,64,70,77,83,90,97,104,110,117$；于是他的界在 $k=9$ 时更小，在 $k=10,11,13$ 时二者一致，而我们的界在 $k=12$ 与 $14\leqslant k\leqslant 20$ 时小 $1$ 到 $4$。对 $k=7$ 与 $k=8$，该方法给出 $G(7)\leqslant 33$ 与 $G(8)\leqslant 39$，这没有改进 [48] 的界 $31$ 与 $39$。用劣弧上的经典 Weyl 和可得 $G(8)\leqslant 37$、$G(9)\leqslant 44$ 与 $G(10)\leqslant 50$；而用一张新的容许指数表可得界 $G(13)\leqslant 69$（附录 C）。对 $37\leqslant k\leqslant 5000$，新的界比命题 10.5 中的数 $G^{\sharp}(k)$ 至少小 $46$，并且小 $2.19$ 到 $17.95\%$；例如我们得到 $G(37)\leqslant 224$、$G(50)\leqslant 307$、$G(100)\leqslant 615$ 与 $G(1000)\leqslant 6186$，以代替 $273,353,680$ 与 $6389$（见表 8）。

**定理 A.3（Theorem A.3）.** (i) 设 $k\geqslant 6$ 是不为 $2$ 的幂的自然数。则
$G^+(k)<\frac12C_0^{\star}k-0.16\sqrt{k}$。此外
$$G^+(k)\leqslant \tfrac12C_0^{\star}k-0.4928\sqrt{k}+\tfrac76\log k+7\qquad(k\geqslant 5000).$$
(ii) 有
$$G^+(7)\leqslant 17,\quad G^+(9)\leqslant 23,\quad G^+(10)\leqslant 26,\quad G^+(11)\leqslant 29,$$
$$G^+(12)\leqslant 32,\quad G^+(13)\leqslant 35,\quad G^+(14)\leqslant 38,\quad G^+(15)\leqslant 41,$$
$$G^+(17)\leqslant 48,\quad G^+(18)\leqslant 51,\quad G^+(19)\leqslant 54,\quad G^+(20)\leqslant 57,$$
且对 $21\leqslant k\leqslant 36$、$k\neq 32$ 有 $G^+(k)\leqslant\ell^{\flat}(k)$，其中数 $\ell^{\flat}(k)$ 是表 8 中的那些。

于是，在不是 $2$ 的幂的那些数 $k$ 上，$G^+(k)/k$ 的上极限至多为 $\frac12C_0^{\star}=3.1112\ldots$，而定理 1.3(i) 已经是最优可能的了。在 (ii) 中，数 $\ell^{\flat}(k)$ 介于 $61$ 与 $109$ 之间。[7, 定理 9.1] 中记录的 $G^+(k)$ 的界，对 $k=14,15,17,18,19,20$ 分别是 $45,49,57,61,65,69$（该文表 3），而对 (ii) 中其他的 $k$ 则是 $\lceil\frac12k(\log k+4.20032)\rceil$；对 $k=7$ 与 $9\leqslant k\leqslant 13$，这分别是 $22,29,33,37,41,44$，而对 $21\leqslant k\leqslant 36$，它介于 $77$ 与 $141$ 之间。因此，当 $k\leqslant 20$ 时，(ii) 把这些界改进了 $5$ 到 $12$；当 $21\leqslant k\leqslant 36$ 时改进了 $16$ 到 $32$。对 $k\leqslant 13$，与 [38] 的表格比较更能说明问题。设 $\tau_k'$ 是 [38] 中 $k$ 对应表格下方印出的 Weyl 型指数。用这些表构成的数 $\min_s\big(s+\lfloor\Delta_s/(2\tau_k')\rfloor+1\big)$，对 $14\leqslant k\leqslant 20$ 与 [7, 表 3] 的条目一致，而对 $k=7$ 与 $9\leqslant k\leqslant 13$ 分别是 $17,25,29,33,37,41$。因此对 $k=7$，(ii) 给不出新东西；而对 $9\leqslant k\leqslant 20$，它把这些数改进了 $2$ 到 $12$。Davidson [13, 定理 1.2 与表 1] 对 $k=9,\ldots,15$ 与 $17,\ldots,20$ 证明了同一类结果（带有例外集中的幂次节省），涉及的幂个数为 $23,26,29,33,36,39,42,49,52,56,59$；对 $k\leqslant 11$，(ii) 给出相同的数，而对 $12\leqslant k\leqslant 20$ 给出的数小 $1$ 或 $2$。用劣弧上的经典 Weyl 和可得 $G^+(7)\leqslant 16$、$G^+(9)\leqslant 22$ 与 $G^+(10)\leqslant 25$，以及 $k=8$ 时的数 $\ell=19$（附录 C）。

当 $k$ 是 $2$ 的幂时，定理 2.4(ii) 中容许的整数 $\ell$ 也变小（定理 A.36(ii)）。对 $k=8,16,32$，可以取 $\ell=20,44,96$；这里 [7, 定理 9.2] 对 $k=16$ 与 $k=32$ 给出 $53$ 与 $123$，而 Davidson [13, 表 1] 对一个相关的剩余类集合，对 $k=8$ 与 $k=16$ 给出 $20$ 与 $46$。对 $k=64,128,256,512,1024,2048,4096$，§10.3 的数 $228,427,831,1646,3271,6515,12996$ 可以换成 $197,394,789,1581,3168,6344,12700$。例如，几乎所有满足 $n\equiv j\ (\mathrm{mod}\ 256)$（$1\leqslant j\leqslant 197$）的自然数 $n$ 都是 $197$ 个六十四次幂之和。

**定理 A.4（Theorem A.4）.** 定理 1.4 的结论对每个 $k\geqslant 6$ 在 $s_1:=C_0^{\star}k-0.54\sqrt{k}$ 时成立，对 $471\leqslant k\leqslant 5000$ 在 $s_1:=C_0^{\star}k-\sqrt{k}$ 时成立。

**定理 A.5（Theorem A.5）.** 设 $k\geqslant 37$，并设 $\alpha$ 是实数。则只要 $N$ 相对于 $k$ 充分大，就有
$$\min_{1\leqslant n\leqslant N}\|\alpha n^k\|<N^{-1/(10.7336k-1.51\sqrt{k})}.$$
若 $k\geqslant 699$，则上式以 $10.7336k-1.97\sqrt{k}$ 代替 $10.7336k-1.51\sqrt{k}$ 仍成立；若 $k\geqslant 5000$，则以 $10.7336k-2.37\sqrt{k}+\frac73\log k+8.2$ 代替时仍成立。此外，对每个 $k\geqslant 37$，该最小值小于 $N^{-1/(10.8k)}$。

对 $37\leqslant k\leqslant 5000$，定理 A.5 的证明依赖于 §A.8 中的数 $B^{\natural}(k)$ 与 $\Theta^{\natural}(k)$（命题 A.39(i)），它们是在带定向舍入的浮点运算中计算出来的。这项计算在如下假设下是严格的：浮点库的对数在出现的那些自变量处的精度不超过最后一位的四个单位；在 $60\,000$ 个抽样自变量上，其误差低于 $0.6$ 个单位（§A.11）。本附录的其他结果不依赖于这一假设。

这里 $10.7336$ 是 $C_0^{\star}+\frac12\cdot 9.027901=10.73357\ldots$ 向上取整的值。对每个 $k\geqslant 37$，这些指数都大于 [11] 在 §1.1 中展示的那个指数（当 $k\leqslant 5000$ 时由命题 A.39(i)，当 $k$ 更大时因为 $10.7336<\log k+8.02113$）；例如，当 $k=100$ 与 $k=1000$ 时，我们得到的指数是 $1/1058$ 与 $1/10669$，而不是定理 1.5 之后提到的指数 $1/1104$ 与 $1/10851$（见表 10）。对大的 $k$，该指数约为 [44] 的非局部化界中指数的 $84\%$。

表 5 表明在 $k$ 的每个范围内五个定理分别依赖于本附录的哪些结果。直到 $k=5000$，$G(k)$、$G^+(k)$ 以及均值的界都来自 §A.6 的递归（数值求值）；超出这个范围，它们来自定理 A.31 的势函数与一个显式估计，后者更弱（在 $k=5000$ 时二者给出 $G(k)\leqslant 31014$ 与 $G(k)\leqslant 31060$）。关于小数部分的结果则始终依赖于定理 A.31，原因在 §A.8 开头作了解释。

| 所界定的量 | $k$ 的范围 | 势函数 | 求值 |
|---|---|---|---|
| $G(k)$ | $k\leqslant 5$ | | (1.1) |
| $G(k)$，$G^+(k)$ | $7\leqslant k\leqslant 20$ | 定理 A.36，配合 [38] | 命题 A.38 |
| $G$，$G^+$，均值 | $6\leqslant k\leqslant 5000$ | 定理 A.36 | 命题 A.37 |
| | $k\geqslant 5000$ | 定理 A.31 | 命题 A.33 |
| 小数部分 | $37\leqslant k\leqslant 5000$ | 定理 A.31 | 命题 A.39(i) |
| | $k\geqslant 5000$ | 定理 A.31 | 命题 A.39(ii) |

表 5. 定理 A.1–A.5 中各界的来源。

这些定理实现了 §12.2 中预期的两项改进。在 §12.2 的 (1) 处曾观察到：若能把引理 4.4 中的数 $N$ 界定得像鸽笼原理所允许的那么小，就会导致常数 $6.23$。新的估计走完了这段路程的一部分：平移对的计数把节省 $X^{-1/(D(D+1))}$ 从 $U\leqslant D-\frac1D$ 延拓到 $U\leqslant D$，这给出常数 $6.2821$。§12.2 中未考虑的指数对、素数乘子以及平移对计数中的抵消，把它进一步降到 $C_0^{\star}$；这比那里提到的常数 $6.23$ 还小：借助其中最后两种手段，节省超过 $1/(D(D+1))$，或者在 $U=D$ 之后仍然保持。在 (4) 处，定理 1.1 中 $\sqrt{k}$ 阶的项被追溯为引理 4.5 对大小约为 $\sqrt{k}$ 的步长的舍入损失。这些损失现在阶更小，而该项变为负的（命题 A.33）；比 $\sqrt{k}$ 更大的步长同样可用，会把它进一步改进（注记 A.40）。§12.2 未考虑步长的精确长度；它对应于下文定理 A.31 中的项 $-\log(z_k/\tau_k)$，而 §A.6 的递归在同一方向上走得更远。

#### A.2　估计（The estimate）

设 $k,J,X,m,\vartheta,q,U,e_p,a$ 与 $\mathcal{S}$ 如 §4。设 $D$ 是满足 $2\leqslant D\leqslant k-1$ 的整数，并置
$$u:=k-D,\qquad s_p:=\max\{1,\lceil e_p/(D+1)\rceil\},\qquad A:=\prod_{p\mid m}p^{s_p},$$
$$q_r:=\prod_{p\mid m}p^{\max\{e_p-rs_p,0\}}\qquad(r=D-1,D).$$
于是 $1\leqslant u<u+1\leqslant k-1$，且当 $D=k-1$ 时 $u=1$；而 $s_p$、$A$ 与 $q_D$ 正是引理 4.4 证明中出现的那些数。当 $e_p\geqslant 1$ 时 $e_p/(D+1)\leqslant s_p\leqslant(e_p+D)/(D+1)$，当 $e_p=0$ 时 $s_p=1$。因此
$$\begin{aligned}
q^{\frac1{D+1}}&\leqslant A\leqslant q^{\frac1{D+1}}m, &\qquad q^{\frac1{D+1}}m^{-D}&\leqslant q_D\leqslant q^{\frac1{D+1}}, &\qquad q_{D-1}&\geqslant q^{\frac2{D+1}}m^{1-D},\\
q_D&\mid A, &\qquad q_D&\mid q_{D-1}, &\qquad q_{D-1}&\leqslant q_D^2m^D.
\end{aligned}\tag{A.2}$$
关于最后一个不等式，注意：若 $e_p\geqslant Ds_p$，则 $v_p(q_{D-1})-2v_p(q_D)=(D+1)s_p-e_p\leqslant D$；否则 $v_p(q_D)=0$ 且 $v_p(q_{D-1})<s_p<D$。这里 $s_p<D$，因为当 $e_p=0$ 时 $s_p=1$，而当 $e_p\geqslant 1$ 时 $(D+1)s_p\leqslant e_p+D<Ds_p+D$。

**引理 A.6（classes，类）.** *设 $p>k$ 为素数。模 $p$ 的既约剩余类可以分成少于 $6k^5$ 个集合，使得在每个集合上映射 $x\mapsto x^i$（$i\in\{u,u+1,2u-1,3u-1\}$）都是单射，并且当 $u\geqslant 2$ 时映射 $x\mapsto x^{u-1}$ 也是单射。*

*证明.* 令 $E:=u(u+1)(2u-1)(3u-1)\max\{u-1,1\}$，于是 $E<6k^5$；并令 $\Gamma$ 为满足 $\omega^E=1$ 的模 $p$ 剩余 $\omega$ 所组成的群，它至多有 $E$ 个元素。令 $\mathcal{X}$ 为 $\Gamma$ 在 $(\mathbb{Z}/p\mathbb{Z})^{\times}$ 中的各个陪集的一个代表集。则诸集合 $\omega\mathcal{X}$（$\omega\in\Gamma$）构成 $(\mathbb{Z}/p\mathbb{Z})^{\times}$ 的一个划分。若 $x,x'\in\omega\mathcal{X}$，且对上述指数之一有 $x^i=x'^i$，则 $x'/x\in\Gamma$，因为 $i$ 整除 $E$；于是 $x/\omega$ 与 $x'/\omega$ 是 $\mathcal{X}$ 中属于同一 $\Gamma$-陪集的元素，从而 $x=x'$。□

我们为每个素数 $p\mid m$ 固定这样一个划分；它依赖于 $u=k-D$。两个与 $m$ 互素的整数（无论正负）称为**等价的**，若对每个 $p\mid m$，它们的模 $p$ 剩余落在该划分的同一个集合中。等价类至多有 $(6k^5)^J$ 个。（指数 $u$ 与 $u+1$ 用于引理 A.7 与 A.8，其余的则用于引理 A.17。）

**引理 A.7（valuations，赋值）.** *若 $n$ 与 $n'$ 等价，则对每个素数 $p\mid m$ 有 $v_p(n^u-n'^u)=v_p(n^{u+1}-n'^{u+1})=v_p(n-n')$。*

*证明.* 设 $i\in\{u,u+1\}$。若 $p\nmid n-n'$，则由划分的选取有 $n^i\not\equiv n'^i\pmod p$，三个赋值全为 $0$。若 $p\mid n-n'$，则 $n^i-n'^i=(n-n')\sum_{l<i}n^ln'^{i-1-l}$，而该和在模 $p$ 下同余于 $in^{i-1}$；由于 $p\nmid n$ 且 $i\leqslant k<p$，它不被 $p$ 整除。□

**引理 A.8（pairs，对）.** *设 $\mathcal{V}$ 是一个由与 $m$ 互素、两两等价的整数组成的集合，并设 $\mathcal{V}$ 包含在一组 $L$ 个连续整数中。设 $r_1\mid r_2$ 为自然数，其素因子都整除 $m$（包含 $r_1=1$ 的情形）；设 $b_1,b_2$ 为满足 $(b_1,r_1)=(b_2,r_2)=1$ 的整数，并设 $\delta_1,\delta_2>0$。则满足*
$$\Big|\frac{b_1(n^u-n'^u)}{r_1}\Big|\leqslant\delta_1\qquad\text{与}\qquad\Big|\frac{b_2(n^{u+1}-n'^{u+1})}{r_2}\Big|\leqslant\delta_2\tag{A.3}$$
*的对 $(n,n')\in\mathcal{V}^2$ 的个数至多为*
$$L+\mathcal{N}_1(\delta_2)+2\delta_1\Big(r_1L+(r_1+L)\mathcal{N}_1(2\delta_2)\Big),\qquad\text{其中}\quad\mathcal{N}_1(\delta):=\frac{2L^2}{r_2}+4k^Jd(r_2)\delta\Big(\frac{Lr_2}{r_1^2}+\frac{L^2}{r_1}\Big),$$
*而 $d(r_2)$ 是 $r_2$ 的除数个数。若 $\delta_1r_1<1$，则这些对的个数至多为 $L+\mathcal{N}_1(\delta_2)$。$\mathcal{V}$ 的元素可以为负，而界随 $L$ 增大。*

*证明.* 假设 $r_1\mid r_2$ 只用于说明下面的数 $c$ 是 $r_1$ 的倍数，而 $\mathcal{V}$ 的元素的等价性只通过引理 A.7 使用。满足 $n=n'$ 的对至多有 $L$ 个。下面我们对给定的 $\delta>0$，计数满足 $n\ne n'$、$r_1\mid n-n'$、且 (A.3) 中第二个条件以 $\delta$ 代替 $\delta_2$ 的那些对；记其个数为 $\mathcal{N}_1^*(\delta)$。置 $h:=n'-n$，于是 $0<|h|<L$，并置 $c:=(h,r_2)$，它是 $r_1$ 的倍数。若 $c=r_2$，则 $h$ 至多有 $2L/r_2$ 种可能，$n$ 至多有 $L$ 种可能。设 $c\ne r_2$，并置 $r':=r_2/c>1$。多项式
$$f_h(t):=\frac{(t+h)^{u+1}-t^{u+1}}{c}$$
有整系数，次数为 $u$，首项系数为 $(u+1)h/c$，并且 $b_2(n'^{u+1}-n^{u+1})/r_2=b_2f_h(n)/r'$。设 $p\mid r'$。则 $v_p(h)=v_p(c)$，故 $f_h$ 的首项系数不被 $p$ 整除；此外由引理 A.7，当 $n$ 与 $n+h$ 等价时，$f_h(n)$ 与 $f_h'(n)=(u+1)\big((n+h)^u-n^u\big)/c$ 都不被 $p$ 整除。于是 $b_2f_h(n)\equiv l\pmod{r'}$，其中整数 $l$ 满足 $0<|l|\leqslant\delta r'$，这至多留下 $2\delta r'$ 个 $l$ 的取值。对其中每个 $l$，所考虑的整数 $n$ 至多落在 $u^J$ 个模 $r'$ 的剩余类中：对每个恰好整除 $r'$ 的素数幂 $p^b$，同余式 $b_2f_h(t)\equiv l\pmod p$ 至多有 $u$ 个解；而由 Hensel 引理，在 $f_h'$ 不被 $p$ 整除的那些模 $p^b$ 的解中，解由它模 $p$ 的剩余唯一确定。一个模 $r'$ 的剩余类中至多含有 $1+L/r'$ 个 $\mathcal{V}$ 的元素。对给定的 $c$，数 $h$ 至多有 $2L/c$ 个，而 $c\geqslant r_1$。因此
$$\mathcal{N}_1^*(\delta)\leqslant\frac{2L^2}{r_2}+\sum_c\frac{2L}{c}\cdot 2u^J\delta(r'+L)\leqslant\mathcal{N}_1(\delta).$$

现在考虑引理中计数的那些满足 $r_1\nmid n-n'$ 的对。设 $r$ 为 $b_1(n'^u-n^u)$ 模 $r_1$ 的最小绝对剩余。则由 (A.3) 有 $|r|\leqslant\delta_1r_1$，而由引理 A.7 有 $r\ne0$；因此 $r$ 至多有 $2\delta_1r_1$ 种可能，且当 $\delta_1r_1<1$ 时一种也没有。对给定的 $n$ 与 $r$，令 $\mathcal{R}(n,r)$ 为出现的 $n'$ 的集合。若 $n_1',n_2'\in\mathcal{R}(n,r)$ 互不相同，则 $n_1'^u\equiv n_2'^u\pmod{r_1}$，从而由引理 A.7 有 $r_1\mid n_1'-n_2'$，并且 $\|b_2(n_1'^{u+1}-n_2'^{u+1})/r_2\|\leqslant2\delta_2$；于是对 $(n_1',n_2')$ 被 $\mathcal{N}_1^*(2\delta_2)$ 计数。反过来，对给定的 $n_1'$ 与 $r$，同余式 $b_1(n_1'^u-n^u)\equiv r\pmod{r_1}$ 同样由引理 A.7 确定 $n$ 模 $r_1$，因此至多有 $2\delta_1r_1(1+L/r_1)$ 个对 $(n,r)$ 使 $n_1'\in\mathcal{R}(n,r)$。由于对每个整数 $N\geqslant0$ 有 $N\leqslant1+N(N-1)$，我们断定
$$\sum_{(n,r)}\#\mathcal{R}(n,r)\leqslant2\delta_1r_1L+\sum_{(n,r)}\#\mathcal{R}(n,r)\big(\#\mathcal{R}(n,r)-1\big)\leqslant2\delta_1r_1L+2\delta_1(r_1+L)\mathcal{N}_1^*(2\delta_2).$$
把三项贡献相加即得引理。□

**引理 A.9（带两个系数的均值）.** *设 $A\leqslant X$，并置 $Y:=\lfloor X/A\rfloor$。则对每个 $\varepsilon>0$ 有*
$$\mathcal{S}\ll X^{1+\varepsilon}\Big(\frac1X+\Big(1+\frac{X}{Y^D}\Big)\Big(\frac1{q_{D-1}}+\frac{q_{D-1}}{Y^{D-1}Xq_D^2}+\frac1{Y^{D-1}q_D}\Big)+\frac{q_D}{Y^DX}\Big)^{\frac1{D(D+1)}}.$$
*隐含常数至多为 $c(k,\varepsilon)^J$，其中 $c(k,\varepsilon)$ 只依赖于 $k$ 与 $\varepsilon$。*

*证明.* $m$ 的每个素因子都整除 $A$，因此对所有整数 $n$ 与 $y$ 有 $(n+Ay,m)=(n,m)$。以两种方式计数满足 $0\leqslant y<Y$ 且 $1\leqslant n+Ay\leqslant X$ 的对 $(n,y)$，得到
$$Y\mathcal{S}=\sum_{\substack{-AY<n\leqslant X\\ (n,m)=1}}\ \sum_{y\in\mathcal{K}_n}e\Big(\frac{a(n+Ay)^k}{q}\Big),$$
其中 $\mathcal{K}_n$ 是 $[0,Y)$ 中的一组连续整数。这里 $n$ 可以为负（$n=0$ 不出现，因为 $(0,m)=m>1$）；引理 A.7 与 A.8 并不要求整数为正。如引理 4.4 的证明中那样，内层和是 $e\big(\sum_{i\leqslant D}\alpha_i(n)y^i\big)$ 在 $y\in\mathcal{K}_n$ 上的和，其中 $\alpha_i(n):=\frac aq\binom{k}{i}A^in^{k-i}$ 对所有整数 $n$ 定义，而它在模意义下不超过 $2g^*(\boldsymbol\alpha(n))$；这里 $\boldsymbol\alpha(n):=(\alpha_1(n),\ldots,\alpha_D(n))$，$g_t$ 与 $g^*$ 如该证明中定义，$Y=\lfloor X/A\rfloor$ 也相同。令 $w:=\frac12D(D+1)$。外层和中出现的整数 $n$ 落入至多 $(6k^5)^J$ 个两两等价的整数集合 $\mathcal{V}$，每个都包含在一个至多有 $2X$ 个整数的区间中；由 Hölder 不等式
$$Y|\mathcal{S}|\leqslant2\sum_{\mathcal{V}}(2X)^{1-1/w}\Big(\sum_{n\in\mathcal{V}}g^*(\boldsymbol\alpha(n))^w\Big)^{1/w}.\tag{A.4}$$
令 $\mathcal{Q}:=\prod_{i\leqslant D}[-Y^{-i},Y^{-i}]$，这是一个体积为 $2^DY^{-w}$ 的盒子。如引理 4.4 的证明中那样，对 $\boldsymbol\beta\in\boldsymbol\alpha+\mathcal{Q}$ 有 $g^*(\boldsymbol\alpha)\leqslant(1+2\pi D)g^*(\boldsymbol\beta)$。对 $\boldsymbol\beta$ 取平均并利用 $g^*$ 的周期性，再用 Cauchy 不等式，得到
$$\sum_{n\in\mathcal{V}}g^*(\boldsymbol\alpha(n))^w\ll Y^w\int_{\mathbb{T}^D}g^*(\boldsymbol\beta)^w\nu(\boldsymbol\beta)\,\mathrm{d}\boldsymbol\beta\leqslant Y^w\Big(\int_{\mathbb{T}^D}g^*(\boldsymbol\beta)^{2w}\,\mathrm{d}\boldsymbol\beta\Big)^{1/2}\Big(\int_{\mathbb{T}^D}\nu(\boldsymbol\beta)^2\,\mathrm{d}\boldsymbol\beta\Big)^{1/2},$$
其中 $\nu(\boldsymbol\beta)$ 是使 $\boldsymbol\beta+\boldsymbol l\in\boldsymbol\alpha(n)+\mathcal{Q}$ 的对 $(n,\boldsymbol l)\in\mathcal{V}\times\mathbb{Z}^D$ 的个数。右端第一个积分 $\ll Y^{w+\varepsilon}$。事实上，引理 4.4 证明中的论证与次数无关，把它界定为 $(\log2Y)^{2w}$ 乘以 $|g_Y|^{2w}$ 在 $\mathbb{T}^D$ 上的均值，而后者由 Vinogradov 中值定理在临界指数 $2w=D(D+1)$ 处 $\ll Y^{w+\varepsilon}$；这对 $D=2$ 是经典的，对 $D=3$ 归功于 Wooley [49]，对 $D\geqslant4$ 归功于 Bourgain、Demeter 与 Guth [5]，而 [50] 覆盖所有次数。至于第二个积分，注意
$$\int_{\mathbb{T}^D}\nu(\boldsymbol\beta)^2\,\mathrm{d}\boldsymbol\beta=\sum_{n,n'\in\mathcal{V}}\sum_{\boldsymbol d\in\mathbb{Z}^D}\mathrm{vol}\Big(\big(\boldsymbol\alpha(n)+\mathcal{Q}\big)\cap\big(\boldsymbol\alpha(n')+\mathcal{Q}+\boldsymbol d\big)\Big).$$
除非 $\boldsymbol\alpha(n)-\boldsymbol\alpha(n')\in\boldsymbol d+2\mathcal{Q}$，否则交集为空；对给定的 $n$ 与 $n'$，这至多留下 $5^D$ 个 $\boldsymbol d$ 的取值，并且除非对 $1\leqslant i\leqslant D$ 有 $\|\alpha_i(n)-\alpha_i(n')\|\leqslant2Y^{-i}$，交集为空。于是第二个积分至多为 $5^D\mathrm{vol}(\mathcal{Q})\mathcal{M}$，其中 $\mathcal{M}$ 是具有这一性质的、$\mathcal{V}^2$ 中的对的个数。因此左端 $\ll Y^{w+\varepsilon}\mathcal{M}^{1/2}$，而由 (A.4)
$$\mathcal{S}\ll X^{1+\varepsilon}\max_{\mathcal{V}}\big(\mathcal{M}/X^2\big)^{1/(2w)}.$$
在 $\mathcal{M}$ 中我们只保留 $i=D$ 与 $i=D-1$ 的条件。由于对 $p\mid m$ 有 $p\nmid a\binom{k}{i}$，数 $\frac aq\binom{k}{D}A^D$ 与 $\frac aq\binom{k}{D-1}A^{D-1}$ 在既约形式下分别是分数 $b_1/q_D$ 与 $b_2/q_{D-1}$，且 $(b_1,q_D)=(b_2,q_{D-1})=1$；于是 $\alpha_D(n)=b_1n^u/q_D$，$\alpha_{D-1}(n)=b_2n^{u+1}/q_{D-1}$。所以引理 A.8 可以取 $r_1=q_D$、$r_2=q_{D-1}$、$\delta_1=2Y^{-D}$、$\delta_2=2Y^{1-D}$ 来应用；又因其界随 $L$ 增大，可取 $L=2X$。令 $\mathcal{B}$ 记引理中内层括号里三项之和，并置 $C_1':=4k^J(k+1)^J$。由于 $d(q_{D-1})\leqslant(k+1)^J$，可得 $\mathcal{N}_1(\delta_2)\leqslant8C_1'X^2\mathcal{B}$ 以及 $\mathcal{N}_1(2\delta_2)\leqslant16C_1'X^2\mathcal{B}$。由于 $q_D\leqslant A\leqslant X$，推出
$$\frac{\mathcal{M}}{X^2}\leqslant\frac2X+8C_1'\mathcal{B}+\frac{8q_D}{Y^DX}\mathcal{B}+\frac{192C_1'X}{Y^D}\mathcal{B}\leqslant192C_1'\Big(\frac1X+\Big(1+\frac{X}{Y^D}\Big)\mathcal{B}+\frac{q_D}{Y^DX}\Big),$$
这就证明了引理。□

**推论 A.10（Corollary A.10）.** *设 $2\leqslant D\leqslant k-1$ 且 $U/(D+1)+\vartheta<1$，并置*
$$E_1:=\frac{2U}{D+1}-(D-1)\vartheta,\qquad E_2:=D-1-\frac{(D-2)U}{D+1}-(2D-1)\vartheta,$$
$$E_3:=(2D-2)\Big(1-\frac U{D+1}\Big)-(3D-1)\vartheta,\qquad E_4:=D+1-U-D\vartheta.$$
*则对每个 $\varepsilon>0$ 有*
$$\mathcal{S}\ll X^{1+\varepsilon-\varrho^{\star}},\qquad\text{其中}\quad\varrho^{\star}:=\frac1{D(D+1)}\min\{1,E_1,E_2,E_3,E_4\}.$$
*隐含常数至多为 $c(k,\varepsilon)^J$，其中 $c(k,\varepsilon)$ 只依赖于 $k$ 与 $\varepsilon$。*

*证明.* 若该最小值不为正，则无需证明。记 $U_1:=U/(D+1)$。由 (A.2) 有
$$A\leqslant X^{U_1+\vartheta}<X,\qquad X^{U_1-D\vartheta}\leqslant q_D\leqslant X^{U_1},\qquad q_{D-1}\geqslant X^{2U_1-(D-1)\vartheta},\qquad\frac{q_{D-1}}{q_D^2}\leqslant X^{D\vartheta},$$
于是 $Y\geqslant X/(2A)\geqslant\frac12X^{1-U_1-\vartheta}$。展开之后，引理 A.9 中大括号内的表达式由 $1/X$ 与下面七项组成：
$$\frac1{q_{D-1}},\quad\frac{q_{D-1}}{Y^{D-1}Xq_D^2},\quad\frac1{Y^{D-1}q_D},\quad\frac{X}{Y^Dq_{D-1}},\quad\frac{q_{D-1}}{Y^{2D-1}q_D^2},\quad\frac{X}{Y^{2D-1}q_D},\quad\frac{q_D}{Y^DX},$$
它们分别 $\ll X^{-E}$，其中 $E$ 分别等于 $E_1$、$E_2+1-U_1$、$E_2$、$E_2$、$E_3+1-U_1$、$E_3$ 与 $E_4$；由 $Y$ 的下界产生的 $2$ 的幂至多为 $2^{2k}$，可被吸收到隐含常数中。□

当 $\vartheta=0$ 且 $D\geqslant3$ 时，推论 A.10 中的最小值等于 $\min\{1,\frac{2U}{D+1},D+1-U\}$（对 $U\leqslant D+1$）。于是当 $\frac12(D+1)\leqslant U\leqslant D$ 时节省为 $1/(D(D+1))$；这正是该方法的极限，正如引理 A.9 中的项 $1/X$ 所表明的，它来自 $n=n'$ 的那些对。对 $D=2$ 与 $\vartheta=0$，节省为 $\min\{1,\frac23U,\frac23(3-U)\}/6\leqslant\frac19(3-U)$，小于引理 4.3(ii) 中 $j=1$ 时的节省 $\frac16(3-U)$，因此我们只在 $D\geqslant3$ 时使用该推论。对 $D=3$，涉及的中值定理是主猜想的立方情形，它已在 [49] 中获证（另见 [50]）。

**素数乘子.** 在范围 $\frac12(D+1)\leqslant U\leqslant D$ 内，推论 A.10 节省 $1/(D(D+1))$；而引理 A.9 中来自 $n=n'$ 那些对的项 $1/X$ 表明，该论证不能给出更多。Davidson [14, §4] 观察到，若用 $A$ 的倍数 $Aby$ 作平移（其中 $b$ 取遍区间 $[B,2B)$ 中的素数），这一障碍可以被降低：此时对角线由具有相同乘子的中心对组成，而对两个不同的乘子，最后两个系数条件如此之刚性，以致几乎没有对能存活下来。最后一个条件把 $n'$ 模 $q_D$ 确定为 $cn$ 的形式，其中 $c^u=(b/b')^D$；而倒数第二个条件则变成关于单个数量 $H=(bn'-b'n)/d$ 的条件，因为 $n$ 紧靠相位的驻点。我们在自己的框架中给出这一论证。数 $H$ 由下面的引理来计数。

**引理 A.11（power residues，幂剩余）.** *设 $s>1$ 为自然数，其素因子都超过 $k$；设 $2\leqslant l\leqslant k$；设 $v$ 为满足 $(v,s)=1$ 的整数；设 $0<\Delta\leqslant\frac12$；并设 $\mathcal{I}$ 为一组 $L$ 个连续整数。则满足 $(t,s)=1$ 且 $\|vt^l/s^2\|\leqslant\Delta$ 的 $t\in\mathcal{I}$ 的个数至多为*
$$6k^{\omega(s)}\Delta L+4k^{\omega(s)}d(s^2)s\log^2(2s^2).$$

*证明.* 置 $N:=s^2$。若 $\Delta N<1$，则条件是说 $vt^l\equiv0\pmod N$，而这对 $(t,s)=1$ 是不可能的；故设 $\Delta N\geqslant1$，并令 $\mathcal{T}$ 为满足 $\|r/N\|\leqslant\Delta$ 的模 $N$ 剩余 $r$ 的集合，于是 $\#\mathcal{T}\leqslant2\Delta N+1\leqslant3\Delta N$。对 $p\mid s$，当 $p\nmid r$ 时同余式 $vt^l\equiv r\pmod p$ 至多有 $l$ 个解，且由于 $p>k\geqslant l$ 它们全是单根；于是由 Hensel 引理，当 $(r,s)=1$ 时同余式 $vt^l\equiv r\pmod N$ 至多有 $l^{\omega(s)}$ 个解，而当 $(t,s)\ne1$ 时无解。把 $\mathcal{I}$ 分成 $\lfloor L/N\rfloor$ 个长为 $N$ 的连续整数块以及一个由 $L'<N$ 个整数组成的剩余部分 $\mathcal{I}'$。每块至多贡献 $3l^{\omega(s)}\Delta N$，合起来至多贡献 $3k^{\omega(s)}\Delta L$。

至于剩余部分，对模 $N$ 的 $h$ 置 $c_h:=N^{-1}\sum_{r\in\mathcal{T}}e(-hr/N)$；则 $|c_0|\leqslant3\Delta$，且当 $h\not\equiv0$ 时 $|c_h|\leqslant1/(2N\|h/N\|)$。在 $\mathcal{I}'$ 上的计数为
$$\sum_{h\bmod N}c_h\sum_{\substack{t\in\mathcal{I}'\\ (t,s)=1}}e\Big(\frac{hvt^l}{N}\Big),$$
而 $h=0$ 的项至多贡献 $3\Delta L$。对 $h\not\equiv0$，我们把内层和补全：
$$\sum_{\substack{t\in\mathcal{I}'\\ (t,s)=1}}e\Big(\frac{hvt^l}{N}\Big)=\frac1N\sum_{g\bmod N}\Big(\sum_{t\in\mathcal{I}'}e\Big(-\frac{gt}{N}\Big)\Big)K(h,g),\qquad K(h,g):=\sum_{\substack{x\bmod N\\ (x,s)=1}}e\Big(\frac{hvx^l+gx}{N}\Big).$$
我们证明 $|K(h,g)|\leqslant l^{\omega(s)}s(h,N)^{1/2}$。由中国剩余定理，$K(h,g)$ 是各素数幂 $p^f\|s$ 上诸和 $K_p=\sum_{x\bmod p^{2f},\,p\nmid x}e\big((Hx^l+Gx)/p^{2f}\big)$ 的乘积，其中 $H=hvh_p$，$G=gh_p$，$h_p$ 是模 $p^{2f}$ 的单位；于是 $v_p(H)=v_p(h)=:\gamma$。若 $\gamma\geqslant2f$，则 $|K_p|\leqslant p^{2f}=p^f(h,p^{2f})^{1/2}$。否则代换 $x\mapsto x+p^{2f-\gamma}z$ 把相位改变 $Gz/p^{\gamma}$（模 $1$），因此除非 $p^{\gamma}\mid G$ 否则 $K_p=0$；而若 $p^{\gamma}\mid G$，则 $K_p$ 是 $p^{\gamma}$ 乘以引理 4.1 类型的、模 $p^{2f-\gamma}$ 的一个和，其多项式为 $(H/p^{\gamma})t^l$、$\ell=G/p^{\gamma}$，从而 $|K_p|\leqslant p^{\gamma}lp^{f-\gamma/2}=lp^f(h,p^{2f})^{1/2}$。相乘即得所断言。由于 $\sum_{t\in\mathcal{I}'}e(-gt/N)$ 的模至多为 $\min\{N,1/(2\|g/N\|)\}$，对 $g$ 的平均至多是 $2\log(2N)$ 乘以 $l^{\omega(s)}s(h,N)^{1/2}$，并且
$$\sum_{1\leqslant|h|\leqslant N/2}\frac{(h,N)^{1/2}}{2|h|}\leqslant\sum_{g\mid N}g^{-1/2}\sum_{1\leqslant h'\leqslant N}\frac1{h'}\leqslant d(N)\log(2N)\cdot2.$$
因此 $h\not\equiv0$ 的项至多贡献 $4k^{\omega(s)}d(N)s\log^2(2N)$，引理得证。□

**引理 A.12（prime multipliers，素数乘子）.** *设 $3\leqslant D\leqslant k-1$，设 $u,A,q_D,q_{D-1}$ 如上，设 $B\geqslant2$ 且 $Y:=\lfloor X/(2AB)\rfloor$，并假设 $X\geqslant4AB$、$4q_D<Y^D$ 且 $B\leqslant q_D\leqslant X/B$。令 $\mathcal{P}$ 为 $[B,2B)$ 中不整除 $m$ 的素数所成之集，并假设 $\#\mathcal{P}\geqslant B/(4\log2B)$。则对每个 $\varepsilon>0$ 有*
$$\mathcal{S}\ll X^{1+\varepsilon}\Big(\frac1{BX}+\frac{q_{D-1}}{Y^{D-1}q_D^3}+\frac1B\Big(\frac1{q_{D-1}}+\frac{q_{D-1}}{Y^{D-1}Xq_D^2}+\frac1{Y^{D-1}q_D}\Big)\Big)^{\frac1{D(D+1)}}.$$
*隐含常数至多为 $c(k,\varepsilon)^J$。*

由素数定理，存在绝对常数 $B_0$，使得只要 $B\geqslant B_0$ 且 $J\leqslant B/(4\log2B)$，关于 $\#\mathcal{P}$ 的假设就成立。

*证明.* $m$ 的每个素因子都整除 $A$，而 $\mathcal{P}$ 的元素不整除 $m$；因此对 $b\in\mathcal{P}$ 有 $(n+Aby,m)=(n,m)$。以两种方式计数满足 $b\in\mathcal{P}$、$0\leqslant y<Y$ 且 $1\leqslant n+Aby\leqslant X$ 的三元组 $(b,n,y)$，得到
$$Y\#\mathcal{P}\mathcal{S}=\sum_{b\in\mathcal{P}}\ \sum_{\substack{-2ABY<n\leqslant X\\ (n,m)=1}}\ \sum_{y\in\mathcal{K}_{n,b}}e\Big(\frac{a(n+Aby)^k}{q}\Big),$$
其中 $\mathcal{K}_{n,b}$ 是 $[0,Y)$ 中的一组连续整数；这里 $|n|\leqslant X$，因为 $2ABY\leqslant X$。如引理 A.9 的证明中那样，内层和是 $e\big(\sum_{i\leqslant D}\alpha_i(n,b)y^i\big)$ 在 $\mathcal{K}_{n,b}$ 上的和，其中 $\alpha_i(n,b):=\frac aq\binom{k}{i}A^ib^in^{k-i}$，并且 $\alpha_D(n,b)=b_1b^Dn^u/q_D$、$\alpha_{D-1}(n,b)=b_2b^{D-1}n^{u+1}/q_{D-1}$，$b_1$ 与 $b_2$ 同前；注意 $b$ 与 $q$ 互素。把该证明的论证施于至多 $2X\#\mathcal{P}$ 个中心 $(n,b)$（其中 $n$ 取自一个两两等价的整数集合 $\mathcal{V}$，$b\in\mathcal{P}$），得到
$$\mathcal{S}\ll X^{1+\varepsilon}\max_{\mathcal{V}}\Big(\frac{\mathcal{M}}{(X\#\mathcal{P})^2}\Big)^{\frac1{D(D+1)}},$$
其中 $\mathcal{M}=\sum_{b,b'\in\mathcal{P}}\mathcal{M}(b,b')$，而 $\mathcal{M}(b,b')$ 是满足对 $i=D$ 与 $i=D-1$ 有 $\|\alpha_i(n,b)-\alpha_i(n',b')\|\leqslant2Y^{-i}$ 的、$\mathcal{V}^2$ 中的对 $(n,n')$ 的个数。

由于 $2Y^{-D}<1/q_D$，$i=D$ 的条件是说
$$b^Dn^u\equiv b'^Dn'^u\pmod{q_D}.\tag{A.5}$$
此外 $q_D^2\mid q_{D-1}$：若 $e_p\geqslant Ds_p$，则 $v_p(q_{D-1})-2v_p(q_D)=(D+1)s_p-e_p\geqslant0$，否则 $v_p(q_D)=0$。因此，令 $\delta:=2Y^{1-D}q_{D-1}/q_D^2$，$i=D-1$ 的条件蕴含
$$\|b_2F/q_D^2\|\leqslant\delta,\qquad F:=b^{D-1}n^{u+1}-b'^{D-1}n'^{u+1}.\tag{A.6}$$

*相同乘子.* 令 $\mathcal{B}$ 为引理中内层括号里三项之和。由于 $4Y^{-D}q_D<1$，按引理 A.9 的证明中的方式应用引理 A.8（以 $b_1b^D$ 与 $b_2b^{D-1}$ 代替 $b_1$ 与 $b_2$，取 $\delta_1=4Y^{-D}$、$\delta_2=4Y^{1-D}$、$L=2X$，并采用 $\delta_1r_1<1$ 的形式），可知至多有 $c_1^JX^2(1/X+\mathcal{B})$ 个对 $(n,n')\in\mathcal{V}^2$ 满足对 $i=D,D-1$ 有 $\|\alpha_i(n,b)-\alpha_i(n',b)\|\leqslant4Y^{-i}$；这里以及下文 $c_1,c_2,\ldots$ 只依赖于 $k$ 与 $\varepsilon$。特别地 $\mathcal{M}(b,b)\leqslant c_1^JX^2(1/X+\mathcal{B})$。对任意的 $b,b'$，把这两个圆周各分成 $\lfloor Y^i/2\rfloor$ 段等长的弧，其长度介于 $2Y^{-i}$ 与 $4Y^{-i}$ 之间；对所得的每个盒子 $\mathcal{Q}$，令 $\mathcal{N}_b(\mathcal{Q})$ 为满足 $(\alpha_D(n,b),\alpha_{D-1}(n,b))\in\mathcal{Q}$ 的 $n\in\mathcal{V}$ 的个数。在 $\mathcal{M}(b,b')$ 中计数的对，其两个点落在同一个或相邻的盒子中，因此由 Cauchy 不等式
$$\mathcal{M}(b,b')\leqslant9\Big(\sum_{\mathcal{Q}}\mathcal{N}_b(\mathcal{Q})^2\Big)^{1/2}\Big(\sum_{\mathcal{Q}}\mathcal{N}_{b'}(\mathcal{Q})^2\Big)^{1/2}\leqslant9c_1^JX^2\Big(\frac1X+\mathcal{B}\Big).$$

*不同乘子.* 设 $b\ne b'$，并固定一个在 $\mathcal{M}(b,b')$ 中计数的对 $(n,n')$。对 $p\mid q_D$，令 $p^f\|q_D$。同余式 $x^u\equiv(b/b')^D\pmod p$ 至多有 $u$ 个解，且因 $p>k$ 它们全是单根；每个解唯一提升为方程 $c_p^u=(b/b')^D$ 的根 $c_p\in\mathbb{Z}_p$。由 (A.5)，对其中一个根有 $n'\equiv c_pn\pmod{p^f}$；因此该对确定了一个 $u$ 元组 $\mathbf c=(c_p)_{p\mid q_D}$，它是从至多 $u^J$ 个元组中选出的。置 $j_p:=\min\{v_p(bc_p-b'),f\}$，$d:=\prod_pp^{j_p}$，$s:=q_D/d$。由于 $bn'-b'n\equiv(bc_p-b')n\pmod{p^f}$，有 $d\mid bn'-b'n$；置 $H:=(bn'-b'n)/d$。设 $p\mid s$，于是 $j:=j_p<f$。则 $p\nmid H$，且 $n\equiv x_*\pmod{p^{f-j}}$，其中 $x_*:=dH/(bc_p-b')$ 是 $\mathbb{Z}_p$ 中的单位。考虑
$$F(x):=b^{D-1}x^{u+1}-b'^{D-1}\Big(\frac{b'x+dH}{b}\Big)^{u+1}\in\mathbb{Z}_p[x],$$
于是 $F=F(n)$。有 $(b'x_*+dH)/b=c_px_*$，并利用 $c_p^u=(b/b')^D$ 可得
$$F(x_*)=-\frac{b^{D-1}}{b'}(bc_p-b')x_*^{u+1},\qquad F'(x_*)=0,$$
而对 $\ell\geqslant2$，$F$ 在 $x_*$ 处的第 $\ell$ 个 Taylor 系数为
$$\binom{u+1}{\ell}b^{D-1}x_*^{u+1-\ell}\big(1-(b'/(bc_p))^{\ell-1}\big),$$
它被 $p^j$ 整除，因为 $b'/(bc_p)\equiv1\pmod{p^j}$。由于 $n-x_*$ 被 $p^{f-j}$ 整除，推出 $F(n)\equiv F(x_*)\pmod{p^{2f-j}}$，亦即
$$\frac{F(n)}{d}\equiv K_pH^{u+1}\pmod{p^{2(f-j)}},\qquad K_p:=-\frac{b^{D-1}}{b'}\Big(\frac{d}{bc_p-b'}\Big)^u\in\mathbb{Z}_p^{\times}.$$
若 $p\nmid s$，则 $p^f\mid bc_p-b'$，并且
$$F(n)\equiv n^{u+1}(b^{D-1}-b'^{D-1}c_p^{u+1})=-\frac{b^{D-1}}{b'}(bc_p-b')n^{u+1}\equiv0\pmod{p^f},$$
而 $p^f\|d$。因此 $d\mid F(n)$，并且存在一个与 $s$ 互素的整数 $K$（只依赖于 $b,b'$ 与 $\mathbf c$），使得 $F(n)/d\equiv KH^{u+1}\pmod{s^2}$。由于 $q_D^2=d^2s^2$，不等式 (A.6) 给出
$$\|b_2KH^{u+1}/s^2\|\leqslant d\delta.\tag{A.7}$$
设 $d<B$，于是 $s>1$。由于 $|n|,|n'|\leqslant X$，数 $H$ 落在一个长为 $8BX/d$ 的区间中，它与 $s$ 互素，并满足 (A.7)；由引理 A.11（取 $l=u+1$；或者当 $d\delta>\frac12$ 时平凡地）可知这样的 $H$ 至多有 $c_2^JX^{\varepsilon}(BX\delta+s)$ 个。给定 $H$ 后，$n$ 模 $s$ 被确定（因为对 $p\mid s$ 有 $n\equiv x_*\pmod{p^{f-j_p}}$），而模 $b$ 由 $b'n\equiv-dH\pmod b$ 确定；因此它落在模 $bs$ 的一个剩余类中，这至多留下 $1+2X/(Bs)$ 种可能，然后 $n'=(b'n+dH)/b$。由于 $Bs\leqslant Bq_D\leqslant X$，对给定的 $b,b'$ 与 $\mathbf c$，满足条件的对的个数至多为 $c_2^JX^{\varepsilon}(BX\delta+s)(1+2X/(Bs))\leqslant c_3^JX^{\varepsilon}(X/B+X^2d\delta/q_D)$。

最后，同余式 $bc_p\equiv b'\pmod{p^{j_p}}$ 给出 $b^uc_p^u\equiv b'^u$，即同余式 $b^k\equiv b'^k\pmod{p^{j_p}}$；因此 $d\mid b^k-b'^k$。对给定的 $b$ 与 $d\mid q_D$，同余式 $x^k\equiv b^k\pmod d$ 模 $d$ 至多有 $k^{\omega(d)}$ 个解，因此至多有 $k^J(B/d+1)$ 个素数 $b'\in\mathcal{P}$ 能与此 $d$ 同时出现。若 $d<B$，我们对至多 $u^J$ 个元组 $\mathbf c$ 分别使用刚证明的界；若 $d\geqslant B$，我们使用 $\mathcal{M}(b,b')$ 的界。对 $d\mid q_D$ 求和，并利用 $\sum_{d\mid q_D}1/d\leqslant2^J$ 与 $d(q_D)\leqslant(k+1)^J$，对每个 $b\in\mathcal{P}$ 得到
$$\sum_{b'\in\mathcal{P}}\mathcal{M}(b,b')\leqslant c_4^JX^{\varepsilon}\Big(X+\frac{BX^2\delta}{q_D}+X^2\mathcal{B}\Big).$$
再对 $b$ 求和并利用 $\#\mathcal{P}\geqslant B/(4\log2B)$，得到
$$\frac{\mathcal{M}}{(X\#\mathcal{P})^2}\leqslant c_5^JX^{2\varepsilon}\Big(\frac1{BX}+\frac{\delta}{q_D}+\frac{\mathcal{B}}{B}\Big),$$
而引理得证，因为 $\delta/q_D=2q_{D-1}/(Y^{D-1}q_D^3)$。□

**推论 A.13（Corollary A.13）.** *设 $3\leqslant D\leqslant k-1$，$\beta_D^*:=\min\{(D-U)/D-\vartheta,\ U/(D+1)-D\vartheta\}$，设 $\varepsilon>0$ 且 $\varepsilon\leqslant\beta\leqslant\beta_D^*-\varepsilon$，并假设 $J\leqslant X^{\varepsilon/2}$。置 $U_1:=U/(D+1)$ 以及*
$$G_1:=(D-1)(1-U_1-\beta)+U_1-(3D-1)\vartheta,\qquad G_2:=2U_1+\beta-(D-1)\vartheta,$$
$$G_3:=1+\beta+(D-1)(1-U_1-\beta)-(2D-1)\vartheta.$$
*则 $\mathcal{S}\ll X^{1+2\varepsilon-\varrho_\beta}$，其中 $\varrho_\beta:=\min\{1+\beta,G_1,G_2,G_3\}/(D(D+1))$。隐含常数至多为 $c(k,\varepsilon)^J$。*

*证明.* 令 $B:=X^{\beta}$。由 (A.2) 有
$$A\leqslant X^{U_1+\vartheta},\qquad X^{U_1-D\vartheta}\leqslant q_D\leqslant X^{U_1},\qquad q_{D-1}\geqslant X^{2U_1-(D-1)\vartheta},\qquad\frac{q_{D-1}}{q_D^2}\leqslant X^{D\vartheta}.$$
由 $\beta\leqslant\beta_D^*-\varepsilon$ 可得 $D(1-U_1-\vartheta-\beta)\geqslant U_1+D\varepsilon$ 以及 $\beta\leqslant U_1-D\vartheta-\varepsilon$；因此当 $X\geqslant X_0(k,\varepsilon)$ 时有 $X\geqslant4AB$、$Y\geqslant X/(4AB)$、$4q_D<Y^D$ 与 $B\leqslant q_D\leqslant X/B$，并且由于 $J\leqslant X^{\varepsilon/2}\leqslant X^{\beta}/(4\log2X^{\beta})$，关于 $\#\mathcal{P}$ 的假设成立。对更小的 $X$，断言是平凡的。引理 A.12 适用，其五项分别 $\ll X^{-E}$，其中 $E$ 分别等于 $1+\beta$、$G_1$、$G_2$、$G_3$ 与 $G_1+\beta+D\vartheta\geqslant G_1$。□

当 $\vartheta=0$ 且 $\frac12(D+1)\leqslant U\leqslant D$ 时，有 $G_2\geqslant1+\beta$、$G_3\geqslant1+\beta$，且 $\min\{1+\beta,G_1\}$ 在 $\beta=\frac{D-2}{D}(1-U_1)$ 时最大；于是节省趋于
$$\omega_D(U):=\frac{1+\beta_D(U)}{D(D+1)},\qquad\beta_D(U):=\min\Big\{\frac{D-U}{D},\frac{D-2}{D}\Big(1-\frac U{D+1}\Big)\Big\},\tag{A.8}$$
它在 $U<D$ 时超过 $1/(D(D+1))$。这些就是 [14, (M)] 中的数。

**用整除模的平移模作差分.** 在引理 4.3(ii) 中，每个平移模 $A_i$ 都被 $m$ 的每个素因子整除，因此各平移保持条件 $(n,m)=1$；正是这一点在那里损失了因子 $X^{\vartheta/2}$。Davidson [13, 引理 3.2] 观察到，可以改用这样的平移模：它们整除相位的模、且被其根式整除，逐个素因子地构造起来，因而超出给定大小的部分至多是一个素因子；在不整除各平移模的那些素数 $p\mid m$ 上，（$n,p$）=1 这一条件以有界数目的被排除剩余类的形式保留下来。我们在自己的框架中给出这一论证。对整数 $j\geqslant0$ 与实数 $u,\vartheta'\geqslant0$，用 $\mathfrak{s}_j(u,\vartheta')$ 表示满足
$$2^{j+1}s\leqslant1,\qquad j\vartheta'+2^{j+1}s\leqslant u\leqslant j+2-(2^{j+2}-2)s,\qquad\text{以及}\quad 2^js\leqslant1-\vartheta'\ (j\geqslant1)\tag{A.9}$$
的最大数 $s\geqslant0$；若不存在这样的数，则置 $\mathfrak{s}_j(u,\vartheta'):=0$。具体言之，$\mathfrak{s}_j(u,\vartheta')$ 等于 $0$ 与数 $(u-j\vartheta')/2^{j+1}$、$(j+2-u)/(2^{j+2}-2)$、$2^{-j-1}$ 以及（当 $j\geqslant1$ 时）数 $(1-\vartheta')/2^j$ 中最小者的较大者。于是 $\mathfrak{s}_0(u,\vartheta')=\max\{0,\min\{\frac12u,1-\frac12u\}\}$；并且若 $j\geqslant1$、$\vartheta\leqslant\frac12$，且 $j+2^{-j}\leqslant U\leqslant j+2$，则 $\mathfrak{s}_j(U,\vartheta)$ 等于引理 4.3(ii) 中的数 $\varrho=(j+2-U)/(2^{j+2}-2)$，而该引理只节省 $\varrho-\frac12\vartheta$。

**引理 A.14（用模的除数作差分）.** *设 $0<\omega\leqslant1$，假设 $m\leqslant X$ 且 $m$ 的每个素因子至多为 $X^{\omega}$，并设 $1\leqslant j\leqslant k-2$。则对每个 $\varepsilon>0$ 有*
$$\mathcal{S}\ll X^{1-\mathfrak{s}_j(U,\vartheta)+\omega+\varepsilon}.$$
*隐含常数至多为 $c(k,\varepsilon)^J$，其中 $c(k,\varepsilon)$ 只依赖于 $k$ 与 $\varepsilon$。*

*证明.* 在本证明中，符号 $\ll$ 所隐含的常数都具有 $c^J$ 的形式，其中 $c$ 只依赖于 $k$ 与 $\varepsilon$；注意对 $m^k$ 的每个除数 $r'$ 有 $\log(2r'm)\leqslant(k+2)\log X\ll X^{\varepsilon/2}$，因为 $m\leqslant X$。数 $\vartheta=\log m/\log X$ 在证明过程中不变。

*一类和.* 设 $2\leqslant v\leqslant k$。考虑和
$$\mathcal{F}=\sum_{n\in\mathcal{I}}\mathbf 1_{\mathcal{Z}}(n)e\Big(\frac{bf(n)}{r}\Big),$$
其中 $\mathcal{I}$ 是至多 $X$ 个连续整数组成的集合，模 $r$ 是 $m^k$ 的除数（可能 $r=1$），数 $b$ 是与 $r$ 互素的整数，多项式 $f\in\mathbb{Z}[t]$ 的系数对每个素数 $p\mid r$ 都与某个满足 $p\nmid c_p$ 的整数 $c_p$ 所给 $c_pt^v$ 的系数模 $p$ 同余，而 $\mathbf 1_{\mathcal{Z}}(n)$ 当且仅当对每个素数 $p\mid m$ 有 $n\bmod p\notin\mathcal{Z}_p$ 时为 $1$，否则为 $0$；这里 $\mathcal{Z}_p$ 是模 $p$ 的一个包含 $0$ 的剩余类集合。我们称 $\mathcal{F}$ 的次数为 $v$，并置 $u(\mathcal{F}):=\log r/\log X$，$z(\mathcal{F}):=\max_{p\mid m}\#\mathcal{Z}_p$。例如和 $\mathcal{S}$ 的次数为 $k$，其中 $r=q$、$f=t^k$、$\mathcal{Z}_p=\{0\}$，于是 $u(\mathcal{S})=U$、$z(\mathcal{S})=1$。

*完备化.* 若 $\mathcal{F}$ 的次数为 $v$ 且 $z(\mathcal{F})\leqslant2^k$，则
$$\mathcal{F}\ll Xr^{-1/2}+r^{1/2}\log(2rm).\tag{A.10}$$
这按引理 4.2 的方式证明，只是局部和有两处变化。在素数 $p\mid r$ 处，令 $e=v_p(r)$，引理 4.1 中的和现在取遍满足 $n\bmod p\notin\mathcal{Z}_p$ 的模 $p^e$ 剩余 $n$。对 $e=1$，这至多把它改变 $\#\mathcal{Z}_p\leqslant2^k$，所以它的模至多为 $(d-1+2^k)p^{1/2}$。对 $e\geqslant2$，引理 4.1 的证明把它写成按满足 $p\nmid y$ 的模 $p^{\lfloor e/2\rfloor}$ 剩余 $y$ 的和，其中每一项为 $0$ 或模至多 $p^{e/2}$，至多有 $d-1$ 项非零；条件 $y\bmod p\notin\mathcal{Z}_p$ 去掉其中一些项，而界 $(d-1)p^{e/2}$ 仍然成立。在素数 $p\mid m$、$p\nmid r$ 处，Ramanujan 和变成 $\sum_{n\bmod p,\,n\notin\mathcal{Z}_p}e(\ell'n/p)$，当 $p\mid\ell'$ 时它等于 $p-\#\mathcal{Z}_p$，否则等于 $-\sum_{x\in\mathcal{Z}_p}e(\ell'x/p)$，所以它的模至多为 $2^k(\ell',p)$。证明的其余部分除常数之外不变。

*差分.* 设 $\mathcal{F}$ 是次数 $v\geqslant3$ 的和，并设 $B$ 为满足 $\mathrm{rad}(r)\mid B\mid r$ 与 $B\leqslant X$ 的自然数。置 $H:=\lfloor X/B\rfloor$，于是 $H\geqslant1$ 且 $2X/H\leqslant4B$。把 (4.1) 在平移求和指标之后取 $A=B$、$Y=H$ 来应用，得到
$$|\mathcal{F}|^2\leqslant4B\Big(X+\sum_{0<|h|<H}|\mathcal{F}_h|\Big),\tag{A.11}$$
其中
$$\mathcal{F}_h:=\sum_{\substack{n\in\mathcal{I}\\ n+hB\in\mathcal{I}}}\mathbf 1_{\mathcal{Z}}(n+hB)\mathbf 1_{\mathcal{Z}}(n)e\Big(\frac{b(f(n+hB)-f(n))}{r}\Big).$$
由 Taylor 公式 $f(t+hB)-f(t)=hBg_h(t)$，其中 $g_h:=\sum_{i\geqslant1}(f^{(i)}/i!)(hB)^{i-1}\in\mathbb{Z}[t]$。置 $r_0:=r/B$，$r_h:=r_0/(r_0,h)$。则 $b(f(n+hB)-f(n))/r=b_hg_h(n)/r_h$，其中 $b_h:=bh/(r_0,h)$ 与 $r_h$ 互素。每个素数 $p\mid r_h$ 都整除 $B$，因为 $\mathrm{rad}(r)\mid B$；所以 $g_h$ 的系数模 $p$ 与 $f'$ 的系数同余，从而与 $vc_pt^{v-1}$ 的系数同余，而 $p\nmid vc_p$，因为 $v\leqslant k<p$。此外，$\mathbf 1_{\mathcal{Z}}(n+hB)\mathbf 1_{\mathcal{Z}}(n)=1$ 当且仅当对每个 $p\mid m$ 有 $n\bmod p\notin\mathcal{Z}_p\cup(\mathcal{Z}_p-hB)$。因此 $\mathcal{F}_h$ 是模为 $r_h$、次数为 $v-1$ 的和，有 $z(\mathcal{F}_h)\leqslant2z(\mathcal{F})$，并且
$$u(\mathcal{F}_h)=u(\mathcal{F})-\frac{\log B}{\log X}-\frac{\log(r_0,h)}{\log X}.$$
由于 $(r_0,h)=\sum_{d\mid(r_0,h)}\varphi(d)$，有 $\sum_{0<|h|<H}(r_0,h)\leqslant2Hd(r_0)\leqslant2H(k+1)^J$。

*贪心模.* 设 $r\mid m^k$，并设 $\beta$ 是满足 $\vartheta\leqslant\beta\leqslant\log r/\log X$ 的实数。则存在数 $B$ 满足 $\mathrm{rad}(r)\mid B\mid r$ 且 $X^{\beta}\leqslant B<X^{\beta+\omega}$。事实上，从 $B=\mathrm{rad}(r)$ 开始，它至多为 $m\leqslant X^{\beta}$；只要 $B<X^{\beta}$，就用 $pB$ 代替 $B$，其中 $p$ 是 $r/B$ 的一个素因子；这样的素数存在，因为 $B<X^{\beta}\leqslant r$。每一步都把 $B$ 乘以 $m$ 的一个素因子，它至多为 $X^{\omega}$，过程终止时 $X^{\beta}\leqslant B<X^{\beta+\omega}$。

*归纳.* 函数 $u\mapsto\mathfrak{s}_i(u,\vartheta)$ 是 Lipschitz 连续的，常数 $\frac12$，因为它由斜率模不超过 $\frac12$ 的线性函数取极大与极小构成。我们对 $i$ 归纳证明：对 $0\leqslant i\leqslant k-2$，
$$\mathcal{F}\ll X^{1-\mathfrak{s}_i(u(\mathcal{F}),\vartheta)+\omega+\varepsilon}\tag{A.12}$$
对一切次数 $v\geqslant i+2$ 且 $z(\mathcal{F})\leqslant2^{k-2-i}$ 的和 $\mathcal{F}$ 成立，隐含常数依赖于 $i$、$k$ 与 $\varepsilon$。取 $i=j$、$\mathcal{F}=\mathcal{S}$ 即得引理的断言。

令 $i=0$ 且 $u:=u(\mathcal{F})$。若 $u\leqslant2$，则 $Xr^{-1/2}=X^{1-u/2}$、$r^{1/2}=X^{1-(1-u/2)}$，而 (A.12) 由 (A.10) 推出；若 $u>2$，则 $\mathfrak{s}_0(u,\vartheta)=0$，(A.12) 平凡。现设 $1\leqslant i\leqslant k-2$，假设 (A.12) 对 $i-1$ 成立，并设 $\mathcal{F}$ 是次数 $v\geqslant i+2$、$z(\mathcal{F})\leqslant2^{k-2-i}$ 的和。置 $u:=u(\mathcal{F})$，$\sigma:=\mathfrak{s}_i(u,\vartheta)$。我们可以假设 $\sigma>\omega$，否则 (A.12) 平凡。我们断言存在数 $\beta$ 使
$$\vartheta\leqslant\beta\leqslant1-2\sigma\qquad\text{且}\qquad\mathfrak{s}_{i-1}(u-\beta,\vartheta)\geqslant2\sigma.\tag{A.13}$$
由 (A.9)，并且由 $\sigma$ 的选取有 $2^{i+1}\sigma\leqslant1$ 与 $2^i\sigma\leqslant1-\vartheta$，可知第二个不等式在
$$u-(i+1)+(2^{i+2}-4)\sigma\leqslant\beta\leqslant u-(i-1)\vartheta-2^{i+1}\sigma$$
时成立。因此只需证明：数 $\vartheta$ 与 $u-(i+1)+(2^{i+2}-4)\sigma$ 中的较大者，不超过数 $1-2\sigma$ 与 $u-(i-1)\vartheta-2^{i+1}\sigma$ 中的较小者。这里 $\vartheta\leqslant1-2\sigma$ 由 $2^i\sigma\leqslant1-\vartheta$ 推出；不等式 $\vartheta\leqslant u-(i-1)\vartheta-2^{i+1}\sigma$ 等价于 $i\vartheta+2^{i+1}\sigma\leqslant u$，而不等式 $u-(i+1)+(2^{i+2}-4)\sigma\leqslant1-2\sigma$ 等价于 $u\leqslant i+2-(2^{i+2}-2)\sigma$，二者都由 (A.9) 成立。四个不等式中最后一个为 $(i-1)\vartheta+(3\cdot2^{i+1}-4)\sigma\leqslant i+1$。由于 $\vartheta\leqslant1-2^i\sigma$ 且 $2^{i+1}\sigma\leqslant1$，其左端至多为 $i-1+((7-i)2^i-4)\sigma\leqslant i-1+\max\{0,\frac12(7-i)-2^{1-i}\}$，而后者至多为 $i+1$，因为 $i+2^{2-i}\geqslant3$。这证明了断言。

取 (A.13) 中的 $\beta$。由于 $\vartheta\leqslant\beta\leqslant u-(i-1)\vartheta-2^{i+1}\sigma\leqslant u$，存在数 $B$ 满足 $\mathrm{rad}(r)\mid B\mid r$ 且 $X^{\beta}\leqslant B<X^{\beta+\omega}$，并且 $B<X^{1-2\sigma+\omega}<X$，因为 $\sigma>\omega$。我们应用 (A.11)。每个和 $\mathcal{F}_h$ 的次数为 $v-1\geqslant(i-1)+2$，满足 $z(\mathcal{F}_h)\leqslant2^{k-2-(i-1)}$，而 $u(\mathcal{F}_h)$ 与 $u-\beta$ 的差小于 $\omega+\log(r_0,h)/\log X$。由归纳假设以及 $\mathfrak{s}_{i-1}(\cdot,\vartheta)$ 的 Lipschitz 连续性，有
$$\mathcal{F}_h\ll X^{1-2\sigma+\frac32\omega+\varepsilon}(r_0,h)^{1/2}\leqslant X^{1-2\sigma+\frac32\omega+\varepsilon}(r_0,h).$$
由于 $BH\leqslant X$ 且 $\sum_{0<|h|<H}(r_0,h)\leqslant2H(k+1)^J$，由 (A.11) 推出
$$|\mathcal{F}|^2\ll BX+X^{2-2\sigma+\frac32\omega+\varepsilon}\leqslant X^{2-2\sigma+\omega}+X^{2-2\sigma+\frac32\omega+\varepsilon},$$
这给出对 $i$ 的 (A.12)。至多有 $k-2$ 步，因此隐含常数具有所断言的形式。□

**指数对.** Davidson [13, 命题 3.3] 借助 van der Corput 的进程 $A$ 与 $B$ 的 $p$ 进形式，把指数对方法移植到了和 $\mathcal{S}$ 上；对素数幂模，这样的指数对归功于 Milićević [28]。在他的估计中，$m$ 的素因子造成损失 $X^{(1+D)\vartheta}$，其中 $\frac12\leqslant D<1$；对 $k\leqslant200$，这超过 §A.6 递归中的收益。我们给出一个版本，其中损失只来自那些 $e_p$ 很小的素数 $p\mid m$（命题 A.15）；当 $q$ 接近 $m^k$（如 §A.3 的链的两端那样）时，这样的素数很少。

对实数 $\kappa$ 与 $\lambda$ 置
$$A(\kappa,\lambda):=\Big(\frac{\kappa}{2+2\kappa},\frac{\kappa+\lambda+1}{2+2\kappa}\Big),\qquad B(\kappa,\lambda):=\Big(\lambda-\tfrac12,\kappa+\tfrac12\Big).$$
对字母表 $A,B$ 中的词 $w=w_1w_2\cdots w_r$，令 $(\kappa_w,\lambda_w)$ 为由 $(\frac12,\frac12)$ 依次作用 $w_r$、$w_{r-1}$、…、$w_1$ 所得的指数对；空词给出 $(\frac12,\frac12)$。令 $a(w)$ 为 $w$ 中字母 $A$ 的个数，置 $E_w:=a(w)+2$，并对 $0\leqslant i\leqslant r$ 令 $w(i):=w_{i+1}\cdots w_r$。令 $\mathcal{W}$ 为满足 $2\leqslant r\leqslant10$、含字母 $B$、不含两个连续字母 $B$、以 $A$ 结尾但不以 $BA$ 结尾的词 $w$ 所成的集合。被排除的词不给出新东西：有 $B(B(\kappa,\lambda))=(\kappa,\lambda)$ 与 $B(A(\frac12,\frac12))=A(\frac12,\frac12)=(\frac16,\frac32)$，而词 $A\cdots A$ 对应于 (A.9) 中的数 $\mathfrak{s}_j$。集合 $\mathcal{W}$ 有 $133$ 个元素，且它们的指数对互不相同。若 $w\in\mathcal{W}$ 的长度为 $r$，则对 $0\leqslant i<r$ 有 $0<\kappa_{w(i)}<\frac12<\lambda_{w(i)}<1$ 且 $\kappa_{w(i)}+\lambda_{w(i)}<1$；这可以由从 $w(r-1)=A$（其指数对为 $(\frac16,\frac32)$）向下归纳看出。

对整数 $k\geqslant3$ 与长为 $r$ 的词 $w$，置 $v_0:=k$，并对 $1\leqslant i\leqslant r$，当 $w_i=A$ 时令 $v_i:=v_{i-1}-1$，当 $w_i=B$ 时令 $v_i:=v_{i-1}/(v_{i-1}-1)$。若有理数 $v_0,\ldots,v_r$ 都不为 $0$ 或 $1$，我们称 $w$ 对 $k$ 是**容许的**。对 $k\geqslant5$，$w\in\mathcal{W}$ 对 $k$ 容许当且仅当它不以 $k-2$ 个字母 $A$ 开头。事实上，若 $w$ 恰好以 $a$ 个字母 $A$ 开头，则对 $i\leqslant a$ 有 $v_i=k-i$，随后是字母 $B$ 与 $A$，于是 $v_{a+2}=1/(k-a-1)$；若 $a\leqslant k-3$，则 $0<v_{a+2}\leqslant\frac12$，而映射 $x\mapsto x-1$ 与 $x\mapsto x/(x-1)$ 把集合 $(-\infty,0)\cup(0,1)$ 映入自身；若 $a=k-2$，则 $v_{a+2}=1$；若 $a\geqslant k-1$，则 $v_0,\ldots,v_a$ 中有一个为 $0$ 或 $1$。由于 $\mathcal{W}$ 中没有以八个字母 $A$ 开头的词，故对 $k\geqslant10$ 它们全都是容许的。对 $w\in\mathcal{W}$ 与满足 $w_i=A$ 的指标 $i$，令 $a_i:=a(w(i))$，并令 $\Pi_i$ 为 $\kappa_{w(j)}/(1-\lambda_{w(j)})$ 在满足 $2\leqslant j<i$ 且 $w_j=B$ 的指标 $j$ 上的乘积（空积为 $1$）。置
$$c_w:=\max_i\frac{3+a_i}{\Pi_i},\qquad\vartheta_w:=\frac12\quad\text{若 }w_1=B;\qquad c_w:=0,\qquad\vartheta_w:=\min_i\frac{\Pi_i}{3+a_i}\quad\text{若 }w_1=A,\tag{A.14}$$
其中极大与极小取遍满足 $w_i=A$ 的指标 $i$。表 6 列出了 $\mathcal{W}$ 中在节省函数的极限中出现的那 $43$ 个词的这些数（引理 A.26）。

**命题 A.15（Proposition A.15）.** *设 $k\geqslant5$，并设 $w\in\mathcal{W}$ 对 $k$ 容许。则存在数 $p_1=p_1(k)$ 使下述成立。在 §4 的情形中，设 $0<\omega<1/k$，并假设 $m$ 的每个素因子都落在 $(p_1,X^{\omega}]$ 中，$\vartheta\leqslant\vartheta_w$，且 $U\geqslant1+c_w\vartheta$。令 $m_{\flat}$ 为满足 $1\leqslant e_p<E_w$ 的素数 $p\mid m$ 之积，$\vartheta_{\flat}:=\log m_{\flat}/\log X$。则对每个 $\varepsilon>0$ 有*
$$\mathcal{S}\ll X^{1-\sigma+10\omega+\varepsilon},\qquad \sigma:=1-\lambda_w-\kappa_w(U-1)-\tfrac12\vartheta_{\flat},$$
*隐含常数至多为 $c(k,\varepsilon)^J$。此外 $\vartheta_{\flat}\leqslant\vartheta$，且若 $k\geqslant E_w$ 则 $\vartheta_{\flat}\leqslant(k\vartheta-U)/(k-E_w+1)$。*

| $w$ | $\kappa_w$ | $\lambda_w$ | $E_w$ | $c_w$ | $\vartheta_w$ | $U$ 的区间 |
|---|---|---|---|---|---|---|
| $\mathrm{BAAAAAAAAA}$ | $1013/2046$ | $512/1023$ | $11$ | $11$ | $1/2$ | $[11/10,\ 4609/4097]$ |
| $\mathrm{BAAAAAAAA}$ | $251/511$ | $256/511$ | $10$ | $10$ | $1/2$ | $[4609/4097,\ 2049/1793]$ |
| $\mathrm{BAAAAAAA}$ | $247/510$ | $128/255$ | $9$ | $9$ | $1/2$ | $[2049/1793,\ 237/205]$ |
| $\mathrm{BAAAAAABAA}$ | $67/140$ | $88/175$ | $10$ | $12$ | $1/2$ | $[237/205,\ 641/545]$ |
| $\mathrm{BAAAAAA}$ | $60/127$ | $64/127$ | $8$ | $8$ | $1/2$ | $[641/545,\ 513/433]$ |
| $\mathrm{BAAAAABAA}$ | $161/348$ | $44/87$ | $9$ | $12$ | $1/2$ | $[513/433,\ 1605/1333]$ |
| $\mathrm{BAAAAABAAA}$ | $376/821$ | $416/821$ | $10$ | $20$ | $1/2$ | $[1605/1333,\ 5847/4807]$ |
| $\mathrm{BAAAABABAA}$ | $181/408$ | $26/51$ | $9$ | $30$ | $1/2$ | $[5847/4807,\ 165/133]$ |
| $\mathrm{BAAAABAA}$ | $75/172$ | $22/43$ | $8$ | $12$ | $1/2$ | $[165/133,\ 669/533]$ |
| $\mathrm{BAAAABAAA}$ | $347/810$ | $208/405$ | $9$ | $20$ | $1/2$ | $[669/533,\ 771/607]$ |
| $\mathrm{BAAABABAAA}$ | $181/440$ | $57/110$ | $9$ | $500/11$ | $1/2$ | $[771/607,\ 9/7]$ |
| $\mathrm{BAAABABAA}$ | $81/200$ | $13/25$ | $8$ | $30$ | $1/2$ | $[9/7,\ 67/51]$ |
| $\mathrm{BAAABAA}$ | $11/28$ | $11/21$ | $7$ | $12$ | $1/2$ | $[67/51,\ 179/135]$ |
| $\mathrm{BAAABAABAA}$ | $97/251$ | $132/251$ | $9$ | $42$ | $1/2$ | $[179/135,\ 96/71]$ |
| $\mathrm{BAAABAAA}$ | $75/197$ | $104/197$ | $8$ | $20$ | $1/2$ | $[96/71,\ 307/225]$ |
| $\mathrm{BAABABAAA}$ | $75/212$ | $57/106$ | $8$ | $500/11$ | $1/2$ | $[307/225,\ 71/51]$ |
| $\mathrm{BAABABAA}$ | $11/32$ | $13/24$ | $7$ | $30$ | $1/2$ | $[71/51,\ 149/105]$ |
| $\mathrm{BAABABABAA}$ | $81/242$ | $6/11$ | $8$ | $165/2$ | $1/2$ | $[149/105,\ 730/499]$ |
| $\mathrm{BAABAABAAA}$ | $347/1086$ | $100/181$ | $9$ | $720/11$ | $1/2$ | $[730/499,\ 211/142]$ |
| $\mathrm{BAABAABAA}$ | $75/238$ | $66/119$ | $8$ | $42$ | $1/2$ | $[211/142,\ 73/48]$ |
| $\mathrm{BAABAAA}$ | $19/62$ | $52/93$ | $7$ | $20$ | $1/2$ | $[73/48,\ 63/41]$ |
| $\mathrm{BAABAAABAA}$ | $161/534$ | $50/89$ | $9$ | $54$ | $1/2$ | $[63/41,\ 1466/947]$ |
| $\mathrm{BABABAAA}$ | $13/49$ | $57/98$ | $7$ | $500/11$ | $1/2$ | $[1466/947,\ 74/47]$ |
| $\mathrm{BABABAABAA}$ | $33/128$ | $75/128$ | $8$ | $1302/13$ | $1/2$ | $[74/47,\ 18/11]$ |
| $\mathrm{BABABAA}$ | $1/4$ | $13/22$ | $6$ | $30$ | $1/2$ | $[18/11,\ 5/3]$ |
| $\mathrm{BABABABAA}$ | $13/55$ | $3/5$ | $7$ | $165/2$ | $1/2$ | $[5/3,\ 155/89]$ |
| $\mathrm{BABABABAAA}$ | $57/248$ | $75/124$ | $8$ | $2875/22$ | $1/2$ | $[155/89,\ 341/191]$ |
| $\mathrm{BABAABAAA}$ | $52/243$ | $50/81$ | $8$ | $720/11$ | $1/2$ | $[341/191,\ 152/83]$ |
| $\mathrm{BABAABAA}$ | $11/53$ | $33/53$ | $7$ | $42$ | $1/2$ | $[152/83,\ 77/41]$ |
| $\mathrm{BABAABABAA}$ | $26/129$ | $27/43$ | $8$ | $225/2$ | $1/2$ | $[77/41,\ 1427/728]$ |
| $\mathrm{BABAAABAAA}$ | $13/68$ | $347/544$ | $9$ | $940/11$ | $1/2$ | $[1427/728,\ 2]$ |
| $\mathrm{ABAAABAAA}$ | $75/544$ | $47/68$ | $9$ | $0$ | $11/940$ | $[2,\ 457/225]$ |
| $\mathrm{ABAABABAAA}$ | $75/574$ | $401/574$ | $9$ | $0$ | $22/3875$ | $[457/225,\ 211/102]$ |
| $\mathrm{ABAABABAA}$ | $11/86$ | $181/258$ | $8$ | $0$ | $2/225$ | $[211/102,\ 77/36]$ |
| $\mathrm{ABAABAA}$ | $13/106$ | $75/106$ | $7$ | $0$ | $1/42$ | $[77/36,\ 102/47]$ |
| $\mathrm{ABAABAABAA}$ | $75/626$ | $445/626$ | $9$ | $0$ | $13/1848$ | $[102/47,\ 215/96]$ |
| $\mathrm{ABAABAAA}$ | $19/162$ | $347/486$ | $8$ | $0$ | $11/720$ | $[215/96,\ 341/150]$ |
| $\mathrm{ABABABAAA}$ | $13/124$ | $181/248$ | $8$ | $0$ | $22/2875$ | $[341/150,\ 155/66]$ |
| $\mathrm{ABABABAA}$ | $1/10$ | $81/110$ | $7$ | $0$ | $2/165$ | $[155/66,\ 80/33]$ |
| $\mathrm{ABABABABAA}$ | $13/136$ | $101/136$ | $8$ | $0$ | $2/435$ | $[80/33,\ 764/299]$ |
| $\mathrm{ABABAABAAA}$ | $26/295$ | $89/118$ | $9$ | $0$ | $209/33360$ | $[764/299,\ 218/83]$ |
| $\mathrm{ABABAABAA}$ | $11/128$ | $97/128$ | $8$ | $0$ | $13/1302$ | $[218/83,\ 74/27]$ |
| $\mathrm{ABABAAA}$ | $4/49$ | $75/98$ | $7$ | $0$ | $11/500$ | $[74/27,\ 264/95]$ |

表 6. (A.45) 中出现的 $\mathcal{W}$ 的四十三个词、它们的指数对、(A.14) 中的数，以及使 $1-\lambda_w-\kappa_w(U-1)$ 取为 (A.45) 中函数 $\varsigma^{\star}$ 之值的 $U$ 区间。

隐含常数至多为 $c(k,\varepsilon)^J$。此外 $\vartheta_{\flat}\leqslant\vartheta$，且若 $k\geqslant E_w$ 则 $\vartheta_{\flat}\leqslant(k\vartheta-U)/(k-E_w+1)$。

最后一个断言成立，因为 $U\log X$ 是数 $e_p\log p$ 之和，其中 $e_p\leqslant k$，于是 $U\leqslant(E_w-1)\vartheta_{\flat}+k(\vartheta-\vartheta_{\flat})$。特别地，当 $q=m^k$ 时没有损失。数 $c_w$ 与 $\vartheta_w$ 保证：施加各步 $A$ 的那些和足够长，使得引理 A.14 的平移模使指数 $e_p\geqslant E_w$ 保持足够大；而 $e_p<E_w$ 的那些素数则可能在步骤过程中失掉其整个指数。

*证明.* 写 $w=w_1\cdots w_r$，并置 $(\kappa_i,\lambda_i):=(\kappa_{w(i)},\lambda_{w(i)})$、$a_i:=a(w(i))$（$0\leqslant i\leqslant r$），并如上定义 $v_0,\ldots,v_r$。令 $s_0:=1$，然后当 $w_i=A$ 时令 $s_i:=s_{i-1}$，当 $w_i=B$ 时令 $s_i:=s_{i-1}(v_{i-1}-1)$；由归纳法，$s_i$ 与 $s_iv_i$ 都是整数，且 $s_i(v_i-1)\ne0$。令 $K\geqslant1$ 为诸数 $|s_i|$ 与 $|s_i(v_i-1)|$ 中的最大者，并令 $N_i:=11-a(w)+a_i$，于是 $N_i\geqslant2$，因为 $a(w)\leqslant9$。我们取 $p_1\geqslant11$ 足够大，使得没有素数 $p>p_1$ 整除诸数 $v_i$ 与 $v_i-1$（$0\leqslant i\leqslant r$）中任何一个的分子或分母；由容许性这是可能的。对这种 $p$ 与 $j\leqslant11$，二项式系数 $\binom{v_i}{j}$、$\binom{v_i-1}{j}$ 与 $\binom{1/(v_i-1)}{j}$ 都是 $p$ 进整数。所有隐含常数都具有 $c(k,\varepsilon)^J$ 的形式，而对数因子被吸收到因子 $X^{\varepsilon}$ 中；注意 $m\leqslant X^{1/2}$，因为 $\vartheta\leqslant\vartheta_w\leqslant\frac12$。对 $y\in\mathbb{Z}_p$ 与 $e\geqslant0$，我们把 $e(y/p^e)$ 记作 $e(y'/p^e)$，其中 $y'$ 是满足 $y'\equiv y\pmod{p^e}$ 的整数。

**类型与一个局部和.** 设 $p>p_1$，$v\in\{v_0,\ldots,v_r\}$，并设 $2\leqslant N\leqslant11$。幂级数 $\Phi(y_0+y)=\sum_{i\geqslant0}\alpha_iy^i$（$y_0\in\mathbb{Z}$，$\alpha_i\in\mathbb{Z}_p$）在圆盘 $y_0+p\mathbb{Z}_p$ 上称为具有**类型** $v$ 与**阶** $N$、常数 $A,B\in\mathbb{Z}_p^{\times}$，若对 $2\leqslant i\leqslant N$ 有 $\alpha_i\equiv AB^i\binom{v}{i}\pmod p$。关于圆盘上另一个点 $y_1$ 展开并不改变系数模 $p$，因为第 $i$ 次的系数变成 $\sum_{l\geqslant i}\alpha_l\binom{l}{i}(y_1-y_0)^{l-i}$；展开式的系数属于 $\mathbb{Z}_p$；而 $\Phi(x)$ 模 $p^e$ 的剩余只依赖于 $x$ 模 $p^e$。特别地，在圆盘上 $\Phi'\equiv\alpha_1\pmod p$，且 $\Phi(x)-\Phi(x')=(x-x')\Phi'(x)+(x-x')^2\rho$，其中 $\rho\in\mathbb{Z}_p$。

**断言.** 设 $\Phi$ 如上，$e\geqslant2$，并对 $\ell\in\mathbb{Z}_p$ 置 $S(\ell):=\sum_{x\bmod p^e}e\big((\Phi(x)-\ell x)/p^e\big)$，其中求和取遍满足 $x\equiv y_0\pmod p$ 的模 $p^e$ 剩余 $x$。则除非 $\ell\equiv\alpha_1\pmod p$，否则 $S(\ell)=0$。若 $\ell\equiv\alpha_1\pmod p$，则方程 $\Phi'(x)=\ell$ 在 $y_0+p\mathbb{Z}_p$ 中恰有一个解 $x_\ell$，并且
$$S(\ell)=p^{e/2}\mathfrak{g}\,e\big(\Phi^*(\ell)/p^e\big),\qquad\Phi^*(\ell):=\Phi(x_\ell)-\ell x_\ell,$$
其中 $|\mathfrak{g}|=1$，$\mathfrak{g}$ 只依赖于 $p$、$e$ 与 $\alpha_2\bmod p$。函数 $\Phi^*(\alpha_1+s)$ 是 $s$ 的幂级数，系数在 $\mathbb{Z}_p$ 中；它的一次项系数为 $-y_0$，并且在圆盘 $\alpha_1+p\mathbb{Z}_p$ 上具有类型 $v/(v-1)$、阶 $N$、常数 $(1-v)A$ 与 $1/(vAB)$。

事实上，置 $F(x):=\Phi(x)-\ell x$、$u:=\lceil e/2\rceil$，并写 $x=y+p^ut$，其中 $y$ 模 $p^u$、$t$ 模 $p^{e-u}$。由于 $2u\geqslant e$，有 $F(x)\equiv F(y)+F'(y)p^ut\pmod{p^e}$，因此 $S(\ell)$ 等于 $p^{e-u}$ 乘以 $e(F(y)/p^e)$ 在满足 $F'(y)\equiv0\pmod{p^{e-u}}$ 的圆盘中模 $p^u$ 剩余 $y$ 上的和。在圆盘上 $F'\equiv\alpha_1-\ell\pmod p$，而 $F'(x)-F'(x')$ 是 $x-x'$ 乘以一个单位，因为 $F''\equiv2\alpha_2\equiv AB^2v(v-1)\not\equiv0$。于是若 $\ell\not\equiv\alpha_1$ 则没有这样的 $y$；否则由 Hensel 引理，$F'$ 在圆盘中恰有一个零点 $x_\ell$，而所考虑的剩余正是满足 $y\equiv x_\ell\pmod{p^{e-u}}$ 的那些。若 $e=2u$，这样的剩余只有一个，并且由于 $F'(x_\ell)=0$ 有 $F(x_\ell+p^uz)\equiv F(x_\ell)\pmod{p^e}$。若 $e=2u-1$，则所考虑的剩余为 $y=x_\ell+p^{u-1}z$，$z$ 模 $p$；并且由于 $3(u-1)\geqslant e$，有 $F(y)\equiv F(x_\ell)+\frac12F''(x_\ell)p^{e-1}z^2\pmod{p^e}$；对 $z$ 的求和是一个模 $\sqrt{p}$ 的 Gauss 和，它只依赖于 $\frac12F''(x_\ell)\equiv\alpha_2\pmod p$，因为 $p$ 是奇数。这就给出 $S(\ell)$ 的公式。

其次，级数 $\Phi'(y_0+t)-\alpha_1=\sum_{i\geqslant1}(i+1)\alpha_{i+1}t^i$ 的一次项系数是单位 $2\alpha_2$，因此其复合逆 $t(s)$ 的系数在 $\mathbb{Z}_p$ 中，且 $x_{\alpha_1+s}=y_0+t(s)$。于是 $\Phi^*(\alpha_1+s)=\Phi(y_0+t(s))-(\alpha_1+s)(y_0+t(s))$ 是系数在 $\mathbb{Z}_p$ 中的幂级数，其导数为 $-y_0-t(s)$；所以它对 $i\geqslant1$ 的第 $i$ 次系数是 $-t_{i-1}/i$，其中 $t(s)=\sum_{j\geqslant1}t_js^j$，$t_0:=y_0$。模 $p$ 且模 $t^N$ 有 $\Phi'(y_0+t)-\alpha_1\equiv ABv\big((1+Bt)^{v-1}-1\big)$，因为 $(i+1)\binom{v}{i+1}=v\binom{v-1}{i}$。因此，模 $p$ 且模 $s^N$，有 $1+Bt(s)\equiv(1+\hat s)^{1/(v-1)}$，其中 $\hat s:=s/(vAB)$；对该导数积分，模 $p$ 且模 $s^{N+1}$ 得到
$$\Phi^*(\alpha_1+s)\equiv\Phi^*(\alpha_1)-y_0s-\frac1B\int_0^s\big((1+\hat s)^{\frac1{v-1}}-1\big)\,\mathrm{d}s=(1-v)A(1+\hat s)^{\frac v{v-1}}+c_0+c_1s,$$
其中 $c_0,c_1\in\mathbb{Z}_p$；除以 $i\leqslant N<p$ 是无害的。这就是关于类型的断言。

**系统.** 类型为 $v$、阶为 $N$ 的**系统** $\mathcal{F}$ 由以下内容组成：一个自然数 $r>1$，满足 $r\mid m^k$ 且对每个素数 $p\mid r$ 有 $\epsilon_p:=v_p(r)\geqslant2$；一个实数 $X'\geqslant1$ 以及一个包含在长为 $X'$ 的区间中的连续整数集合 $\mathcal{I}$；一个实数 $\alpha$；以及一个有限集 $C$，并对每个 $c\in C$ 有模 $M:=\mathrm{rad}(r)$ 的一个剩余类 $\kappa(c)$，以及对每个素数 $p\mid M$ 一个在圆盘 $\kappa(c)+p\mathbb{Z}_p$ 上类型为 $v$、阶为 $N$ 的幂级数 $\Phi_{p,c}$。我们称 $r$ 为系统的**模**，$X'$ 为**长度**，而 $\nu:=\log r/\log X'$（若 $X'>1$）为 $\mathcal{F}$ 的**指数**。它的成员是诸和
$$T_c:=\sum_{\substack{n\in\mathcal{I}\\ n\equiv\kappa(c)\bmod M}}e(\alpha n)\prod_{p\mid M}e\Big(\frac{\Phi_{p,c}(n)}{p^{\epsilon_p}}\Big)\qquad(c\in C),$$
并置 $|\mathcal{F}|:=\sum_{c\in C}|T_c|$。若 $\alpha\notin\mathbb{Z}$，则称该系统是**扭的**。令 $\delta_p(c)$ 为 $\Phi'_{p,c}$ 在圆盘上模 $p$ 的剩余。**重数** $\mu(\mathcal{F})$ 是具有相同类 $\kappa(c)$、或对一切 $p\mid M$ 具有相同剩余 $\delta_p(c)$ 的指标 $c$ 的最大个数。于是 $|C|\leqslant\mu(\mathcal{F})M$，且平凡地 $|\mathcal{F}|\leqslant\mu(\mathcal{F})(X'+M)$。
