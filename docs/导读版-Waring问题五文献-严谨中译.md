# Waring 问题五文献：严谨中译（附照片说明、背景与时间线）

> 译自照片「資料來源」所列五份文献（其中四份是 2026 年 11 月底—12 月初的新稿，一份是 2002 年综述）；中文（中国大陆）。下载与核对时间：2026-12-08。

**目录**

- 〇、照片内容与任务
- 一、背景：Waring 问题中的 g(k) 与 G(k)
- 二、五篇文献是什么、什么关系
- 三、关键数字速查（含版本）
- 四、AI 参与与「數學家比以前更忙」
- 五、翻译原则与范围说明
- 文献一：Chow & Dietmann，*A linear bound in Waring's problem*
- 文献二：Wooley，*Explicit linear bounds in Waring's problem*
- 文献三：Davidson，*Linear bounds and restricted moments in Waring's problem*
- 文献四：Davidson，*An improved asymptotic coefficient for Waring's problem*
- 文献五：Vaughan & Wooley，*Waring's Problem: A Survey*（2002）
- 附录 A–D：术语表、版本差异、题录汇总、照片转写

## 〇、照片内容与任务

照片是一张手机截图，包含两部分：

**视频画面**：上方文字「最多準用幾個？」（最多允许用几个？）；中间公式

    n = □^k + □^k + … + □

其中「n」下方标注「正整數」；公式整体用大括号括起，下方是一个问号「?」；底部字幕「才能保證每個數都夠用」（才能保证每个数都够用）。

**评论区**（两条评论，均要求「翻譯成中文（中国）」）：
- @myth-543（已置顶，6 小时前）：「資料來源：」后列五条链接——
  1. https://arxiv.org/abs/2611.29821
  2. https://hexagonmath.org/2611.01301
  3. https://arxiv.org/abs/2611.38306
  4. https://hexagonmath.org/2612.00087
  5. https://www.math.purdue.edu/~twooley/publ/2002%20wps.pdf
- @zandrawaoo5777（3 小时前）：「數學家比以前更忙.」（数学家比以前更忙。）

**含义**：视频问的是 Waring 问题——把正整数 $n$ 写成若干个 $k$ 次幂之和，「最多准用几个」才能保证每个数都够用。评论列出的五条来源，正是这个问题在 2026 年 11 月下旬取得重大突破后一周内的文献：先是 Chow–Dietmann 证明 $G(k)$ 的量级是 $k$（此前长期停留在 $k\log k$），随后几天内多篇论文把显式常数一再压低。

**本文件的处理**：五条链接均已访问、核实并下载原文（编号与照片列表一一对应）；按原文版本逐篇译出题录、摘要、引言与主要结果（技术正文的结构另作说明，未逐字全译）；并附背景、术语、时间线与译注。所有文献均标注版本与日期，因为这些论文在 2026 年 11 月底至 12 月初几乎每天更新。

## 一、背景：Waring 问题中的 $g(k)$ 与 $G(k)$

Waring 问题源自 1770 年 Waring 的《Meditationes Algebraicae》：每个自然数都是至多若干个 $k$ 次幂之和。以下是两个标准函数（文献五 §1–§3 有系统叙述）：

- **$g(k)$**：最小的 $s$，使**每个**自然数都是至多 $s$ 个 $k$ 次幂之和。Waring 认为 $g(3)=9$、$g(4)=19$；$g(k)$ 的公式（在标准条件下）为
  $$g(k)=2^k+\left[\left(\tfrac32\right)^k\right]-2,$$
  若条件 $2^k\{(\tfrac32)^k\}+[(\tfrac32)^k]\le 2^k$ 不成立，则
  $$g(k)=2^k+\left[\left(\tfrac32\right)^k\right]+\left[\left(\tfrac43\right)^k\right]-\theta,\quad \theta\in\{2,3\}.$$
- **$G(k)$**：最小的 $s$，使**每个充分大**的自然数都是至多 $s$ 个正整数 $k$ 次幂之和。已知 $G(2)=4$（Lagrange，1770）、$G(4)=16$（Davenport）；下界为 $G(k)\ge k+1$（$k\ge2$），且当 $k\ge4$ 是 $2$ 的幂时 $G(k)\ge 4k$。

难点全在 $G(k)$。Hilbert 1909 年证明 $G(k)$ 对每个 $k$ 存在（即 $g(k)$、$G(k)$ 有限）；Hardy–Littlewood 的圆法给出首个显式上界 $G(k)\le (k-2)2^{k-1}+5$；Vinogradov 1934 年把量级降到 $G(k)\ll k\log k$；此后九十余年，所有上界本质上都是 $k\log k$ 型（Wooley 1992 年：$G(k)\le k(\log k+\log\log k+2+O(\log\log k/\log k))$；Brüdern–Wooley 2023 年：$G(k)\le\lceil k(\log k+4.20032)\rceil$）。

**2026 年 11 月的转折**：Chow 与 Dietmann 证明 $G(k)\ll k$，即 $G(k)$ 的量级就是 $k$（文献一）。随后一周内，$G(k)\le Ck$ 中的常数 $C$ 被从「未给出」一路压到 $1922$、$6.873$、$6.313234\ldots$、$6.219627\ldots$、$6.216216301169$。这就是评论区「數學家比以前更忙」所指的现象（详见第四节）。

**回到视频里的问题**：视频问「最多準用幾個」。若要求对**每个**自然数都成立，答案由 $g(k)$ 的公式给出（如 $k=3$ 时 $g(3)=9$，$k=4$ 时 $g(4)=19$）；若只要求对**充分大**的数成立（$G(k)$），那么 2026 年 11 月之前最好只知道 $G(k)\ll k\log k$，现在已知 $G(k)$ 的量级是 $k$，且显式常数正在被压向 $4$（$G(k)\ge 4k$ 只在 $k$ 为 $2$ 的幂时成立；一般下界仅为 $k+1$，Wooley 等人的目标是 $G(k)\le 2k+1$，最终 $G(k)=k+1$）。评论列出的五篇文献讨论的正是后者。

## 二、五篇文献是什么、什么关系

| 编号 | 文献 | 角色 |
|---|---|---|
| 文献一 | Chow & Dietmann，*A linear bound in Waring's problem*（arXiv:2611.29821v2） | 源头突破：$G(k)\ll k$；修订版给出显式界 $G(k)\le 1922k+1$ |
| 文献二 | Wooley，*Explicit linear bounds in Waring's problem*（Hexagon:2611.01301v2） | 把 Chow–Dietmann 的方法整理成现代圆法可用的形式，给出显式 $C_0=6.313234\ldots$；附录进一步给出 $C_0^\star=6.219627\ldots$ |
| 文献三 | Davidson，*Linear bounds and restricted moments in Waring's problem*（arXiv:2611.38306v2） | 独立路线：PDF v2 给出 $\limsup G(k)/k\le 6.216216301169$、$G(k)<6.258k$（$k\ge10^{12}$）、$G(k)<6.873k$（对所有 $k$）；并给出中间幂次、几乎所有的数、平方根为无平方因子等结果 |
| 文献四 | Davidson，*An improved asymptotic coefficient for Waring's problem*（Hexagon:2612.00087v2） | 把渐近常数压到 $C\le6.216216301169$；$G(7)\le30$ |
| 文献五 | Vaughan & Wooley，*Waring's Problem: A Survey*（2002） | 背景综述：$g(k)$、$G(k)$ 的定义与历史，2002 年时的已知上界 |

编号顺序与照片「資料來源」列表一致（①文献一、②文献二、③文献三、④文献四、⑤文献五）。阅读顺序建议：文献五（背景）→ 文献一（突破）→ 文献二（显式化方法）→ 文献三（独立路线与更多结论）→ 文献四（常数竞赛的最新一步）。

## 三、关键数字速查（含版本）

| 日期（版本） | 文献 | 结果 |
|---|---|---|
| 2026-11-22（v1）；2026-12-05（v2） | Chow–Dietmann，arXiv:2611.29821 | $G(k)\ll k$；v2 显式 $G(k)\le 1922k+1$（对所有 $k\in\mathbb N$） |
| 2026-11-27（v1）；2026-12-04（v2） | Davidson，arXiv:2611.38306 | PDF v2：$\limsup_{k\to\infty}G(k)/k\le 6.216216301169$；$G(k)<6.258k$（$k\ge10^{12}$）；$G(k)<6.873k$（对所有 $k\ge1$）；表中有 $G(8)\le38$、$G(9)\le43$（后者取自 [35]，正文第 7 节证明 $G(9)\le44$）。注意：arXiv 页面摘要仍是旧版（$6.87205868$、$6.873$、$12.04k$），与 PDF v2 不一致，见附录 B |
| Hexagon 页面 Version 2 / 2026-11-29（12-03 更新说明） | Wooley，Hexagon:2611.01301 | $G(k)<C_0k+7\sqrt k$（$k\ge37$，$C_0=6.313234\ldots$）；$G(k)<7k$（$k\ge76$）；$G(k)<7.81k$（对所有 $k$）；附录 $C_0^\star=6.219627\ldots$，$G(k)<C_0^\star k$（对所有 $k$）、$G(8)\le37$、$G(9)\le44$、$G(10)\le50$ |
| 2026-12-01（v1）；2026-12-04（v2） | Davidson，Hexagon:2612.00087 | v1：$C\le6.219680188$；v2：$C\le6.216216301169$；$G(7)\le30$ |
| 2002 | Vaughan–Wooley 综述 | 历史上的 $g(k)$ 公式与 $G(k)$ 上界（截至 2002 年） |

（注：同一篇论文的不同版本数字可能不同；表中数字均按所注版本的原文，详见各篇译文与译注。）

## 四、AI 参与与「數學家比以前更忙」

五篇文献中有四篇明确写了 AI 参与；原文的声明本身也是这次事件的一部分，译文均按原文逐字译出、未作增删。要点：

- **文献一（Chow–Dietmann）**：AI statement：「The work was carried out by GPT-6.2 Astra, rewritten by the authors, and proof-read by GPT-6.2 Astra.」；资助说明：SC 由 OpenAI「ChatGPT for Academic Researchers」计划资助。
- **文献二（Wooley，Hexagon）**：手稿由作者与 Anthropic 的 Claude（Fable 5.2、Opus 5.5）的长期对话产生；作者检查了数学论证并轻量编辑；附录计算只做了轻量核对。作者在「Motivation」中写道：AI 的进步「从根本上改变了消化与发表重要工作的数学环境」，「过去可以花很长时间反复思考新发展……现在另一篇论文可以在数小时或数天内产出并推进这一主题」。
- **文献三（Davidson，arXiv）**：使用 OpenAI ChatGPT（GPT-6）进行数学探索、证明完善、数值实验、证书准备、Lean 形式化辅助、文献检索与手稿起草修订；作者对全部数学论断负责。
- **文献四（Davidson，Hexagon）**：Provenance 写明「AI used: GPT-Astra 6.2 (Ultra, 30 minutes of mathematical research time)」。

这也解释了评论「數學家比以前更忙」：2026 年 11 月 22 日 Chow–Dietmann 的突破之后，27 日 Davidson 的 arXiv 稿、29 日 Wooley 的 Hexagon 稿、12 月 1 日 Davidson 的 Hexagon 稿、3 日 Wooley 的更新、4 日 Davidson 的 v2、5 日 Chow–Dietmann 的 v2 接连出现——作者们必须在几天内读完、判断、改进甚至回应彼此的工作，节奏与过去「几十年一遇」的进展完全不同。

## 五、翻译原则与范围说明

1. **底本**：以 2026-12-08 抓取的版本为准（arXiv v2、Hexagon v2）；题录中保留版本号、日期与原始链接。
2. **忠实**：逐句翻译，不概括、不增删；公式用 LaTeX 原样保留，定理/引理/备注编号与原文一致；参考文献编号（如 [12]）保留。
3. **术语**：按统一术语表（附录 A）；重要术语首次出现附英文原词；人名、机构、期刊、模型名不译。
4. **AI 声明**：原样逐字翻译，并在译注中指出原文的措辞。
5. **范围**：每篇均全译「题录 + 摘要 + 引言 + 主要结果（含 AI 声明、作者说明）」；正文技术证明部分不逐字翻译，各篇以「结构说明」交代其内容与位置（因为五篇合计数百页，且技术细节超出「翻译」所需）。文献五为 2002 年综述，全译其 §1–§3（古典问题、现代问题、$G(k)$ 的一般上界），其余技术章节不在本次范围。
6. **存疑**：原文排版、版本差异、数字前后不一致处，用【译注】标出，不擅自「修正」原文。
7. 网络来源属外部资料；本译文只对原文负责，不构成对论文结论的独立验证。

---

# 五篇文献中译

（以下为五篇文献的译文；每篇依次为：题录、摘要、正文翻译、引文原文摘录、译注与存疑。）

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


# 文献二：Waring 问题中的显式线性界

## 题录

- 原文标题：Explicit linear bounds in Waring's problem
- 作者：Trevor D. Wooley
- 出处与版本：Hexagon 预印本，编号 hexagon:2611.01301v2；v1 于 2026 年 11 月 28 日提交（112 页，已被取代），v2 为当前版本（196 页；Hexagon 版本历史标注 Current · Dec 03, 2026，页面版本行标注 “Version 2 / Nov 29, 2026 / CC BY 4.0”）；DOI 未分配
- 分类/关键词：math.NT（Number Theory，数论）；Hexagon 标签：Waring's problem（Waring 问题）、fractional parts（小数部分）、smooth Weyl sums（光滑 Weyl 和）；原文 Key words and phrases：Waring's problem、Hardy-Littlewood method、smooth Weyl sums、exponential sums、fractional parts；2020 Mathematics Subject Classification：11P05, 11P55, 11L07, 11L15, 11J54
- 原文语言：英文
- 许可：CC BY 4.0
- 文本来源标识：A mix of human-written and AI-generated（人机混写）；Human understanding: some parts（仅部分内容经人工理解）
- 贡献者：Trevor Wooley（ORCID 0000-0002-8781-4706）
- 声明使用的 AI 工具：Anthropic Claude Fable 5.2；Anthropic Claude Opus 5.5；Python Software Foundation Programming Language Python

## 摘要（全译）

设 $G(k)$ 表示最小的数 $s$，使得每个充分大的自然数都是至多 $s$ 个正整数的 $k$ 次幂之和。Chow 与 Dietmann 最近证明了 $G(k)\ll k$。我们使他们的方法在数值上变得有效，并证明对所有 $k\geqslant 37$ 有 $G(k) < C_0 k + 7\sqrt{k}$，其中 $C_0 = 6.313234\ldots$ 由一个显式级数给出；特别地，当 $k\geqslant 76$ 时 $G(k) < 7k$，而对每个 $k$ 有 $G(k) < 7.81k$。对于几乎所有的自然数所对应的类似数 $G^+(k)$，我们得到：当 $k$ 不是 $2$ 的幂时 $G^+(k)\leqslant \tfrac12 C_0 k + O(\sqrt{k})$；当 $k\geqslant 8$ 是 $2$ 的幂时 $G^+(k) = 4k$。新的要素是关于光滑 Weyl 和的一个中值估计：当 $k\geqslant 37$ 时，其阶 $s\geqslant C_0 k + 7\sqrt{k}$ 的矩具有预期的阶。把它与 Brüdern 和 Wooley 的一个大筛法估计结合，就得到：当 $k\geqslant 116$ 且 $N$ 充分大时，对每个实数 $\alpha$ 有 $\min_{1\leqslant n\leqslant N}\|\alpha n^k\| < N^{-1/(11k)}$。在各附录中，进一步的估计（其中若干来自 Davidson）把 $C_0$ 换成 $C_0^{\star} = 6.219627\ldots$，并对每个 $k$ 给出 $G(k) < C_0^{\star} k$；而劣弧上的经典 Weyl 和给出 $G(8)\leqslant 37$、$G(9)\leqslant 44$ 与 $G(10)\leqslant 50$。当 $k\leqslant 5000$ 时，证明涉及数值计算。

## 作者说明（Author comments，Hexagon 页面，全译）

由 Chow 与 Dietmann 借助 OpenAI 的 GPT-6.2 Astra 就 $G(k)$ 取得的显著进展，看来难以应用，而且关于该方法局限性的迹象很有限。撰写本文件的动机，部分在于：AI 的进展已经从根本上改变了在消化与发表重要工作时所处的数学环境。在过去（确实包括非常近的过去），人们可以对新发展作长时间的反省，确信进一步的进展需要消化新的思想，因此向前迈出的重要一步会被下一份有分量的出版物所涵盖。而现在的情况是，另一篇论文可以在数小时或数天内产生，从而推进这一课题。显然，这些由 AI 协助的论文并不真正值得正式发表。因此我们与 Claude 合作，把最初的工作迅速转化为一种便于使用、同时也更易于改进的形式。我的希望是，一场由大约 10 到 100（甚至更多）人参与的社群努力，把这些新思想提炼成最终值得严肃正式发表的形式，最好还包括在不存在同余约束时对界 $G(k)\leqslant 2k+1$ 的证明。与此同时，要在同样条件下证明 $G(k)=k+1$，这一更为宏大的目标看来需要一整套全新的思想。沿途的这些小步骤——包括本手稿——很可能不会被认为值得正式发表。正是由于这最后一个原因，尽管我在写作过程中非常仔细地引导了 Claude，并引导了上述研究上的增强，还对文本作了进一步编辑，本手稿仍未按完整的 “Wooley” 标准写成。尽管如此，仍希望它在所述的社群努力中证明是有用的。（v2 于 2026 年 12 月 3 日更新，加入了若干增强。）

## Provenance 标识与声明（Hexagon 页面，全译）

### Provenance statement（出处声明）

本手稿是作者与 Anthropic 的 Claude AI 工具之间一场长时间对话的产物。第 1.0 节详述了作者进行这一练习的动机，而关于 AI 使用的声明则给出了 Claude 对这次交互的解释，最后以作者的两句话作结。作者带领 Claude 进行了这场长时间的对话，目的是把一长串改进想法引入基本项目。作者已核对了本手稿的数学论证，并对文本作了轻度编辑。附录 A 与附录 C 中的计算已经过轻度核对，但其规模过大，无法由人类主导作详细的合理核查。若无 Claude Fable 5.2 与 Claude Opus 5.5 的慷慨协助，本手稿的完成将是不可能的。

### 页面其它标识

- 文本来源（Text origin）：A mix of human-written and AI-generated（人机混写）
- 人工理解程度（Human understanding）：some parts（部分内容）
- 贡献者（Contributed by）：Trevor Wooley
- 版本（Version）：2 / current；版本历史：v1 · 112 pages · 2026 年 11 月 28 日（Superseded）；v2 · 196 pages · 2026 年 12 月 3 日（Current）
- 许可（License）：CC BY 4.0
- 标识符（Identifiers）：Hexagon hexagon:2611.01301v2；DOI 未分配
- 声明使用的工具（Tools used）：Anthropic Claude Fable，Version 5.2；Anthropic Claude Opus，Version 5.5；Python Software Foundation Programming Language，Version Python

### BibTeX 记录原文（供核对）

> @misc{hexagon:2611.01301v2,
>  title={Explicit linear bounds in Waring's problem},
>  author={{Trevor Wooley}},
>  key={hexagon:2611.01301v2},
>  howpublished={Hexagon preprint hexagon:2611.01301v2},
>  year={2026},
>  note={Contributor credit: Trevor Wooley. Text origin: A mix of human-written and AI-generated. Some parts of this contribution, but not all, have been checked and understood by a human. Declared AI tools: Anthropic Claude Fable 5.2; Anthropic Claude Opus 5.5; Python Software Foundation Programming Language Python},
>  url={https://hexagonmath.org/2611.01301v2}
> }

## 正文翻译

### 1. 引言

#### 1.0. 动机（Motivation）

撰写本文件的动机有三重。第一，Chow 与 Dietmann [12] 借助 OpenAI 的 GPT-6.2 Astra 就 $G(k)$ 取得的显著进展，应用起来多少有些困难，其加项显然是以一种棘手的方式构造出来的。这些加项相当人为的性质，妨碍了现代圆法实践者庞大工具箱的直接应用。我们通过调整论证、改用通常的光滑数集合来处理这一问题。（本手稿的第一版使用的是 Brüdern 与 Wooley 在关于光滑数的八个立方和的工作 [6, §5] 中先前用过的那种集合。）这使得现代优弧与劣弧估计的工具箱 [7, 8, 11] 得以应用，在最终的界中省下若干变量，从而明显降低所能达到的 $G(k)$ 的界。第二，除了把思想置入现代常规框架所带来的显著改进之外，通过更仔细地运用现代版本 Vinogradov 中值定理 [5, 50] 的全部力量，还可以取得进一步的可观改进。这些想法将在本手稿的 §4 中找到。这些显著改进还包括：借助 Brüdern 与 Wooley 的想法 [7, §§4 and 5]，对中间弧获得了强得多的控制。第三，也许是最重要的，AI 的进展已经从根本上改变了在消化与发表重要工作时所处的数学环境。在过去（确实包括非常近的过去），人们可以对新发展作长时间的反省，确信进一步的进展需要消化新的思想，因此向前迈出的重要一步会被下一份有分量的出版物所涵盖。而现在的情况是，另一篇论文可以在数小时或数天内产生，从而推进这一课题。显然，这些由 AI 协助的论文并不真正值得正式发表。因此我们与 Claude 合作，把最初的工作迅速转化为一种便于使用、同时也更易于改进的形式。我的希望是，一场由大约 10 到 100（甚至更多）人参与的社群努力，把这些新思想提炼成最终值得严肃正式发表的形式，最好还包括在不存在同余约束时对界 $G(k)\leqslant 2k+1$ 的证明。与此同时，要在同样条件下证明 $G(k)=k+1$，这一更为宏大的目标看来需要一整套全新的思想。沿途的这些小步骤——包括本手稿——很可能不会被认为值得正式发表。正是由于这最后一个原因，尽管我在写作过程中非常仔细地引导了 Claude，并引导了上述研究上的增强，还对文本作了进一步编辑，本手稿仍未按完整的 “Wooley” 标准写成。尽管如此，仍希望它在所述的社群努力中证明是有用的。

**2026 年 12 月 3 日的更新（Update 3rd December 2026）。** 本论文已经修订，以纳入相对于其第一版的若干改进：(a) 首先也是最重要的，本版论文中所用的指数和现在是通常的光滑 Weyl 和，其加项是直至 $P$ 的整数的 $k$ 次幂，而这些整数的素因子都不超过 $P$ 的一个小幂。这些光滑 Weyl 和正是本领域工作者在几乎所有前沿应用中所使用的那种，并且属于可以调动先前所用改进的类型。Chow 与 Dietmann [12] 所用的指数和在许多应用中难以应用，而本论文第一版所用的那些指数和虽可在小心的情况下广泛使用，但仍会出现额外的复杂性。因此，引入通常的光滑 Weyl 和是把这些新思想更广泛地付诸实施的重要一步；(b) 对引理 4.4 有一种新的处理，它虽然本质上并不复杂多少，却明显地改进了随之而来的界；(c) 有一个新的附录 B，它为大的 $k$ 记录了新的容许指数（用光滑 Weyl 和的语言）的数值表。文中还给出了新的容许指数相对于旧容许指数的图示。希望本领域的工作者能够利用这些表格来评估新方法可能在多大程度上影响他们先前或当前的应用。这应能避免在判断是否值得追求某一潜在应用之前进行大量计算的需要；(d) 有一个新的附录 C，它把新方法与源自 Wooley 关于打破经典凸性工作的思想结合起来，并给出其他小 $k$ 的显式容许指数。本节的高光之处是证明 $G(8)\leqslant 37$，这改进了 Davidson [13] 与 Wooley [48] 先前的工作；(e) 有一个经过大量更新的附录 A，记录了用于估计指数和的 van der Corput 方法方面若干繁重改进所带来的影响。这是受 Morley Davidson 在其 Hexagon 论文 [14]（日期为 2026 年 12 月 1 日）中所付出的额外工作启发而作的。这涉及大量计算，需要超过 90 页的篇幅来阐述，并且其写法再一次使用通常的光滑 Weyl 和，以便能在别处方便地应用；(f) 最后，有一个新的附录 D，它探讨附录 A 的方法还能在多大程度上得到进一步改进。把结论概括为：进一步的改进很可能只会影响 $C_0^{\star}$ 的第三位小数，除非也许是通过把涉及指数对的最先进发展移植到 $p$ 进情形。虽然这样的事本身也许有价值，但对 $C_0^{\star}$ 的影响仍将是有限的。因此，最大的影响必须预期来自 §§4 和 5 中远为推测性的改进，或者也许来自涉及重复有效差分本身的迭代方法的进展。我们再次表达希望：这次更新在先前所述的社群努力中是有用的。

#### 1.1. 结果（Results）

设 $k$ 为自然数，并设 $G(k)$ 表示具有下述性质的最小整数 $s$：每个充分大的自然数都是至多 $s$ 个自然数的 $k$ 次幂之和。自一个世纪前 Hardy 与 Littlewood 引入其圆法 [19] 以来，该方法上的进展就一直反映在 $G(k)$ 的界中。我们按照 [7, §1] 的叙述回顾主要步骤。第一个一般性的界，即
$$G(k)\leqslant (k-2)2^{k-1}+5,$$
是由 Hardy 与 Littlewood [20] 得到的。它在随后四十年间被迅速改进，这一发展在 1959 年以 Vinogradov 的界
$$G(k)\leqslant k\big(2\log k+4\log\log k+2\log\log\log k+13\big)\qquad (k\geqslant 170\,000)$$
（见 [40]）而达到高峰。这一结果被 Karatsuba [27] 以及稍后 Vaughan [34] 改进；Vaughan 的迭代方法把光滑数引入本课题，并给出
$$G(k)\leqslant 2k\Big(\log k+\log\log k+1+\log 2+O\Big(\frac{\log\log k}{\log k}\Big)\Big).$$
在 Vinogradov 的工作之后三十余年，Wooley 得到了大约只有前者一半大小的界，即
$$G(k)\leqslant k\Big(\log k+\log\log k+2+O\Big(\frac{\log\log k}{\log k}\Big)\Big)$$
（见 [42, 43] 与 [45, Theorem 1.4]）。大小为 $k\log\log k$ 的第二项被 Brüdern 与 Wooley [7] 去掉，他们证明了
$$G(k)\leqslant \lceil k(\log k+4.20032)\rceil\qquad (k\in\mathbb{N}),\tag{1.1}$$
并且以稍锐利的形式证明了对所有 $k$ 有 $G(k) < k(\log k+4.200189\ldots)+3.015478\ldots$，其中的常数在那里被显式给出。对于中等大小的指数，这些界还能进一步改进；例如，由 [7, Theorem 1.3] 有 $G(14)\leqslant 89$ 与 $G(20)\leqslant 137$；而对于更小的 $k$，我们参见 [38, 48] 以及综述 [39]，其中包含对该问题历史的详细叙述。另一方面，对 $k\geqslant 2$ 有 $G(k)\geqslant k+1$，且当 $k\geqslant 4$ 是 $2$ 的幂时 $G(k)\geqslant 4k$ [22, §21.6]。

刚才描述的所有上界至少都是 $k\log k$ 阶的。在一篇引人注目的近期论文中，Chow 与 Dietmann [12] 通过证明
$$G(k)\ll k$$
确定了 $G(k)$ 的阶。

他们的论证很短，且 [12] 未试图控制隐含常数：按那里所选的参数，它是 $12\,000\,005$（见 §12.3）。[12] 中未加证明地断言，更精细的推理给出对所有 $k$ 有 $G(k)\leqslant 8.4k$。

本文的目的是表明 [12] 的方法可以做到数值上有效。令
$$\Lambda := \frac13\log 2+\frac14\log\frac{25}{9}+\frac15\log\frac75+\sum_{D\geqslant4}\frac{1}{D+1}\log\frac{D+1}{D-1}\tag{1.2}$$
$$=1.058004\ldots,$$
以及
$$C_0 := 2+\log 9+2\Lambda = 6.313234\ldots.\tag{1.3}$$

**定理 1.1.** 对每个 $k\geqslant 37$ 有 $G(k) < C_0 k + 7\sqrt{k}$；对每个 $k\geqslant 132$ 有 $G(k) < C_0 k + 4\sqrt{k}$；对每个 $k\geqslant 215$ 有 $G(k) < C_0 k + 3\sqrt{k}$。此外
$$G(k)\leqslant C_0 k + 1.572\sqrt{k}+4\log k+11\qquad (k\geqslant 5000).$$
特别地 $\limsup_{k\to\infty}G(k)/k\leqslant C_0$。

**定理 1.2.** 对每个 $k\in\mathbb{N}$ 有 $G(k) < 7.81k$。此外，对 $k\geqslant 37$ 有 $G(k) < 7.38k$，而不等式 $G(k) < 7k$、$G(k) < 6.5k$ 与 $G(k) < 6.4k$ 分别在 $k\geqslant 76$、$k\geqslant 243$ 与 $k\geqslant 806$ 时成立。

两定理都是关于 $G(k)$ 的一个不等式的推论，该不等式对所有 $k\geqslant 37$ 成立且含有一个自由参数（定理 2.3）。对 $k=37$ 它给出 $G(37)\leqslant 273=\lfloor 37\cdot 7.3897\ldots\rfloor$（命题 10.5），而 $273 < 7.38\cdot 37$；对 $k\geqslant 38$ 它给出 $G(k)\leqslant 7.3567k$；所以在 $k=37$ 处，定理 1.2 的系数 $7.38$ 依赖于取整数部分。下面关于中值的推论 2.6 是以系数 $7.39$ 陈述的。对 $k\leqslant 36$，定理 1.2 的第一个断言包含在 (1.1) 中；对 $k\geqslant 37$，我们的界比 (1.1) 更小：当 $k=37$ 时小 $17$，而当 $k\geqslant 49$ 时小超过 $k$。例如，我们得到 $G(50)\leqslant 353$、$G(100)\leqslant 680$ 与 $G(1000)\leqslant 6389$，而 (1.1) 给出的是 $406$、$881$ 与 $11109$（见表 3）。由于当 $k\geqslant 4$ 是 $2$ 的幂时 $G(k)\geqslant 4k$，形如 $G(k)\leqslant Ck$ 的界不可能对所有的 $k$ 以 $C < 4$ 成立。

该方法同样适用于几乎所有自然数的表示。设 $G^+(k)$ 表示具有下述性质的最小个数 $s$：按自然密度的意义，几乎所有自然数都是至多 $s$ 个自然数的 $k$ 次幂之和。由 Bessel 不等式，生成函数在劣弧上阶为 $2s$ 的中值的一个界表明，在奇异级数允许的范围内，几乎所有自然数都是 $s$ 个 $k$ 次幂之和。这样，由圆法得到的 $G(k)$ 的上界 $t$ 就伴随着 $G^+(k)$ 的上界 $\tfrac12(t+1)$，除非同余条件介入。对于界 (1.1)，这由 Brüdern 与 Wooley 在 [7, §9] 中完成，那里记录了除 $4,8,16,32$ 之外所有 $k$ 的界 $G^+(k)\leqslant \lceil\tfrac12 k(\log k+4.20032)\rceil$。当 $k$ 是 $2$ 的幂时同余条件确实会介入：若 $k\geqslant 8$ 是 $2$ 的幂，则没有整数 $n\equiv 4k\ (\mathrm{mod}\ 8k)$ 是少于 $4k$ 个 $k$ 次幂之和（引理 9.6），于是 $G^+(k)\geqslant 4k$。等式 $G^+(k)=4k$ 由 Vaughan [33] 对 $k=8$ 证明，并由 Wooley [43] 对 $k=16$ 与 $k=32$ 证明。对 $k=4$ 有 $G^+(4)=15$，这是 Hardy 与 Littlewood [21] 的一个定理；另见综述 [39]。

**定理 1.3.** (i) 设 $k\geqslant 8$ 是 $2$ 的幂。则 $G^+(k)=4k$。
(ii) 设 $k\geqslant 37$，并设 $k$ 不是 $2$ 的幂。则 $G^+(k) < \tfrac12 C_0 k + 3.5\sqrt{k}$。此外
$$G^+(k)\leqslant \tfrac12 C_0 k + 0.786\sqrt{k}+2\log k+6\qquad (k\geqslant 5000).$$

第 (i) 部分对 $k\geqslant 64$ 是新的。在第 (ii) 部分中，这些界是 $G(k)$ 的界的一半；例如，我们得到 $G^+(37)\leqslant 137$、$G^+(50)\leqslant 177$、$G^+(100)\leqslant 340$ 与 $G^+(1000)\leqslant 3195$，而刚才引用的 [7] 的界给出的是 $145$、$203$、$441$ 与 $5555$。连同上面回顾过的关于 $k\leqslant 36$ 的结果，定理 1.3 表明
$$G^+(k)\leqslant 4k\qquad (k\in\mathbb{N}),$$
且等号成立当且仅当 $k\geqslant 8$ 是 $2$ 的幂（§10.3）。于是 $\limsup_{k\to\infty}G^+(k)/k = 4$，而在不是 $2$ 的幂的那些数 $k$ 上，$G^+(k)/k$ 的上极限至多为 $\tfrac12 C_0 = 3.156617\ldots$。

定理 1.3 是下面定理 2.4 的推论；在定理 2.4 中，例外 $n\leqslant N$ 的个数为 $O(N^{1-\delta})$，其中 $\delta > 0$。该定理还进一步表明：当 $k$ 是 $2$ 的幂时，对那些允许这样做的模 $4k$ 剩余类中的几乎所有整数，少于 $4k$ 个 $k$ 次幂就已足够；例如，几乎所有满足 $n\equiv j\ (\mathrm{mod}\ 256)$ 且 $1\leqslant j\leqslant 228$ 的自然数都是 $228$ 个 $64$ 次幂之和。

**中值（Mean values）。** 所有这些结果都依赖于光滑 Weyl 和的中值估计。对实数 $Y,Z\geqslant 1$，设 $\mathcal{A}(Y,Z)$ 表示所有素因子都不超过 $Z$ 的自然数 $n\leqslant Y$ 的集合。对固定的 $\eta > 0$，集合 $\mathcal{A}(P,P^{\eta})$ 有 $\gg P$ 个元素；这是经典的，且对小 $\eta$ 它也可由 §9.1 中的 (V) 推出。相应和的中值估计是圆法在涉及 $k$ 次幂的问题中大多数应用的主要工具，因此我们以显式形式记录其结果。

**定理 1.4.** 设 $k\geqslant 37$ 且 $s_1 := C_0 k + 7\sqrt{k}$，或者设 $k\geqslant 215$ 且 $s_1 := C_0 k + 3\sqrt{k}$。则存在一个仅依赖于 $k$ 的数 $\eta_1 > 0$，使得对 $0 < \eta\leqslant \eta_1$ 与所有充分大的 $P$ 有
$$\int_0^1\Big|\sum_{n\in\mathcal{A}(P,P^{\eta})} e(\alpha n^k)\Big|^s\mathrm{d}\alpha\asymp P^{s-k}\qquad \text{对所有实数 } s\geqslant s_1.$$
隐含常数依赖于 $k$、$\eta$ 与 $s$。

定理 1.4 是定理 2.5 的特殊情形；定理 2.5 还进一步表明，积分在远离优弧的那部分要小 $P$ 的一个幂，它也是推论 2.6 的特殊情形；在推论 2.6 中，关于 $s$ 的条件取 $s\geqslant A_1 k + A_2\sqrt{k}$ 的形式，其中 $(A_1,A_2)$ 为若干对，依 $k$ 的大小而定；例如，当 $k\geqslant 76$ 时条件 $s\geqslant 7k$ 就已足够，而当 $k\geqslant 12500$ 时条件 $s\geqslant C_0 k + 2\sqrt{k}$ 已足够。下界是平凡的：当 $|\alpha|\leqslant (4\pi P^k)^{-1}$ 时，该和的模至少为 $\tfrac12\#\mathcal{A}(P,P^{\eta})$。作为比较，对于遍及所有 $n\leqslant P$ 的和，当 $s$ 为 $k^2$ 阶时已知这种强度的界 [3, 5, 50]；而对于遍及光滑数 $n\leqslant P$ 的和，当 $s$ 为 $k\log k+O(k)$ 阶时已知这样的界 [7]。

我们预期定理 1.4 在 Waring 问题之外也有用处。圆法的一次应用通常需要这类中值估计、劣弧上的非平凡界以及优弧上的渐近公式。对于光滑 Weyl 和，后两者已由 Vaughan [34] 以及 Brüdern 与 Wooley [7, 8] 的工作得到，而定理 1.4 以与 $k$ 成正比的变量个数提供了第一个。因此人们可以期望，在其他出现 $k$ 次幂的问题中，与 $k$ 成正比的 $k$ 次幂个数将会足够；而在那些问题中，已知的方法需要 $k\log k$ 个或更多。例子包括：$k$ 次幂与另一类变量（例如平方 [9]）相伴出现的表示问题；关于例外集的问题，定理 1.3 即是一例；以及关于 $\alpha n^k$ 模 $1$ 分布的问题。我们的最后一个定理就是最后一类的一个应用。

**小数部分（Fractional parts）。** 设 $\|x\|$ 表示实数 $x$ 到最近整数的距离。一个经典问题要求给出对所有实数 $\alpha$ 与所有大的 $N$ 都成立的 $\min_{1\leqslant n\leqslant N}\|\alpha n^k\|$ 的上界；这些界被称为局部化界（localised bounds）。沿着 Vinogradov 与 Heilbronn 的工作，Danicic 证明了该最小值小于 $N^{\varepsilon-2^{1-k}}$（见 [1]）。对大的 $k$，最锐利的结果属于 Brüdern 与 Wooley [11, Theorem 1.2]：当 $k\geqslant 6$ 且 $N$ 充分大时，有
$$\min_{1\leqslant n\leqslant N}\|\alpha n^k\|\leqslant N^{-1/(k(\log k+8.02113))}.$$
这改进了 Wooley [44, Theorem 1.2]、[45, Theorem 1.2] 的界，其中的指数分别是 $1/(2k(\log k+\log\log k+2+o(1)))$ 与 $1/(k(\log k+O(\log\log k)))$。在最近关于多项式的小数部分的工作中，Baker [2, Theorem 2] 表明，Vinogradov 中值定理 [5, 50] 中主猜想的解决导致界 $N^{\varepsilon-1/(k(k-1))}$（$k\geqslant 6$），这在 $k$ 小时是更锐利的。如果只要求对无穷多个 $n$ 成立，那么已知的更多：Wooley [44, Theorem 1.1 and Corollary 2] 证明了，对 $k\geqslant 4$、每个实数 $\alpha$ 与每个 $\varepsilon > 0$，存在无穷多个自然数 $n$ 使
$$\|\alpha n^k\|\leqslant n^{\varepsilon-1/(9.028k)},$$
这改进了 Heath-Brown [24] 的一个同形状的界。于是，这个非局部化界中的指数是 $1/k$ 阶的，而局部化界中的指数最好也只是 $1/(k\log k)$ 阶的。我们证明存在一个指数为 $1/k$ 阶的局部化界。

**定理 1.5.** 设 $k\geqslant 37$，并设 $\alpha$ 为实数。则只要 $N$ 相对于 $k$ 充分大，就有
$$\min_{1\leqslant n\leqslant N}\|\alpha n^k\| < N^{-1/(10.8272k+3.5\sqrt{k})}.$$
若 $k\geqslant 112$，则用 $2\sqrt{k}$ 代替 $3.5\sqrt{k}$ 时该结论成立；若 $k\geqslant 5000$，则以 $0.04\sqrt{k}+4\log k+9$ 代替 $3.5\sqrt{k}$。此外，对每个 $k\geqslant 37$ 该最小值都小于 $N^{-1/(11.33k)}$，而当 $k\geqslant 116$ 时小于 $N^{-1/(11k)}$（命题 11.7）。

这里 $10.8272$ 是数 $C_0+\tfrac12\cdot 9.027901 = 10.82718\ldots$ 向上取整的值，而后者正是该方法所给出的常数。对每个 $k\geqslant 37$，该方法给出的界比上面展示的 [11] 的界更锐利（命题 11.7）；例如，当 $k=100$ 与 $k=1000$ 时，它给出的指数是 $1/1104$ 与 $1/10851$，而不是 $1/1262.6\ldots$ 与 $1/14928.8\ldots$。对大的 $k$，该指数约为 [44] 的非局部化界中指数的 $83\%$。定理 1.5 在 §11.3 中用 Brüdern 与 Wooley [11] 的方法得到，其中把 (7.1) 的中值换成了推论 8.5 的矩。他们的大筛法估计 [11, Lemma 3.1] 接受 $f$ 的任何矩，只要其容许指数对具有任意系数的和一致成立；再结合 [10, Lemma 3.3] 的 Weyl 型界，它对大的 $k$ 给出：对所有没有有理逼近 $a/q$（其中 $q\leqslant P^{0.59}$ 且 $|q\beta-a|\leqslant P^{0.59-k}$）的实数 $\beta$，有 $f(\beta)\ll P^{1-1/((10.8272+o(1))k)}$ [11, Theorem 3.3]；然后小数部分按 [11, §5] 的方式处理。该常数有两个来源：大筛法，以 $f$ 的约 $C_0 k$ 阶矩来应用，这贡献了项 $C_0$；以及 [7, Lemma 7.1] 的 Weyl 型界中的指数 $1/(9.027901k)$，这贡献了项 $\tfrac12\cdot 9.027901$。若使用 (7.1) 的中值，则需要约 $k\log k$ 阶的矩，这就导致上面展示的 [11] 的指数。一般性陈述是定理 2.7。

**一个精化（A refinement）。** 这些结果所依赖的关于完全指数和的估计（§4）可以通过若干手段来精化：使用两个系数的中值论证、$p$ 进指数对、素数乘子，以及该论证所依赖的平移对计数中的抵消。这些在附录 A 中完成，那里把本节的定理加以锐化：常数 $C_0$ 被替换为 $C_0^{\star}=6.219627\ldots$，定理 1.1 中 $\sqrt{k}$ 阶的项变为负的，并且例如对每个 $k$ 有 $G(k) < C_0^{\star}k$，对所有 $k\geqslant 6$ 有 $G(k) < C_0^{\star}k-0.46\sqrt{k}$（定理 A.1–A.5）。Davidson [13, 14] 关于 §4 的差分步骤、关于指数对、关于素数乘子以及关于对计数的观察，在那里也被使用，并且素数乘子与对计数中的抵消被结合起来。作为比较，Davidson [14] 宣布相应常数的值为 $6.219680\ldots$。这还进一步依赖于对差分步骤与 Poisson 求和所得估计的变换、更长的词以及对计数的迭代，而这些我们并未进行（注记 A.43）；若不把素数乘子与抵消结合起来，我们的常数将是 $6.2224\ldots$。对 $9\leqslant k\leqslant 36$，[48, 7] 关于 $G(k)$ 的界以及 [7] 关于 $G^+(k)$ 的界（对 $7\leqslant k\leqslant 36$，$k\neq 8,16,32$）都得到了改进。对 $k\leqslant 5000$，这些界还进一步依赖于 §8 的势函数的一种递推形式，用指数和的大值代替矩来对高度大的弧进行剪枝（§A.6）。在附录 C 中，该递推与劣弧上的经典 Weyl 和相结合，借助 Vinogradov 中值定理中的主猜想；这给出 $G(8)\leqslant 37$、$G(9)\leqslant 44$ 与 $G(10)\leqslant 50$，以及 $G^+(7)\leqslant 16$、$G^+(9)\leqslant 22$ 与 $G^+(10)\leqslant 25$，并且借助一张新的许可指数表给出界 $G(13)\leqslant 69$（定理 C.1）。我们把这些结果推迟到附录，因为它们的证明足够复杂，若收入正文就会使我们的主要论证变得模糊；而且无论如何，它们的影响相对有限。正文不依赖于各附录。

#### 1.2. 方法（The method）

我们描述 [12] 的论证以及我们偏离它的那些地方。设 $N$ 很大且 $P=N^{1/k}$。在 [12] 中，人们使用的整数集合是 $n=p_1\cdots p_l u\leqslant P$，其中 $p_i$ 是来自 $l$ 个大小递增的不相交区间的素数（每个区间取一个），而 $u$ 是光滑数。我们直接使用光滑数本身：
$$n\in\mathcal{A}(P,R),\qquad \text{其中 } R=P^{\eta},\tag{1.4}$$
取小 $\eta > 0$，并使用这些整数的 $k$ 次幂上的和 $f(\alpha)$。更一般地，对 $X\leqslant P$，我们考虑光滑数 $n\in\mathcal{A}(X,R)$ 上的和 $F_a(\alpha)=\sum_n a(n)e(\alpha n^k)$，其系数模至多 $1$。设 $\mathcal{D}$ 是某个指定大小的无平方因子数 $d$ 的集合，其素因子都落在 $((\log P)^3,R]$ 内。按 $n$ 的、且与 $n/d$ 互素的因子 $d\in\mathcal{D}$ 对各项分组，权取 $1/\#\mathcal{D}(n)$，其中 $\mathcal{D}(n)$ 是这些因子的集合，便得到
$$F_a(\alpha)=\sum_{d\in\mathcal{D}}F_a^{*d}(d^k\alpha)+(\text{一个小误差}),\tag{1.5}$$
其中 $F_a^{*d}$ 是同一类型、长度为 $X/d$ 的和，其系数为 $a(dy)/\#\mathcal{D}(dy)$；误差来自那些在 $((\log P)^3,R]$ 中素因子很少的整数，而它们是稀少的（引理 3.2 与 3.3(a)）。若 $|F_a(\alpha)|\geqslant X/W$，则对许多 $d$ 有 $|F_a^{*d}(d^k\alpha)|$ 很大。[12] 的核心观察是关于 $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ 上映射 $\alpha\mapsto d^k\alpha$ 的纤维的一个大筛法不等式：给定 $\beta$，使得 $d^k\alpha=\beta$、且系数有界的指数和 $\sum_{n\leqslant X}c_n e(\alpha n^k)$ 在此超过 $X/W$ 的那些 $\alpha$ 的个数为 $O(W^2)$，只要对满足 $q>X$ 的模 $q\mid d^k$ 的完全和 $\sum_{n\leqslant X,\,(n,d)=1}e(an^k/q)$ 都小于 $X/W^2$；其证明仿照 Halász 与 Montgomery 处理 Dirichlet 多项式大值的方式（见 §5）。这个不等式把 $F_a^{*d}$ 很大之集合的测度界，转化为 $F_a$ 很大之集合的测度界，代价是 $W$ 的一个幂，同时把和的长度从 $X$ 降到 $X/d$。迭代之后，对于 $r\ll k$ 得到 $\int_{\mathbb{T}}|f|^r\mathrm{d}\alpha$ 的一个本质上最优的估计；而在 [12] 中，再用 $2k$ 个额外的光滑变量处理劣弧与优弧，圆法就完成了证明。

**表 1.** [12] 的论证与本文的论证。这里 $q=X^U$ 是整除 $d^k$ 的一个模，而 $W=X^z$ 且 $d\leqslant X^{\theta/k}$。

| 项目 | [12] 的论证 | 本文 |
|---|---|---|
| 变量 | $p_1\cdots p_l u\leqslant P$，其中素数 $p_i$ 来自 $l$ 个大小递增的不相交区间，且 $u$ 光滑 | 光滑数 $n\leqslant P$，不含超过 $P^{\eta}$ 的素因子；具有任意系数的和，系数模至多 $1$（§3） |
| 对 $q=X^U>X$ 的完全和中的节省量 | 对所有 $U\leqslant\theta$ 为 $X^{-10^{-3}/\theta^2}$，来自每个剩余类上的 Weyl 型界 | $X^{-\varsigma(U)}$，其中 $\varsigma(U)\asymp U^{-2}$：对小 $U$ 用适配于模的 van der Corput 差分，对大 $U$ 用平移剩余类上的中值（§4） |
| 一步中的损失 | $W^3$ | 当较短的和为相对大小 $1/V$ 时为 $W^3/V$；实际上为 $W^2$（§6） |
| 步长 | $\theta\leqslant 3\log k$，与 $z$ 由 $\theta\asymp z^{-1/2}$ 相联系 | $\theta\leqslant\Theta$，其中 $\Theta\asymp k^{1/2}$；最优的 $\theta=\theta(z)$（§8） |
| 大的 $W$ | 对 $z\geqslant 2.5\cdot 10^{-7}$ 用平凡界 | 对 $z\geqslant\tfrac1{10}$ 用光滑数上的中值（§7） |
| 劣弧与剪枝 | $2k$ 个辅助光滑 Weyl 和 | 无辅助和：$f$ 的矩的容许指数以及 [7, 8]（§9） |
| 优弧 | 光滑 Weyl 和的理论 | 光滑 Weyl 和的理论 [34] |
| 常数 | $12\,000\,005$ | $6.313234$；附录 A 中为 $6.219627$ |

分解 (1.5) 并非我们所出发的那种和的形状，因为一个整数在给定大小下有许多因子；这就是为什么我们始终使用具有任意模至多 $1$ 的系数的和，这一类在论证的各种运算下封闭（§3）。因子 $d$ 至多有 $\asymp\log P/\log\log P$ 个素因子，因此随模的素因子个数指数增长的常数（§4）归结为因子 $P^{o(1)}$。$d$ 与 $n/d$ 的互素性由容斥强加，而容斥的各项通过一个两边都出现待估量的界来吸收（§§6 与 8）。因此我们估计中的损失都具有 $P^{\varepsilon}$ 的形式。

我们保留 [12] 的框架，并改动七处，这些总结在表 1 中。常数 $C_0$ 分解为 $(2+\log 9)+2\Lambda$：项 $2+\log 9=4.197\ldots$ 来自大值的范围 $W\geqslant X^{1/10}$，它由已知的光滑 Weyl 和中值控制；而 $2\Lambda=2.116\ldots$ 是纤维步骤的代价。这将在 §2.2 中解释。

表中涉及劣弧与优弧的两行需要一些说明。在 [12] 中，其矩受到控制的那个和伴有 $2k$ 个光滑 Weyl 和，对这些和可在劣弧上以及优弧附近得到逐点界。这里所有变量都是光滑的，而光滑 Weyl 和的圆法可以按其本身的形式应用。设 $\mathfrak{N}(Q)$ 表示具有有理逼近 $a/q$、且 $q+P^k|q\alpha-a|$ 的阶恰好为 $Q$ 的那些 $\alpha$ 的集合，其中 $1\leqslant Q\leqslant P^{k/2}$。对 $f$ 已知下述结果；这里 $b$ 是按 [7] 的意义、关于 $r$ 阶矩的容许指数，即成立 $\int_{\mathbb{T}}|f|^r\mathrm{d}\alpha\ll P^{r-k+b+\varepsilon}$，而 $\varepsilon$ 表示一个正的指数，取 $\eta$ 足够小即可把它取得任意小。

(i) **中值。** 有 $\int|f|^r\mathrm{d}\alpha\ll P^{r-k+\varepsilon}Q^{2b/k}$，其中积分遍历 $Q'\leqslant Q$ 的集合 $\mathfrak{N}(Q')$ 之并 [7, Theorem 4.2]。

(ii) **一个 Weyl 型界。** 对 $\alpha\in\mathfrak{N}(Q)$ 有 $f(\alpha)\ll PQ^{-2\tau_k/k}$ [10, Lemma 3.3]，其中 $\tau_k:=1/(9.027901k)$ 是 [7, Lemma 7.1] 的指数；见引理 11.1。

(iii) **小高度。** 对实数 $s>2\lfloor k/2\rfloor+4$，在 $Q<Q'\leqslant P^{1/2}$ 的集合 $\mathfrak{N}(Q')$ 之并上的 $s$ 阶矩 $\ll P^{s-k}Q^{-\varrho}$，对每个 $\varrho<(s-2\lfloor k/2\rfloor-4)/(2k)$ 成立 [8, Theorem 1.3]。

(iv) **优弧。** 对 $q\leqslant Q_0$ 与 $|\beta|\leqslant Q_0P^{-k}$，其中 $Q_0$ 是 $\log P$ 的一个小幂，有
$$f(a/q+\beta)=c(\eta)q^{-1}S(q,a)v(\beta)+O\big(P(\log P)^{-1/4}\big),$$
其中 $q^{-1}S(q,a)v(\beta)$ 是长度为 $P$ 的 Weyl 和的经典逼近，且 $c(\eta)>0$ [34, Lemma 5.4]。

由 (i) 与 (ii)，Brüdern 与 Wooley [7, Theorem 6.1] 只要 $t\tau_k>b$ 就推出劣弧上 $s=r+t$ 阶矩的一个界，而我们按其本身的形式使用他们的定理（命题 9.2）。这里的新东西是中值：推论 8.5 提供当 $r$ 接近 $C_0k$ 时很小的容许指数 $b$，而 $t$ 与 $r$ 超出 $C_0k$ 的量最终都是 $O(\sqrt{k})$。圆法给出光滑数的 $k$ 次幂的表示个数的一个渐近公式，其误差项节省 $\log N$ 的一个幂；见 (9.4)。

推论 8.5 的、约 $C_0k$ 阶的中值，比光滑 Weyl 和先前已知的中值强得多；在 §11 中，我们把它们用于 Brüdern 与 Wooley 的大筛法估计 [11, Lemma 3.1]，后者接受这样的任何矩：其容许指数对系数一致成立；这给出第二个 Weyl 型估计（推论 11.3）。它大致在 $Q<P^{0.41k}$ 的集合 $\mathfrak{N}(Q)$ 上强于 (ii)，而定理 1.5 所依赖的正是这个估计。然而变量个数是由高度更大的那些弧决定的，在那些弧上 (ii) 是更强的估计，而这些中值并不改进 (ii) 背后的指数 $\tau_k$（§11.2 与附录 B）。因此，大筛法估计并不进入定理 1.1–1.4 的证明。

对有限的 $k$，§4 中出现的模只是近似地具有人们所希望的大小，而长于 $\Theta$ 的步长（在定理 2.3 中 $\Theta$ 必须小于 $\sqrt{k}$）不可用（附录 A 容许稍大的步长）。第二个限制被节省量 (ii) 吸收，这就是为什么在 (i) 中可以容忍正的 $b$；而平衡这两种效应就给出定理 1.1 中 $\sqrt{k}$ 阶的项（见 §2.2）。

所有证明都完整给出，包括论证中从 [12] 原样取来的部分，即纤维命题（§5）。因此，除 Weil 界、Vinogradov 中值定理 [5, 50]、(7.1) 中所引的 [11, 44] 的光滑 Weyl 和中值估计、§9.1 中所引的光滑 Weyl 和理论的结果 [7, 8, 34]、Weyl 和的经典理论、奇异级数与奇异积分 [35]，以及为定理 1.5 所需的 §11 中所引的 [10, 11] 的结果之外，本文是自足的。定理 1.1–1.5 还依赖于在一个显式闭表达式上于 $4964$ 个点处的求值，即对每个满足 $37\leqslant k\leqslant 5000$ 的 $k$ 求值一次；这在 §10.4 中讨论。

#### 1.3. 组织与记号（Organisation and notation）

显式界在 §2 中陈述。§§3–7 包含工具：光滑数上的和的分解、到整除 $m^k$ 的模的指数和、纤维命题、迭代不等式，以及来自光滑 Weyl 和中值的先验界。迭代在 §8 中借助一个势函数进行。§9 包含圆法的应用，先是对所有大的自然数，然后在 §9.3 中对几乎所有自然数；中值估计在 §9.4 中证明。所得的界在 §10 中求值，那里证明了定理 1.1、1.2、1.3 与 1.4。在 §11 中，我们回顾 Brüdern 与 Wooley 的两个 Weyl 型界，其中一个是大筛法估计，并把后者与推论 8.5 结合；这给出定理 1.5（§11.3）。这些界在本文的其他地方不被使用。一些注记收集在 §12 中。附录 A 包含 §1.1 末尾提到的那种精化；附录 B 把推论 8.5 当 $k\to\infty$ 时提供的容许指数列成表，并说明表中各条目的含义；附录 C 对 $7\leqslant k\leqslant 13$ 使用劣弧上的经典 Weyl 和；附录 D 讨论常数 $C_0^{\star}$ 的构成，以及指数和的进一步估计能在多大程度上降低它。

我们记 $e(x)=e^{2\pi ix}$，而 $e$ 表示自然对数的底；$\mathbb{T}=\mathbb{R}/\mathbb{Z}$；$\|x\|$ 是 $x$ 到最近整数的距离。字母 $p$ 表示素数，$v_p(q)$ 是 $p$ 在 $q$ 中的指数，符号 $(a,b)$ 表示最大公因数，$\varphi$ 是 Euler 函数。对实数 $Y\geqslant 1$ 与 $Z\geqslant 1$，我们用 $\mathcal{A}(Y,Z)$ 表示所有素因子都不超过 $Z$ 的自然数 $u\leqslant Y$ 的集合；这里允许 $Y<Z$。§3.1 的参数 $\gamma$ 与 $\varepsilon$ 在 §9 中选取；在 §4 中，由于那里的陈述对每个 $\varepsilon > 0$ 都成立，这一点被明确说明。隐含常数的依赖关系在 §3 末尾描述。主要记号收集在第 10 页的表中。

本文的工作是在作者受 NSF 基金 DMS-2502625 资助期间进行的。

**主要记号（Principal notation，原文第 10 页表）**

| 符号 | 含义 | 定义处 |
|---|---|---|
| $G(k)$，$G^+(k)$ | 对一切大的 $n$、以及对几乎所有 $n$ 所需的最小 $s$ | §1.1 |
| $\Lambda$，$C_0$ | $\Lambda=1.058004\ldots$ 且 $C_0=2+\log 9+2\Lambda=6.313234\ldots$ | (1.2), (1.3) |
| $\varsigma$；$\sigma$，$\theta^*$，$I$，$T$ | 完全和中的节省量；由它导出的函数 | 定义 2.1 |
| $\kappa$，$\varpi$，$\eta_k$ | 舍入损失；最大步长 $\Theta$ 的容许性 | 定义 2.2 |
| $R_k$，$C(h)$，$h_k$ | 定理 2.3 的界的其余项 | §2 |
| $\tau_k$，$y_k$，$W_k$ | Weyl 指数 $1/(9.027901k)$，以及相关项 | (2.3) |
| $B(k,\Theta)$，$\Theta^{\sharp}(k)$ | $G(k)\leqslant\lfloor kB\rfloor$；$\Theta$ 的选取 | §10.2 |
| $a_k$ | $a(a+4)=k$ 的正根 | 引理 10.4 |
| $\gamma$，$\varepsilon$，$\eta$，$R$，$L$ | 参数；$R=P^{\eta}$，$L=\log P$ | §3.1 |
| $\mathcal{A}(Y,Z)$，$f$ | 不含超过 $Z$ 的素因子的整数 $n\leqslant Y$；$f(\alpha)=\sum_{n\in\mathcal{A}(P,R)}e(\alpha n^k)$ | §3.1 |
| $\mathcal{W}(X)$，$F_a$ | 满足 $|a|\leqslant 1$、支集在 $\mathcal{A}(X,R)$ 上的函数 $a$；和 $\sum_n a(n)e(\alpha n^k)$ | §3.1 |
| $D(X,W)$ | $\sup_{a\in\mathcal{W}(X)}X^k\,\mathrm{meas}\{\alpha:|F_a(\alpha)|\geqslant X/W\}$ | §3.1 |
| $p_0$，$u(n)$，$\mathcal{D}$ | $p_0=L^3$；在 $(p_0,R]$ 中恰好整除 $n$ 一次的素数之积；模 | §3.2 |
| $\omega_1$，$C_1(J)$ | 一个模的素因子最大个数；§5 的一个常数 | §6 |
| $S$，$\vartheta$，$U$ | 到模 $q=X^U\mid m^k$ 的完全和，其中 $m=X^{\vartheta}$ | §4 |
| $\mathfrak{d}(t)$，$\Psi$ | 光滑 Weyl 和的指数；$\Psi(z)=2+\log((1-z)/z)$ | §7 |
| $\mathcal{G}$，$g$，$\Phi$ | 势函数；$g(z)=-z\mathcal{G}'(z)$；$\Phi(x,\lambda)\approx k\lambda\mathcal{G}(\lambda/x)$ | §8.1 |
| $u_{\Theta}$，$c_{\Theta}$ | 对 $0<z\leqslant u_{\Theta}$ 有 $\mathcal{G}(z)=\mathcal{G}(u_{\Theta})+c_{\Theta}\log(u_{\Theta}/z)$ | (8.4) |
| $a_*$ | 阶为 $k(\mathcal{G}(u_{\Theta})+a_*)$ 的矩的超出量至多 $X^b$ | (8.11) |
| $\mathfrak{M}(Q;Y)$，$\mathfrak{N}(Q;Y)$ | 高度至多 $Q$ 的弧；$\mathfrak{M}(Q;Y)\setminus\mathfrak{M}(\tfrac12 Q;Y)$ | §9.1 |
| $\mathfrak{m}(Q)$ | $\mathbb{T}\setminus\mathfrak{M}(Q;P)$ | §9.1 |
| $\Delta_u$，$\tau(k)$ | [7] 的容许指数与 Weyl 型指数 | §9.1 |
| $r$，$b$，$t$，$s$，$\nu$ | 阶 $r$、超出量 $P^b$、$t$ 个额外变量、$s=r+t$、$\nu=t\tau_k-b$ | (9.1) |
| $\delta_*$ | $\mathfrak{d}(2k)=0.27846\ldots$ | §11.1 |
| $\mathcal{G}_{\infty}$，$\mathfrak{d}_{\infty}(v)$ | $\mathcal{G}$ 的极限；阶为 $vk$ 的指数的极限 | §11.2 |
| $E^{\sharp}(k)$，$s_0^{\sharp}(k)$，$\chi_0$ | (11.3) 的指数 $\rho<1/E^{\sharp}(k)$；$E^{\sharp}(k)$ 的组成部分 | §11.3 |
| $\Lambda^{\star}$，$C_0^{\star}$ | $\Lambda^{\star}=1.050658\ldots$ 且 $C_0^{\star}=2+\log\frac{341}{41}+2\Lambda^{\star}=6.219627\ldots$ | (A.1) |
| $\varsigma^{\star}$；$\sigma_k$，$\theta_k$ | 带有实际舍入损失的节省量；由它导出的函数 | 定义 A.25 |
| $(\Psi^{\circ},\tau^{\circ})$ | 先验界与 Weyl 型指数，分两种情形 | §A.4 |
| $z_k$，$\Theta_k$，$Y_k(\Theta)$ | 对 $\tfrac94\leqslant\Theta\leqslant\Theta_k$ 有 $G(k)\leqslant\lfloor Y_k(\Theta)\rfloor+1$ | 定理 A.31 |
| $Y^{\flat}(k)$，$G^{\flat}(k)$，$\ell^{\flat}(k)$ | 由递推得到的界 $G(k)\leqslant G^{\flat}(k)$ 与 $G^+(k)\leqslant\ell^{\flat}(k)$ | §A.7 |
| $Y^{\mathrm{VW}}$，$G^{\mathrm{VW}}$，$\ell^{\mathrm{VW}}$ | 对 $7\leqslant k\leqslant 20$ 的同样对象，用 [38] 的表格 | §A.7 |
| $B^{\natural}(k)$，$\Theta^{\natural}(k)$，$E^{\natural}(k)$ | 由链得到的 $Y_k$ 的一个界；所用步长；$\|\alpha n^k\|$ 的指数 | §A.8 |
| $\mathcal{G}_{\infty}^{\star}$，$\mathfrak{d}_{\infty}^{\star}(v)$ | 同样的对象，以 $\varsigma^{\star}$ 代替 $\varsigma$ | §B.1 |

### 2. 显式界（The explicit bound）

#### 2.1. 陈述（Statement）

该界涉及一个函数 $\varsigma$，它衡量某些完全指数和中的节省量，以及由它导出的一些量。

**定义 2.1（节省函数）。** 对 $U\geqslant 1$ 令
$$\varsigma(U):=\begin{cases}
(2-U)/2, & 1\leqslant U\leqslant\tfrac32,\\[2pt]
(3-U)/6, & \tfrac32\leqslant U\leqslant\tfrac94,\\[2pt]
(4-U)/14, & \tfrac94\leqslant U\leqslant\tfrac{25}{8},\\[2pt]
(5-U)/30, & \tfrac{25}{8}\leqslant U\leqslant\tfrac72,\\[2pt]
\tfrac1{20}, & \tfrac72\leqslant U\leqslant\tfrac{15}{4},\\[2pt]
\dfrac{D+1-U}{(D+1)^2}, & D-\tfrac1D\leqslant U\leqslant\dfrac{(D+1)^2}{D+2},\quad D\geqslant 4,\\[2pt]
\dfrac{1}{(D+1)(D+2)}, & \dfrac{(D+1)^2}{D+2}\leqslant U\leqslant D+1-\dfrac{1}{D+1},\quad D\geqslant 4,
\end{cases}$$
其中 $D$ 表示整数。再令
$$\sigma(\theta):=\min_{1\leqslant U\leqslant\theta}\varsigma(U)\ \ (\theta\geqslant 1),\qquad
\theta^*(s):=\max\{\theta\geqslant 1:\sigma(\theta)\geqslant s\}\ \ (0<s\leqslant\tfrac12),$$
$$I(s):=\int_0^s\frac{\mathrm{d}t}{t\,\theta^*(t)}\ \ (0<s\leqslant\tfrac12),\qquad
T(\Theta):=I(\sigma(\Theta))\ \ (\Theta\geqslant 1).$$
在公共端点处的定义彼此一致，因此 $\varsigma$ 是连续的，且当 $U\to\infty$ 时 $\varsigma(U)\to 0$。最后两支的取值范围，当 $D=4,5,\ldots$ 依次取遍时，覆盖 $[\tfrac{15}{4},\infty)$；在这条半直线上，$\varsigma$ 交替地递减与保持不变。于是 $\varsigma$ 是非增的，从而 $\sigma$ 与 $\varsigma$ 重合；我们保留两个符号，因为这两个函数起着不同的作用。对 $U\geqslant\tfrac72$ 可以验证
$$\varsigma(U)=\max_{D\geqslant 4}\min\Big\{\frac{1}{D(D+1)},\ \frac{D+1-U}{(D+1)^2}\Big\},$$
这正是 $\varsigma$ 在 §4 中出现的形式。无论如何，$\sigma$ 连续、非增，满足 $\sigma(1)=\tfrac12$ 且 $\sigma(\theta)\to 0$，而 $\theta^*$ 是良定义且非增的。这些函数在 §10 中被显式化；特别地 $\theta^*(t)\asymp t^{-1/2}$，因此积分收敛，并且（引理 10.2）
$$I\big(\tfrac15\big)=\Lambda.\tag{2.1}$$
$\varsigma$ 的意义如下（引理 4.5）：若 $m$ 是无平方因子的数，由至多 $J$ 个超过 $k$ 的素数构成，且 $q=X^U$ 是 $m^k$ 的一个因子，$U>1$，则只要 $(a,q)=1$，就有
$$\sum_{n\leqslant X,\,(n,m)=1}e(an^k/q)\ll X^{1-\varsigma(U)+\varepsilon},$$
至多相差一个损失 $c(k,\varepsilon)^J$ 和一个依赖于 $m$ 大小的微小损失。在应用中 $J$ 是 $\log X/\log\log X$ 阶的，于是 $c(k,\varepsilon)^J=X^{o(1)}$。因此，当 $m\leqslant X^{\theta/k}$ 时，$X^{-\sigma(\theta)}$ 是对所有这类模可用的节省量；而 $\theta^*(s)$ 是保证得到节省量 $X^{-s}$ 的最大 $\theta$。

**定义 2.2（容许参数）。** 对 $\theta\geqslant 1$ 令
$$\kappa(\theta):=\begin{cases}
4, & \theta\leqslant\tfrac94,\\
8, & \tfrac94<\theta\leqslant\tfrac{25}{8},\\
\max\{10,\theta+4\}, & \theta>\tfrac{25}{8},
\end{cases}\qquad
\varpi(\theta):=\begin{cases}
\tfrac1{16}, & \theta\leqslant\tfrac{25}{8},\\
\tfrac1{20}, & \theta>\tfrac{25}{8},
\end{cases}$$
并令 $\eta_k(\theta):=\theta\kappa(\theta)/k$。实数 $\Theta$ 称为对 $k$ **容许的**，若
$$\Theta\geqslant\tfrac94,\qquad \Theta\leqslant\varpi(\Theta)k,\qquad \Theta(\Theta+4)<k.$$
对 $k\geqslant 37$，容许数构成一个区间，其左端点为 $\tfrac94$。其右端点在 $37\leqslant k\leqslant 49$ 时为 $k/16$，在 $50\leqslant k\leqslant 62$ 时为 $\tfrac{25}{8}$，在 $63\leqslant k\leqslant 319$ 时为 $k/20$，而当 $k\geqslant 320$ 时为 $a_k$，其中 $a_k$ 是 $a(a+4)=k$ 的正根（$a_k$ 点本身被排除）；$\tfrac{25}{8}$ 处的平台来自 $\varpi$ 的跳跃。由于 $\kappa$ 非减而 $\varpi$ 非增，容许的 $\Theta$ 满足
$$\theta\leqslant\varpi(\theta)k\qquad\text{且}\qquad \eta_k(\theta)\leqslant\eta_k(\Theta)<1\qquad(1\leqslant\theta\leqslant\Theta);\tag{2.2}$$
事实上，若 $\Theta\leqslant 6$ 则 $\eta_k(\Theta)\leqslant\tfrac12$，若 $\Theta>6$ 则 $\eta_k(\Theta)=\Theta(\Theta+4)/k$。数 $\Theta$ 将是迭代中所用的最大步长，而 $\eta_k(\theta)$ 界定了舍入对节省量 $\sigma(\theta)$ 造成的相对损失。要求 $\Theta\geqslant\tfrac94$ 是一个规范化条件，它使 §2.2 的两种情形保持区分（见 (8.3)）。按照 [7]，“容许”（admissible）一词也用于指数（§9.1），并在附录 A 中用于词；它修饰的对象表明所指的是哪一种含义。再令
$$R_k(\Theta):=\int_{9/5}^{\Theta}\frac{\mathrm{d}\big(-\log(1-\eta_k(\theta))\big)}{\theta},$$
$$C(h):=2+2\Lambda+\log\frac{45+6h-h^2}{(1-h)(5-h)}-\frac23\log\frac{15+2h}{15-3h}\qquad(0\leqslant h<1).$$
其中第一个是关于一个非减函数的 Riemann–Stieltjes 积分，该函数在 $\tfrac94$ 与 $\tfrac{25}{8}$ 处有跳跃；它的封闭形式由引理 10.4 给出。注意 $C(0)=C_0$。最后令
$$\tau_k:=\frac{1}{9.027901k},\qquad
y_k(\Theta):=\frac{(1-\eta_k(\Theta))\sigma(\Theta)}{2\tau_k},\qquad
W_k(\Theta):=\frac{2}{\Theta}\log y_k(\Theta).\tag{2.3}$$
数 $\tau_k$ 是光滑 Weyl 和在极端劣弧上 Weyl 型界中的指数；它由 Brüdern 与 Wooley [7, Lemma 7.1] 得到（另见引理 11.1）。注意当 $y_k(\Theta)<1$ 时 $W_k(\Theta)$ 为负。

**定理 2.3.** 设 $k\geqslant 37$，$\Theta$ 对 $k$ 容许，并令 $h_k:=\frac{36}{5(k-1)}$。则
$$G(k)\leqslant\Big\lfloor k\Big(C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta)\Big)\Big\rfloor+1.$$
此外 $kC(h_k)\leqslant C_0k+11$，于是 $G(k)\leqslant k\big(C_0-2T(\Theta)+2R_k(\Theta)+W_k(\Theta)\big)+12$。

依赖于 $\Theta$ 的三项是有限 $k$ 的效应：大于 $\Theta$ 的步长不被使用（$-2T$），模必须舍入（$2R_k$），而 §8 的势函数需要用到水平 $\tau_k$，前两项却只把它考虑到 $\tfrac12(1-\eta_k(\Theta))\sigma(\Theta)=y_k(\Theta)\tau_k$（$W_k$）。当 $y_k(\Theta)=1$ 时，即当最大步长可用的节省量是 Weyl 指数的两倍时，项 $W_k(\Theta)$ 消失；而界正是在这个 $\Theta$ 值附近最小。容许的 $\Theta$ 小于 $\sqrt{k}$。当 $\Theta=\lambda\sqrt{k}$ 且 $\lambda\in(0,1)$ 固定时，有 $T(\Theta)\sim 2/\Theta$，$R_k(\Theta)\sim k^{-1/2}\log\frac{1+\lambda}{1-\lambda}$，$W_k(\Theta)\ll 1/\Theta$，因此这三项都是 $k^{-1/2}$ 阶的；这导向定理 1.1（见 §10.3）。对 $37\leqslant k\leqslant 5000$，我们在显式的 $\Theta=\Theta^{\sharp}(k)$ 处计算该界；见 §10.2。

对于几乎所有自然数的表示，只要同余条件允许，一半数量的 $k$ 次幂就足够。回顾 §1 中 $G^+(k)$ 的定义。

**定理 2.4.** 设 $k\geqslant 37$，$\Theta$ 对 $k$ 容许，并设 $\ell$ 为整数，满足
$$\ell>\tfrac12 k\Big(C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta)\Big).$$
则存在数 $\delta>0$，具有下述性质。

(i) 设 $k$ 不是 $2$ 的幂。则除至多 $O(N^{1-\delta})$ 个例外外，所有自然数 $n\leqslant N$ 都是 $\ell$ 个自然数的 $k$ 次幂之和。特别地
$$G^+(k)\leqslant\Big\lfloor \tfrac12 k\Big(C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta)\Big)\Big\rfloor+1.$$

(ii) 设 $k$ 是 $2$ 的幂，并设 $j$ 为整数，$1\leqslant j\leqslant\min\{\ell,4k\}$。则除至多 $O(N^{1-\delta})$ 个例外外，所有满足 $n\equiv j\ (\mathrm{mod}\ 4k)$ 的自然数 $n\leqslant N$ 都是 $\ell$ 个自然数的 $k$ 次幂之和。特别地 $G^+(k)\leqslant\max\{\ell,4k\}$。

证明在 §9.3。对 $k=16$ 与 $k=32$，与第 (ii) 部分同类的结果是 [7, Theorem 9.2]。当 $k$ 是 $2$ 的幂且 $\ell<4k$ 时，第 (ii) 部分中的条件 $j\leqslant\ell$ 不能省略：整数 $n\equiv j\ (\mathrm{mod}\ 4k)$（$1\leqslant j<4k$）不是少于 $j$ 个 $k$ 次幂之和（引理 9.6）。

定理 2.3 与 2.4 背后的中值估计具有独立的意义，我们把它单独陈述。对 $Q\geqslant 1$，令 $\mathfrak{M}(Q;P)$ 表示所有 $\alpha\in\mathbb{T}$ 的集合，其中存在互素的整数 $a$ 与 $q$ 使 $1\leqslant q\leqslant Q$ 且 $|q\alpha-a|\leqslant QP^{-k}$，如 §9.1。

**定理 2.5.** 设 $k\geqslant 37$，$\Theta$ 对 $k$ 容许，并设 $s_1$ 为实数，满足
$$s_1>k\Big(C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta)\Big).$$
令 $\varrho^{\dagger}:=\min\{2,(s_1-k-5)/(2k)\}$。则存在仅依赖于 $k$、$\Theta$ 与 $s_1$ 的数 $\eta_1>0$ 与 $\nu_1>0$，具有下述性质。设 $0<\eta\leqslant\eta_1$，并令 $f(\alpha):=\sum_{n\in\mathcal{A}(P,P^{\eta})}e(\alpha n^k)$。则对所有实数 $s\geqslant s_1$ 与所有充分大的 $P$：

(i) 有 $\displaystyle\int_{\mathbb{T}}|f(\alpha)|^s\mathrm{d}\alpha\asymp P^{s-k}$。

(ii) 对 $Q\geqslant 1$ 有
$$\int_{\mathbb{T}\setminus\mathfrak{M}(Q;P)}|f(\alpha)|^s\mathrm{d}\alpha\ll P^{s-k}\big(Q^{-\varrho^{\dagger}}+P^{-\nu_1}\big).$$

隐含常数依赖于 $k$、$\Theta$、$s_1$、$s$ 与 $\eta$。

证明在 §9.4。有 $\varrho^{\dagger}>1.5$，因为 $s_1>4.19k$（§9.1）；且当 $s_1\geqslant 5k+5$ 时 $\varrho^{\dagger}=2$。对更小的阶 $s$，推论 8.5 给出形如 $P^{s-k+\Delta+\varepsilon'}$ 的界，其中 $\Delta$ 由 §8 的函数 $\mathcal{G}$ 决定，并且这些界对具有任意模不超过 $1$ 的系数的光滑数上的和一致成立；这样的界在定理 2.7 的证明中被用到。对于给定高度的弧，命题 9.3 给出 [7, Theorem 5.2] 类型的界。下述推论使 $s_1$ 的条件显式化；这里 $\Theta=\Theta^{\sharp}(k)$ 是 §10.2 中定义的数。

**推论 2.6.** 设 $k\geqslant 37$。当 $k\geqslant k_1$ 且 $(k_1,A_1,A_2)$ 为下表各列之一时，定理 2.5 的结论在 $\Theta=\Theta^{\sharp}(k)$ 与 $s_1=A_1k+A_2\sqrt{k}$ 下成立；在所有这些情形中 $\varrho^{\dagger}=2$。

| $k_1$ | 37 | 37 | 76 | 132 | 215 | 243 | 12500 |
|---|---|---|---|---|---|---|---|
| $A_1$ | 7.39 | $C_0$ | 7 | $C_0$ | $C_0$ | 6.5 | $C_0$ |
| $A_2$ | 0 | 7 | 0 | 4 | 3 | 0 | 2 |

对 $k\geqslant 5000$，它们在 $s_1=C_0k+1.572\sqrt{k}+4\log k+10$ 下成立。此外，对每个 $\varepsilon_0>0$ 存在数 $k_0(\varepsilon_0)$，使得对 $k\geqslant k_0(\varepsilon_0)$ 它们在 $\Theta=0.90478\sqrt{k}$ 与 $s_1=C_0k+(1.5712+\varepsilon_0)\sqrt{k}$ 下成立。

证明在 §10.3。

对于 $\alpha n^k$ 的小数部分，一般性陈述如下。回顾 $\|x\|$ 表示 $x$ 到最近整数的距离，且 $\tau_k=1/(9.027901k)$，于是 $4.5139505k=1/(2\tau_k)$。

**定理 2.7.** 设 $k\geqslant 37$，$\Theta$ 对 $k$ 容许，$b>0$，并设 $s_0\geqslant\tfrac52 k$ 为自然数，满足
$$2s_0>k\Big(C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta)\Big)-\frac{2k}{\Theta}\Big(1+\log\frac{9.027901\,\Theta\, b}{2}\Big).$$
设 $\rho$ 为实数，满足
$$\rho<\frac{1}{2s_0+(1+b)\cdot 4.5139505\,k}.$$
则存在数 $N_0$，使得对所有实数 $\alpha$ 与所有 $N\geqslant N_0$ 有 $\min_{1\leqslant n\leqslant N}\|\alpha n^k\|<N^{-\rho}$。

证明在 §11.3。数 $b$ 是 $f$ 的 $2s_0$ 阶矩被允许超出其预期大小的指数。除 $s_0$ 的舍入之外，最佳选择是 $b=4/(9.027901\Theta)$，此时函数
$$b\mapsto-\frac{2k}{\Theta}\log b+4.5139505\,bk$$
的导数消失。对这一选择，关于 $s_0$ 的条件右端第二项等于 $2(1+\log 2)k/\Theta$，且 $b\cdot 4.5139505k=2k/\Theta$。当 $\Theta$ 是 $\sqrt{k}$ 阶时，这给出的指数 $\rho$ 满足 $1/\rho=(C_0+4.5139505)k+O(\sqrt{k})$；它们在命题 11.7 中求值。

## 附：关于人工智能使用的声明（原文第 193–194 页）

> 本节位于正文末尾，是原文的「AI 使用声明」；Provenance 声明指出“the statement on AI use provides Claude's explanation of the interaction”，故一并译出，供读者核对 AI 参与情况。

**关于人工智能使用的声明。** 除 §1.0 由作者撰写之外，本论文的结果、证明、计算与文本，都是 Anthropic 开发的 AI 系统 Claude 在与作者的对话过程中产生的；作者在这段对话中：提出了该问题；提出了 §12.1 中所报告的中间系数的检验；提议利用变量的乘法结构，以 [7, Lemma 7.1] 的 Weyl 指数获得 [7, Theorem 5.2] 类型的估计；要求改进剪枝以达到常数 $2+\log 9+2\Lambda$；提议用这些新的中值估计（它们强于先前已知的光滑 Weyl 和中值估计）来导出劣弧上更强的估计（对这一问题的研究导致了 §11 以及引理 8.1(iv)、推论 8.5 与定理 2.3 的当前形式）；提议把整个论证写成针对整数 $mp_1\cdots p_J$ 的形式，其中素数取自单个二进区间 $(R,2R]$ 且 $m\leqslant R$；指出对数量与 $\log P$ 成正比的二进区间的并集（如 [6] 中那样）可以补回该集合密度中的对数损失（在本手稿第一版中）；询问能否以损失一个因子 $P^{\varepsilon}$ 为代价把该集合换成光滑数 $\mathcal{A}(P,P^{\eta})$，并指出 [8] 的优弧估计消除了这一替换看来会带来的限制（这导致了本版本）；指出 [11, Theorem 2.2] 给出所有实阶的光滑 Weyl 和中值，这导致了 (7.1) 与引理 7.1 的当前形式以及定理 2.3 中的 $+1$ 项；要求按照 [7] 回顾该问题的历史；提议把 $G^+(k)$ 的界（以 [7, §9] 为范本）及其对 $2$ 的幂的推论一并写出（定理 1.3 与 2.4）；注意到 §5 的论证与 Halász 和 Montgomery 的方法相似；提议借助 [44] 将其应用于 $\alpha n^k$ 的小数部分（定理 1.5 与 2.7）；要求把中值估计显式化，并把它记录为可供其他应用使用的工具（定理 1.4 与 2.5、推论 2.6）；建议 van der Corput 方法的近期增强应当在 $j$ 与 $k$ 小时改进引理 4.3，并要求查阅文献以减小 $C_0$（这导致了引理 A.9，附录 A 是应作者要求撰写的）；要求一个经审读且自足的阐述；要求附录 B 中的表格与容许指数图；要求对照 Brüdern 与 Wooley 的论文核查 §11，以便那里已证明的结果是被引用而不是重新证明（这导致了 §11 的当前形式）；要求把 Davidson 的预印本 [13] 用本论文的语言解释，并把其改进用于 $k\geqslant 5$ 的各附录；提供了 [36, 37, 38] 的许可指数表（这导致了引理 A.14、命题 A.15 与常数 $C_0^{\star}$、定理 A.36 到 $k\geqslant 6$ 的推广以及注记 A.44）；要求在命题 A.15 中使用长度至多 $10$ 的词；要求检查 Davidson 的报告 [14] 以求进一步改进（这导致了引理 A.11 与 A.12、节省函数中的函数 $\omega_D$，以及在 $\frac{41}{382}$ 处的区制改变）；提供了附录 C 的草稿，其中含有 $k=7$ 与 $k=13$ 的许可指数表及其验证，以供纳入（在当前的附录 C 中，该草稿被改编为适合本版本，加入了定理 C.13，并且 §C.7 与命题 C.17、C.18 的计算是程序的一部分）；提供了该论文的一个修订版，其中引理 4.4 证明中的初始项 $n_0$ 在长度约为 $2X$ 的区间上变化（这导致了定义 2.1 与 2.2 以及 §4 的当前形式，以及 $C_0$ 的当前值）；要求确定 [14] 中宣布的常数 $6.2197$ 是如何产生的，并在附录 A 中加以利用（这导致了引理 A.16 与 A.17 以及定义 A.25 中的数 (f)）；询问这里能否应用 van der Corput 方法的进一步改进，并要求证明并纳入其中最有希望者（这导致了引理 A.19–A.23、推论 A.24、定义 A.25 中的数 (g)，以及 $C_0^{\star}$ 的当前值）；询问对非常大的 $k$，情形是否会随 van der Corput 方法更复杂的变体而改善，并要求把这些观察总结在一个附录中（这导致了附录 D）；要求也记录下 [7, Theorem 5.2] 的类似物（这导致了命题 9.3）；要求对论文进行审读，然后根据审读报告修订（这导致了摘要的当前形式、引理 11.4(ii) 的完整证明、§10.4 末尾对计算的叙述，以及别处的更正与澄清）；并提供了 $k=13$ 的表格验证脚本（这导致了 §C.8 的证书与检查器，以及对表 16 的六个条目作了 $10^{-7}$ 的更正）。作者已核对了本手稿的数学论证，并对文本作了轻度编辑。若无 Claude Fable 5.2 与 Claude Opus 5.5 的慷慨协助，本手稿的完成将是不可能的。

## 引文原文摘录（供核对）

1. 摘要首句："Let $G(k)$ denote the least number $s$ such that every sufficiently large natural number is the sum of at most $s$ positive integral $k$-th powers."
2. Author comments："Obviously, these AI-assisted papers are not really worthy of formal publication."
3. Provenance statement："This manuscript was produced as the result of an extended conversation between the author and Anthropic's Claude AI tool."
4. Statement on the use of artificial intelligence 首句："With the exception of §1.0, which was written by the author, the results, proofs, computations and text of this paper were produced by Claude, an AI system developed by Anthropic, in the course of a conversation with the author..."
5. 定理 2.3 原文："Let $k\geqslant 37$, let $\Theta$ be admissible for $k$, and put $h_k:=\frac{36}{5(k-1)}$. Then $G(k)\leqslant\big\lfloor k\big(C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta)\big)\big\rfloor+1$."

## 译注与存疑

**一、术语选择。**

1. 原文用两个形近的希腊变体字母：$\varsigma$（varsigma，用于“节省函数”$\varsigma(U)$）与 $\varrho$（varrho，用于 $\varrho^{\dagger}$）。为免与 $\sigma$、$\rho$ 混淆，均保留原字形，不改为 $\sigma$、$\rho$。$\varsigma$ 一词按上下文译为“节省（量）”，$\varsigma$ 称“节省函数”（saving function）；$X^{-\varsigma(U)}$ 读作“节省量 $X^{-\varsigma(U)}$”。
2. “admissible”统一译“容许的”（容许参数、容许指数、容许的 $\Theta$）；“permissible exponents”（附录 C 及 [36–38] 的表格用语）译“许可指数”，以保留原文两个不同形容词的区分；文中已按对象标注英文原词。
3. “saving in complete sums”译“完全和中的节省量”；“complete exponential sums”译“完全指数和”；“fibre”译“纤维”；“pruning”译“剪枝”；“potential”译“势函数”；“height”（弧的高度）保留“高度”；“regime”依上下文译“情形/区制”（如 $41/382$ 处的区制改变）。
4. “excess”译“超出量”（如 $P^b$ 为超出量）；“implied constant / implied constants”统一译“隐含常数”。“Riemann–Stieltjes integral”保留人名并译“Riemann–Stieltjes 积分”。
5. 人名、机构、期刊、模型名一律不译（Wooley、Chow、Dietmann、Davidson、Brüdern、Vaughan、Vinogradov、Karatsuba、Hardy、Littlewood、Halász、Montgomery、Heilbronn、Danicic、Baker、Heath-Brown、Weil、Bessel、Poisson、van der Corput、Euler、OpenAI、GPT-6.2 Astra、Anthropic、Claude Fable 5.2、Claude Opus 5.5、Hexagon、NSF 等）；参考文献编号 [1]–[50] 原样保留，未译其条目。

**二、版本与日期（Hexagon 记录内部有细微不一致，已并列保留）。**

- Hexagon 页面版本行：“Version 2 / Nov 29, 2026 / CC BY 4.0”；版本历史：v1 · 112 pages（2026-11-28，Superseded）、v2 · 196 pages（Current · Dec 03, 2026）。
- 作者说明括注：“(v2 updated with enhancements 3rd December 2026)”。
- PDF 元数据：Producer pdfTeX-1.40.28，CreationDate 2026-12-04 05:51:26（CST），Pages 196。
- 我的判断：v2 于 11 月 29 日上线，12 月 3 日更新；题录中按“v1 11-28 / v2 11-29 发布 / v2 当前修订 12-03”并列记录，未强行统一。

**三、关键数字与公式的自查（逐项复算）。**

1. (1.2) 的级数 $\Lambda=\frac13\log 2+\frac14\log\frac{25}{9}+\frac15\log\frac75+\sum_{D\geqslant4}\frac{1}{D+1}\log\frac{D+1}{D-1}$ 复算得 $\Lambda=1.05800486\ldots$，与原文“$1.058004\ldots$”一致。
2. $C_0=2+\log 9+2\Lambda=6.31323430\ldots$，与原文“$6.313234\ldots$”一致；$\frac12C_0=3.15661715\ldots$（原文 3.156617）；$C_0+\frac12\cdot 9.027901=10.8271848\ldots$（原文 10.82718）。
3. $C_0^{\star}=2+\log\frac{341}{41}+2\Lambda^{\star}$（取 $\Lambda^{\star}=1.050658533$）$=6.21962747\ldots$，与原文一致；$C_0-C_0^{\star}=0.0936068\ldots$（原文 0.09360…）。
4. $G(37)\leqslant 273=\lfloor 37\cdot 7.3897\ldots\rfloor$：$37\times 7.3897=273.42$，取整为 273，自洽。
5. 定理 1.1–1.5 中所有常数（$7.81$、$7.38$、$7k$、$6.5$、$6.4$、$1.572$、$0.786$、$3.5$、$10.8272$、$0.04$、$11.33$、$11$、$1104$、$10851$、$1262.6$、$14928.8$、$2.5\cdot10^{-7}$、$10^{-3}$、$12\,000\,005$、$0.46$、$6.2224$、$6.219680$ 等）均按 PDF 逐字核对，未改动。
6. 定义 2.1 的分段函数在端点处连续（依次为 $1/2,\,1/4,\,1/8,\,1/16,\,1/20,\,1/30,\ldots$），与原文“在公共端点处的定义彼此一致”相符；最后两支的区间 $[D-\frac1D,\frac{(D+1)^2}{D+2}]$ 与 $[\frac{(D+1)^2}{D+2},D+1-\frac{1}{D+1}]$ 首尾相接，$D=4$ 时依次为 $[15/4,25/6]$、$[25/6,24/5]$。
7. 式 (2.1) $I(\frac15)=\Lambda$：按 $\varsigma$ 的分段反解 $\theta^*(t)$ 并逐段积分，$t\in(0,\frac15)$ 上的积分恰分成四部分：$t\in[\frac18,\frac15]$ 给 $\frac13\log 2$；$t\in[\frac1{16},\frac18]$ 给 $\frac14\log\frac{25}{9}$；$t\in[\frac1{20},\frac1{16}]$ 给 $\frac15\log\frac75$；$t\in(0,\frac1{20}]$ 的各 $D\geqslant4$ 分支给 $\sum_{D\geqslant4}\frac{1}{D+1}\log\frac{D+1}{D-1}$。四者之和正是 (1.2) 的 $\Lambda$，故 (2.1) 自洽（我做了这一分段解析核对，并用高精度求和验证了 $\Lambda$ 的值）。
8. “$4964$ 个点”= 对每个 $37\leqslant k\leqslant 5000$ 的 $k$ 求值一次：$5000-37+1=4964$，一致。
9. 定理 2.3 的第二式 $G(k)\leqslant k(C_0-2T(\Theta)+2R_k(\Theta)+W_k(\Theta))+12$ 原文本无取整号（与第一式的取整不同），我按原文照译；由 $kC(h_k)\leqslant C_0k+11$ 及 $\lfloor x\rfloor\leqslant x$ 可推得，故不是笔误。
10. 定理 2.4 与 §1.1 中出现的同余式均为 $n\equiv 4k\ (\mathrm{mod}\ 8k)$、$n\equiv j\ (\mathrm{mod}\ 4k)$（PDF 400 dpi 放大核对，$4k$、$8k$ 无上标）。

**四、原文疑似笔误/排版问题与处理。**

1. 原文 (2.1) 前的 $I(s)$、$\theta^*(s)$ 定义中，PDF 文本层把 $\mathrm{d}t$ 的上标、$\theta^*$ 的星号拆散，我已对照渲染页（第 12 页）复原：$\sigma(\theta)=\min_{1\leqslant U\leqslant\theta}\varsigma(U)$，$\theta^*(s)=\max\{\theta\geqslant1:\sigma(\theta)\geqslant s\}$，$I(s)=\int_0^s \mathrm{d}t/(t\theta^*(t))$。
2. $R_k(\Theta)$ 的原文为 $R_k(\Theta):=\int_{9/5}^{\Theta}\mathrm{d}(-\log(1-\eta_k(\theta)))/\theta$（文本层显示为“d − log…”，我已按 Riemann–Stieltjes 积分语义及渲染页核对为微分 $\mathrm{d}(\cdot)$；原文随后也明说它是关于非减函数的 Riemann–Stieltjes 积分）。
3. 定义 2.2 中 $\kappa(\theta)$ 的第二个分支点为 $\frac94$（文本层曾被误读为 $\frac49$，渲染页确认为 $\theta\leqslant\frac94$、$\frac94<\theta\leqslant\frac{25}{8}$），与此后“左端点为 $\frac94$”“$\Theta\geqslant\frac94$”一致。
4. Hexagon 页面（h1）的摘要文本把公式渲染成三重重复（如 “G(k)G(k)G(k)”），且次序有错乱；我以 PDF 首页摘要为准翻译，未受页面渲染影响。
5. 原文 §1.1 有一处“the term of order $\sqrt{k}$ in Theorem 1.1 becomes negative”，我译作“定理 1.1 中 $\sqrt{k}$ 阶的项变为负的”（初稿曾误作“$k$ 阶”，已改正）。

**五、AI 参与声明情况（客观记录，不加评论）。**

1. Hexagon 记录：Text origin: “A mix of human-written and AI-generated”；Human understanding: “some parts”；BibTeX note 进一步写明 “Some parts of this contribution, but not all, have been checked and understood by a human.”
2. 声明使用的 AI 工具：“Anthropic Claude Fable 5.2; Anthropic Claude Opus 5.5; Python Software Foundation Programming Language Python”。
3. Author comments 与 §1.0 含作者对 AI 时代发表环境的评论（“Obviously, these AI-assisted papers are not really worthy of formal publication.” 等），已逐字译出，未加改写或评论。
4. Provenance statement 与文末 Statement on the use of artificial intelligence 已全译；后者（第 193–194 页）列出作者在对话中的具体贡献（提出问题、提出若干检验与方向、要求若干改进等），译文按原文逐项对应，末尾两句为作者自述：“The author has checked the mathematical arguments of this manuscript and lightly edited the text. Its production would not have been possible without the gracious assistance of Claude Fable 5.2 and Claude Opus 5.5.”
5. 需注意：Provenance statement 说“Section 1.0 details the author's motivation”，但 §1.0 本身是由作者撰写的（文末声明明确 §1.0 除外）；两处表述并不矛盾，我在译文中未作调和。

**六、无法核实或需留意之处。**

1. “Claude Fable 5.2”“Claude Opus 5.5”“GPT-6.2 Astra”“Morley Davidson”等名称按原文保留，未作外部核实；Davidson 的 [13]、[14] 两篇文献（Hexagon 2612.00087、Hexagon 论文 dated 1st December 2026）我只按本文引用转述，未核对其原文。
2. 附录 A、C 的计算“已经过轻度核对（lightly checked）”系原文自述，无法独立验证；其“规模过大，无法由人类主导作详细核查”亦为原文表述。
3. 原文称 “[12] 未加证明地断言更精细推理给出 $G(k)\leqslant 8.4k$”，我只是照译，未核 Chow–Dietmann 原文。
4. 本文 §1.2 对 [12] 方法的转述涉及许多未在本次范围内展开的技术细节（纤维大筛法、Halász–Montgomery 论证等），译文严格依原文句式，未作补证或改写；若与其他各篇（Chow–Dietmann、Davidson）的译法不一致（如“smooth numbers”“fibre”“admissible exponent”的译名），以本译注所列统一表为准。
5. 本次范围止于 §2.2 之前；§2.2 及以后（含 §3–§12、附录 A–D、参考文献）未译，故定理 2.3–2.7 的证明细节未纳入。

# 文献三：Waring 问题中的线性界与受限矩

## 题录

- 原文标题：Linear bounds and restricted moments in Waring's problem
- 作者：Morley Davidson
- 出处与版本：arXiv:2611.38306v2 [math.NT]；首次提交日期 2026 年 11 月 27 日；修订版 v2 标注 2026 年 12 月 4 日（正文首页另标 "Revised 3 December 2026"，即 2026 年 12 月 3 日修订）；PDF 共 73 页。原文链接：https://arxiv.org/abs/2611.38306
- 分类/关键词：math.NT（数论）；原文未列关键词。
- 原文语言：英文

## 摘要（全译）

每个充分大的正整数都是三十个正七次幂之和。从 Vaughan 与 Wooley 的偶矩出发，我们得到阶为 $83/4$ 的光滑矩（smooth moment），并将其用于一个含 1 个普通根与 29 个标记根（marked roots）的劣弧（minor arcs）估计。对大的次数，我们证明 $\limsup_{k\to\infty} G(k)/k \le 6.216216301169$，并且当 $k \ge 10^{12}$ 时 $G(k) < 6.258k$。我们通过界定幂映射每个纤维（fibre）上大值的平方和，来估计对带标记素因子的整数求和的 Weyl 和的矩。Vinogradov 中值定理（Vinogradov's mean value theorem）与算术 van der Corput 变换控制所得的 Gram 矩阵。对 $k = 2^j$（$j \ge 3$），我们得到 $G_1(k) = 4k$，并对一系列较小的求和项个数计算了被表示整数的密度。对 $k \ge 21$，少于 $6.873k$ 个求和项即足够，且其根为无平方因子、并具有相同数目的素因子。对最小次数充分大的混合幂，倒指数和 $6.219572214$ 就足以表示所有大整数。从 $k$ 开始所需的连续指数个数为 $k$ 阶。对大的 $k$，标记矩（marked moments）给出：对 $\alpha \in \mathbb{R}$ 一致地有 $\min_{1\le n\le P}\lVert \alpha n^k\rVert \le P^{-1/(11.25k)}$。最后，有 $\gg A^{0.91709477}$ 个不超过 $A$ 的整数具有数量不断增多的表示：它们可表为三个正立方数之和，且三个根互不相同、均无平方因子。在半径为 $Z$ 的盒子中，使六变量 Fermat 三次曲面的对偶被某个素数 $p \in [L, 2L)$ 的平方整除的整向量个数为 $O_\eta\!\left(Z^6 L^{-\delta(\eta)}\right)$，其中 $1 \le L \le Z^{3/2-\eta}$，且对每个固定的 $0 < \eta < 3/2$ 有 $\delta(\eta) > 0$。临界范围 $L = Z^{3/2-o(1)}$ 仍未解决。完整的加权 Hooley–Manin 渐近式将给出三个正立方数之和的下密度大于 $0.09521$。

## 正文翻译

### 目录（Contents，原文第 1 页）

1. 引言（Introduction）——2
2. 标记根及其完全和（Marked roots and their complete sums）——4
3. 导子估计（Conductor estimates）——6
4. 纤维估计与矩递推（Fibre estimates and the moment recursion）——17
5. 线性系数（The linear coefficient）——19
6. 表示与例外集（Representation and exceptional sets）——26
7. 中间次幂（Intermediate powers）——28
8. 三十个七次幂（Thirty seventh powers）——30
9. 双线性和与殆素数根（Bilinear sums and almost-prime roots）——37
10. 联立对角方程（Simultaneous diagonal equations）——40
11. 逐点估计与小分数部分（Pointwise estimates and small fractional parts）——41
12. 混合幂与指数的算术级数（Mixed powers and arithmetic progressions of exponents）——44
13. 三个正立方数与六变量三次曲面（Three positive cubes and the six-variable cubic）——45
A. 数值证书与复现（Numerical certificates and reproduction）——71

### 1 引言（Introduction）

设 $G(k)$ 为使每个充分大的正整数都能表为至多 $s$ 个正整数 $k$ 次幂之和的最小整数 $s$。把 $G_1(k)$ 记为相应阈值，其例外集（set of exceptions）的自然密度（natural density）为零；把 $G^+(k)$ 记为给出正下密度的最小个数。Davenport 证明了 $G(4) = 16$ 与 $G_1(3) = 4$ [11, 10]。三个立方数在 $4, 5 \pmod 9$ 这些类上的障碍给出了后一断言中的下界。当陈述一个表示估计时，变量 $k$ 是固定的。隐含常数（implicit constants）以及估计开始生效的点可能依赖于 $k$。

Hardy 与 Littlewood 的圆法（circle method）把同余限制与表示的解析代价分离开来。Vinogradov 对光滑数（smooth numbers）的使用以及 Wooley 的有效差分法（efficient differencing）[37, 38] 降低了 $k\log k$ 阶界中的主系数。Brüdern 与 Wooley [3] 得到 $G(k) \le \lceil k(\log k + 4.20032)\rceil$。Chow 与 Dietmann [8, Theorem 1.1] 证明了 $G(k) \ll k$。他们的第一版在定理之后宣称 $G(k) \le 8.4k$，并给出了阶数界（$G(k) \ll k$）的细节。我们使用他们关于交错素数区间的构造以及他们的 Gram 矩阵论证。我们在每个纤维上保留量级，并直接迭代由此得到的矩估计。对相继差及其 Fourier 变换作补全，随后便给出一个明确的容许模数范围。Wooley 随后得到对每个 $k$ 都有 $G(k) < 6.43k$，以及极限系数 $6.2821\ldots$ [43, Theorems A.1–A.2]。对 Taylor 步长的素数倍取平均，并对 Taylor 系数对作补全，在 [12] 中给出了上系数 $6.219680188$。我们在同一对系数上把这两种操作结合起来。补全后的驻定同余把两个频率放到一条精确直线上，在这条直线上，三次驻相法（stationary phase）与算术差分给出进一步的节省。Bourgain、Demeter 与 Guth 的完整中值定理 [1]，以及 Wooley 通过嵌套有效同余给出的证明 [42]，被用于次数约化与中间幂估计。我们的若干数值界依赖于参数的选择，而我们并没有在每种情形下都寻求最佳选择。

在次数为七时，相关的增益来自非整数阶的全圆矩（full-circle moment）。两个相继的纤维估计在同一高度上适用，而最后应用一次 Hölder 不等式使表示在整个劣弧上保持不变。相应的计算从 Vaughan 与 Wooley 已发表的表格 [30, §9] 开始。

令 $C_\infty = 6.219572214$，$C_{\mathrm{new}} = 6.216216301169$。

> **定理 1.1.** 每个充分大的正整数都是三十个正七次幂之和。
>
> 此外，
> $$\limsup_{k\to\infty} \frac{G(k)}{k} \le C_{\mathrm{new}}.$$
>
> 还有 $G(k) \le \lfloor C_\infty k - \sqrt{k}\rfloor$ 对所有充分大的 $k$ 成立，并且当 $k \ge 10^{12}$ 时 $G(k) < 6.258k$。标记矩论证还给出对每个 $k \ge 1$ 都有 $G(k) < 6.873k$。表 1 记录了中间次数的界，并指出哪些界取自姊妹论文。

| $k$ | 早先的界 | $G(k)\le$ | $t$ |
|---|---|---|---|
| 7 | 31 | 30 | – |
| 8 | 39 | 38 | 20 |
| 9 | 47 | 43 | 23 |
| 10 | 55 | 50 | 26 |
| 11 | 63 | 57 | 29 |
| 12 | 72 | 64 | 33 |
| 13 | 81 | 70 | 36 |
| 14 | 89 | 77 | 39 |
| 15 | 97 | 83 | 42 |
| 16 | 105 | 90 | 46 |
| 17 | 113 | 97 | 49 |
| 18 | 121 | 104 | 52 |
| 19 | 129 | 110 | 56 |
| 20 | 137 | 117 | 59 |

表 1：中间次数的界。早先的界取自 [41, Theorem 1.1] 与 [3, Theorem 1.3]。$k = 9, 10$ 的「全目标」（all-target）条目使用 [35]。对每个列出的数值 $t$，本原局部可解类（primitive locally soluble classes）上的例外集都具有幂节省（power saving）。

例如，$k = 8$ 这一行给出关于八次幂的两个结论。每个充分大的正整数都是至多 38 个八次幂之和。用恰好 20 个求和项，仍能表示每个不超过 $N$、且在每个素数处都有本原局部表示（primitive local representation）的整数，只有 $O(N^{1-\epsilon})$ 个例外，其中 $\epsilon > 0$ 为某个数。

> **定理 1.2.** 对每个 $k \ge 21$，存在一个偶数 $S$，满足 $S + 1 < 6.873k$。可以选得使当 $k \ge 10^{12}$ 时 $S + 1 < 6.258k$，并且对所有充分大的 $k$ 有 $S + 1 \le C_\infty k - \sqrt{k}$。当 $t \ge S/2$ 时，除 $O_{k,t}\!\left(N^{1-\epsilon_{k,t}}\right)$ 个整数外，所有不超过 $N$、且处处都有本原局部表示的整数 $n$ 都是恰好 $t$ 个正 $k$ 次幂之和。这里，本原局部表示是指在给定的素数处含有一个单位（unit）求和项，且 $\epsilon_{k,t} > 0$。对 $8 \le k \le 20$，同样的断言从表 1 中标明的 $t$ 起成立。特别地，
> $$G_1(k) < 3.4365k \quad (k \ge 21,\ k \text{ 不是 } 2 \text{ 的幂}), \qquad G_1(2^j) = 4\cdot 2^j \quad (j \ge 3).$$

对不是 $2$ 的幂的充分大 $k$，$G_1(k)$ 的界可以换成 $C_\infty k/2$。若 $k = 2^j$，$j \ge 3$，且 $t$ 处于标明的、低于 $4k$ 的范围内，则用恰好 $t$ 个幂表示的整数 $n \le N$ 的个数为

$$\frac{t}{4k(1-2^{-k})}N + O_{k,t}\!\left(N^{1-\epsilon_{k,t}}\right). \tag{1}$$

同一个精确矩（sharp moment）给出 $G^+(k) \le S/2$ 对每个 $k \ge 21$ 成立，包括 $2$ 的幂。事实上，当 $t = S/2$ 时，标记集提供 $\gg P^t$ 个元组，而 (40) 把它们的碰撞数上界为 $O(P^{2t-k})$。Cauchy 不等式给出 $[1, tP^k]$ 中 $\gg P^k$ 个不同的和。

> **定理 1.3.** 设 $k \ge 21$，并按定理 1.2 取 $s = S + 1$。对每个 $\eta > 0$，存在 $c > 0$ 和一个整数 $\ell$，使得每个充分大的 $n$，只要它在每个素数 $p$ 处都能表为 $\mathbb{Z}_p$ 中 $s$ 个单位 $k$ 次幂之和，就能表为 $s$ 个正 $k$ 次幂之和，其根是恰好 $\ell$ 个素数的无平方因子乘积，且这些素数全都介于 $n^c$ 与 $n^\eta$ 之间。这些根可以取成两两互素的。此种有序表示的个数为 $\gg n^{s/k-1}(\log n)^{-s}$。当 $t = S/2 + 1$ 时，对每个 $A > 0$，相应的结论在 $O_A\!\left(N(\log N)^{-A}\right)$ 之外对局部可容许的目标 $n \le N$ 成立。

对所有充分大的 $n$，在 $s = S + 1$ 时同样的下界成立，其中无平方因子的根具有共同的固定数目 $\ell^*$ 个不同素因子，每个素因子或属于一个固定的有限集，或属于 $[n^c, n^\eta]$。在这个断言中，不同的根可以共享来自该固定集的素因子。

对 $2$ 的幂，Vaughan 得到 $G_1(8) = 32$，Wooley 得到 $G_1(16) = 64$ 与 $G_1(32) = 128$ [31, §2]。Brüdern 与 Wooley 给出了十六次幂与三十二次幂的算术级数估计（progression estimates）[3, Theorems 9.1 and 9.2]。公式 (1) 把密度计算推广到每个 $2^j$（$j \ge 3$）。

一份 2026 年 11 月 22 日的工作手稿用有效差分法报告了 $G(8) \le 38$ 与 $G(9) \le 46$ [13]。第 7 节中 $G(8) \le 38$ 与 $G(9) \le 44$ 的证明使用标记矩。更强的有理界 $G(9) \le 43$ 与 $G(10) \le 50$ 出现在 [35] 中。第 8 节给出新的七次幂界。

在第 9 节中，我们利用每个标记分解末尾那个不受限制的整数，过渡到殆素数根（almost-prime roots）。第 10 节把同一个精确矩用于若干个联立方程。第 11 节给出小分数部分的一致估计，第 12 节处理次数不同的指数。最后一节考虑稀疏得多的三个正立方数问题。

第 A 节为导子区间、矩递推及其数值代价提供可复现的有理证书。每个证书都使用下文证明的不等式。

**致谢。** 大约三十年前，作为密歇根大学（University of Michigan）的一名博士生，我有幸从 Robert Vaughan 和我的导师 Trevor Wooley 那里了解到 Waring 问题（Waring's problem，华林问题）。我至今仍感谢他们二位的教导与指引，也感谢他们在这个课题上写作的清晰与优美。在修订这份预印本时，我希望把其中的论证整理得更清楚，并给读者一些我在他们论文中所感受到的乐趣。

**生成式 AI 的使用。** OpenAI 的 ChatGPT（GPT-6）被广泛用于数学探索、证明的建立与完善、数值实验、证书的准备、Lean 形式化方面的协助、文献调研，以及手稿的起草与修订。作者对本文的数学论断、参考文献和最终内容承担责任。

## 引文原文摘录（供核对）

1. "Every sufficiently large positive integer is a sum of thirty positive seventh powers."
2. "For each $k \ge 21$ there is an even integer $S$ with $S + 1 < 6.873k$."
3. "The marked moment argument also gives $G(k) < 6.873k$ for every $k \ge 1$."
4. "OpenAI's ChatGPT (GPT-6) was used extensively for mathematical exploration, the development and refinement of proofs, numerical experimentation, preparation of certificates, assistance with Lean formalization, literature research, and drafting and revision of the manuscript."
5. "Some thirty years ago, as a doctoral student at the University of Michigan, I had the good fortune to learn about Waring's problem from Robert Vaughan and my advisor, Trevor Wooley."

## 译注与存疑

1. **版本与日期**：以 PDF（arXiv:2611.38306v2）为准。标题页日期为 "27 November 2026"，其下另有 "Revised 3 December 2026"；页边 arXiv 标注为 "arXiv:2611.38306v2 [math.NT] 4 Dec 2026"；PDF 共 73 页。题录照录这些信息，未合并或改写日期。源 .txt 由 PDF 转写时将上标压平（如 $10^{12}$ 作 1012、$2^j$ 作 2j、$C_\infty$ 作 C∞、$\epsilon_{k,t}$ 作 ϵk,t 等），译文已逐处对照 PDF 恢复为 LaTeX 上标。另需说明：.txt 中定理 1.2 行出现的孤立 "√" 实为**下一行**公式 "$C_\infty k - \sqrt{k}$" 的根号（PDF 中该字形跨行），原句 "$S + 1 < 6.873k$" 并无根号；已核对 PDF 第 3 页。原文第 1 页的目录（Contents）已按原样译出，置于「正文翻译」开头。
2. **"对每个 $k \ge 1$"**：原文（PDF 第 3 页）确为 "for every $k \ge 1$"，字号为正文字号、非上标，并非 "$k \ge 21$" 之误。论文正文 §7（原文第 30 页）又称 "For $1 \le k \le 6$ the bounds 1, 4, 7, 16, 17, 24 complete the all-degree assertion of Theorem 1.1"，可见这是论文有意为之的断言。此处按原文直译；它与古典已知小 $k$ 上界的关系，本译者未作独立数学核实。
3. **"all-target"**：表 1 说明中的 "all-target entries" 直译为「『全目标』条目」，并保留英文原词。结合正文 §7 "The two stronger all-target entries for $k = 9, 10$ in Table 1 follow from [35]"，它应指对所有目标整数成立的界（即 $G(k) \le 43$、$G(10) \le 50$ 两项），与只对几乎所有整数成立的 $t$ 列不同；原文未给定义，存疑。
4. **"companion paper"**：引言中 "the bounds taken from the companion paper" 直译为「取自姊妹论文的界」；原文未点名，据表 1 说明（$k=9,10$ 的条目使用 [35]）推测应指 [35]，但未在正文中补出编号，以免过度解读。
5. **"rational bounds"**：$G(9) \le 43$、$G(10) \le 50$ 被称为 "stronger rational bounds"，直译「更强的有理界」。结合第 A 节 "reproducible rational certificates" 与 §7 "rational updates"，应指由有理数证书（精确有理计算）得到的界，但原文未下定义，存疑。
6. **"progression estimates"**：Brüdern 与 Wooley 的 "progression estimates" 译作「算术级数估计」并保留英文原词；原文未说明指何种级数（表示所在的算术级数，或指数构成的级数），存疑。
7. **"sharp moment"**：译作「精确矩」；原文用以指在所需阶上已足够精确、不再有幂节省余量的矩估计。该词不在统一术语表内，特此说明。
8. **"completion"**：圆法语境中 completing sums 的通常译法「补全」；与之相关的 "complete sums" 译「完全和」（如 §2 标题）。译文按此区分。
9. **"smooth moment of order $83/4$"**：$83/4$ 保留原写法（即 $20.75$），PDF 摘要中为行内分数 $83/4$；正文第 30 页亦出现 $\mu(83/4) \le 14.2715994993$，可互相印证。
10. **"a reciprocal exponent sum of 6.219572214"**：译「倒指数和 $6.219572214$」。摘要未给出公式，按字面理解为各指数倒数之和（如 $\sum_i 1/k_i$）；具体所指以正文第 12 节为准，本次范围未及，存疑。
11. **"the number of consecutive exponents needed, starting at $k$, has order $k$"**：直译为「从 $k$ 开始所需的连续指数个数为 $k$ 阶」；原文摘要中仅此一句，未展开。
12. **"the dual of the six-variable Fermat cubic"**：直译「六变量 Fermat 三次曲面的对偶」；原文未说明「对偶」指对偶簇还是对偶方程，按字面处理。
13. **小 $k$ 数值**：原表为双栏并排（左栏 $k = 7$–$14$，右栏 $k = 15$–$20$），译文合并为一张 4 列表格，数值逐格核对。表 1 中 $k = 7$ 行的 $t$ 列为「–」（原文无值）；$k = 9$ 的 $G(k) \le 43$ 与正文「第 7 节证明 $G(9) \le 44$」并存（前者取自 [35] 的更强结果），并非笔误，均已按原文保留。
14. **AI 声明**：已逐字忠实翻译（"OpenAI's ChatGPT (GPT-6)"、"used extensively"、"assistance with Lean formalization"、"drafting and revision of the manuscript" 等表述均未改写）。本 PDF 的声明只提到 GPT-6；未出现其他模型名。声明后的责任句亦按原文译出。
15. **人名与机构**：Morley Davidson、Robert Vaughan、Trevor Wooley、University of Michigan、OpenAI、ChatGPT、Lean、Hooley–Manin、Fermat、Hardy、Littlewood、Vinogradov、Bourgain、Demeter、Guth、Cauchy、Hölder、Taylor、Fourier、Gram、Weyl、van der Corput 等均按统一术语表不译。
16. **未核实项**：译文中的全部数学结论（含 $G(k) < 6.873k$ 对所有 $k \ge 1$、$G_1(2^j) = 4\cdot 2^j$、公式 (1) 的密度、定理 1.3 的表示个数下界等）均只保证与原文表述一致，未作独立数学验证；原文内部前后引用（如 (40)、[31, §2]）亦按原文保留。

# 文献四：Waring 问题的一个改进的渐近系数

## 题录

- 原文标题：An improved asymptotic coefficient for Waring's problem
- 作者：Morley Davidson（Hexagon 记录中记为“Contributed by Morley Davidson”）
- 出处与版本：Hexagon 预印本，记录编号 hexagon:2612.00087v2（Hexagon 2612.00087v2）；PDF 封面题记“4 December 2026 (version 2)”。版本历史：v1 共 15 页，2026 年 12 月 1 日由 Morley Davidson 提交，为初始存档，已被取代；v2 共 30 页，2026 年 12 月 4 日提交为新版本，为当前版。DOI：未分配；ORCID：0009-0003-4657-8668；许可：CC BY 4.0；记录 URL：https://hexagonmath.org/2612.00087v2。
- 分类/关键词：math.NT — Number Theory（数论）；标签：Waring's problem；MSC 11P05。
- 原文语言：英文
- 出处记录的文本来源（Text origin）：“A mix of human-written and AI-generated”（中译：人类撰写与 AI 生成混合）。
- 人工理解标注（Human understanding）：“some parts”（中译：部分）；Hexagon 记录对该标签的说明为“Some parts of this contribution, but not all, have been checked and understood by a human.”（中译：本贡献的某些部分，但不是全部，已经过人类的检查与理解。）
- AI 参与声明（Provenance statement，原文逐字照录）：“AI used: GPT-Astra 6.2 (Ultra, 30 minutes of mathematical research time)”。中译（逐字）：AI 使用：GPT-Astra 6.2（Ultra，30 分钟数学研究时间）。
- 使用的工具（Tools used）：OpenAI — ChatGPT，版本 6.2 Astra。
- Hexagon 记录 BibTeX 的 note 字段（原文照录）：“Contributor credit: Morley Davidson. Text origin: A mix of human-written and AI-generated. Some parts of this contribution, but not all, have been checked and understood by a human. Declared AI tools: OpenAI ChatGPT 6.2 Astra”。中译：贡献者署名：Morley Davidson。文本来源：人类撰写与 AI 生成混合。本贡献的某些部分（但不是全部）已经过人类的检查与理解。声明的 AI 工具：OpenAI ChatGPT 6.2 Astra。
- 备注：Hexagon 记录页面顶栏显示“Version 2 / Dec 01, 2026 / CC BY 4.0”，与版本历史栏的“v2 … Current Dec 04, 2026”以及 PDF 封面的“4 December 2026 (version 2)”不一致，见“译注与存疑”。

## 摘要（全译）

设 $G(k)$ 表示足以表示每个充分大的正整数所需的、正整数的 $k$ 次幂的最少个数。我们得到
$$\limsup_{k\to\infty} G(k)/k \le 6.216216301169.$$
把 Taylor 平移在素数倍数（prime multiples）上取平均，并完成对接近的系数对（close coefficient pairs）的计数，给出了第一个导子剖面（conductor profile）。四次 Fourier 估计（degree-four Fourier estimate）的一条精确支撑线（supporting line）锐化了精细剖面的尾部。这一方法还给出自七次起小 $k$ 的新界；一个分数阶光滑矩（fractional smooth moment）连同两次缩短（shortenings）给出 $G(7)\le 30$。我们给出直到二十次的固定次数界，并把它们与在数域上一致的界作比较。

## 正文翻译

### 1 引言（Introduction）

在 2026 年 11 月 22 日提交给 arXiv 的一篇预印本中，Chow 与 Dietmann [5] 证明了 $G(k)\ll k$，给出了 Waring 问题（Waring's problem）中第一个仅随 $k$ 线性增长的上界，终于改进了长期以来的 $k\log k$ 型界。如果暂且抛开同余障碍，最小的可能隐含常数是多少？

为了在所有指数之间作比较，记 $C=\limsup_{k\to\infty}G(k)/k$。在 11 月 27 日提交给 arXiv 的一篇预印本中，我们通过估计一个受限 Weyl 和的大值，得到 $C\lessapprox 6.873$ [6, 定理 1.1]。与此同时，11 月 29 日，Wooley 在 Hexagon 上发布了一篇预印本；通过在 Gram 矩阵元素的估计中保留两个 Taylor 系数，他得到 $C\lessapprox 6.283$ [16, 附录 A]。我们是在 11 月 30 日得知他的预印本的；同一天，我们自己的预印本于美国东部时间（EST）晚上 8 点出现在 arXiv 上。Waring 问题早先的一些进展相隔数十年。这一次，若干改进则在几天之内相继出现。本报告本身就是这种超现代、由 AI 驱动的现象之一例；当前这一修订版同样如此。

事实上，这是我在二十四小时内经历的第二次这种反转。早上，我收到一位数论之外的人士的来信，其 AI 改进了我最近发布在 GitHub 上的、关于 $\zeta(3)$ 无理性指数的上界。读完那封邮件后 45 分钟内，我就得以回信，给出了一项有相当实质内容的进一步改进。我所做的全部事情，就是请我的 AI 把我们的想法结合起来。当 Waring 问题上发生几乎相同的事情时，我不得不笑出声来。看到如此古老的问题上的界接连得到改进、且彼此只相隔几个小时，确实让人感到一种真正的好笑。这正是我此刻就发出这份报告的部分原因。当然，我可以再给 AI 几个小时，但到那时我可能要回复更多来信了！

本报告除第一节之外几乎全部由 AI 撰写，谨以 Wooley 关于一项集体努力（a community effort）的邀请之精神呈上 [16, p. 2]。对于 $k>3$，期望是把 $G(k)$ 的上界大幅拉近到 $2k+1$，甚至或许在每当同余条件允许时就达到它。第一版处理的是极限系数。在固定次数下，一次节省必须用同一组标记根（marked roots）的选择来覆盖整个振幅范围。下文七次幂与八次幂的论证说明了这一要求。

有一个实验似乎值得一试。把原问题与早先的文献交给若干个研究组，但故意让他们所用的 AI 系统拿不到最新的优化成果。给不同模型看同样的改进，它们可能都会被引回同一个证明。我们怀疑，在这些条件下进行的有针对性的搜索，会更有可能找到通往线性界的另一条路径，或许还能沿这条路把系数压低得多得多。

这里的出发点相当具体。Wooley 在 [16] 的注 A.28 中特别指出了同时含有素数的一次幂与更高次幂的模。[6, 命题 3.3] 的算术 B-过程（arithmetic B-process）已经适用于这样的模。

**定理 1.** 有 $C\le 6.216216301169$。

表中前三行显示：当两篇预印本的估计被直接使用时，它们能带我们走多远。其余各行给出 §4–§7 的论证所带来的增益。全部六个上界都向上舍入到三位小数。§2 说明极限导子计算如何给出 $G(k)$ 的一个估计。

| 所用的估计 | $C$ 的上界 |
|---|---|
| Wooley 的双系数估计与原始差分线 | 6.283 |
| 使用指数对 $(1/9, 13/18)$ 的 Wooley 估计 | 6.270 |
| 使用深度至 25 的算术指数对的 Wooley 估计 | 6.258 |
| 以双系数估计作为变换的输入 | 6.257 |
| 素数乘子估计与这些变换结合 | 6.233 |
| 素数乘子估计以及系数对计数中的相消 | 6.220 |

第一版 [7] 中的计算给出 $C\le 6.219680188$。Wooley 12 月 3 日的修订版预印本给出系数 $6.219627\ldots$，并附有一个显式的次级项 [17, 定理 A.1]。[8] 中的精细构造给出 $6.216216302$。§9 使用其中一个 Fourier 估计的精确支撑线得到定理 1。对于有限次数，按时间顺序的比较如下。

**表 1：对所有充分大的合格目标（eligible targets）的上界。箭头从期刊中的界（journal bound）指向此处引用的、截至 2026 年 12 月 3 日其他作者给出的最佳界。在数域一列中，$\Gamma^*_k=\sup_K\Gamma_{0,K}(k)$ 是一致本原局部宽度（uniform primitive local width）。**

| $k$ | 早先的 $G(k)$ | 本文的 $G(k)$ | $G_K(k)$，所有 $K$ | 来源与日期 |
|---|---|---|---|---|
| 5 | 17 | 17 | 17 | Vaughan–Wooley 1995; F2 |
| 6 | 24 | 24 | 24 | Vaughan–Wooley 1994; F2 |
| 7 | 31 | **30** | 30 | Wooley 2016; C3, F4 |
| 8 | 39 → 37 | 37 | 38 | Wooley 2016; W3; R1, F2 |
| 9 | 47 → 44 | **43** | 44 | Wooley 2016; W3; F2 |
| 10 | 55 → 50 | 50 | 50 | Wooley 2016; W3; F2 |
| 11 | 63 → 57 | **56** | 60 | Wooley 2016; W3; R1, F2 |
| 12 | 72 → 63 | **62** | $\max(66,\Gamma^*_k)\le 229$ | Wooley 2016; W3; R1, F2 |
| 13 | 81 → 69 | 69 | 72 | Wooley 2016; W3; R1, F2 |
| 14 | 89 → 76 | **75** | $\max(80,\Gamma^*_k)\le 110$ | Brüdern–Wooley 2023; W3; R1, F2 |
| 15 | 97 → 82 | 82 | 86 | Brüdern–Wooley 2023; W3; R1, F2 |
| 16 | 105 → 88 | 88 | $\max(94,\Gamma^*_k)\le 320$ | Brüdern–Wooley 2023; W3; R1, F2 |
| 17 | 113 → 95 | **94** | 100 | Brüdern–Wooley 2023; W3; R1, F2 |
| 18 | 121 → 101 | **100** | 106 | Brüdern–Wooley 2023; W3; R1, F2 |
| 19 | 129 → 107 | 107 | 114 | Brüdern–Wooley 2023; W3; R1, F2 |
| 20 | 137 → 113 | 113 | $\max(120,\Gamma^*_k)\le 421$ | Brüdern–Wooley 2023; W3; R1, F2 |

这些期刊中的界来自 Vaughan 与 Wooley、Wooley，以及 Brüdern 与 Wooley [10, 11, 15, 2]。W3 是 Wooley 12 月 3 日的公开修订版 [17, 表 9 与表 14]。R1 表示作者 12 月 1 日的经典估计，用 §11 的证书证明；F2 表示 12 月 2 日公开的 Waring–Siegel 预印本 [8]。C3 表示 [6] 的替代稿（replacement）中经典的七次幂证明，于 12 月 3 日提交。证明见 §10。F4 表示作者 12 月 4 日未发表的在数域上的推广。在该行中，F2 给出 31。粗体的经典条目改进了早先的经典界。在九次时，有理界 43 已经出现在 F2 中。在 12、14、16、20 次处的最后几个不等式给出了对所有数域取最大值时的显式上界；其推导见 §12。

### 2 一个导子估计及其代价（A conductor estimate and its cost）

设 $X$ 为长度尺度，$m$ 是若干标记素数（marked primes）的无平方因子乘积，且 $q\mid m^k$。对于固定的 $k$，标记素数的个数有界，而这些素数随 $X$ 趋于无穷。置 $U=\log q/\log X$。函数 $s(U)$ 度量下式中的节省：
$$\sum_{\substack{n\in I\\ (n,m)=1}} e^{2\pi i a n^k/q} \ll_{k,\varepsilon} X^{1-s(U)+\varepsilon} m^{C_1}, \qquad (a,q)=1,\ |I|\le X.$$
隐含常数可能依赖于标记的个数以及那份有限的估计清单。这里重要的是 $m$ 的指数 $C_1$。在任何固定的导子区间上，它与 $k$ 无关，因此在 $m\le X^{M/k}$ 的一步中，对于固定的 $M$，因根式（radical）而失去的指数趋于零。正交性（orthogonality）处理 Gram 矩阵中 $q\le X$ 的那部分。

对于 $U\ge 1$，我们取 $s$ 为正、连续、分段仿射且非增。在紧区间上，当 $k\to\infty$ 时，我们能以任意小的损失达到这一节省。在某个整数截断之外，我们使用 §8 的两条线。

设 $u_0+s(u_0)=2$，$t_0=s(u_0)$。这里用到的所有剖面的斜率都在 $[-1/2,0]$ 中，且 $s(1)=1/2$，故 $u_0$ 唯一。于是
$$C \le \max\{4,\,C(s)\},\qquad C(s)=2+\log\frac{2-t_0}{t_0}+2\int_{u_0}^{\infty}\frac{-s'(U)}{U s(U)}\,dU. \tag{1}$$
这里 $s'(U)$ 表示在开仿射片段上的导数。其中的 $4$ 是为所有 $k$ 的本原局部可解性（primitive local solubility）而设的。本注记中的所有系数都超过 4。

**(1) 的推导。** 设 $E_r$ 表示大小为 $X^{r-k+E_r}$ 的标记 $r$ 次矩中的一个可容许超出量（admissible excess），并允许通常的任意小指数损失。记 $d=E_r/k$。对于 $1<L<M$，在 $1\le U\le M$ 上严格大于 $2z$ 的一致导子节省给出
$$E_{r+2}\le\max\{0,\,(1-L/k)E_r,\,E_r-2z\}. \tag{2}$$
矩递推 [6, 引理 4.1 与命题 4.2] 中有两项贡献。在每个纤维（fibre）上，Gram 估计控制水平 $X^{1-z}/2$ 处的大值的平方和，而取补的值则提供因子 $X^{-2z}$。该证明只要求在所指区间上有一致地超过 $2z$ 的节省。因此我们可以自由使用下文建立的任何导子估计。

对于初始矩，取 $d_0=t_0/u_0$。Wooley 的光滑偶次矩估计给出 $E_{r_0}/k\le d_0$，其中 $r_0/k\to 1-d_0-\log d_0$ [14, 引理 2.1]。它为何适用于标记根呢？在偶次时，该矩通过正交性来计数解，而标记根构成光滑根的一个子集。这一 $r_0$ 的选法还满足 $r_0\ge k+2$。

取定充分大的 $R$。当 $2z$ 略低于 $s(U)$、$L$ 略低于 $U$ 时，(2) 中每单位 $r/k$ 的减少量趋近于 $\frac{1}{2}\min\{Ud,s(U)\}$。当 $d=s(U)/U$ 时这两个量相等，而这一选择使最小值达到最大。在 $[u_0,R]$ 上，这一关系把 $d$ 连续且严格递减地参数化。为了得到严格的近似，在 $U$ 中取有限网格，并在 $L$、$2z$ 中用 $(1-\delta)U$、$(1-\delta)s(U)$ 替换 $U$、$s(U)$。单调性保证每个网格点处都覆盖 $[1,U]$；并且对所有充分大的 $k$，根式损失都落在余裕之内。对于由此得到的有限最大值 $V(d)=\frac{1}{2}\max_i\min\{L_i d,2z_i\}$，(2) 的每一步都使 $1/V$ 的积分朝任一固定停止水平下降至少 $2/k$，直到最后一步为止。在这个紧的正值区间上作一致逼近，再令 $\delta\downarrow 0$，就得到极限代价
$$2\int_{s(R)/R}^{d_0}\frac{dx}{s(U(x))}=\frac{2}{u_0}-\frac{2}{R}+2\int_{u_0}^{R}\frac{-s'(U)}{U s(U)}\,dU.$$
由于 $u_0=2-t_0$，加入种子项后，$1-d_0-\log d_0+2/u_0$ 就变成 $2+\log((2-t_0)/t_0)$。

为论证导子范围无界，取任一超出被修改部分的整数 $R\ge 300$，并在 $k\to\infty$ 时保持它固定。在 $R$ 处有 $s(R)=1/[R(R+1)]$。[6, §5, 引理 5.1 的证明] 中的增长导子估计使我们能以 $z=1/(14M^2)$、$R\le M\le H=\sqrt{k}/8$ 以及 $L=bM$ 继续，其中 $b=99999/100000$。在 $R$ 以下的导子处，由于 $M/k\le 1/(8\sqrt{k})$，所有这些检验都保持固定前缀的节省，至多相差 $o_k(1)$。在 $R$ 处的切换在归一化阶（normalized order）上花费 $O(1/R)$。随后的速度与 $d^{2/3}$ 成正比，直到上限 $H$，因此从 $d\asymp R^{-3}$ 起算的积分代价也是 $O(1/R)$。到达上限后，沿线性分支下行到 $d^*=16/[k^{3/2}(\log k+8.1)]$，额外代价为 $O(\log\log k/\sqrt{k})$。

现在取偶整数 $a=2\lceil 8\sqrt{k}\rceil$，便给出 $E_r<a\rho$，其中 $\rho^{-1}=k(\log k+8.02113)$。在允许 $r\ge 4k+4$ 之后，[6, §6] 中的劣弧估计、优弧裁剪（major-arc pruning）与局部可解性给出 $G(k)\le r+a+1$。除这一局部阈值之外，所增加的阶的代价为 $o(k)$。先令 $k\to\infty$，再令 $R\to\infty$，即证明了 (1)。

### 3 由一对指数对得到的增益（A gain from one exponent pair）

对于 $D\ge 3$，Wooley 的推论 A.10 给出极限节省
$$w_D(U)=\frac{\max\{0,\ \min(1,\ 2U/(D+1),\ D+1-U)\}}{D(D+1)}.$$
连同补全（completion）与三条迭代差分线，它们的最大值就是 [16, (A.5)] 中的 $\sigma_W$。对于整数 $D\ge 4$ 且 $D\le U\le D+1$，它为
$$\sigma_W(U)=\max\left\{\frac{D+1-U}{D(D+1)},\ \frac{1}{(D+1)(D+2)}\right\}. \tag{3}$$
由 [6, 命题 3.3]，每个算术指数对（arithmetic exponent pair）$(\kappa,\lambda)$ 提供一条额外的直线 $1-\lambda-\kappa(U-1)$。只考虑其中一对。把 ABAA 从右到左作用于 $(1/2,1/2)$ 得到 $(1/9,13/18)$，因而得到直线 $(7-2U)/18$。在 $U=2$ 与 $U=13/5$ 之间，它严格位于旧剖面之上：在该区间内，$\sigma_W$ 先沿 $(3-U)/6$ 一直到 $9/4$，之后沿 $(4-U)/14$。在两个端点处，两剖面相交，取值分别为 $1/6$ 与 $1/10$。这一区间上的增益可以手工算出。

设 $s(U)=aU+b>0$ 于 $l\le U\le h$，且 $a<0$，则对 (1) 中积分的贡献为
$$\frac{-2a}{b}\log\left(\frac{s(l)h}{s(h)l}\right). \tag{4}$$
平坦片段（flat pieces）的贡献为零。在这个例子中，旧的种子 $u_0=9/5$ 保持不变。$C(s)$ 的精确减少量为
$$\frac{2}{3}\log\frac{3}{2}+\frac{1}{2}\log\frac{13}{9}-\frac{4}{7}\log\frac{13}{6}=0.01234966885\ldots.$$
允许一个更大的有限指数对线（pair lines）集合，就给出表中的第三行。接下来的几节给出其余各行所用的额外估计。

## 引文原文摘录（供核对）

1. “Let G(k) denote the least number of positive integral kth powers sufficient to represent every sufficiently large positive integer.”（摘要首句）
2. “This report, written almost entirely by AI beyond the first section, is offered in the spirit of Wooley's invitation to a community effort [16, p. 2].”（§1 第 4 段首句）
3. “Theorem 1. One has C ≤ 6.216216301169.”（§1）
4. “All six upper bounds are rounded upwards to three decimal places.”（§1，$C$ 的上界表之后）
5. “For s(U) = aU + b > 0 on l ≤ U ≤ h with a < 0, the contribution to the integral in (1) is … Flat pieces contribute zero.”（§3，(4) 及其后一句）

## 译注与存疑

1. **术语选择**：“conductor”译“导子”，“conductor profile”译“导子剖面”，“marked primes / marked roots / marked moments”译“标记素数 / 标记根 / 标记矩”，“profile”译“剖面”，“supporting line”译“支撑线”，“exponent pair”译“指数对”，“pair lines”译“指数对线”，“differencing lines”译“差分线”，“completion”在 §3 语境中译“补全”，“eligible targets”直译“合格目标”（指待表示的整数，原文用 target），“radical”译“根式”，“uniform primitive local width”译“一致本原局部宽度”，“normalized order”译“归一化阶”，“secondary term”译“次级项”，“shortenings”译“缩短”（原文未在译段内展开，故不译作“降维”），“flat pieces”译“平坦片段”，“seeds”译“种子（项）”。首次出现的术语均附英文原词。

2. **数字与公式核对**：已用 PDF 逐页（第 1–5 页正文）核对 txt 转写中错位的公式。公式 (1)–(4)、§2 的 Weyl 和式、极限代价式、§3 的 $w_D(U)$ 式均按 PDF 版面还原；关键数字 $6.216216301169$、$6.873$、$6.283$、$6.270$、$6.258$、$6.257$、$6.233$、$6.220$、$6.219680188$、$6.219627\ldots$、$6.216216302$、$0.01234966885\ldots$、$b=99999/100000$、$z=1/(14M^2)$、$H=\sqrt{k}/8$、$\rho^{-1}=k(\log k+8.02113)$、$d^*=16/[k^{3/2}(\log k+8.1)]$、$a=2\lceil 8\sqrt{k}\rceil$、$s(R)=1/[R(R+1)]$、$u_0=9/5$，以及表 1 全部 16 行数值，均逐字照录。对 §3 的精确减少量又做了独立数值复核：$\frac{2}{3}\log\frac{3}{2}+\frac{1}{2}\log\frac{13}{9}-\frac{4}{7}\log\frac{13}{6}\approx 0.012349668858$，与原文 $0.01234966885\ldots$ 一致；并按 (4) 式分别计算旧剖面两段与新剖面一段的贡献，所得三项与原文完全吻合。

3. **原文疑点（版本日期）**：Hexagon 记录页面顶栏作“Version 2 / Dec 01, 2026”，版本历史栏作“v2 … Current Dec 04, 2026”，PDF 封面作“4 December 2026 (version 2)”。本文件正文按 PDF 封面与版本历史栏记录为 12 月 4 日，并在题录中保留三者原样。

4. **原文疑点（“In that row F2 gives 31.”）**：“该行”指代不明确：表 1 中 $k=7$ 行的“来源与日期”列为“Wooley 2016; C3, F4”，未列 F2；按上下文推测指 $k=7$ 行（F4 给出 30，而 F2 给出 31），但原文未明说。译文照录“在该行中，F2 给出 31”。

5. **原文疑点（粗体条目）**：表 1 原文说明“Bold classical entries improve on the earlier classical bounds.”；纯文本转写丢失粗体信息，本文件据 PDF 字体还原：$k=7,9,11,12,14,17,18$ 行的“本文的 $G(k)$”列分别为 **30、43、56、62、75、94、100**。

6. **原文疑点（排版歧义）**：§2 中“at level X^{1−z}/2”按版面读作 $X^{1-z}/2$；“ρ−1”按上标读作 $\rho^{-1}$；“$2z$、$2z_i$”与“$L$、$L_i$”等记号均沿用原文。若句法上另有合理读法，以 PDF 版面为准。

7. **原文指代**：§1“the two preprints”（两篇预印本）指 [6]（作者 11 月 27 日预印本）与 [16]（Wooley 11 月 29 日 Hexagon 预印本）；译文中保留“两篇预印本”。

8. **AI 声明情况**：Hexagon 记录标注文本来源为“A mix of human-written and AI-generated”，人工理解为“some parts”；Provenance statement 仅一行“AI used: GPT-Astra 6.2 (Ultra, 30 minutes of mathematical research time)”；正文 §1 自述“除第一节之外几乎全部由 AI 撰写”。以上均按要求逐字/照录翻译，未作改写、弱化或评论；Hexagon 页面的标签文字与 BibTeX note 亦原文照录。

9. **未能核实的内容**：未联网核对参考文献 [2]–[17] 的具体内容（本译段只涉及引用编号与题名转述）；“ABAA”“arithmetic B-process”“Waring–Siegel 预印本”等原文在译段内未展开定义，按原样保留。

10. **翻译范围**：本文件覆盖源 PDF 第 1–5 页的正文，从标题页、摘要到 §3 结束，止于 §4 “Averaging over the Taylor step” 之前；§1 的 $C$ 上界表与表 1 均已全译，§4 及以后未译。


# 文献五：Waring 问题（华林问题）：一篇综述

## 题录

- 原文标题：Waring's Problem: A Survey
- 作者：R. C. Vaughan（脚注 1）；T. D. Wooley（脚注 2）
- 出处与版本：2002 年；本地文件 `wps.pdf`（pdfTeX-0.13d 生成，PDF 1.2，Letter 版式，正文 40 页；PDF 元数据 CreationDate 为 Tue Feb 26 00:54:00 2002 CST），另有由该 PDF 转出的纯文本 `wps.txt`（1724 行）。据任务说明，此 PDF 取自 Purdue 主页（Wooley 个人主页）上的版本。PDF 内未印期刊/文集出处与页码，本译本不作推测补全。
- 分类/关键词：原文未见 AMS 分类号，亦未列关键词。
- 原文语言：英文
- 作者脚注：
  1. Research supported by NSF grant DMS-9970632.（研究由 NSF 批准号 DMS-9970632 资助。）
  2. Packard Fellow, and supported in part by NSF grant DMS-9970440.（Packard Fellow，部分研究由 NSF 批准号 DMS-9970440 资助。）

## 摘要（全译）

原文没有摘要：标题页之后直接进入 §1 The Classical Waring Problem。此处如实说明，不代拟摘要；原文也没有关键词与 AMS 分类号。

## 正文翻译

### 1　经典的 Waring 问题（The Classical Waring Problem）

> "Omnis integer numerus vel est cubus, vel e duobus, tribus, 4, 5, 6, 7, 8, vel novem cubis compositus, est etiam quadrato-quadratus vel e duobus, tribus, &c. usque ad novemdecim compositus, & sic deinceps."
>
> ——Waring [150, pp. 204-5]。
>
> "每个整数或是一个立方，或是两个、三个、……、九个立方之和；每个整数也或是一个平方的平方，或是至多十九个这样的数之和；如此类推。"
>
> ——Waring [152, p. 336]。

据推测，用现代记号来说，Waring 借此表达的是：对每个 $k \ge 3$，都存在数 $s$，使得每个自然数都是至多 $s$ 个自然数的 $k$ 次幂之和；并且这样的数中最小的那一个数 $g(k)$ 满足 $g(3)=9$、$g(4)=19$。

到 19 世纪末，人们只知道对有限多个 $k$ 值 $g(k)$ 存在。关于这些工作的记述见 Dickson [48]；据我们所能查明，到 1909 年，已知 $g(k)$ 对于 $k=3,4,5,6,7,8,10$ 存在，但对任何更大的 $k$ 都不知道（当然，按 $g(k)$ 定义的自然推广，Lagrange 已于 1770 年证明 $g(2)=4$）。然而，自 Hilbert [69] 证明 $g(k)$ 对每个 $k$ 确实存在开始，20 世纪见证了这一问题的近乎完全解决。记 $[x]$ 为不超过 $x$ 的最大整数，并记 $\{x\}$ 为 $x-[x]$。由于许多数学家的共同努力，我们现在知道

$$g(k)=2^k+[(3/2)^k]-2,$$

只要

$$2^k\{(3/2)^k\}+[(3/2)^k]\le 2^k.\qquad(1.1)$$

若 (1.1) 不成立，则

$$g(k)=2^k+[(3/2)^k]+[(4/3)^k]-\theta,$$

其中 $\theta$ 为 2 或 3，视

$$[(4/3)^k][(3/2)^k]+[(4/3)^k]+[(3/2)^k]$$

是等于还是超过 $2^k$ 而定。

已知（Kubina & Wunderlich [85]）只要 $k\le 471{,}600{,}000$，条件 (1.1) 就成立；Mahler [91] 已证明例外至多有有限多个。要对所有 $k$ 完成证明，只须知道 $\{(3/2)^k\}\le 1-(3/4)^{k-1}$。Beukers [3] 已证明：只要 $k>5{,}000$，就有 $\{(3/2)^k\}\le 1-a^k$，其中 $a=2^{-0.9}=0.5358\ldots$；Dubitskas [49] 把这一结果略微改进为 $a=0.5769\ldots$，只要 $k$ 充分大（相关估计另见 Bennett [1]）。一个与 $g(k)$ 的求值相关的问题如今几乎有了定论。记 $g_r(k)$ 为具有下述性质的最小整数 $s$：每个自然数都是集合 $\{1^k,r^k,(r+1)^k,\ldots\}$ 中至多 $s$ 个元素之和。那么 Bennett [2] 已证明：当 $4\le r\le (k+1)^{1-1/k}-1$ 时，有

$$g_r(k)=r^k+[(1+1/r)^k]-2.$$

顺便说一句，在转入 Waring 问题的现代形式之前，或许值得指出：在《Meditationes Algebraicæ》1782 年版中，Waring 作了一处增补：

> "confimilia etiam affirmari possunt (exceptis excipiendis) de eodem numero quantitatum earundem dimensionum."
>
> ——Waring [151, p. 349]。
>
> "类似的规律（exceptis excipiendis）也可就任意同次数的量按相应方式定义的个数加以断言。"
>
> ——Waring [152, p. 336]。

若能确切知道 Waring 心中所想的是什么，那将会很有意思。这一点，连同紧接该评论之后的一些观察，提示：对于比 $k$ 次幂更一般的多项式，他已经意识到某种局部条件可以在决定表示何时出现时发挥作用。

### 2　现代问题（The Modern Problem）

$g(k)$ 的值由前三个或四个 $k$ 次幂的特殊行为所决定。一个更具挑战性的问题是：对 $k\ge 2$，函数 $G(k)$ 的值是多少——它是使每个*充分大*（sufficiently large）的数都是至多 $t$ 个正整数的 $k$ 次幂之和的最小整数 $t$。函数 $G(k)$ 只在两个 $k$ 值上被确定，即 Lagrange 于 1770 年证明的 $G(2)=4$，以及 Davenport [30] 证明的 $G(4)=16$。关于 $G(k)$ 的已知成果，大部分是通过 Hardy–Littlewood 方法这一途径获得的。该方法的源头是 Hardy 与 Ramanujan [64] 一篇关于分拆函数（partition function）的著名论文。该文（第 7.2 节）还简要讨论了将自然数表示为固定个数的整数平方和的问题；而且几乎毫无疑问，正是其中所描述的方法启发了 Hardy 与 Littlewood 后来的工作。

目前我们关于函数 $G(k)$ 的知识仍远不能令人满意。如果不去坚持要求所有充分大的数都能以某种指定形式表示，而是改为要求*几乎所有*（almost all）数（按自然密度（natural density）的意义）都能这样表示，那么情况会有所改善。记 $G_1(k)$ 为使几乎每个数 $n$ 都是至多 $u$ 个正整数的 $k$ 次幂之和的最小整数 $u$。函数 $G_1(k)$ 已在五个非平凡情形下被确定，具体如下：

| 来源 | 结论 |
|---|---|
| Davenport [29] | $G_1(3)=4$ |
| Hardy and Littlewood [62] | $G_1(4)=15$ |
| Vaughan [121] | $G_1(8)=32$ |
| Wooley [155] | $G_1(16)=64$ |
| Wooley [155] | $G_1(32)=128$ |

（当然，结论 $G_1(2)=4$ 是经典的。）

### 3　$G(k)$ 的一般上界（General Upper Bounds for $G(k)$）

$G(k)$ 的第一个显式一般上界，即

$$G(k)\le (k-2)2^{k-1}+5,$$

是由 Hardy 与 Littlewood [61] 得到的（在 [58] 与 [59] 中只陈述了 $G(k)$ 的存在性，尽管已经清楚，他们的方法原则上给出了一个显式上界）。在 Hardy 与 Littlewood [62] 中，这被改进为

$$G(k)\le (k-2)2^{k-2}+k+5+[\zeta_k],$$

其中

$$\zeta_k=\frac{(k-2)\log 2-\log k+\log(k-2)}{\log k-\log(k-1)}.$$

多年来，为降低这一上界有过相当多的活动；下面的表 1 列出了 $G(k)$ 的一些上界，它们很可能是在其发表之时所已知的最佳上界，至少对充分大的 $k$ 而言是如此。

| 文献 | 上界 |
|---|---|
| Vinogradov [136] | $32(k\log k)^2$ |
| Vinogradov [137][139] | $k^2\log 4+(2-\log 16)k\ (k\ge 3)$ |
| Vinogradov [135] [138] [140] [143] | $6k\log k+3k\log 6+4k\ (k\ge 14)$ |
| Vinogradov [147] | $k(3\log k+11)$ |
| Tong [114] | $k(3\log k+9)$ |
| Jing-Run Chen [24] | $k(3\log k+5.2)$ |
| Vinogradov [148] | $2k(\log k+2\log\log k+O(\log\log\log k))$ |
| Vaughan [124] | $2k(\log k+\log\log k+O(1))$ |
| Wooley [155] | $k(\log k+\log\log k+O(1))$ |

表 1. $G(k)$ 的一般上界

这份列表并不详尽。特别地，Vinogradov 在 1934 年至 1947 年间有一长串论文；更详细的情况，读者可参阅 I. M. Vinogradov 的英国皇家学会讣告（见 Cassels and Vaughan [23]）。

这份列表的最后一项已由 Wooley [159] 进一步改进，由此得到估计

$$G(k)\le k(\log k+\log\log k+2+O(\log\log k/\log k)),$$

对较大的指数 $k$，这仍然是可得到的最尖锐的估计。

## 引文原文摘录（供核对）

1. "It is presumed that by this, in modern notation, Waring meant that for every $k\ge 3$ there are numbers $s$ such that every natural number is the sum of at most $s$ $k$-th powers of natural numbers and that the smallest such number $g(k)$ satisfies $g(3)=9$, $g(4)=19$."
2. "A much more challenging question is the value, for $k\ge 2$, of the function $G(k)$, the smallest number $t$ such that every sufficiently large number is the sum of at most $t$ $k$-th powers of positive integers."
3. "where $\theta$ is 2 or 3 according as $[(4/3)^k][(3/2)^k]+[(4/3)^k]+[(3/2)^k]$ equals or exceeds $2^k$."
4. "There has been considerable activity reducing this upper bound over the years, and Table 1 below presents upper bounds for $G(k)$ that were probably the best that were known at the time they appeared, at least for $k$ sufficiently large."
5. "The last entry on this list has been refined further by Wooley [159], and this provides the estimate $G(k)\le k(\log k+\log\log k+2+O(\log\log k/\log k))$ that remains the sharpest available for larger exponents $k$."

## 译注与存疑

1. **翻译范围**：按任务要求，本次只译题录与 §1 The Classical Waring Problem、§2 The Modern Problem、§3 General Upper Bounds for $G(k)$（含 Table 1），止于 §4 Cubes 之前。该综述其余部分（§4 Cubes 至 §17 Open Problems and Conjectures，以及文末参考文献 [1]–[159]）不在本次翻译范围，此处不译、不概述。
2. **摘要与题录**：原文无摘要、无关键词、无 AMS 分类号；题录各字段据 PDF 首页、PDF 元数据（CreationDate 2002-02-26 00:54:00 CST，40 页）与任务说明（2002 年、出自 Purdue 主页）填写。PDF 内未印出版出处（期刊/文集名与页码），故未补写；"2002" 亦与 PDF 生成日期一致。
3. **作者脚注**：原文首页两条脚注均为资助信息，已并入题录并附英文原文；其中 "Packard Fellow" 为称号，未译。
4. **记号**：原文中 $[x]$ 表示不超过 $x$ 的最大整数（非区间记号），$\{x\}=x-[x]$ 表示小数部分；$G(k)$、$g(k)$、$G_1(k)$、$g_r(k)$ 等符号一律保留。公式 (1.1) 的编号按原文保留。
5. **$\theta$ 的表述存疑**：原文 "where $\theta$ is 2 or 3 according as $[(4/3)^k][(3/2)^k]+[(4/3)^k]+[(3/2)^k]$ equals or exceeds $2^k$" 中，两分情形与 $\theta=2/3$ 的对应关系未逐项写明。译文按字面处理为"视其是等于还是超过 $2^k$ 而定"；若按常规读法，等于时取 $\theta=2$、超过时取 $\theta=3$，此对应系译者按字面顺序的理解，原文未明言，存疑。
6. **拉丁引文**：第二处拉丁引文中的 "confimilia" 系照录原 PDF（该词疑为 "consimilia" 的排印误植，或旧体长 s 的转写，未改）；"quadrato-quadratus" 按字面译作"平方的平方"（即四次方），"novemdecim" 即十九。"exceptis excipiendis" 为拉丁语，义近"应予例外者除外"，正文括号内照录原文。
7. **表 1 排版核对**：原表无表头，左列为文献（右对齐）、右列为上界。为 Markdown 展示，此处补"文献 | 上界"两列表头，逐项内容照录。已用 300 dpi 栅格图逐行核对，确认：第一条为 $32(k\log k)^2$；第二条文献号连写作 [137][139]、上标为 $k^2$（不是 $2k$），界为 $k^2\log 4+(2-\log 16)k\ (k\ge 3)$；第三条文献号分写作 [135] [138] [140] [143]；"Jing-Run Chen" 为人名罗马化（陈景润），按"人名不译"保留原文。原表各行末尾的逗号在表格中省略。原文该表所在句"...at least for $k$ sufficiently large"跨页（"at least for"在表前、"$k$ sufficiently large"在表后），译文将全句补全于表前，特此说明。
8. **$G_1(k)$ 列表排版**：原文该处为无编号的两列对齐列表（左列来源、右列结论，各行以逗号分隔），本译本改为两列表格，五组数值 $4,15,32,64,128$ 与来源编号已逐一核对；原文 $G_1(2)=4$ 以括注形式置于列表之后，译文保持同一位置。
9. **关键数字自查**：$k\le 471{,}600{,}000$；$k>5{,}000$；$a=2^{-0.9}=0.5358\ldots$；Dubitskas 的 $a=0.5769\ldots$；$4\le r\le (k+1)^{1-1/k}-1$；$g_r(k)=r^k+[(1+1/r)^k]-2$；$G(k)\le (k-2)2^{k-1}+5$；$G(k)\le (k-2)2^{k-2}+k+5+[\zeta_k]$；$\zeta_k=\frac{(k-2)\log 2-\log k+\log(k-2)}{\log k-\log(k-1)}$；$G(k)\le k(\log k+\log\log k+2+O(\log\log k/\log k))$；年份 1770、1782、1909、1934、1947；节号 7.2。以上均与 PDF 原文逐字核对。
10. **术语说明**：partition function 译"分拆函数"（组合数学惯用译法）；natural density 译"自然密度"；Hardy–Littlewood method 译"Hardy–Littlewood 方法"；"square of a square" 按字面译"平方的平方"；人名、机构名（Vinogradov、Tong、Jing-Run Chen、Kubina & Wunderlich、Dubitskas、Beukers、Bennett、Mahler、Davenport、Hilbert、Lagrange、Hardy、Ramanujan、Dickson、Cassels、Vaughan、Wooley）与 NSF 均保留原文。原文 "rôle" 带扬抑符，译作"作用"。
11. **AI 参与声明**：本文是 2002 年的综述（据 PDF 元数据日期 2002-02-26），原文中没有任何生成式 AI 参与或 AI 辅助的声明，也没有致谢段落，仅有两条资助脚注（见题录）。此处客观记录，未作改写或添加评论。
12. **其他存疑**：原文 "the first three or four $k$-th powers" 未列举具体是哪几个 $k$ 次幂（按上下文当指 $1^k,2^k,3^k,4^k$ 一类最初几项），译文按字面保留"前三个或四个 $k$ 次幂"；原文 "Taken with some of the observations which immediately follow the remark, suggest" 中主谓数的不一致（"suggest"）照原意译为复述性的"提示"。


# 附录

## 附录 A　术语表（英—中对照）

| 英文 | 中译 | 备注 |
|---|---|---|
| Waring's problem | Waring 问题（华林问题） | 首次出现用全称 |
| perfect $k$-th powers | 完全 $k$ 次幂 | 即正整数的 $k$ 次幂 |
| $g(k)$ | $g(k)$ | 不译符号；定义为「每个自然数」都适用的最小项数 |
| $G(k)$ | $G(k)$ | 不译符号；定义为「每个充分大整数」都适用的最小项数 |
| $G_1(k)$ | $G_1(k)$ | 例外集自然密度为零的类似阈值 |
| $G^+(k)$ | $G^+(k)$ | 正下密度的类似阈值 |
| sufficiently large | 充分大 | |
| order of magnitude | 阶（数量级） | |
| implied constant | 隐含常数 | |
| circle method | 圆法 | |
| Hardy–Littlewood method | Hardy–Littlewood 方法 | |
| major arcs / minor arcs | 优弧 / 劣弧 | 首次出现附英文 |
| Weyl sum | Weyl 和 | |
| smooth Weyl sums | 光滑 Weyl 和 | |
| smooth numbers | 光滑数 | 素因子都不超过某个小幂的数 |
| Vinogradov's mean value theorem | Vinogradov 中值定理 | |
| mean value estimate | 中值估计 | |
| efficient differencing | 有效差分法 | |
| diminishing ranges | 递减区间法 | |
| exponential sum | 指数和 | |
| Gram matrix | Gram 矩阵 | |
| fibre | 纤维 | |
| large sieve | 大筛法 | |
| Farey fractions | Farey 分数 | |
| conductor | 导子 | |
| Taylor shift / Taylor coefficients | Taylor 平移 / Taylor 系数 | |
| marked roots / marked moments | 标记根 / 标记矩 | |
| squarefree | 无平方因子 | |
| asymptotic formula | 渐近公式 | |
| natural density | 自然密度 | |
| exceptional set | 例外集 | |
| primitive local representation | 本原局部表示 | |
| locally soluble | 局部可解 | |
| almost all | 几乎所有 | |
| powers of two | $2$ 的幂 | |
| Hölder's inequality / Cauchy's inequality | Hölder 不等式 / Cauchy 不等式 | |
| stationary phase | 驻相法 | |
| arithmetic van der Corput transformations | 算术 van der Corput 变换 | |
| power map | 幂映射 | |
| numerical certificate | 数值证书 | |
| supporting line | 支撑线 | |
| conductor profile | 导子剖面 | |
| exponent pair | 指数对 | |
| arithmetic exponent pair | 算术指数对 | |
| Lean formalization | Lean 形式化 | |
| fractional parts | 小数部分 | |
| $\ll,\ \gg,\ \asymp,\ O,\ o,\ \sim$ | 原样保留 | Bachmann–Landau 与 Vinogradov 记号 |

## 附录 B　版本差异与原文勘误说明

以下差异均在原文中真实存在；本译文一律「照录原文、另加说明」，不擅自合并或修正。

1. **arXiv:2611.38306 的页面摘要与 PDF（v2）不一致。** arXiv 页面与 API 的记录摘要仍是较早版本的内容（$\limsup G(k)/k\le 6.87205868$、倒指数和 $6.873$、小分数指数 $12.04k$），而 2026-12-04 的 PDF v2 已把摘要与定理更新为 $\limsup G(k)/k\le 6.216216301169$、倒指数和 $6.219572214$、小分数指数 $11.25k$。文献三译文以 **PDF v2** 为准；引用时应注明版本，避免把两个摘要混用。
2. **Hexagon:2611.01301 的日期三种写法并存**：页面版本行作「Version 2 / Nov 29, 2026」；版本历史栏作「v2……Current Dec 03, 2026」；作者说明末尾作「v2 updated with enhancements 3rd December 2026」。文献二题录三者并列。
3. **Hexagon:2612.00087 的日期三种写法并存**：页面版本行作「Version 2 / Dec 01, 2026」；版本历史栏作「v2……Current Dec 04, 2026」；PDF 封面作「4 December 2026 (version 2)」。v1 为 15 页（2026-12-01），v2 为 30 页（2026-12-04）。文献四题录三者并列。
4. **文献三内部 $G(9)$ 的两个数**：表 1 列 $G(9)\le 43$（注明取自 [35]），而摘要与第 7 节证明的是 $G(9)\le 44$。原文如此，并非翻译笔误。
5. **文献一 Remark 1.2 的「若干投稿」**：原文称「此后 arXiv 与 Hexagon 上已出现若干关于该常数的投稿」，但未给编号或作者；译文不补。
6. **文献一 v1 与 v2 的常数说法**：v2 的 Remark 1.2 说初版只给出非显式界 $G(k)\ll k$；而文献三转述 [12] 时提到「未加证明地断言 $G(k)\le 8.4k$」、按所选参数隐含常数为 $12\,000\,005$。这些说法来自不同版本的转述，本文件按各自原文照译并注明来源，不作统一。
7. **文献四中 $6.216216302$ 与 $6.216216301169$**：前者出现在「[8] 中的精细构造给出」一句，为原文的另一写法（末位不同）；后者是定理 1 的数值。两者均照录。
8. **文献五（2002 年综述）**：原文无摘要、无关键词、无 AMS 分类号、无 AI 声明；有两条 NSF/Packard 资助脚注。PDF 元数据生成日期为 2002-02-26。

## 附录 C　五篇文献题录汇总

| | 标题 | 作者 | 出处 | 版本/日期 | 链接 | AI 参与（原文声明） |
|---|---|---|---|---|---|---|
| 文献一 | A linear bound in Waring's problem | Sam Chow、Rainer Dietmann | arXiv:2611.29821 | v1 2026-11-22；v2 2026-12-05 | https://arxiv.org/abs/2611.29821 | 「The work was carried out by GPT-6.2 Astra, rewritten by the authors, and proof-read by GPT-6.2 Astra.」；OpenAI「ChatGPT for Academic Researchers」资助 |
| 文献二 | Explicit linear bounds in Waring's problem | Trevor D. Wooley | Hexagon:2611.01301 | 页面「Version 2 / Nov 29, 2026」；版本历史 v2「Dec 03, 2026」；v1 112 页 | https://hexagonmath.org/2611.01301 | 与 Anthropic Claude（Fable 5.2、Opus 5.5）的长期对话产物；作者核对数学论证并轻度编辑；附录计算轻度核对 |
| 文献三 | Linear bounds and restricted moments in Waring's problem | Morley Davidson | arXiv:2611.38306 | v1 2026-11-27；v2 2026-12-04 | https://arxiv.org/abs/2611.38306 | OpenAI ChatGPT（GPT-6）广泛用于探索、证明、数值实验、证书、Lean 形式化、文献调研、起草修订；作者承担责任 |
| 文献四 | An improved asymptotic coefficient for Waring's problem | Morley Davidson | Hexagon:2612.00087 | 页面「Version 2 / Dec 01, 2026」；版本历史 v2「Dec 04, 2026」；PDF「4 December 2026 (version 2)」 | https://hexagonmath.org/2612.00087 | 「AI used: GPT-Astra 6.2 (Ultra, 30 minutes of mathematical research time)」 |
| 文献五 | Waring's Problem: A Survey | R. C. Vaughan、T. D. Wooley | 2002 年综述（取自 Purdue 主页 Wooley 个人主页） | PDF 元数据 2002-02-26；40 页 | https://www.math.purdue.edu/~twooley/publ/2002%20wps.pdf | 无（2002 年文本） |

## 附录 D　照片文字转写

**视频画面（繁体原文）**：

> 最多準用幾個？
>
> $n=\square^k+\square^k+\cdots+\square$（$n$ 下注「正整數」）
>
> 才能保證每個數都夠用

**评论区（繁体原文）**：

> （已由 @myth-543 置顶）
> @myth-543 · 6小時前
> 資料來源：
> https://arxiv.org/abs/2611.29821
> https://hexagonmath.org/2611.01301
> https://arxiv.org/abs/2611.38306
> https://hexagonmath.org/2612.00087
> https://www.math.purdue.edu/~twooley/publ/2002%20wps.pdf
>
> 翻譯成中文（中国）

> @zandrawaoo5777 · 3小時前
> 數學家比以前更忙.
>
> 翻譯成中文（中国）

