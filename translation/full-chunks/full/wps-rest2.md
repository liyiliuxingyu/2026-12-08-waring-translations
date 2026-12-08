### 13　打破经典凸性（Breaking Classical Convexity）

以上描述的所有方法，都在根本意义上依赖于把指数和的偶阶矩自然地解释为某个底层丢番图方程的解的个数。例如在 §12 中，人们局限于与整数 $s$ 相对应的许可指数 $\lambda_s$；在这种情形下，界定光滑 Weyl 和的奇数阶矩与分数阶矩的最有效办法，是应用 Hölder 不等式在偶阶矩之间插值。若把许可指数 $\lambda_s$ 的概念从整数值 $s$ 自然地推广到任意正数 $s$，则所得指数构成许可指数集合 $\{\lambda_s: s\in\mathbb{N}\}$ 的凸包。通读 §12 可以看出，取消这一"经典凸性"壁垒将带来参数选择上的额外灵活性，从而带来进一步改进的潜力；而这样的工具近来已经可得。

在 Wooley [158] 中建立了一种方法，粗略地说，它使人们能够把 §12 中出现过的、其中 $s$ 被限制为自然数的不等式

$$S_{s+1}(P,R)\ll P^{\varepsilon}M_1^{2s-1}(PM_1S_s(Q_1,R)+T(1,s))$$

替换为新的不等式

$$S_{s+t}(P,R)\ll P^{\varepsilon}M_1^{2s-t}(P^tM_1^tS_s(Q_1,R)+T^*),$$

其中

$$T^*=\int_0^1|F(\alpha)^t f_1(\alpha)^{2s}|\,d\alpha,$$

且

$$F(\alpha)=\sum_{\substack{u\in\mathcal{A}(M_1R,R)\\u>M_1}}\ \sum_{\substack{z_1,z_2\in\mathcal{A}(P,R)\\ z_1\equiv z_2\ (\mathrm{mod}\ u^k)\\ z_1\ne z_2}} e\big(\alpha u^{-k}(z_1^k-z_2^k)\big).$$

在后一估计中，参数 $s$ 不再局限于整数，参数 $t$ 可在 $0<t\le 1$ 内自由选取。此外，均值 $T^*$ 与 $T(1,s)$ 非常相似，只是其中用 $F(\alpha)$ 代替了 $F_1(\alpha)$，并表现出类似的性质。因此，除了取消对 $s$ 的整数性限制外，人们还可以用分数个变量 $2t$ 进行迭代。

可以预料，由于我们的方法具有高度的迭代性，以这种方式获得的额外灵活性即使对整数 $s$ 也能给出改进的许可指数 $\lambda_s$。总体改进通常相当小，并且在 $k$ 较小时最大。这类进展尚未给出更尖锐的 $G(k)$ 上界，但这项工作提供了关于立方和的最尖锐结果（见 §4，另见 Brüdern and Wooley [18]），并使得在若干涉及混合幂和的问题中能够得出新的结论（见 Brüdern and Wooley [16] [19] [17]，另见下文 §15）。此外，这一"打破凸性"的手段给出了不超过 $X$、且为 $s$ 个正整数的 $k$ 次幂之和的自然数个数 $\mathcal{N}_{k,s}(X)$ 的最佳可用下界，至少在 $s$ 与 $k$ 相比较小时是如此。于是，当 $2<s\le 2e^{-1}\sqrt{k}$ 时，有

$$\mathcal{N}_{k,s}(X)\gg X^{s/k-e^{-\gamma_s k}},$$

其中 $\gamma_s=16/(es)^2$（见 Wooley [158] 的定理 1.3 与 1.4，以及相关讨论）。作为比较，人们猜测只要 $s<k$，就有下界 $\mathcal{N}_{k,s}(X)\gg X^{s/k}$。

关于分数阶矩，还有许多问题有待研究，部分原因是底层计算的复杂度大幅增加（关于这一点详见 Wooley [161]）。然而，就目前看来，这类进展不太可能对经典 Waring 问题中界定 $G(k)$ 这一核心问题产生大的影响。

### 14　Waring 问题的变体：素数（Variants of Waring's Problem: Primes）

大量工作投入到了经典 Waring 问题的各种推广之中，讨论其中较为主流的一些变体看来是合适的。

我们从 Waring–Goldbach 问题（Waring-Goldbach problem）开始，在其中人们寻求把整数表示为素数的 $k$ 次幂之和。为了描述相关的局部条件，设 $k$ 为自然数，$p$ 为素数。记 $\theta=\theta(k,p)$ 为满足 $p^\theta\mid k$ 且 $p^{\theta+1}\nmid k$ 的整数，然后定义 $\gamma=\gamma(k,p)$ 为

$$\gamma(k,p)=\begin{cases}\theta+2,&\text{当 }p=2\text{ 且 }\theta>0,\\ \theta+1,&\text{其他情形}.\end{cases}$$

最后，置

$$K(k)=\prod_{(p-1)\mid k}p^{\gamma}.$$

记 $H(k)$ 为最小的整数 $s$，使得每个模 $K(k)$ 同余于 $s$ 的充分大正整数都可以写成 $s$ 个素数的 $k$ 次幂之和。注意当 $(p-1)\mid k$ 时，有 $p^\theta(p-1)\mid k$，从而只要 $(p,a)=1$ 就有 $a^k\equiv 1\pmod{p^\gamma}$。这就解释了我们关于 $H(k)$ 的看似别扭的定义：因为只要 $n$ 是 $s$ 个大于 $k+1$ 的素数的 $k$ 次幂之和，就必然有 $n\equiv s\pmod{K(k)}$。自然，来自满足 $(p-1)\nmid k$ 的素数 $p$ 的同余条件还可能带来更多的限制。

追随 Vinogradov [145][146] 的开创性研究（另见 Vinogradov [147]），Hua 在其影响深远的著作中全面考察了涉及素数的加性问题（见 Hua [79]，另见 Hua [78]）。于是已知：对每个自然数 $k$，有

$$H(k)\le 2^k+1,$$

而当 $k$ 很大时有

$$H(k)\le 4k\big(\log k+\tfrac12\log\log k+O(1)\big).$$

在 Waring–Goldbach 问题的常规攻关方案中，人们以类似于上文概述的方式应用 Hardy–Littlewood 方法，但在解释方程 (11.1) 的类比在素数上的解的个数时，通过舍弃素性条件来获得上界。当采用足够多的变量、以便用这种办法省下一个因子 $n$ 时，额外的素数性考量所要求的额外 $\log n$ 幂次只需再增加一个变量即可省出。尽管这一策略显然排除了使用光滑数的可能，但由 Davenport 完善、并经 Vaughan [121] 与 Thanigasalam [109]–[113] 改进的递减区间技术在建立 $k$ 较小时 $H(k)$ 的最佳可用上界方面起着突出作用。我们还应当提到，最近的进展依赖于素变量指数和及相关和的良好 Weyl 型估计，这些估计可利用 Vaughan 恒等式（见 Vaughan [117]）连同配备切换原理的线性筛（见 Kawada and Wooley [83]）得到。于是，对 $4\le k\le 10$，$H(k)$ 的已知最佳上界如下：

- Kawada and Wooley [83]：$H(4)\le 14$，$H(5)\le 21$；
- Thanigasalam [111]：$H(6)\le 33$，$H(7)\le 47$，$H(8)\le 63$，$H(9)\le 83$，$H(10)\le 107$。

尽管针对指数 1、2 与 3 的 Waring–Goldbach 问题付出了大量努力，进一步的进展仍难以取得。然而，如果人们愿意接受殆素数（almost-primes）代替素数，改进是可行的（特别见 Chen [25]、Brüdern [13][14] 以及 Brüdern and Fouvry [15]）。当用其他序列代替素数时，会遇到与 Waring–Goldbach 问题相关联的那些困难。关于带光滑变量的 Waring 问题，见 Harcos [57] 与 Brüdern and Wooley [18]。另外，关于和式为多项式的 Waring 问题的工作，见 Nechaev [97]（Wooley [160] 与 Ford [55] 采用光滑数得到了受限的改进）。

### 15　Waring 问题的变体：混合幂（Variants of Waring's Problem: Sums of Mixed Powers）

设 $k_1,k_2,\ldots,k_s$ 是自然数，且 $2\le k_1\le k_2\le\cdots\le k_t$。【译注：原文此处先写 $k_1,\ldots,k_s$，而后面不等式链写作 $k_t$，两处下标不一致，疑为原文笔误；译文照原文保留。】那么一个乐观的计数论证提示：只要方程

$$x_1^{k_1}+x_2^{k_2}+\cdots+x_s^{k_s}=n\qquad(15.1)$$

对每个素数 $p$ 都有 $p$ 进解，并且

$$k_1^{-1}+k_2^{-1}+\cdots+k_s^{-1}>1,\qquad(15.2)$$

那么只要 $n$ 相对于 $\mathbf{k}$ 充分大，它就应该能表示为正整数的混合幂之和，即形如 (15.1)。当 $s=3$ 时，这样的断言在某些情形下可能不成立（见 Jagy and Kaplansky [80]，或 Vaughan [128] 第 8 章习题 5）；但对 Hardy–Littlewood 方法的启发式应用至少提示，条件 (15.2) 应当保证预期的同余类中的几乎所有整数都能这样表示。此外，若改为以条件

$$k_1^{-1}+k_2^{-1}+\cdots+k_s^{-1}>2\qquad(15.3)$$

为前提，则对圆法的形式化应用提示，预期的同余类中的所有整数都应能表示为 (15.1) 的形式。同时，一个简单的计数论证表明，在条件 (15.2) 不成立的情形下，任意大的整数都不能表示为所求的形式。

自 Hardy–Littlewood 方法的早期起，对混合幂的这类 Waring 问题类比的研究就促进了技术的进步，而这些技术甚至在经典 Waring 问题中也有用处。其中被加项限制为平方、立方或四乘方的加性问题，或许比涉及更高次幂的问题更受关注；在这方面，目前的情形令人相当满意。下面我们概述这类较简单问题方面目前的知识状况。在表 5 与表 6 中，我们列出若干幂的组合，其和分别表示（在预期的同余条件下）几乎所有整数与所有整数。这些表格大致按以下方式排列：从以较小指数为主的情形开始，到以较大指数为主的情形结束，因此并非按结果的年代顺序排列。

我们未能查到"一个平方、两个四乘方与一个 $k$ 次幂"这一结论在文献中的出处；相关想法请读者参见 Vaughan [128] 的 §2.8 习题 6（另见 Roth [101]）。

【译注：原文中两表跨页排印，且"我们未能查到……"一句被表 5、表 6 分隔；译文将整句置于表前，表内条目及其顺序不变。】

表 5. 几乎所有整数的表示

| 文献 | 幂的组合 |
|---|---|
| Davenport & Heilbronn [36] | 两个平方，一个 $k$ 次幂 |
| Davenport & Heilbronn [37] | 一个平方，两个立方 |
| Roth [101] | 一个平方，一个立方，一个四乘方 |
| Vaughan [116] | 一个平方，一个立方，一个五次幂 |
| 民间说法（?） | 一个平方，两个四乘方，一个 $k$ 次幂 |
| Hooley [70] | 一个平方，一个立方，一个六次幂，一个 $k$ 次幂 |
| Davenport [29] | 四个立方 |
| Brüdern [9][8] | 三个立方，一个四乘方 |
| Brüdern [8], Lu [89] | 三个立方，一个五次幂 |
| Brüdern & Wooley [19] | 三个立方，一个六次幂 |
| Kawada & Wooley [82] | 一个立方，四个四乘方 |
| Vaughan [124] | 六个四乘方 |
| Kawada & Wooley [82] | 五个四乘方，一个 $k$ 次幂（$k$ 为奇数） |

表 6. 所有整数的表示

| 文献 | 幂的组合 |
|---|---|
| Gauss [56] | 三个平方 |
| Hooley [71] | 两个平方，三个立方 |
| Hooley [70] | 两个平方，各种幂 |
| Vaughan [123] | 一个平方，五个立方 |
| Brüdern & Wooley [16] | 一个平方，四个立方，一个四乘方 |
| Ford [54] | 一个平方，一个立方，一个四乘方，……，一个十五次幂 |
| Linnik [87][88] | 七个立方 |
| Brüdern [9] | 六个立方，两个四乘方 |
| Brüdern [9] | 五个立方，三个四乘方 |
| Kawada & Wooley [82] | 三个立方，六个四乘方 |
| Brüdern & Wooley [17] | 两个立方，七个四乘方 |
| Kawada & Wooley [82] | 一个立方，九个四乘方 |
| Vaughan [124] | 十二个四乘方 |
| Kawada & Wooley [82] | 十个四乘方，一个 $k$ 次幂（$k$ 为奇数） |

我们指出，所有令人感兴趣的三元问题都已解决，因为对于表 5 未涵盖的非平凡三元组 $(k_1,k_2,k_3)$，都有 $k_1^{-1}+k_2^{-1}+k_3^{-1}\le 1$。此外，精力充沛的读者也许会有兴趣处理一个目前仅以极微小差距而未能解决的问题，即证明几乎所有整数都可以表示为两个立方与两个四乘方（底数均为正整数）之和。

注意，尽管三平方定理通常归功于 Legendre，但他的"证明"依赖于一个当时未经证实的假设，该假设后来才由 Dirichlet 确立；第一个完整证明归功于 Gauss。最后我们指出，在涉及两个平方和的问题中，可以运用比圆法更有效的方法（特别见 Hooley [70][71] 与 Brüdern [7]）。

### 16　Waring 问题的变体：$\mathbb{Z}$ 之外（Variants of Waring's Problem: Beyond $\mathbb{Z}$）

考虑到在有理整数上研究 Waring 问题所耗费的大量精力，把这一工作推广到代数数域看来是自然的。这里人们立刻会遇到一个困难：在这一更宽广的语境中，Waring 问题究竟应当意味着什么？例如，数域 $K$ 中的一个代数整数可能并不是该域中任意有限多个代数整数的 $k$ 次幂之和（试看 $\alpha\in\mathbb{Z}[i]$ 时 $\alpha^2$ 的虚部的奇偶性）。有鉴于此，当 $K$ 是数域、$\mathfrak{O}_K$ 是其整数环时，我们定义 $J_k$ 为由 $K$ 中整数的 $k$ 次幂在 $\mathfrak{O}_K$ 中生成的子环。我们还必须为经典 Waring 问题中 $k$ 次幂固有的正性提供一个类比。于是我们定义 $G_K(k)$ 为最小的正整数 $s$，使得存在某个正数 $c=c(k,K)$，对所有范数充分大的全正代数整数 $\nu\in J_k$，方程

$$\nu=\lambda_1^k+\lambda_2^k+\cdots+\lambda_s^k\qquad(16.1)$$

总能用 $K$ 中的全非负整数 $\lambda_j$ 求解，且 $N(\lambda_j)\le cN(\nu)^{1/k}$（$1\le j\le s$）。

继 Meissner [93] 与 Mordell [95] 对一类受限数域的早期工作之后，Siegel [102][103] 首先对平方和得到相当一般的结论，并由此通过 Hilbert [69] 的方法对 $k$ 次幂得到结论。Siegel 后来为 Hardy–Littlewood 方法发展出适用于数域的真正推广；在这里，把积分区间划分为优弧与劣弧是困难的一个特殊来源。用这种方式，Siegel [104][105] 得到上界

$$G_K(k)\le dk(2^{k-1}+d)+1,$$

其中 $d$ 表示域 $K$ 的次数。如果把方程 (16.1) 按 $\mathfrak{O}_K$ 的一组整基分解为分量，那么就会得到 $d$ 个关于 $ds$ 个变量的 $k$ 次方程；于是人们可以乐观地期望，圆法的解析部分能在 $K$ 与 $\mathbb{Q}$ 中以大致相同的变量个数适用。也许正是受这类考虑的推动，Siegel 提出了关于与 $d$ 无关的 $G_K(k)$ 的合理上界的问题。这个问题最终通过 Birch [4] 与 Ramanujam [98] 的工作得到处理，他们给出了上界

$$G_K(k)\le\max\{8k^5,2^k+1\}.\qquad(16.2)$$

显然，一致上界 (16.2) 与上文所引 Wooley [155] 的界 $G(k)\le(1+o(1))k\log k$、以及 Vinogradov 那些仅稍弱的前驱结果相距甚远。因此，一个重要的问题是：把上界 (16.2) 降低到与目前 $G(k)$ 可用的界同一量级，或至少降低为关于 $k$ 的多项式界。

在未能做到这一点的情况下，人们转而致力于寻求量级为 $k\log k$ 的界，但只对域 $K$ 的次数 $d$ 有适度的依赖。朝着这一目标的进展与经典 Waring 问题中的发展相呼应。于是，在 Körner [84] 与 Eda [50] 把 Vinogradov 的工作推广到数域情形的基础上，Davidson [39] 近来应用了使用光滑数与重复有效差分的方法，建立了界

$$G_K(k)\le(3+o(1))k\log k+c_dk,$$

其中

$$c_d=4d+3\log\bigl(\tfrac12(d^2+1)\bigr)+7,$$

而 $o(1)$ 项与 $d$ 无关（显然，这里的 $3+o(1)$ 只需适度努力即可换成 $2+o(1)$）。此外，当 $K$ 的类数为 1 时，Davidson [40][42] 得到了界

$$G_K(k)\le k(\log k+\log\log k+c_d),$$

其中 $c_d$ 约为 $4d$。最后，Davidson [41] 改进了 Tatuzawa [106] 的早期工作，建立了如下惊人简单的结论：对每个数域 $K$，都有

$$G_K(k)\le 2d(\widehat{G}(k)+2k),$$

其中 $\widehat{G}(k)$ 表示满足下述性质的最小整数 $s$：可表示为 $s$ 个自然数的 $k$ 次幂之和的有理整数集合具有正密度（当然，特别地有 $\widehat{G}(k)\le G_1(k)$）。

比起数域上的 Waring 问题变体更为奇特的是在多项式环 $\mathbb{F}_q[t]$ 上工作的那些变体。这里人们必须再次对表示中所用多项式的规模施加限制（在这种情形下，多项式的次数提供了其规模的一种度量）。在多项式环的情形中，人们已经设计出 Hardy–Littlewood 方法的类比（例如见 Effinger and Hayes [51]）。然而不幸的是，当在 $\mathbb{F}_q[t]$ 上考虑 $k$ 次幂且 $k\ge\mathrm{char}(\mathbb{F}_q)$ 时，Weyl 差分法被证明是无效的；因为在这样的情形下，通过差分论证引入到 $k$ 次幂上的指数和的自变量中的因子 $k!$，在 $\mathbb{F}_q[t]$ 中等于零。因此，人们常常把注意力限制在 $k$ 小于特征的 $k$ 次幂上（但关于 $\mathbb{F}_{2^h}[t]$ 中 11 个立方和的结果，见 Car and Cherly [22]）。在这一限制下，Car [20][21] 已证明：每个次数充分大的多项式 $M$（$M\in\mathbb{F}_q[t]$）都可写成

$$M=M_1^k+\cdots+M_s^k,$$

其中 $M_i\in\mathbb{F}_q[t]$ 的次数小于 $1+(\deg(M))/k$（$1\le s\le k$），只要

$$s\ge\min\{2^k+1,\ 2k(k-1)\log 2+2k+3\}.$$

【译注：原文写作"$1\le s\le k$"，按上下文（对每个 $M_i$ 的次数给出限制）疑应为"$1\le i\le s$"；译文照原文保留。】

### 17　未解决的问题与猜想（Open Problems and Conjectures）

暂时回到 §12 的方法，有若干与均值

$$I_m=\int_0^1|F_j(\alpha)|^{2^m}d\alpha$$

相关的问题，它们引出一些有趣的问题。我们将把注意力集中在 $m=1$ 的情形，并且只说明：当 $m$ 增大时，可得到的结果变得不那么令人满意。

一个简单的组合论证表明，差分多项式 $\Psi_j=\Psi_j(z;\mathbf{h};\mathbf{m})$ 由下述公式显式给出：

$$\Psi_j=k!2^j h_1\cdots h_j\sum_{u\ge0}\sum_{v_1\ge0}\cdots\sum_{v_j\ge0}\frac{z^u(h_1m_1^k)^{2v_1}\cdots(h_jm_j^k)^{2v_j}}{u!(2v_1+1)!\cdots(2v_j+1)!},$$

其中求和受条件 $u+2v_1+\cdots+2v_j=k-j$ 的约束。于是有

$$\Psi_j=h_1\cdots h_j z^d\sum_{r=0}^{\frac12(k-j-d)}c_r(h_1m_1^k,\ldots,h_jm_j^k)z^{2r},$$

其中

$$d=\begin{cases}0,&\text{当 }k-j\text{ 为偶数},\\ 1,&\text{当 }k-j\text{ 为奇数},\end{cases}$$

并且对 $0\le r\le(k-j-d)/2$，系数 $c_r(\boldsymbol{\xi})$ 是具有正整数系数的多项式，它们关于 $\xi_1^2,\ldots,\xi_j^2$ 对称，且总次数为 $k-j-2r-d$。现在均值

$$I_1=\int_0^1|F_j(\alpha)|^2d\alpha$$

等于丢番图方程

$$\Psi_j(z;\mathbf{h};\mathbf{m})=\Psi_j(z';\mathbf{h}';\mathbf{m}')\qquad(17.1)$$

的解的个数，其中各变量的范围可从 §12 中 $F_j(\alpha)$ 的定义看出；人们也许希望解的总数接近于对角解的个数，也就是说

$$I_1\ll P^{1+\varepsilon}\widetilde{M}_j\widetilde{H}_j.$$

当 $k-j$ 为奇数（于是 $d=1$）时，$z^d$ 项的存在使得利用内在的乘法结构来处理方程 (17.1) 特别容易；事实上，只要 $j\le(k-d)/3$ 也成立，就能得到所需的界。$j=1$ 以及 $k-j=2$ 或 $4$ 的情形也是可处理的。然而，当 $k-j$ 为偶数且 $1<j\le k-6$ 时，情形就不那么容易了。顺便说一句，这一困难在 Davenport 的工作 [31] 中已经出现。为说明这一情形，我们无法直接处理的最简单特例对应于 $k=8$ 与 $j=2$，此时有

$$\begin{aligned}\Psi_j=h_1h_2\bigl(&224z^6+1120z^4(h_1^2m_1^{16}+h_2^2m_2^{16})\\ &+z^2(672h_1^4m_1^{32}+2240h_1^2h_2^2m_1^{16}m_2^{16}+672h_2^4m_2^{32})\\ &+32h_1^6m_1^{48}+224h_1^4h_2^2m_1^{32}m_2^{16}+224h_1^2h_2^4m_1^{16}m_2^{32}+32h_2^6m_2^{48}\bigr).\end{aligned}$$

这提示了各种一般的问题。

• 设 $f,g\in\mathbb{Z}[x]$。对 $f,g$ 是否存在简单的条件，使得满足 $f(x)=g(y)$ 的整点 $(x,y)\in[-P,P]^2$ 的个数 $N$ 满足

$$N\ll(P\mathcal{H}(f)\mathcal{H}(g))^{\varepsilon}\,?$$

这里 $\mathcal{H}(h)$ 表示 $h$ 的高度。Davenport、Lewis 与 Schinzel [38] 已经考察过这一问题的一个定性版本；并且若 $f(x)-g(y)$ 在 $\mathbb{C}$ 上不可约，则 Siegel 的一个著名定理表明，除非存在特殊形式的有理参数解，解的个数是有限的。

顺便说一句，鉴于上述情况，我们在处理 $I_m$ 时 Bombieri 与 Pila [6] 的界发挥作用，也许并不令人意外。

• 设 $\mathcal{A}\subset\mathbb{Z}^k\cap[-X,X]^k$。以 $R(n;\mathcal{A})$ 表示方程

$$a_1x+a_2x^2+\cdots+a_kx^k=n$$

的解的个数，其中 $x\in\mathbb{Z}\cap[-P,P]$ 且 $\mathbf{a}\in\mathcal{A}$。是否存在任何简单的条件，使得

$$\sum_n R(n;\mathcal{A})^2\ll\mathrm{card}(\mathcal{A})P(XP)^{\varepsilon}\,?$$

• 与 Waring 问题有关的一个著名猜想是假设 K（Hypothesis K，Hardy and Littlewood [62]）。令

$$R_{k,s}(n)=\mathrm{card}\{\mathbf{x}\in\mathbb{N}^s: x_1^k+\cdots+x_s^k=n\}.$$

那么假设 K 断言：对每个自然数 $k$，有

$$R_{k,k}(n)\ll n^{\varepsilon}.\qquad(17.2)$$

由此将推出

$$G(k)\le\max\{2k+1,\Gamma_0(k)\}\qquad(17.3)$$

以及

$$G_1(k)=\max\{k+1,\Gamma_0(k)\}.\qquad(17.4)$$

猜想 (17.2) 后来被 Mahler [90] 证明在 $k=3$ 时不成立；事实上，他的反例表明，无穷多次地有 $R_{3,3}(n)>9^{-1/3}n^{1/12}$。然而，当 $k\ge4$ 时该猜想仍未解决；而对于 (17.3) 与 (17.4)，只须知道

$$\sum_{n\le N}R_{k,k}(n)^2\ll N^{1+\varepsilon}.$$

Hooley [74] 在 $k=3$ 时、在某个 Hasse–Weil $L$-函数满足 Riemann 假设的前提下证明了这一点。据我们所知，目前还不知道任何这类简单猜想能推出 $G(k)=\max\{k+1,\Gamma_0(k)\}$。

• 当 $k\ge3$ 时，很可能有

$$\sum_{n\le N}R_{k,k}(n)^2\sim CN.$$

然而 Hooley [72] 已证明，至少当 $k=3$ 时，这里的常数 $C$ 大于仅由优弧所产生的值。这导致了一些有趣的推测。方程

$$x_1^k+\cdots+x_s^k=y_1^k+\cdots+y_s^k\le N,$$

的解（其中右侧的变量是左侧诸变量的一个排列）的个数渐近于 $C_1N^{s/k}$，其中 $C_1=C_1(k,s)$ 是某个正数；而当 $s<k$ 时，来自优弧的贡献较小。也许人们应当把这些解看成"平凡的"、"参数的"，或源于曲面几何的某种"退化"性质。无论如何，它们的贡献大多集中在劣弧上。这一现象很可能对 $s\ge k$ 也持续成立，并解释 Hooley 的发现。这导致这样一种哲学：优弧对应非平凡解，而劣弧对应平凡解。Vaughan 与 Wooley [133] 中有一个这种现象的例子。

• 回忆 §7 中 $f(\alpha)$、$S(q,a)$ 与 $v(\beta)$ 的定义。可以猜想：只要 $(a,q)=1$，就有

$$f(\alpha)-q^{-1}S(q,a)v(\alpha-a/q)\ll\bigl(q+P^k|q\alpha-a|\bigr)^{1/k}.\qquad(17.5)$$

或许指数必须减弱为 $1/k+\varepsilon$，但任何反例都会是有趣的。

由 (17.5) 将推出

$$\sum_{n\le N}R_{k,k}(n)^2\ll N.$$

此外，完全可以设想：(17.5) 与 Hardy–Littlewood–Kloosterman 方法的一个变体相结合，将能达到界 $G(k)\le\max\{\mathfrak{G}(k),\Gamma_0(k)\}$，其中 $\mathfrak{G}(k)<2k+1$。

• 不等式 (17.5) 是关于指数和

$$f(\boldsymbol{\alpha})=\sum_{x\le P}e(\alpha_1x+\cdots+\alpha_kx^k)$$

所能做出的猜想的一个特例，而这些猜想在解析数论中会有许多推论。例如人们可以问，是否成立形如

$$f(\boldsymbol{\alpha})-q^{-1}S(q,\mathbf{a})v(\boldsymbol{\alpha}-\mathbf{a}/q)\ll\sum_{j=2}^{k}\left(\frac{q+P^j|\alpha_jq-a_j|}{(q,a_j)}\right)^{1/j}\qquad(17.6)$$

的不等式。这里

$$S(q,\mathbf{a})=\sum_{r=1}^{q}e\bigl((a_1r+\cdots+a_kr^k)/q\bigr),$$

$$v(\boldsymbol{\beta})=\int_0^P e(\beta_1\gamma+\cdots+\beta_k\gamma^k)d\gamma,$$

且 $a_1=c(q,a_2,\ldots,a_k)$，其中 $c=c(q,\mathbf{a})$ 是满足

$$-\frac12<c-\alpha_1q/(q,a_2,\ldots,a_k)\le\frac12$$

的唯一整数。

已知不等式 (17.6) 对 $k=2$ 成立（Vaughan，未发表），但右端须略微减弱为

$$\left(\frac{q}{(q,a_2)}\right)^{1/2}\left(\log\frac{2q}{(q,a_2)}+P\left|\alpha_2-\frac{a_2}{q_2}\right|^{1/2}\right).$$

【译注：此处分母原文作 $q_2$（$q$ 带下标 2），照录；按上下文（对照 (17.6)）疑为排印问题，原文未另作说明。】

• 看待 Hardy–Littlewood 方法的一种方式是：我们先对某个由加性特征定义的适当生成函数，考虑其在 $[0,1)$ 上关于 Lebesgue 测度的 Fourier 变换，然后用一列离散测度之积去逼近它。由于在变量相对较少时，部分问题在于几何会真正介入，人们可以问：我们是否对手头的问题使用了最好的测度？在这种情形下，与底层几何关系更密切的东西也许更有用。

最后，可以清楚地看到：尽管我们在 20 世纪已经走了很长的路，但仍有大量工作要做！

