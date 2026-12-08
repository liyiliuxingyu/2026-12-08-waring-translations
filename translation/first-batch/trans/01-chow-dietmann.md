# 文献一：Waring 问题的一个线性上界

## 题录

- 原文标题：A Linear Bound in Waring's Problem
- 作者：Sam Chow、Rainer Dietmann
- 出处与版本：arXiv:2611.29821v2 [math.NT]，共 19 页；v1 首次提交于 2026 年 11 月 22 日，v2 修订于 2026 年 12 月 5 日（arXiv 备注：Expanded introduction and given modest explicit constant）。
- 分类/关键词：2020 Mathematics Subject Classification：11P05（主）；11P55（次）。关键词：Waring's problem（Waring 问题）、circle method（圆法）、diophantine equations（丢番图方程）。
- 原文语言：英文

## 摘要（全译）

Waring 问题（华林问题）（1770）讨论的是这样的最小 $s$：任何充分大的正整数都是至多 $s$ 个完全 $k$ 次幂（perfect $k$-th powers）之和。我们证明其阶（数量级，order of magnitude）为 $k$。

## 正文翻译

### 1. Introduction（引言）

Waring 问题 [26]、[21, §1.1] 可追溯到 1770 年。在现代表述中，它讨论的是 $G(k)$，即便得任意充分大的正整数都是至多 $s$ 个完全 $k$ 次幂之和的最小 $s$。一个简单的计数论证表明，

$$G(k)\ge k+1$$

对所有 $k\ge2$ 成立，参见例如 [12, §21.6]。当 $k\ge4$ 且为 2 的幂时，局部考虑可推出更强的下界 $G(k)\ge4k$，参见 [22, §8]。

Hilbert [14] 最先证明了对所有 $k$，$G(k)$ 的有限性。Hardy 与 Littlewood [10] 的开创性工作给出了形如 $G(k)\ll k2^k$ 的上界。早在 1934 年，Vinogradov [23] 就把阶降到 $G(k)\ll k\log k$。对大的 $k$，迄今所获得的最佳上界来自 Brüdern 与 Wooley [3, Theorem 1.1]，他们证明了

$$G(k)\le\lceil k(\log k+4.20032)\rceil \tag{1.1}$$

对所有 $k\in\mathbb{N}$ 成立。该结果使用了 Hardy 与 Littlewood 的圆法（circle method）[21]，建立在 Davenport [7, 8]、[22, §11] 的工作，以及 Vaughan [20] 与 Wooley [28] 后续涉及光滑数（smooth numbers）的工作之上。

我们确定了 $G(k)$ 的阶为 $k$。

**定理 1.1（Theorem 1.1）.** 我们有

$$G(k)\le1922k+1$$

对所有 $k\in\mathbb{N}$ 成立。

**注 1.2（Remark 1.2）.** 我们最初把本稿件发布到 arXiv 时给出的是非显式（inexplicit）的界 $G(k)\ll k$。为便于阅读，我们在这里没有追求尽可能最佳的常数因子。目前的显式界反映了我们在没有实质改动论证、也没有使论证变得更复杂的情况下所能得到的结果。此后，arXiv 与 Hexagon 上已出现若干关于该常数的投稿。

我们注意到，Sawin [19] 在假定 $\mathbb{F}_q$ 的基数与特征满足某些下界的条件下，对 $\mathbb{F}_q[T]$ 上的类似问题得到了线性界。那里的变量个数最近由 Hase-Liu [13] 改进，他在类似假设下得到了 $2k+1$ 的界。

**证明概要（Proof outline）.** 我们使用圆法，并由正交性注意到，$N$ 表为 $s$ 个正 $k$ 次幂之和的表示数（number of representations）为

$$R_{s,k}(N)=\int_{\mathbb{T}}\left(\sum_{n\le P}e(\alpha n^k)\right)^s e(-N\alpha)\,\mathrm{d}\alpha,$$

其中 $P=N^{1/k}$，$\mathbb{T}$ 是环面 $\mathbb{R}/\mathbb{Z}$。我们将证明更强的结论

$$R_{s,k}(N)\gg_{s,k}P^{s-k},$$

它在 $k>10^8$ 且 $s\ge1922k+1$ 时成立。为处理 $k\le10^8$，我们只需引用 Brüdern 与 Wooley 的界 (1.1)。注意 $P^{s-k}$ 被预期为 $R_{s,k}(N)$ 的正确阶。

下面的中值估计（mean value estimate）是关键。

**定理 1.3（Theorem 1.3）.** 对所有整数 $k>10^8$，存在常数 $d_k>0$ 与集合 $\mathcal{A}_k(P)\subseteq[1,P]\cap\mathbb{Z}$，使得

$$\#\mathcal{A}_k(P)\sim d_kP\quad(P\to\infty),\qquad\int_{\mathbb{T}}\left|\sum_{n\in\mathcal{A}_k(P)}e(\alpha n^k)\right|^{r}\mathrm{d}\alpha\ll_kP^{r-k+4/k^2},$$

其中 $r=1920k+1$。

此后，额外的光滑变量在劣弧（minor arcs）上再多带来超过 $P^{4/k^2}$ 的节省。随后优弧（major arcs）给出主要贡献，从而完成证明。

为建立定理 1.3，我们使用“因子与纤维”（factors and fibres）。前者是递减区间法（diminishing ranges）论证的 $p$ 进类比，正如 Davenport [8] 所倡导的那样。从一个长度为 $X$ 的 Weyl 和（Weyl sum）的相位 $\alpha n^k$ 中提出某个 $m^k$ 后，长度从 $X$ 缩短为 $X/m$。这里 $m$ 是取自互不相交区间的素数之积，而 $n/m$ 是光滑余因子。这是对变量的一种刻意限制，在估计中值时极为有利。

后者指的是环面 $\mathbb{T}$ 上乘以 $m^k$ 的映射的纤维（fibres）。假定 $m$ 与 $W$ 不太大。主命题（main proposition）则断言：对任意 $\beta\in\mathbb{T}$，至多有 $O_k(W^2)$ 个 $\alpha\in\mathbb{T}$ 满足

$$m^k\alpha=\beta$$

且 Weyl 和的大小至少为 $X/W$。其证明使用纤维上相位向量 $e(n^k\alpha)$ 的 Gram 矩阵（Gram matrix），我们借助同余式来控制矩阵的元素。

主命题使得可以在大值谱（large spectrum）上实施一个迭代过程。它与 Vaughan [20] 的迭代过程平行，但取测度论的观点。另一个区别是，我们的过程是自适应的。重要的是，要仔细选取每一步取走多少个素数。其中的权衡在于 Weyl 和的有效缩短与纤维上坏点个数之界之间。

**两点创新（Two novelties）.** 我们认为命题 3.2 是主要的创新点。如前所述，它利用 Hilbert 空间结构来界定满足 $m^k\alpha=\beta$ 且 Weyl 和的大小至少为 $X/W$ 的 $\alpha\in\mathbb{T}$ 的个数。我们从 Trevor Wooley 处得知，这与 Halász 与 Montgomery [18, 第 1 章与第 8 章] 的方法有相似之处。在他们的方法中，大筛法（large sieve）被用来界定使 Dirichlet 多项式 $\sum_{n\le N}a_nn^{-it}$ 变大的、彼此分离的 $t\in[T,2T]$ 的个数。另外，我们从 [6] 得知，Vinogradov [23] 为得到 $G(k)\ll k\log k$ 曾使用类似的 Hilbert 空间技巧，尽管其中并不涉及频率空间。

执行这一方案需要对 Gram 矩阵的算子范数给出界。环面上乘以 $m^k$ 的映射的纤维上，各点之间的差经约分后带有有效的分母 $q$，我们据此分解该矩阵。对小的 $q$，我们使用同余式与循环矩阵（circulant matrices）来界定特征值，从而界定算子范数。对大的 $q$，我们使用前述 Weyl 型估计 [2, Theorem 5] 来界定各行的 $L^1$ 范数，从而界定算子范数。

GPT-6.2 Astra 起初认为，主要创新在于自适应地选择提出多少个素数。这一点在命题 5.1 的证明中选取 $T$ 时可以看到。如前所述，递减区间法与纤维上坏点个数之界之间存在微妙的权衡。该选择之所以是自适应的，是因为它依赖于在转而处理 $S$ 之前已经选定的那些素数，即 (2.3) 的语境。AI 此后修正了它的看法，同意命题 3.2 确实是主要的创新。

**更多历史讨论（Further historical discussion）.** 让我们简要阐述定理 1.1 的证明中所用某些现有工具的发展。

在 Hardy–Littlewood 圆法中，环面 $\mathbb{T}$ 被划分成优弧与劣弧。优弧是 Farey 分数附近的短区间，最终给出主要贡献 $\asymp P^{s-k}$。为说明劣弧的贡献为 $o(P^{s-k})$，我们把中值估计与劣弧上 Weyl 和的逐点节省结合起来。在最基本的形式中，这是通过一个称为 Weyl 差分（Weyl differencing）的过程提供的。Weyl [27] 由此能够对次数作归纳，建立界

$$\sum_{n\le P}e(\alpha n^k)\ll_{k,\varepsilon}P^{1+\varepsilon}\left(q^{-1}+P^{-1}+qP^{-k}\right)^{2^{1-k}},\tag{1.2}$$

对任意 $k\in\mathbb{N}$ 与 $\varepsilon>0$ 成立，其中假定 $|\alpha-a/q|\le q^{-2}$ 且 $(a,q)=1$。

为扩展 Riemann zeta 函数的无零点区域（zero-free region），Vinogradov [25] 与 Korobov [16] 研究了所谓的 Vinogradov 中值

$$J_{t,k}(P)=\int_{\mathbb{T}^k}\left|\sum_{n\le P}e(\alpha_1n+\cdots+\alpha_kn^k)\right|^{2t}\mathrm{d}\boldsymbol{\alpha},$$

尽管 Vinogradov 更早就引入了它 [24]。在一项重大突破中，$J_{t,k}(P)$ 的一个本质上精确的上界由 Bourgain–Demeter–Guth [1] 与 Wooley [29, 30] 确定。这对 Waring 问题有直接的推论，特别是对 $R_{s,k}(N)$ 的渐近公式（asymptotic formula）。此外，它还导出了 Bourgain [2] 提供的一个 Weyl 型不等式；该不等式对大的 $k$ 更强，其中把 (1.2) 中的 $2^{1-k}$ 换成 $\frac{1}{k(k-1)}$。

Hardy 与 Littlewood 在 [11] 中引入了递减区间法。由正交性，偶数阶的中值计数的是丢番图方程（diophantine equations）的解；例如，若 $t\in\mathbb{N}$，则

$$\int_{\mathbb{T}}\left|\sum_{n\le P}e(\alpha n^k)\right|^{2t}\mathrm{d}\alpha$$

计数满足

$$x_1^k+\cdots+x_t^k=y_1^k+\cdots+y_t^k$$

的整数组 $(x_1,\ldots,x_t,y_1,\ldots,y_t)\in[1,P]^{2t}$。

基本想法是：若各对 $(x_j,y_j)$ 落在快速递减的区间中，则仅有的解是对角解（diagonal solutions），即作为多重集（multi-sets）满足

$$\{\{x_1,\ldots,x_t\}\}=\{\{y_1,\ldots,y_t\}\}$$

的那些解。对递减更慢的区间，差分过程仍然能获得节省，参见例如 [17]。无论如何，这些区间所施加的强限制是有代价的。

如前所述，Davenport [8] 发展了递减区间技巧的 $p$ 进类比，这对我们的证明至关重要；这一类比的一个简单情形见 [17]。Vaughan [20] 把 Davenport 的方法纳入一个新的迭代方法。Wooley 随后不久在 [28] 中改进了该论证，把 $G(k)$ 的界从大约 $2k\log k$ 降到大约 $k\log k$。

我们版本的 Davenport 论证直接在 Fourier 空间中运作。我们从相位 $\alpha n^k$ 中提出 $m^k$。余因子 $n/m$ 是光滑的，也就是说它没有大的素因子。光滑 Weyl 和曾在 Vaughan [20]、Wooley [28] 与 Brüdern–Wooley [3] 的工作中占据显著位置。为完成定理 1.1 的证明，我们采用 Brüdern 与 Wooley 最近的分析 [4, 5]。

**记号（Notation）.** 字母 $p$ 专用于素数。对 $x\in\mathbb{R}$，我们记 $e(x)=e^{2\pi ix}$。

我们采用 Bachmann–Landau 与 Vinogradov 渐近记号，现描述如下。若 $f$ 与 $g$ 是复值函数，则当存在常数 $C>0$ 使得 $|f|\le C|g|$ 逐点成立时，我们记 $f\ll g$ 或 $f=O(g)$。若 $g\ll f\ll g$，我们记 $f\asymp g$。若在某个指定的极限下 $f/g\to0$，我们记 $f=o(g)$；若 $f=g(1+o(1))$，我们记 $f\sim g$。我们用下标表示隐含常数（implied constant）$C$ 允许依赖于某些变量。

**AI 声明（AI statement）.** 本工作由 GPT-6.2 Astra 完成，由作者重写，并由 GPT-6.2 Astra 校对。

**致谢（Acknowledgements）.** 我们感谢 Jörg Brüdern 与 Trevor Wooley 教我们 Waring 问题与圆法。我们也感谢 Trevor Wooley 的有益评论。

**资助（Funding）.** SC 由 OpenAI 提供的一项使用资助（grant of use）支持，属于“ChatGPT for Academic Researchers”计划的一部分。

**权利（Rights）.** 为开放获取之目的，作者已对本提交所产生的任何作者接受稿（Author Accepted Manuscript）版本采用 Creative Commons 署名（CC-BY）许可协议。

## 引文原文摘录（供核对）

- 摘要：“Waring's problem (1770) concerns the least s such that any sufficiently large positive integer is a sum of at most s many perfect kth powers. We show that this has order of magnitude k.”
- 定理 1.1：“We have G(k) ⩽ 1922k + 1 for all k ∈ N.”
- 定理 1.3：“For all integers k > 10^8, there exist a constant d_k > 0 and a set A_k(P) ⊆ [1, P] ∩ Z such that #A_k(P) ∼ d_k P (P → ∞), ∫_T |Σ_{n∈A_k(P)} e(αn^k)|^r dα ≪_k P^{r−k+4/k²}, where r = 1920k + 1.”
- 式 (1.2)：“Σ_{n≤P} e(αn^k) ≪_{k,ε} P^{1+ε}(q^{−1} + P^{−1} + qP^{−k})^{2^{1−k}}, for any k ∈ N and ε > 0, assuming that |α − a/q| ⩽ q^{−2} and (a, q) = 1.”
- AI 声明：“The work was carried out by GPT-6.2 Astra, rewritten by the authors, and proof-read by GPT-6.2 Astra.”

## 译注与存疑

1. **底本与公式核对**：源 PDF 的文本层（chow-dietmann.txt）在若干处把上标错排成独立行，正文若直接照抄 .txt 会失真。最要紧的两处是：定理 1.3 右端在 .txt 中呈现为 $P\;r-k+4/k$（斜体字母与上标被拆行，"/k" 的指数 "2" 漂到上一行），按 PDF 第 2 页图像核对，原文为 $P^{r-k+4/k^2}$；式 (1.2) 的指数在 .txt 中也错位成两行（"2" 与 "1−k"），按 PDF 第 3 页图像核对，原文为 $\left(q^{-1}+P^{-1}+qP^{-k}\right)^{2^{1-k}}$（即指数 $2^{1-k}=1/2^{k-1}$，与 Weyl 差分逐次归纳所得的标准指数形式相符）。译文以 PDF 图像为准，未照抄 .txt 的错排。
2. **术语说明**：“order of magnitude” 按统一术语表译「阶（数量级）」；“large spectrum” 在圆法文献中似无统一中译，此处暂译「大值谱」并附英文（他处若有约定译法，以统一约定为准）；“factors and fibres” 译「因子与纤维」；“diminishing ranges” 按表译「递减区间法」；“espoused” 译「倡导」；“inexplicit bound” 译「非显式的界」；“grant of use” 译「使用资助」并保留英文；“circulant matrices” 译「循环矩阵」；“multi-sets” 译「多重集」；“Weyl differencing” 译「Weyl 差分」。
3. **AI 声明情况**：原文 AI statement 仅一句，译文逐句对应、语序不变（"carried out by GPT-6.2 Astra / rewritten by the authors / proof-read by GPT-6.2 Astra" → 「由 GPT-6.2 Astra 完成，由作者重写，并由 GPT-6.2 Astra 校对」）。此外，§1 中 "Two novelties" 段后段有两处提到 GPT-6.2 Astra 的最初判断与后来的自我修正，Funding 段提到 OpenAI 的 "ChatGPT for Academic Researchers" 资助，均按原文逐字照译，未加评论、未弱化。
4. **存疑与说明**：
   - 注 1.2 称 "There have since been several posts to arXiv and Hexagon about the constant"，原文未给出编号或作者，无法核实具体所指，译文未补。
   - 同一字母 $T$ 在 §1 中有两种用法：环面写作 $\mathbb{T}$（黑体），而 "when $T$ is chosen" 中的 $T$ 是 §2、§5 选取的参数（斜体）；译文以 $\mathbb{T}$ / $T$ 严格区分。
   - 原文定理 1.3 的集合用花体字母，写作 $\mathcal{A}_k(P)$；.txt 文本层丢失字体信息，已据 PDF 图像改回。
   - 定理 1.1 的界 $G(k)\le1922k+1$、定理 1.3 的 $d_k$ 与 $r=1920k+1$、式 (1.1) 的 $4.20032$，以及 $10^8$、$P^{4/k^2}$、$P^{s-k}$ 等数值与符号均已逐字回查。
   - §1 提及命题 3.2、命题 5.1 与 (2.3)，这些内容不在本译范围，无法核对其具体陈述；编号照录原文。
   - 本文件只译到 §2 Setup 之前（止于 §1 末尾 Notation 段及其后的 AI 声明、致谢、资助、权利各段），§2 及以后不属于本文件。
   - 题录中的 v1/v2 日期与 arXiv 备注（Expanded introduction and given modest explicit constant）取自本地 arXiv 摘要页快照 a1.html；PDF 页面上只印有 arXiv:2611.29821v2 [math.NT] 5 Dec 2026，未列首次提交日期。
