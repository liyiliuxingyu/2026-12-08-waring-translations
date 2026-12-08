### 4　立方（Cubes）

对于较小的 $k$ 值，已经发展出许多 Hardy–Littlewood 方法的专门变体。然而，就立方的情形而言，直到不久以前，最好的上界都是通过颇为不同的途径得到的，这些途径把立方与二次型、尤其是平方和联系起来。例如 Landau [86] 曾证明 $G(3)\le 8$，这一上界又被 Linnik [87][88] 降到 $G(3)\le 7$，Watson [153] 给出了另一个更简单的证明。只有随着利用有效差分法（efficient differencing）对圆法所作改进的出现，经由 Hardy–Littlewood 方法证明 $G(3)\le 7$ 才成为可能（Vaughan [119]）。随后涉及光滑数使用的进展（见 Vaughan [124][125] 与 Wooley [158]）为这一问题提供了更有力的途径；从实用角度看，它比早先的处理更为直接。尽管如此复杂，后一类证明却给出了多得多的关于立方情形 Waring 问题的信息。我们可以用两个例子来说明后一观察；在关于 $G(3)$ 上界的研究没有可预见的进展的情况下，这两个例子给出了当前围绕立方情形 Waring 问题的研究活动中的核心问题。

设 $X$ 是大实数，用 $E(X)$ 表示不超过 $X$、不能写成四个正整数立方之和的正整数个数。那么上面归于 Davenport [29] 的结论 $G_1(3)=4$，便是该文中所建立的估计 $E(X)\ll X^{29/30+\varepsilon}$ 的直接推论。继 Vaughan [119]、Brüdern [10][12] 与 Wooley [158] 的后续工作之后，目前可得的最尖锐结论（见 Wooley [162]）表明：对任何小于
$$(422-6\sqrt{2833})/861=0.119215\ldots$$
的正数 $\beta$，都有 $E(X)\ll X^{1-\beta}$。

猜想有 $G(3)=4$（见下文 §10），而这将蕴含 $E(X)\ll 1$。

下面考虑可表示为三个正整数立方之和的整数的密度。设 $X$ 是大实数，用 $N(X)$ 表示不超过 $X$ 的这类正整数的个数。猜想 $N(X)\gg X$；在 Davenport [29][33]、Vaughan [118][119]、Ringrose [100]、Vaughan [124] 与 Wooley [158] 的工作之后，Wooley [162] 给出的当前可得最尖锐结论表明：对任何大于
$$(\sqrt{2833}-43)/123=0.083137\ldots$$
的实数 $\alpha$，都有 $N(X)\gg X^{1-\alpha}$。

我们指出：在关于某些 Hasse–Weil $L$-函数的一个未获证明的 Riemann 假设成立的前提下，Hooley [73][74] 与 Heath-Brown [67] 给出了条件性估计 $N(X)\gg X^{1-\varepsilon}$。不幸的是，人们甚至还不知道这些底层的 $L$-函数在临界带内是否有解析延拓。

作为关于立方情形 Waring 问题讨论的结束，我们指出：虽然 Dickson [47] 能够证明 23 与 239 是仅有的不能表示成八个自然数立方之和的正整数，但对于七个或更少个立方之和，目前还得不到这样的结论（不过关于七个立方之和可参看 McCurley [92]，关于四个立方之和可参看 Deshouillers、Hennecart 与 Landreau [44]）。

### 5　双平方数（Biquadrates）

Davenport 关于 $G(4)=16$ 的定论并不是四次幂（又称双平方数）之和这一故事的终点。设 $G^{\#}(4)$ 表示最小的整数 $s_0$，使得只要 $s\ge s_0$，并且对某个满足 $1\le r\le s$ 的整数 $r$ 有 $n\equiv r\pmod{16}$，则 $n$ 就是至多 $s$ 个双平方数之和。那么 Davenport [30] 证明了 $G^{\#}(4)\le 14$，而这一结果已被 Vaughan [121][124] 逐步降到 $G^{\#}(4)\le 12$。在命运的一次颇具讽刺意味的转折中，那个令人想起 19 世纪所用恒等式的多项式恒等式
$$x^4+y^4+(x+y)^4=2(x^2+xy+y^2)^2,$$
最近被用来取得进一步的进展。于是，当对某个满足 $1\le r\le 10$ 的整数 $r$ 有 $n\equiv r\pmod{16}$ 时，Kawada 与 Wooley [82] 已证明 $n$ 是至多 11 个双平方数之和。这个恒等式及其同类恒等式也使人们得以证明 Davenport 著名定理的一个有效版本。因此，作为 Deshouillers、Hennecart 与 Landreau [45] 以及 Deshouillers、Kawada 与 Wooley [46] 工作的推论，现在已知所有超过 $13{,}792$ 的整数都可以写成至多十六个双平方数之和。关于双平方情形 Waring 问题的详细历史，见 Deshouillers、Hennecart、Kawada、Landreau 与 Wooley [43]。

### 6　$5\le k\le 20$ 时 $G(k)$ 的上界（Upper Bounds for $G(k)$ when $5\le k\le 20$）

由于篇幅不足，无法对较小的 $k$ 值时 $G(k)$ 的可得上界之历史演变作全面叙述，我们在表 2 中记录了许多关键进展，重点放在过去二十五年。表中每一行给出在所列文献发表之时，对相应 $k$ 值所已知的 $G(k)$ 最佳上界。我们注意到，Sambasiva Rao [99] 所声称的界 $G(7)\le 52$ 基于一处算术错误，因此我们把界 $G(7)\le 53$ 加括号归诸 Davenport 的方法 [28][32]。此外值得一提的是，Vaughan 与 Wooley [130][131] 以及 [132] 的工作发表顺序与其实际发展的先后顺序相反（事实上，这项工作最早于 1991 年公布）。加括号归诸 Vaughan 与 Wooley [132] 的那些界直接由该文中的方法得出，并已在当时公布，尽管细节（连同进一步的改进）只出现于 Vaughan 与 Wooley [134]。与此同时，Wooley [159] 中记录的界是 Wooley [155] 的方法与前者所得到的关于光滑 Weyl 和的新估计相结合的直接结果（该文中并未试图利用 Vaughan 与 Wooley [132] 的方法）。

| 文献 / $k$ | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hardy & Littlewood [62] | 41 | 87 | 192 | 425 | 949 | 2113 | | | | | | | | | | |
| James [81] | 35 | | 164 | | 824 | | | | | | | | | | | |
| Heilbronn [68] | | | | 164 | 190 | 217 | 244 | 272 | 300 | 329 | 359 | 388 | 418 | 449 | 480 | 511 |
| Estermann [52] | 29 | 42 | 59 | 78 | 101 | 125 | 153 | 184 | 217 | 253 | 292 | 333 | 377 | 424 | 474 | |
| Hua [76] | 28 | | | | | | | | | | | | | | | |
| Davenport [28][32] | 23 | 36 | (53) | | | | | | | | | | | | | |
| Narasimhamurti [96] | | | | 73 | 99 | 122 | | | | | | | | | | |
| Chen [24] | | | | | | 121 | | | | | | | | | | |
| Cook [26] | | | | | 96 | | | | | | | | | | | |
| Vaughan [115] | | | | | 91 | 107 | 122 | 137 | 153 | 168 | 184 | 200 | 216 | | | |
| Thanigasalam [107] | | | | | 90 | 106 | 121 | 136 | 152 | 167 | 183 | 199 | 215 | 231 | 248 | 264 |
| Thanigasalam [108] | | | | | 88 | 104 | 119 | 134 | 150 | 165 | 181 | 197 | 213 | 229 | 245 | 262 |
| Thanigasalam [109] | | | 50 | 68 | 87 | 103 | | | | | | | | | | |
| Vaughan [120][121] | 21 | 31 | 45 | 62 | 82 | | | | | | | | | | | |
| Vaughan [124][126] | 19 | 29 | 41 | 57 | 75 | 93 | 109 | 125 | 141 | 156 | 171 | 187 | 202 | 217 | 232 | 248 |
| Brüdern [11] | 18 | | | | | | | | | | | | | | | |
| Vaughan & Wooley [129] | 18 | 28 | | | | 92 | 108 | 124 | 139 | 153 | 168 | 183 | 198 | 213 | 228 | 243 |
| Wooley [155] | | 27 | 36 | 47 | 55 | 63 | 70 | 79 | 87 | 95 | 103 | 112 | 120 | 129 | 138 | 146 |
| Wooley [159] | | | | | | 62 | | 78 | 86 | 94 | 102 | 110 | 118 | 127 | 135 | 144 |
| Vaughan & Wooley [132] | 17 | 25 | 33 | 43 | 51 | (59) | (67) | (76) | (84) | (92) | (100) | | | | | |
| Vaughan & Wooley [130] | | | | 42 | | | | | | | | | | | | |
| Vaughan & Wooley [131] | | 24 | | | | | | | | | | | | | | |
| Meng [94] | | | | | | | | | | | | | | | | 143 |
| Vaughan & Wooley [134] | | | | | 50 | 59 | 67 | 76 | 84 | 92 | 100 | 109 | 117 | 125 | 134 | 142 |
| Conjectured | 6 | 9 | 8 | 32 | 13 | 12 | 12 | 16 | 14 | 15 | 16 | 64 | 18 | 27 | 20 | 25 |

表 2. $5\le k\le 20$ 时 $G(k)$ 的上界

### 7　Hardy–Littlewood 方法（The Hardy–Littlewood Method）

以上几乎所有结论都是通过 Hardy–Littlewood 方法得到的。这里作一个简要介绍。设 $n$ 是大自然数，记 $P=n^{1/k}$，并令
$$f(\alpha)=\sum_{x\le P} e(\alpha x^k)$$
（这里我们遵循标准约定，用 $e(z)$ 表示 $e^{2\pi iz}$）。那么，记 $R(n)$ 为 $n$ 表示成 $s$ 个自然数的 $k$ 次幂之和的表示数，由正交性可得
$$R(n)=\int_0^1 f(\alpha)^s e(-\alpha n)\,d\alpha.$$
当 $\alpha$ “接近”分母“较小”且 $(a,q)=1$ 的有理数 $a/q$ 时，我们期望有
$$f(\alpha)\sim q^{-1}S(q,a)v(\alpha-a/q),$$
其中
$$S(q,a)=\sum_{r=1}^{q} e(ar^k/q)\quad\text{与}\quad v(\beta)=\int_0^P e(\beta\gamma^k)\,d\gamma.$$
只要“接近”与“较小”作适当的解释，这一关系在 $a/q$ 附近的一个区间内是容易建立的。现在令
$$R_A(n)=\int_A f(\alpha)^s e(-\alpha n)\,d\alpha.$$
对于以 $a/q$ 为中心的这类区间的一个适当并集 $\mathfrak M$（即优弧），并且当 $s$ 相对于 $k$ 充分大时，可以证明：当 $n\to\infty$ 时，渐近关系
$$R_{\mathfrak M}(n)\sim\frac{\Gamma(1+1/k)^s}{\Gamma(s/k)}n^{s/k-1}S(n)$$
成立，其中 $S(n)$ 是奇异级数（singular series）
$$S(n)=\sum_{q=1}^{\infty}T(q;n)$$
而
$$T(q;n)=\sum_{\substack{a=1\\(a,q)=1}}^{q}q^{-s}S(q,a)^s e(-an/q).$$

### 8　必要的同余条件（The Necessary Congruence Condition）

对每个素数 $p$，令
$$U(p;n)=\sum_{k=0}^{\infty}T(p^k;n).$$
函数 $T(q;n)$ 是乘性的。因此，当奇异级数绝对收敛时，有
$$S(n)=\prod_{p}U(p;n).$$
奇异级数应当满足 $S(n)\gg 1$，这对圆法的成功是有帮助的。基于这一观察，Hardy 与 Littlewood [61] 把 $\Gamma(k)$ 定义为具有下述性质的最小整数 $s$：对每个素数 $p$，都存在正数 $C(p)$，使得 $U(p;n)\ge C(p)$ 关于 $n$ 一致成立。随后，Hardy 与 Littlewood [62] 证明：当 $s\ge\max\{\Gamma(k),4\}$ 时，确实有 $S(n)\gg 1$。接下来，设 $\Gamma_0(k)$ 为具有下述性质的最小 $s$：方程
$$x_1^k+\cdots+x_s^k=n\qquad(8.1)$$
在 $\mathbb Q_p$ 中有非奇异解（更确切地说，相应的模 $q$ 同余式总有满足 $(x_1,q)=1$ 的解）。Hardy 与 Littlewood [63] 得以证明 $\Gamma_0(k)=\Gamma(k)$（见上述论文的定理 1）。由此可见，奇异级数反映了 $k$ 次幂之和的局部性质。特别地，当方程 (8.1) 对某个素数 $p$ 没有 $p$ 进解时，奇异级数为零；这反映了如下平凡观察：方程若在 $\mathbb Z$ 上可解，则必在每个局部域上可解。

Hardy 与 Littlewood [63] 猜想当 $k\to\infty$ 时 $\Gamma(k)\to\infty$，但人们甚至不知道是否有
$$\liminf_{k\to\infty}\Gamma(k)\ge 4.$$
当 $k>2$ 时，他们证明了：若 $k$ 是 $2$ 的幂，则 $\Gamma(k)=4k$；否则 $\Gamma(k)\le 2k$。他们还对 $3\le k\le 36$ 精确算出了 $\Gamma(k)$，并证明了当 $3\le k\le 3000$ 时 $\Gamma(k)\ge 4$。在此他们指出，等号只在 $k=3,7,19$ 时出现，并可能在（但不太可能）$k=1163,1637,1861,1997,2053$ 时出现。这些 $k$ 值大概可以用现代计算方法解决，而且无疑计算还可以推进不少。就我们所知，在这个方向上还没有人做过工作。

关于 Hardy–Littlewood 方法以及优弧和奇异级数分析的更详细论述，可参看 Vaughan [128]（特别是第 2 章与第 4 章）。

### 9　劣弧（The Minor Arcs）

为了建立 $R(n)$ 的渐近公式，只需证明 $R_{\mathfrak m}(n)=o(n^{s/k-1})$，其中 $\mathfrak m=[0,1)\setminus\mathfrak M$（即劣弧）。需要证明劣弧上的贡献 $R_{\mathfrak m}(n)$ 比平凡估计 $P^s$ 小一个因子 $o(n^{-1})$，或等价地小一个因子 $o(P^{-k})$。通常，这是通过如下类型的不等式来建立的：
$$\int_{\mathfrak m}|f(\alpha)|^s\,d\alpha\le \sup_{\alpha\in\mathfrak m}|f(\alpha)|^{s-2t}\int_0^1|f(\alpha)|^{2t}\,d\alpha.$$
这一不等式右端的积分可以解释为某个底层丢番图方程的解数，通常大多数节省（saving）都来自这里。另一方面，当 $\alpha\in\mathfrak m$ 时，$|f(\alpha)|$ 的非平凡估计可以来自 Weyl [154] 与 Vinogradov [144] 的工作所引出的估计（更现代的估计见 Vaughan [128]）。当这一途径成功时，就得到关系
$$R(n)\sim\frac{\Gamma(1+1/k)^s}{\Gamma(s/k)}n^{s/k-1}S(n).\qquad(9.1)$$
在 Hardy 与 Littlewood 开创性研究之后的八十年里，大部分研究都集中在寻找处理劣弧的办法，或者修改方法以使劣弧更易于处理。

### 10　渐近公式（The Asymptotic Formula）

定义 $\tilde G(k)$ 为最小的自然数 $s_0$，使得只要 $s\ge s_0$，渐近关系 (9.1) 就成立。已在 §3 中描述过的 Hardy 与 Littlewood [62] 的工作建立了如下一般上界
$$\tilde G(k)\le (k-2)2^{k-1}+5.$$
此后，关于 $\tilde G(k)$ 上界的进展是在两个方面取得的。在表 3 中我们给出与较小 $k$ 值相关的 $\tilde G(k)$ 上界。

当 $k$ 很大时，源自 Vinogradov 中值定理的界比表 3 中记载的估计有戏剧性的改进。

| 文献 | 上界 |
|---|---|
| Hua [75] | $2^k+1$ |
| Vaughan [119][122] | $2^k\ (k\ge 3)$ |
| Heath-Brown [65][66] | $7\cdot 2^{k-3}+1\ (k\ge 6)$ |
| Boklan [5] | $7\cdot 2^{k-3}\ (k\ge 6)$ |

表 3. $\tilde G(k)$ 的上界：较小的 $k$

| 文献 | 上界 |
|---|---|
| Vinogradov [142] | $183k^9(\log k+1)^2+1$ |
| Vinogradov [141] | $91k^8(\log k+1)^9+1\ (k\ge 20)$ |
| Vinogradov [147] | $10k^2\log k$ |
| Hua [77] | $4k^2(\log k+\frac12\log\log k+8)$ |
| Wooley [156] | $2k^2(\log k+O(\log\log k))$ |
| Ford [53] | $k^2(\log k+\log\log k+O(1))$ |

表 4. $\tilde G(k)$ 的上界：较大的 $k$

在表 4 中我们给出主要在 $k$ 很大时有用的 $\tilde G(k)$ 上界。

我们注意到，最后两个界所依据的方法可以加以调整，用以在 $k$ 大小适中时给出 $\tilde G(k)$ 的显式界。于是 Ford 的方法给出的 $\tilde G(k)$ 的界，只要 $k\ge 9$ 就优于表 3 中记载的最佳界；而事实上 Boklan 与 Wooley 未发表的工作把这一转变进一步推进到 $k\ge 8$。

表 3 与表 4 中记录的界很可能与真实值相去甚远。人们或许会期望 $G(k)=\max\{k+1,\Gamma_0(k)\}$；并且，在 $S(n)=0$ 时对渐近公式作适当解释之后，期望 $\tilde G(k)=k+1$。

有一件有趣的事：当 $k=3$、$s=7$ 时，可以证明 $R(n)\gg n^{4/3}$（见 Vaughan [125]），然而我们无法证明 $R(n)\ll n^{4/3}$。事实上，目前的情况是：相当一般地，当 $s$ 位于 $G(k)$ 与 $\tilde G(k)$ 的已知上界之间时，我们能证明 $R(n)\gg n^{s/k-1}$，却不能证明 $R(n)\ll n^{s/k-1}$。

### 11　递减区间（Diminishing Ranges）

在上面概述的 Hardy–Littlewood 方法中，主要问题在于为均值
$$\int_0^1|f(\alpha)|^{2t}\,d\alpha$$
获得合适的估计，也就是方程
$$x_1^k+\cdots+x_t^k=y_1^k+\cdots+y_t^k\qquad(11.1)$$
满足 $1\le x_j,y_j\le P\ (1\le j\le t)$ 的整数解个数。如果把变量限制起来，可得的估计能显著改进——这一想法已见于 Hardy 与 Littlewood [62]。定义
$$P_1=\tfrac12 P,\qquad P_j=\tfrac12 P_{j-1}^{1-1/k}\quad(2\le j\le t),$$
并考虑在约束 $P_j<x_j,y_j\le 2P_j\ (1\le j\le t)$ 之下的方程 (11.1)。当 $x_j\ne y_j$ 时，依次对 $j=1,2,\ldots$ 考察表达式 $|x_j^k-y_j^k|$，我们发现只出现那些满足 $x_j=y_j\ (1\le j\le t)$ 的对角解。于是我们发现这类解的个数至多为 $O(P_1\cdots P_t)$。这比平凡界节省了 $P_1\cdots P_t$，而平凡界是 $(P_1\cdots P_t)^2$ 阶的。现在 $P_1\cdots P_t\approx P^{\lambda}$，其中
$$\lambda=1+(1-1/k)+\cdots+(1-1/k)^{t-1}=k-k(1-1/k)^t.$$
当 $t\sim Ck\log k$（$C$ 为适当的正常数）时，这个指数就已经接近 $k$ 了。Vinogradov 与 Davenport 以多种方式利用并发展了这一想法（例如可参看 Davenport [27][34] 与 Vinogradov [147][149]；另见 Davenport 与 Erdős [35]）。

这一想法有一个“$p$ 进”的类比，最早由 Davenport [31] 利用，其中考虑方程每一边的如下表达式
$$x_1^k+p_2^k(x_2^k+p_3^k(x_3^k+\cdots)).$$
这里 $p_i$ 表示适当选取的素数。分析依赖于 $x_1\equiv y_1\pmod{p^k}$ 这类同余式。当 $p>P^{1/k}$ 且 $1\le x_1,y_1\le P$ 时，这一同余式蕴含 $x_1=y_1$，如此等等，正如递减区间手法中那样。这一想法的优点是使各个 $k$ 次幂 $p_2^k\cdots p_j^k x_j^k$ 回到大小可比的范围内。然而在这些方法中的每一种里，(11.1) 中的变量都具有不同的性质，齐次性本质上丢失了。

### 12　光滑数与有效差分（Smooth Numbers and Efficient Differences）

在应用于 Waring 问题的现代圆法变体中，从 Vaughan [124] 的工作开始，人们通过考虑方程 (11.1) 满足 $x_j,y_j\in\mathcal A(P,R)$ 的解数 $S_t(P,R)$ 来恢复齐次性；这里 $\mathcal A(P,R)$ 表示不超过 $P$ 的 $R$-光滑数（$R$-smooth numbers）的集合，即
$$\mathcal A(P,R)=\{n\in[1,P]\cap\mathbb Z:\ p\mid n\Rightarrow p\le R\}.$$
在应用中，人们取 $R$ 为 $P$ 的一个适当小但为正的幂。集合 $\mathcal A(P,R)$ 有一个极其方便的性质：任给满足 $M\le P$ 的正数 $M$，以及元素 $x\in\mathcal A(P,R)$ 且 $x>M$，总存在整数 $m$，满足 $m\in[M,MR]$ 且 $m\mid x$。此外，可以设法让这个整数 $m$ 扮演前面提到的 $p$ 进论证中素数 $p$ 的角色。最后（这一点在下文中极为重要），只要 $R$ 不小于 $P$ 的某个正幂，集合 $\mathcal A(P,R)$ 就具有正密度。

现在的目标是寻找好的指数 $\lambda_s$，具有如下性质：对任意 $\varepsilon>0$，存在正数 $\eta_0=\eta_0(s,k,\varepsilon)$，使得只要 $R=P^{\eta}$ 且 $0<\eta\le\eta_0$，就有
$$S_s(P,R)\ll P^{\lambda_s+\varepsilon}.$$
这类指数是通过一个迭代过程建立的：在其中构造一列指数集 $\boldsymbol\lambda^{(n)}=(\lambda_1^{(n)},\lambda_2^{(n)},\ldots)$，办法是把每个 $\lambda_s^{(n+1)}$ 表示为 $\boldsymbol\lambda^{(n)}$ 中各元素的表达式。有界性是平凡的，因此总存在收敛的子列。事实上，我们的论证还产生单调性，而且收敛相当快。关于在 Waring 问题中使用光滑数背后基本思想的更详细介绍与动机，可参看综述文章 Vaughan [127]。

从 Wooley [155] 的工作开始，迭代中的一个关键要素是反复使用有效差分（efficient differencing），而这一程序在 Vaughan 与 Wooley [130][131][132][134] 的后续工作中得到充分利用。对每个 $s\in\mathbb N$，取 $\phi_i=\phi_{i,s}\ (i=1,\ldots,k)$ 为满足 $0\le\phi_i\le 1/k$ 的实数。然后对 $0\le j\le k$，定义
$$P_j=2^j P,\quad M_j=P^{\phi_j},\quad H_j=P_jM_j^{-k},\quad Q_j=P_j(M_1\cdots M_j)^{-1},$$
$$\tilde H_j=\prod_{i=1}^{j}H_i\quad\text{与}\quad \tilde M_j=\prod_{i=1}^{j}M_iR.$$
按如下方式递归地定义修正前向差分算子 $\Delta_j^{*}$：
$$\Delta_1^{*}(f(x);h;m)=m^{-k}(f(x+hm^k)-f(x)),$$
当 $j\ge 1$ 时，则归纳地定义
$$\Delta_{j+1}^{*}(f(x);h_1,\ldots,h_{j+1};m_1,\ldots,m_{j+1})=\Delta_1^{*}(\Delta_j^{*}(f(x);h_1,\ldots,h_j;m_1,\ldots,m_j);h_{j+1};m_{j+1}).$$
对 $0\le j\le k$，令
$$f(z)=(z-h_1m_1^k-\cdots-h_jm_j^k)^k,$$
并定义差分多项式
$$\Psi_j=\Psi_j(z;h_1,\ldots,h_j;m_1,\ldots,m_j)$$
为
$$\Psi_j=\Delta_j^{*}(f(z);2h_1,\ldots,2h_j;m_1,\ldots,m_j).$$
这里我们采用约定 $\Psi_0(z;\mathbf h;\mathbf m)=z^k$。我们记
$$f_j(\alpha)=\sum_{x\in\mathcal A(Q_j,R)}e(\alpha x^k),$$
以及
$$F_j(\alpha)=\sum_{z,\mathbf h,\mathbf m}e(\alpha\Psi_j(z;\mathbf h;\mathbf m)),$$
其中求和遍历满足
$$1\le z\le P_j,\qquad 1\le h_i\le 2^{j-i}H_i,$$
$$M_i<m_i\le M_iR,\qquad m_i\in\mathcal A(P,R),$$
（$1\le i\le j$）的 $z,\mathbf h,\mathbf m$。最后，我们定义
$$T(j,s)=\int_0^1|F_j(\alpha)f_j(\alpha)^{2s}|\,d\alpha.$$

现在，考察底层的丢番图方程，我们有
$$S_{s+1}(P,R)\le\int_0^1|F_0(\alpha)^2f_0(\alpha)^{2s}|\,d\alpha.$$
迭代过程的起点是把后一表达式用 $S_s(Q_1,R)$ 与 $T(1,s)$ 来界定。这相当于在经典的 Weyl 差分论证中取第一次差分，并提取出来自那些 $x_1=y_1$ 的项的贡献。于是得到
$$S_{s+1}(P,R)\ll P^{\varepsilon}M_1^{2s-1}(PM_1S_s(Q_1,R)+T(1,s)),$$
而这个不等式我们象征地写作
$$F_0^2f_0^{2s}\longmapsto F_1f_1^{2s}.$$

一种继续进行的办法是反复使用有效差分步骤。原则上这基于 Cauchy–Schwarz 不等式，其应用形式为
$$\int_0^1|F_jf_j^{2s}|\,d\alpha\le\left(\int_0^1|f_j|^{2t}\,d\alpha\right)^{1/2}\left(\int_0^1|F_j^2f_j^{4s-2t}|\,d\alpha\right)^{1/2},$$
其中为简洁起见，我们把 $f_j(\alpha)$ 写作 $f_j$，同样把 $F_j(\alpha)$ 写作 $F_j$。于是，对 $j=1,2,\ldots$，均值 $T(j,s)$ 可以通过如下形状的不等式与 $S_t(Q_j,R)$ 及 $T(j+1,2s-t)$ 相联系，其中 $t<2s$ 是可供我们支配的参数：
$$T(j,s)\ll P^{\varepsilon}(S_t(Q_j,R))^{1/2}(\tilde H_j\tilde M_jM_{j+1}^{4s-2t-1}\Xi_{j+1})^{1/2},$$
其中我们记
$$\Xi_{j+1}=P\tilde H_{j+1}\tilde M_{j+1}S_{2s-t}(Q_{j+1},R)+T(j+1,2s-t).$$
这是差分过程的第 $(j+1)$ 步，可以图示为
$$\begin{array}{ccc}F_jf_j^{2s} & \longrightarrow & F_{j+1}f_{j+1}^{4s-2t}\\ & \Big\downarrow & \\ & f_j^{2t} & \end{array}$$

这一程序还有一些更精细的变体，其中把某些变量限制在区间 $(\tfrac12Q_jR^{-j},Q_j]$ 内，或者把集合 $\mathcal A(Q_j,R)$ 换成 $\mathbb N\cap[1,Q_j]$，可能是有用的（细节及更完整的讨论见 Vaughan 与 Wooley [134] 的 §2）。

另一种选择是用 Hölder 不等式来界定 $T(j,s)$。这样我们得到如下类型的不等式
$$T(j,s)=\int_0^1F_j(\alpha)f_j(\alpha)^{2s}\,d\alpha\ll I_l^aI_{l+1}^bU_v^cU_w^d,$$
其中
$$I_m=\int_0^1|F_j(\alpha)|^{2^m}\,d\alpha\quad(m=l,l+1),$$
$$U_u=\int_0^1|f_j(\alpha)|^{2u}\,d\alpha\quad(u=v,w),$$
而 $l,v,w,a,b,c,d$ 是满足方程
$$a+b+c+d=1,\qquad 2^la+2^{l+1}b=1,\qquad vc+wd=s$$
的非负实数。这里的参数选择显然有很大的灵活性。我们可以把这一过程概括为
$$F_jf_j^{2s}=\Rightarrow(F_j^{2^l})^a(F_j^{2^{l+1}})^b(f_j^{2v})^c(f_j^{2w})^d.$$

还有一种选择是对 $T(j,s)$ 应用 Hardy–Littlewood 方法。在实际中我们预期劣弧贡献占主导，虽然这一点并无保证。但若确实如此，则
$$T(j,s)\ll\left(\sup_{\alpha\in\mathfrak m}|F_j(\alpha)|\right)S_s(Q_j,R),\qquad(12.1)$$
我们把它简写为
$$F_jf_j^{2s}=\Rightarrow(F_j)(f_j^{2s}).$$

通过对参数进行优化选择，以使迭代过程每一阶段都得到最尖锐的估计，人们最终得到用 $\boldsymbol\lambda^{(n)}$ 描述 $\boldsymbol\lambda^{(n+1)}$ 的关系式。用这些方法所能达到的最尖锐的许可指数 $\boldsymbol\lambda$ 一般不易描述，且需要大量计算才能确定（例如可参看 Vaughan 与 Wooley [134]）。不过，人们可以用一般性的语言描述许可指数 $\lambda_s$ 的显著特征。当 $s$ 相对于 $k$ 相当小时，可以推出许可指数 $\lambda_s=s+\delta_s$，其中 $\delta_s$ 为正但很小（这一事实的一个推论见下一节）。此外，反复有效差分法的最简单版本（见 Wooley [155][157]）证明：对每个自然数 $s$，指数 $\lambda_s=2s-k+ke^{1-2s/k}$ 是许可的。因此，粗略地说，人们可以通过比较相应的函数 $k(1-1/k)^s\sim ke^{-s/k}$ 与 $ke^{1-2s/k}$ 随 $s$ 增大而趋于零的速度，来比较递减区间论证与反复有效差分法各自的力量。

最近的工作（Vaughan 与 Wooley [134]）中的改进主要来自以下技术改进：

- 更好地使用 Hardy–Littlewood 方法来估计 $T(j,s)=\int_0^1F_j(\alpha)f_j(\alpha)^{2s}\,d\alpha$。特别地，对指数和 $F_j(\alpha)$ 在优弧上的行为作了更紧的平均控制，这使得可以在比以前更大的参数 $\phi$ 范围内假定 (12.1)。
- 对 $I_m=\int_0^1|F_j(\alpha)|^{2^m}\,d\alpha$ 的更好估计；这主要是通过估计若干仿射平面曲线上的整点个数得到的。
- 对 $\sup_{\alpha\in\mathfrak m}|f_0(\alpha)|$ 的更好估计（见 Wooley [159]）。这类估计可以说在分析的最后阶段对 $G(k)$ 的估计中扮演着重要角色。
