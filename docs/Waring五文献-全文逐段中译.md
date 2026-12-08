# Waring 问题五文献：全文逐段中译（附照片说明、背景与时间线）

> 照片「資料來源」所列五份文献（最新版本）的**全文逐段中译**；中文（中国大陆）。参考文献保留英文原文（不译）。下载与核对时间：2026-12-08。

**目录**

- 〇、照片内容与任务
- 一、背景：Waring 问题中的 g(k) 与 G(k)
- 二、五篇文献是什么、什么关系
- 三、关键数字速查（含版本）
- 四、AI 参与与「數學家比以前更忙」
- 五、翻译原则与范围说明（全文版）
- 文献一（全文）：Chow & Dietmann，*A linear bound in Waring's problem*（19 页）
- 文献二（全文）：Wooley，*Explicit linear bounds in Waring's problem*（196 页）
- 文献三（全文）：Davidson，*Linear bounds and restricted moments in Waring's problem*（73 页）
- 文献四（全文）：Davidson，*An improved asymptotic coefficient for Waring's problem*（30 页）
- 文献五（全文）：Vaughan & Wooley，*Waring's Problem: A Survey*（2002，40 页）
- 附录 A–D：术语表、版本差异与勘误、题录汇总、照片转写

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

## 五、翻译原则与范围说明（全文版）

1. **底本**：以 2026-12-08 抓取的版本为准（arXiv v2、Hexagon v2）；各篇题录保留版本号、日期与原始链接。
2. **全文逐段**：五篇文献的题录、摘要、正文全部章节、附录、文末 AI 声明均逐段译出（文献二 Wooley 的附录 A–D 亦全部译出）；参考文献表保留英文原文、仅译标题。译文不概括、不省略；公式用 LaTeX 原样保留；定理/引理/命题/式号保留原编号；表格译表题、表头与文字说明，数字照录。
3. **术语**：按统一术语表（附录 A）；重要术语首次出现附英文原词；人名、机构、期刊、模型名不译。
4. **AI 声明**：原样逐字翻译，并在译注中指出原文措辞。
5. **规模**：五篇合计约 358 页（文献一 19 页、文献二 196 页、文献三 73 页、文献四 30 页、文献五 40 页）。全部译文分两批完成：第一批译出各篇题录、摘要、引言与主要结果（作为「导读层」保留在各篇开头），第二批补译其余全部正文与附录；本文件把两批合并为完整译文。
6. **存疑**：原文排版、版本差异、数字前后不一致处，用【译注】标出，不擅自「修正」原文；各篇第一批的「译注与存疑」保留在文末。
7. 网络来源属外部资料；本译文只对原文负责，不构成对论文结论的独立验证。

---

# 五篇文献全文中译

（以下按照片「資料來源」顺序排列：文献一至文献五。每篇依次为：题录、摘要、正文全文、参考文献（原文照录）、第一批的引文核对与译注。）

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

### 2. Setup（设置）

对 $k\le10^8$，我们应用 (1.1) 得到

$$G(k)\le\lceil k(\log k+4.20032)\rceil\le23k.$$

于是，我们可以在全文中假定 $k>10^8$，且 $P$ 相对于 $k$ 充分大。

令

$$\gamma=k^{-3},\qquad L=\log(1/\gamma)=3\log k,\qquad R=k^{10},\qquad I=[1,R]\cap\mathbb{Z}.$$

对 $i\in I$，令

$$a_i=\frac{1-2\gamma}{R}\left(1+\frac{i-(R+1)/2}{2R}\right),$$

于是

$$0<a_i<\frac{5}{4R},\qquad \sum_{i\in I}a_i=1-2\gamma.$$

注意到，对某个 $\omega=\omega(k)\in(0,\gamma/10)$，我们有

$$(1+\omega)a_i<a_{i+1}\qquad(1\le i<R).\tag{2.1}$$

对每个 $i\in I$，记

$$\mathcal{P}_i=\{p: P^{a_i}<p\le P^{(1+\omega)a_i}\}.$$

对 $T\subseteq I$，令

$$\mathcal{D}_T=\Big\{\prod_{i\in T}p_i: p_i\in\mathcal{P}_i\Big\}.\tag{2.2}$$

各区间 $\mathcal{P}_i$ 互不相交，这保证 $\mathcal{D}_T$ 的元素与数组 $(p_i)_{i\in T}$ 之间存在双射。取定一个充分小的正常数 $\eta<\min\{a_i: i\in I\}$，并定义

$$f_Y(\alpha)=\sum_{\substack{u\le Y\\ p\mid u\Rightarrow p\le Y^\eta}}e(\alpha u^k).$$

条件 $\eta<\min\{a_i: i\in I\}$ 保证光滑余因子 $n/m$ 与粗糙因子 $m$ 互素。

设 $S\subseteq I$，并假定对每个 $i\notin S$ 都已选定 $p_i\in\mathcal{P}_i$。有了这些数据，定义

$$X=\frac{P}{\prod_{i\notin S}p_i}=P^x,\qquad F_S(\alpha;X)=\sum_{m\in\mathcal{D}_S}f_{X/m}(m^k\alpha),\qquad F(\alpha)=F_I(\alpha;P).\tag{2.3}$$

注意 $F$ 是一个三角多项式，其支集位于

$$\mathcal{A}_k(P)=\{mu\le P: m\in\mathcal{D}_I,\ u\ \text{是}\ (P/m)^\eta\text{-光滑的}\}$$

中元素的 $k$ 次幂上。

**引理 2.1（Lemma 2.1）.** 我们有

$$\gamma\le x\le1,\qquad 0\le x-\sum_{i\in S}a_i\le2\gamma.\tag{2.4}$$

若 $\emptyset\ne T\subseteq S$，则

$$F_S(\alpha;X)=\sum_{m\in\mathcal{D}_T}F_{S\setminus T}(m^k\alpha;X/m),\qquad \sum_{m\in\mathcal{D}_T}\frac{1}{m}\le1.\tag{2.5}$$

对 $T_1\subseteq T$ 与 $m_1\in\mathcal{D}_{T_1}$，

$$\sum_{\substack{m\in\mathcal{D}_T\\ m_1\mid m}}F_{S\setminus T}(m^k\alpha;X/m)=F_{S\setminus T_1}(m_1^k\alpha;X/m_1).$$

**证明（Proof）.** 不等式 (2.4) 由如下观察得出：

$$x-\sum_{i\in S}a_i=2\gamma-\sum_{i\notin S}(\log_P p_i-a_i)\in[2\gamma-\omega,2\gamma].$$

光滑余因子在任何 $\mathcal{P}_i$ 中都没有因子，因此和式 $F_S(\alpha;X)$ 中任何整数 $n=mu$ 都决定了其分解方式。(2.5) 中的恒等式通过对以 $T$ 为下标的那些素数进行分组得到，最后的恒等式同理可得。

由 Mertens 定理，

$$\sum_{p\in\mathcal{P}_i}p^{-1}\sim\log(1+\omega)\qquad(P\to\infty),$$

对 $T$ 取乘积，每个因子都以 $1$ 为界，故乘积亦然。这就验证了 (2.5) 中的不等式。$\square$

### 3. Large values on a fibre（纤维上的大值）

本节中，我们将建立主命题。贯穿本节，我们假定

$$P^{k^{-3}}=P^{\gamma}\le X\le P,\qquad 1\le M\le L=3\log k,$$

并且

$$m\le X^{M/k}$$

是一个正的、无平方因子的整数，它是至多 $R=k^{10}$ 个大于 $k$ 的素数之积。注意集合 $\mathcal{P}_i$（$i\in I$）中的所有素数都大于 $k$。

我们的下一个引理是某个 Weyl 型不等式的推论。

**引理 3.1（Lemma 3.1）.** 令 $c=1/1000$。设 $q\mid m^k$ 且 $q>X$。又设 $a$ 是一个与 $q$ 互素的整数。则

$$\sum_{\substack{n\le X\\ (n,m)=1}}e(an^k/q)\ll_k X^{1-c/M^2}.\tag{3.1}$$

**证明（Proof）.** 定义

$$U=\log_X q,\qquad D=\lceil4U\rceil,$$

并注意 $1<U\le M$。由于 $k>10^8$，我们有 $L=3\log k<k^{1/4}$。因此

$$D\le4L+1<k,\qquad \frac{L}{k}<\frac{1}{12},\qquad \frac{4L(L+1)}{k}<\frac{5}{\sqrt{k}}<\frac{1}{132}.$$

对任何素数 $p\mid m$，令

$$e_p=v_p(q)$$

为 $p$ 整除 $q$ 的最高幂次，并记

$$s_p=\max\Big\{1,\Big\lceil\frac{e_p}{D+1/2}\Big\rceil\Big\},\qquad A=\prod_{p\mid m}p^{s_p}.$$

我们把对 $n$ 的求和按模 $A$ 的剩余类拆分。由于 $m$ 无平方因子且对一切 $p\mid m$ 有 $s_p\ge1$，故 $m\mid A$。于是由求和条件 $(n,m)=1$，对一个形如 $n=n_0+Ay$ 的剩余类，条件 $(n,m)=1$ 成立当且仅当 $(n_0,m)=1$。因此

$$\sum_{\substack{n\le X\\ (n,m)=1}}e(an^k/q)=\sum_{\substack{1\le n_0\le A\\ (n_0,m)=1}}\ \sum_{\substack{y\ge0\\ n_0+Ay\le X}}e\Big(\frac{a(n_0+Ay)^k}{q}\Big).\tag{3.2}$$

现在固定 $n_0$，使 $(n_0,A)=1$。由二项式定理，

$$\frac{a(n_0+Ay)^k}{q}=\sum_{j=0}^k\frac{a}{q}\binom{k}{j}n_0^{k-j}A^jy^j.$$

注意当 $j>D$ 时，系数

$$\frac{a}{q}\binom{k}{j}n_0^{k-j}A^j$$

是整数。事实上，设 $p\mid q$。则 $p$ 也整除 $m$，从而

$$\nu_p(A^j)=js_p\ge(D+1)s_p\ge(D+1)\frac{e_p}{D+1/2}\ge e_p.$$

因此在 (3.2) 中，我们可以把 $a(n_0+Ay)^k$ 替换为截断到 $y^D$ 幂次的二项式展开。$y^D$ 的系数是

$$\lambda_D:=\frac{a}{q}\binom{k}{D}n_0^{k-D}A^D.$$

现在来确定该系数化为最简分式后的分母。$q$ 的每个素因子都整除 $m$，并且大于 $k$，因此不整除 $\binom{k}{D}$。此外

$$(a,q)=1,\qquad(n_0,q)=1,$$

第二个断言由 $(n_0,m)=1$ 与 $q\mid m^k$ 推出。因此 $\lambda_D$ 中的约分只能来自因子 $A^D$。由于 $v_p(A^D)=Ds_p$，$\lambda_D$ 化为最简分式后的分母是

$$q_D:=\prod_{p\mid m}p^{\max\{e_p-Ds_p,0\}}.$$

这就是我们将要施加 $D$ 次 Weyl 型估计的那个分母。

$s_p$ 的定义保证

$$\frac{e_p}{D+1/2}\le s_p\le\frac{e_p}{D+1/2}+1.$$

在 $A$ 的定义中取对数，并利用 $m$ 无平方因子，我们得到

$$\log A=\sum_{p\mid m}s_p\log p\le\frac{1}{D+1/2}\sum_{p\mid m}e_p\log p+\sum_{p\mid m}\log p=\frac{\log q}{D+1/2}+\log m.$$

除以 $\log X$ 得

$$\log_X A\le\frac{U}{D+1/2}+\log_X m.\tag{3.3}$$

其次，由于 $s_p\ge\frac{e_p}{D+1/2}$，我们有

$$e_p-Ds_p\le e_p\Big(1-\frac{D}{D+1/2}\Big)=\frac{e_p}{2D+1},$$

从而 $\max\{e_p-Ds_p,0\}\le\frac{e_p}{2D+1}$。对 $m$ 的素因子求和给出

$$\log q_D\le\frac{\log q}{2D+1}.$$

为得到 $\log q_D$ 的下界，我们利用 $s_p\le\frac{e_p}{D+1/2}+1$ 得出

$$\max\{e_p-Ds_p,0\}\ge e_p-Ds_p\ge\frac{e_p}{2D+1}-D.$$

因此，

$$\log q_D\ge\sum_{p\mid m}\Big(\frac{e_p}{2D+1}-D\Big)\log p=\frac{\log q}{2D+1}-D\log m.$$

要点是

$$\frac{U}{2D+1}-D\log_X m\le\log_X q_D\le\frac{U}{2D+1}.\tag{3.4}$$

现在把这些估计写成显式形式。由于 $U>1$ 且 $4U\le D<4U+1$，

$$\frac{1}{11}<\frac{U}{8U+3}<\frac{U}{2D+1}\le\frac{U}{8U+1}<\frac{1}{8}.$$

另一方面，

$$D\log_X m\le(4L+1)\frac{M}{k}\le\frac{(4L+1)L}{k}<\frac{1}{132}.$$

由于 $1/11-1/132=1/12$，由 (3.4) 便得出

$$X^{1/12}\le q_D\le X^{1/7}.\tag{3.5}$$

类似地，在 (3.3) 中使用 $D\ge4U$，我们得到

$$\log_X A\le\frac{U}{D+1/2}+\frac{M}{k}\le\frac{1}{4}+\frac{L}{k}\le\frac{1}{3},$$

于是 $A\le X^{1/3}$。现在固定 $n_0\in[1,A]$ 且与 $m$ 互素，并令

$$Y=Y_{n_0}=\#\{y\ge0: n_0+Ay\le X\}\asymp\frac{X}{A}\gg X^{2/3}.\tag{3.6}$$

由 Bourgain [2, Theorem 5] 的 $D$ 次 Weyl 型估计，对每个 $\varepsilon>0$ 有

$$\sum_{y=0}^{Y-1}e\Big(\frac{a(n_0+Ay)^k}{q}\Big)\ll_{D,\varepsilon}Y^{1+\varepsilon}\big(q_D^{-1}+Y^{-1}+q_DY^{-D}\big)^{1/[D(D-1)]}.\tag{3.7}$$

由 (3.5) 与 (3.6)，

$$q_D^{-1}\le X^{-1/12},\qquad Y^{-1}\ll X^{-2/3},\qquad q_DY^{-D}\ll_D X^{1/7-2D/3}.$$

由于 $D\ge5$，从而

$$q_D^{-1}+Y^{-1}+q_DY^{-D}\ll X^{-1/12}.$$

将其代入 (3.7)，我们得到

$$\sum_{y=0}^{Y-1}e\Big(\frac{a(n_0+Ay)^k}{q}\Big)\ll_{k,\varepsilon}Y^{1+\varepsilon}X^{-1/[12D(D-1)]}.$$

回顾 (3.2) 并对 $n_0$ 求和，得

$$\sum_{\substack{n\le X\\ (n,m)=1}}e(an^k/q)\ll X^{\varepsilon-1/[12D(D-1)]}\sum_{\substack{n_0\le A\\ (n_0,m)=1}}Y_{n_0}\ll X^{1+\varepsilon-1/[12D(D-1)]}.$$

由于 $U\le M$ 且 $M\ge1$，我们有 $D=\lceil4U\rceil\le4M+1\le5M$，特别地 $12D(D-1)\le300M^2$。因此，

$$\sum_{\substack{n\le X\\ (n,m)=1}}e(an^k/q)\ll_{k,\varepsilon}X^{1+\varepsilon-1/(300M^2)}.$$

取

$$\varepsilon=\frac{1}{2000L^2}\le\frac{1}{2000M^2}$$

便给出 (3.1)。$\square$

我们的主命题如下。

**命题 3.2（Proposition 3.2）.** 设 $P^{\gamma}\le X\le P$，$1\le M\le L$。设 $m$ 是至多 $R$ 个大于 $k$ 的素数之积，且无平方因子，并满足

$$m\le X^{M/k}.$$

令 $c>0$ 如引理 3.1 中那样，并设 $W\ge1$。若 $m^k>X$，则假定

$$W^2\le X^{c/(2M^2)}.\tag{3.8}$$

设 $(c_n)_{n\le X}$ 是满足

$$\sum_{n\le X}|c_n|^2\le X$$

的复系数。则对每个固定的 $\beta\in\mathbb{T}$，满足 $m^k\alpha=\beta$ 且

$$\Big|\sum_{\substack{n\le X\\ (n,m)=1}}c_ne(\alpha n^k)\Big|\ge\frac{X}{2W}$$

的 $\alpha\in\mathbb{T}$ 至多有 $O_k(W^2)$ 个。

**证明（Proof）.** 固定 $\beta\in\mathbb{T}$。令

$$\alpha_j=\frac{\beta+j}{m^k}\qquad(0\le j<m^k)$$

为方程

$$m^k\alpha=\beta$$

的解 $\alpha\in\mathbb{T}$。

设 $\mathcal{J}$ 为满足

$$\Big|\sum_{\substack{n\le X\\ (n,m)=1}}c_ne(\alpha_jn^k)\Big|\ge\frac{X}{2W}$$

的下标 $j$ 之集合。我们希望证明 $J:=\#\mathcal{J}\ll_k W^2$。

令

$$\mathcal{U}=\{n\in\mathbb{N}: n\le X,\ (n,m)=1\}.$$

考虑矩阵

$$V=\big(e(\alpha_jn^k)\big)_{\substack{j\in\mathcal{J}\\ n\in\mathcal{U}}}.$$

令 $K=VV^{*}$ 为其各行构成的 Gram 矩阵，其中 $V^{*}$ 表示 $V$ 的共轭转置。这是一个 $J$ 维 Hermite 矩阵，其元素为

$$K_{ij}=\sum_{n\in\mathcal{U}}e((\alpha_i-\alpha_j)n^k)=\sum_{\substack{n\le X\\ (n,m)=1}}e\Big(\frac{(i-j)n^k}{m^k}\Big).$$

记

$$\frac{i-j}{m^k}=\frac{a}{q},\qquad(a,q)=1,$$

其中

$$q=\frac{m^k}{\gcd(i-j,m^k)}\tag{3.9}$$

是对应于元素 $K_{ij}$ 的分母。于是每个 $K_{ij}$ 都是引理 3.1 中所考虑的那类指数和。

设 $d\mid m^k$。则 $q\mid d$ 当且仅当 $i\equiv j\bmod m^k/d$。令 $K^{(d)}$ 为元素由

$$K^{(d)}_{ij}=\begin{cases}K_{ij},&\text{若 } i\equiv j\bmod m^k/d\\ 0,&\text{否则}\end{cases}$$

给出的矩阵。这是一个由 $m^k/d$ 个方块组成的矩阵，每个剩余类对应一个。一个方块的维数是落在其剩余类中的 $j\in\mathcal{J}$ 的个数；这个数至多为 $d$。每个方块都是 $\tilde{K}^{(d)}$ 的主子矩阵，而 $\tilde{K}^{(d)}$ 的元素为

$$\tilde{K}^{(d)}_{ij}=\sum_{\substack{n\le X\\ (n,m)=1}}e((i-j)n^k/d)\qquad(0\le i,j<d).$$

矩阵 $\tilde{K}^{(d)}$ 是循环矩阵，因而可由离散 Fourier 变换对角化 [9, Theorem 3.2.2]。事实上，对 $b\bmod d$，向量 $\mathbf{v}^{(b)}=(e(jb/d))_{0\le j<d}$ 是一个特征向量，因为

$$\begin{aligned}(\tilde{K}^{(d)}\mathbf{v}^{(b)})_i&=\sum_{\substack{n\le X\\ (n,m)=1}}e(in^k/d)\sum_{j\bmod d}e(j(b-n^k)/d)\\ &=d\,e(ib/d)\#\{n\le X: (n,m)=1,\ n^k\equiv b\bmod d\}.\end{aligned}$$

这些向量构成一组正交基，而 $\tilde{K}^{(d)}$ 的特征值恰为

$$\lambda_b:=d\,\#\{n\le X: (n,m)=1,\ n^k\equiv b\bmod d\},$$

其中 $b$ 跑遍模 $d$ 的剩余类。

由于 $d\mid m^k$，$d$ 的每个素因子都大于 $k$。对每个可逆的 $b\bmod d$，Hensel 引理与中国剩余定理告诉我们，$n^k\equiv b\bmod d$ 至多有 $k^{\omega(d)}\le k^R$ 个解。对不可逆的 $b$，在与 $m$ 互素的整数中无解。因此，

$$\lambda_b\le dk^R\Big(\frac{X}{d}+1\Big)=k^R(X+d).$$

对 $\tilde{K}^{(d)}$ 的任何算子范数界也对其主子矩阵成立，因此

$$\|K^{(d)}\|_{\mathrm{op}}\le k^R(X+d).$$

特别地，

$$\|K^{(d)}\|_{\mathrm{op}}\ll_k X\qquad(d\le X).$$

注意 $K=\sum_{q\mid m^k}K^{(=q)}$，其中当 (3.9) 成立时 $K^{(=q)}_{ij}$ 就是 $K_{ij}$，否则为 $0$。由 Möbius 反演，

$$K^{(=q)}=\sum_{d\mid q}\mu(q/d)K^{(d)}.$$

由于 $m^k$ 至多有 $(k+1)^R$ 个因子，从而

$$\Big\|\sum_{\substack{q\mid m^k\\ q\le X}}K^{(=q)}\Big\|_{\mathrm{op}}\ll X.$$

若 $m^k\le X$，则每个 $q\mid m^k$ 都满足 $q\le X$，我们得到 $\|K\|_{\mathrm{op}}\ll X$。于是

$$\frac{JX^2}{4W^2}\le\|V\mathbf{c}\|_2^2\le X\|V\|_{\mathrm{op}}^2=X\|K\|_{\mathrm{op}}\ll X^2,$$

从而 $J\ll W^2$。因此我们可以改为假定 $m^k>X$，这就给出 (3.8)。

由引理 3.1，

$$\sum_{\substack{q\mid m^k\\ q>X}}K^{(=q)}$$

的任何一行的 $L^1$ 范数为 $O_k(JX^{1-c/M^2})$。该和是 Hermite 矩阵，故这同样是其算子范数的界。记 $\mathbf{c}=(c_n)$，则

$$\frac{JX^2}{4W^2}\le X\|K\|_{\mathrm{op}}\ll X^2\big(1+JX^{-c/M^2}\big).$$

对大的 $P$，关于 $W^2$ 的界 (3.8) 排除了 $1<JX^{-c/M^2}$ 的可能性。我们必须有 $1\ge JX^{-c/M^2}$，于是所要的结论 $J\ll W^2$ 便出现了。$\square$

### 4. Main iterator（主迭代）

在 (2.3) 的语境下，对 $W>0$ 定义

$$D_S(X,W)=X^k\operatorname{meas}\{\alpha\in\mathbb{T}: |F_S(\alpha;X)|\ge X/W\}.$$

注意若 $W<1$ 则 $D_S(X,W)=0$。还要注意 $D_S(X,W)$ 依赖于以 $I\setminus S$ 为下标的那些素数的选取。令 $K_0=2^{R+1}$，并回顾 (2.2) 中的集合 $\mathcal{D}_T$。下面这个不等式很重要，它在概念上与 [20, Lemma 2.1] 类似。

**引理 4.1（Lemma 4.1）.** 设 $W\ge1$ 且 $\emptyset\ne T\subseteq S$。假设命题 3.2 对 $X,W$、对某个 $M\in[1,L]$ 以及一切 $m\in\mathcal{D}_T$ 都适用。则

$$\begin{aligned}D_S(X,W)\ll_k\ &W^3\sum_{m\in\mathcal{D}_T}m^{-1}D_{S\setminus T}(X/m,2W)\\ &+\sum_{\emptyset\ne T_1\subseteq T}\ \sum_{m_1\in\mathcal{D}_{T_1}}m_1^kD_{S\setminus T_1}(X/m_1,K_0W/m_1).\end{aligned}\tag{4.1}$$

**证明（Proof）.** 令

$$E_S=\{\alpha\in\mathbb{T}: |F_S(\alpha;X)|\ge X/W\},$$

并对 $m\in\mathcal{D}_T$ 令

$$H_m(\alpha)=\sum_{\substack{r\in\mathcal{D}_S\\ (r,m)=1}}f_{X/r}(r^k\alpha).$$

我们首先处理满足下列条件的 $\alpha\in E_S$：存在某个 $m\in\mathcal{D}_T$ 使 $|H_m(\alpha)|<X/(2W)$。此时，

$$|F_S(\alpha;X)-H_m(\alpha)|\ge X/(2W).$$

由容斥原理，

$$F_S(\alpha;X)-H_m(\alpha)=\sum_{\substack{r\in\mathcal{D}_S\\ (r,m)>1}}f_{X/r}(r^k\alpha)$$

是形如 $1<m_1\mid m$ 的子和的一个 $\pm1$ 线性组合。于是，对某个 $m_1\in\mathcal{D}_{T_1}$（$T_1\subseteq T$）有

$$|F_{S\setminus T_1}(m_1^k\alpha;X/m_1)|\ge X/(K_0W),$$

这里我们用到了引理 2.1。回想乘以正整数在 $\mathbb{T}$ 上是保测度的，再计入 $D_S(X,W)$ 定义中的归一化因子，便可看出这一情形贡献了 (4.1) 右端的第二项。

下面转而考察满足下列条件的 $\alpha\in E_S$：对一切 $m\in\mathcal{D}_T$ 都有 $|H_m(\alpha)|\ge X/(2W)$；记这类 $\alpha$ 的集合为 $E$。令

$$u_m(\alpha)=\frac{m}{X}|F_{S\setminus T}(m^k\alpha;X/m)|\in[0,1].$$

由 (2.5)，若 $\alpha\in E$ 则

$$\sum_m\frac{u_m(\alpha)}{m}\ge\frac{1}{W},\qquad\sum_{\substack{m\in\mathcal{D}_T\\ u_m(\alpha)\ge1/(2W)}}\frac{1}{m}\ge\frac{1}{2W},$$

从而

$$\sum_{m\in\mathcal{D}_T}\frac{\operatorname{meas}\{\alpha\in E: u_m(\alpha)\ge1/(2W)\}}{m}\ge\frac{\operatorname{meas}(E)}{2W}.$$

给定 $m\in\mathcal{D}_T$，量 $u_m(\alpha)$ 依赖于像 $\beta=m^k\alpha$，而不特别依赖于 $\alpha$。因此，把命题 3.2 应用于系数属于 $\{0,1\}$ 的三角多项式 $H_m(\alpha)$，得

$$\operatorname{meas}\{\alpha\in E: u_m(\alpha)\ge1/(2W)\}\ll_k W^2m^{-k}(X/m)^{-k}D_{S\setminus T}(X/m,2W).$$

要点是

$$X^k\operatorname{meas}(E)\ll W^3\sum_{m\in\mathcal{D}_T}m^{-1}D_{S\setminus T}(X/m,2W),$$

于是这一情形贡献了 (4.1) 右端的第一项。$\square$

### 5. Restricted mean value estimate（受限中值估计）

本节中，我们用引理 4.1 以更显式的形式建立定理 1.3。令 $c$ 如引理 3.1 中那样。取

$$A_0=640,\qquad b=1/64.$$

对 $x\in[\gamma,1]$ 与 $\lambda\ge0$，定义

$$B(x,\lambda)=A_0k\lambda\left(1+\frac{\log(x/\gamma)}{L}+\frac{1}{1+\sqrt{\lambda/x}}\right).$$

**命题 5.1（Proposition 5.1）.** 在 (2.3) 的语境下，对 $X=P^x$ 与 $W=P^\lambda\ge1$ 一致地有

$$D_S(X,W)\ll_k P^{4k\gamma+B(x,\lambda)}.$$

**证明（Proof）.** 我们对 $\#S$ 作归纳。若 $x\le4\gamma$ 或 $B(x,\lambda)\ge kx$，则平凡估计 $D_S(X,W)\le X^k$ 即可。由 (2.4)，这解决了基情形 $S=\emptyset$。现在可假定

$$\#S\ge1,\qquad x>4\gamma,\qquad z:=\lambda/x<1/A_0.$$

取

$$M=\max\{1,\min\{L,b/\sqrt{z}\}\},$$

并约定当 $z=0$ 时 $M=L$。由 (2.4)，

$$\sum_{i\in S}a_i\ge x-2\gamma>\frac{x}{2}>\frac{3xM}{4k}.$$

此外，

$$0<a_i<\frac{5}{4R}=\frac{5}{4k^{10}}<\frac{xM}{8k}.$$

我们可以选取 $T\subseteq S$ 使得

$$\frac{3xM}{4k}\le\sum_{i\in T}a_i\le\frac{7xM}{8k}.$$

对 $m\in\mathcal{D}_T$，

$$3xM/(4k)\le d:=\log_P m\le xM/k\le x/2,\tag{5.1}$$

于是 $m\le X^{M/k}$。若 $M=1$，则 $m^k\le X$，命题 3.2 对一切 $W\ge1$ 都适用。若 $M>1$，则 $zM^2\le b^2$ 且 $4b^2=1/1024<c$，因此

$$W^2=X^{2z}\le X^{c/(2M^2)}.$$

所以引理 4.1 在两种情形下都适用。

我们断言

$$B(x,\lambda)-B(x-d,\lambda)\ge3\lambda.\tag{5.2}$$

若 $\lambda=0$ 这是显然的。现设 $\lambda>0$。对 $x-d\le u\le x$，由 (5.1) 看出

$$z\le\frac{\lambda}{u}\le2z<\frac{1}{320},$$

从而

$$u\frac{\partial}{\partial u}\frac{1}{1+\sqrt{\lambda/u}}=\frac{\sqrt{\lambda/u}}{2(1+\sqrt{\lambda/u})^2}\ge\frac{\sqrt{z}}{2(1+1/16)^2}\ge\frac{2\sqrt{z}}{5}.$$

现在

$$\begin{aligned}B(x,\lambda)-B(x-d,\lambda)&=\int_{x-d}^{x}u\partial_uB(u,\lambda)\frac{\mathrm{d}u}{u}\ge A_0k\lambda\Big(\frac{1}{L}+\frac{2\sqrt{z}}{5}\Big)\int_{x-d}^{x}\frac{\mathrm{d}u}{u}\\ &\ge A_0k\lambda\Big(\frac{1}{L}+\frac{2\sqrt{z}}{5}\Big)\frac{d}{x}.\end{aligned}$$

因此由 (5.1)，

$$B(x,\lambda)-B(x-d,\lambda)\ge\frac{3A_0\lambda M}{4}\Big(\frac{1}{L}+\frac{2\sqrt{z}}{5}\Big).$$

若 $M=L$，则 $B(x,\lambda)-B(x-d,\lambda)\ge3A_0\lambda/4\ge3\lambda$。否则 $M\sqrt{z}\ge b$，于是

$$B(x,\lambda)-B(x-d,\lambda)\ge3A_0\lambda b/10=3\lambda.$$

我们已在所有情形下确认了断言 (5.2)。

上述分析表明 $B(x,\lambda)-A_0k\lambda$ 关于 $x$ 不减，也容易确认它关于 $\lambda$ 不减。现在注意

$$0\le\partial_\lambda B(x,\lambda)\le3A_0k,\tag{5.3}$$

其中偏导数在 $0$ 处取右导数。

引理 4.1 给出 $D_S(X,W)\ll_k S_1+S_2$，其中

$$S_1=W^3\sum_{m\in\mathcal{D}_T}m^{-1}D_{S\setminus T}(X/m,2W),$$

$$S_2=\sum_{\emptyset\ne T_1\subseteq T}\ \sum_{m_1\in\mathcal{D}_{T_1}}m_1^kD_{S\setminus T_1}(X/m_1,K_0W/m_1),$$

且 $K_0=2^{R+1}$。注意若 $2W<1$ 则 $D_{S\setminus T}(X/m,2W)=0$，故由归纳假设，

$$S_1\ll W^3\sum_{m\in\mathcal{D}_T}m^{-1}P^{4k\gamma+B(x-d,\lambda+\log_P2)}.$$

由 (5.2)、(5.3) 与中值定理，

$$S_1\ll W^3P^{4k\gamma+B(x,\lambda)-3\lambda+3A_0k\log_P2}\sum_{m\in\mathcal{D}_T}m^{-1}\le P^{4k\gamma+B(x,\lambda)}2^{3A_0k}\ll_k P^{4k\gamma+B(x,\lambda)}.$$

为估计 $S_2$，记 $d_1=\log_P m_1$。当 $d_1>\lambda+\log_P K_0=:\nu$ 时，我们有

$$D_{S\setminus T_1}(X/m_1,K_0W/m_1)=0.$$

现在改设 $\nu-d_1\ge0$。我们还有 $d_1\le d\le x/2$，从而

$$x-d_1\ge x/2>\lambda.$$

由于 $B(x,\lambda)-A_0k\lambda$ 关于每个变量都不减，

$$B(x-d_1,\nu-d_1)\le B(x,\nu)-A_0kd_1.$$

于是，由归纳假设与 (5.3)，

$$\begin{aligned}S_2&\ll\sum_{\emptyset\ne T_1\subseteq T}\ \sum_{\substack{m_1\in\mathcal{D}_{T_1}\\ d_1\le\nu}}m_1^kP^{4k\gamma+B(x-d_1,\nu-d_1)}\le P^{4k\gamma+B(x,\nu)}\sum_{m_1=1}^\infty m_1^{(1-A_0)k}\\ &\ll K^{3A_0k}P^{4k\gamma+B(x,\lambda)}\sum_{m_1=1}^\infty m_1^{(1-A_0)k}\ll_k P^{4k\gamma+B(x,\lambda)}.\end{aligned}$$

$\square$

**推论 5.2（Corollary 5.2）.** 对 $r=3A_0k+1$ 以及 (2.3) 中的 $F$，

$$\int_{\mathbb{T}}|F(\alpha)|^r\,\mathrm{d}\alpha\ll_k P^{r-k+4/k^2}.$$

**证明（Proof）.** 对 $t\in(0,1]$，应用命题 5.1 并取 $W=1/t$ 可得

$$P^k\operatorname{meas}\{\alpha\in\mathbb{T}: |F(\alpha)|\ge tP\}\ll P^{4k\gamma+B(1,\lambda)},$$

其中 $W=P^\lambda$。由于 $B(1,\lambda)\le3A_0k\lambda$，我们得到

$$\operatorname{meas}\{\alpha\in\mathbb{T}: |F(\alpha)|\ge tP\}\ll P^{(4\gamma-1)k}t^{-3A_0k}.$$

由于

$$(|F(\alpha)|/P)^r=\int_0^{|F(\alpha)|/P}rt^{r-1}\,\mathrm{d}t=\int_0^1rt^{r-1}1_{|F(\alpha)|\ge tP}\,\mathrm{d}t,$$

我们有

$$\begin{aligned}\int_{\mathbb{T}}|F(\alpha)|^r\,\mathrm{d}\alpha&\ll P^r\int_0^1rt^{r-1}\operatorname{meas}\{\alpha\in\mathbb{T}: |F(\alpha)|\ge tP\}\,\mathrm{d}t\\ &\ll P^{r+(4\gamma-1)k}\int_0^1rt^{r-1-3A_0k}\,\mathrm{d}t.\end{aligned}$$

由于 $k\gamma=k^{-2}$ 且 $r=3A_0k+1$，这是 $O(P^{r-k+4/k^2})$。$\square$

### 6. The circle method（圆法）

本节中，我们完成定理 1.1 的证明。对 $1\le Q\le P$，定义优弧

$$\mathfrak{M}(Q)=\bigcup_{\substack{1\le a\le q\le Q\\ (a,q)=1}}\{\alpha\in\mathbb{T}: \|\alpha-a/q\|\le Q/(qP^k)\},$$

并记 $\mathfrak{m}=\mathbb{T}\setminus\mathfrak{M}(P)$ 为劣弧。令

$$S(q,a)=\sum_{x\le q}e(ax^k/q),\qquad V(\xi)=\int_0^1e(\xi t^k)\,\mathrm{d}t.$$

自 Vaughan 的里程碑式文章 [20] 以来，光滑 Weyl 和在 Waring 问题中一直占据显著位置。为方便起见，我们采用 Brüdern 与 Wooley 最近所作的分析。

注意推论 5.2 与所需的相对于平凡界的 $P^k$ 节省之间只差一个 $P^{4/k^2}$ 因子。下面的引理将使我们能借助额外的 $2k$ 个变量，在劣弧上节省超过 $P^{4/k^2}$。回想 $\eta$ 是 §2 中引入的光滑性参数。

**引理 6.1（Lemma 6.1，Smooth Weyl sum estimates）.** 固定 $k\ge14$ 以及充分小的 $\eta>0$。则：

(a) 取 $\rho_k^{-1}=k(\log k+8.02113)$，有

$$\sup_{\alpha\in\mathfrak{m}}|f_P(\alpha)|\ll_k P^{1-\rho_k}.$$

(b) 存在某个 $\kappa_k>0$，使得对 $1\le Q\le P$ 一致地有

$$\int_{\mathfrak{M}(P)\setminus\mathfrak{M}(Q)}|f_P(\alpha)|^{2k}\,\mathrm{d}\alpha\ll_k P^kQ^{-\kappa_k}.$$

(c) 存在 $c_\eta>0$，使得对任何固定的 $Q$，对

$$q\le Q,\qquad(a,q)=1,\qquad|\xi|\le Q\tag{6.1}$$

一致地有逼近式

$$f_Y(a/q+\xi/Y^k)=c_\eta Yq^{-1}S(q,a)V(\xi)+o(Y)\qquad(Y\to\infty).$$

**证明（Proof）.** (a) 应用 [5, Theorem 1.1]。

(b) 应用 [4, Theorem 1.3]，取

$$u=2k,\qquad t=\lfloor k/2\rfloor,\qquad \omega=\omega'=1.$$

(c) 由 [3, Equation (6.15)] 之前紧邻处所用的估计，我们有

$$f_Y(a/q+\xi/Y^k)=c_\eta q^{-1}S(q,a)v(\xi/Y^k)+o(Y),$$

其中 $v(\beta)=k^{-1}\sum_{m\le Y^k}m^{-1+1/k}e(\beta m)$。如 [21] 第 16 页所述，

$$v(\beta)+O(1+Y^k|\beta|)=\int_0^Ye(\beta\gamma^k)\,\mathrm{d}\gamma=YV(\beta Y^k).$$

$\square$

回想 (2.1) 中的小正常数 $\omega$，并令 $\tau=(\log(1+\omega))^R$。再回想 $\mathcal{A}_k(P)=\{mu\le P: m\in\mathcal{D}_I,\ u\ \text{是}\ (P/m)^\eta\text{-光滑的}\}$。

**引理 6.2（Lemma 6.2，Major arc asymptotic）.** 对任何固定的 $Q$，对 (6.1) 一致地有

$$F(a/q+\xi/P^k)=c_\eta\tau Pq^{-1}S(q,a)V(\xi)+o(P)\qquad(P\to\infty).$$

特别地，

$$\#\mathcal{A}_k(P)=(c_\eta\tau+o(1))P.$$

**证明（Proof）.** 回顾 §2 的设定，我们有 $\sum_{i\in I}a_i\le1-2\gamma$。对 $m\in\mathcal{D}_I$，我们应用引理 6.1 的 (c) 部分，取 $Y=P/m\ge P^\gamma$。注意 $(m,q)=1$，因为 $P$ 很大，所以通过置换剩余类有 $S(q,m^ka)=S(q,a)$。对 $m$ 求和得

$$\begin{aligned}F(a/q+\xi/P^k)&=\sum_{m\in\mathcal{D}_I}f_Y(m^ka/q+\xi/Y^k)\\ &=\sum_{m\in\mathcal{D}_I}\big(c_\eta Pm^{-1}q^{-1}S(q,a)V(\xi)+o(P/m)\big).\end{aligned}$$

由 Mertens 定理，

$$\sum_{m\in\mathcal{D}_I}m^{-1}\sim\tau\qquad(P\to\infty),$$

将其代入便完成证明。$\square$

注意推论 5.2 与引理 6.2 以 $d_k=c_\eta\tau$ 蕴含定理 1.3。

**定理 1.1 的证明（Proof of Theorem 1.1）.** 设 $N$ 是一个大的正整数，并令

$$P=N^{1/k},\qquad r=3A_0k+1,\qquad s\ge2k+r=1922k+1.$$

由正交性，

$$R_{s,k}(N)\ge\int_{\mathbb{T}}f_P(\alpha)^{s-r}F(\alpha)^re(-N\alpha)\,\mathrm{d}\alpha=:\tilde{R}(N).$$

由引理 6.1 的 (a) 部分与推论 5.2，

$$\begin{aligned}\int_{\mathfrak{m}}|f_P(\alpha)^{s-r}F(\alpha)^r|\,\mathrm{d}\alpha&\le P^{s-r-2k}\big(\sup_{\alpha\in\mathfrak{m}}|f_P(\alpha)|\big)^{2k}\int_{\mathbb{T}}|F(\alpha)|^r\,\mathrm{d}\alpha\\ &\ll_k P^{s-k+4/k^2-2/(\log k+8.02113)}=o(P^{s-k}).\end{aligned}\tag{6.2}$$

平凡界 $|f_P(\alpha)|\le P$ 与 $|F(\alpha)|\le P$，连同引理 6.1 的 (b) 部分，给出

$$\int_{\mathfrak{M}(P)\setminus\mathfrak{M}(Q)}|f_P(\alpha)^{s-r}F(\alpha)^r|\,\mathrm{d}\alpha\ll P^{s-k}Q^{-\kappa_k},\tag{6.3}$$

对 $1\le Q\le P$ 一致成立。

我们取 $Q$ 很大但固定。定义截断奇异级数与截断奇异积分分别为

$$\mathfrak{S}_{s,Q}(N)=\sum_{q\le Q}\sum_{\substack{a\bmod q\\ (a,q)=1}}\big(q^{-1}S(q,a)\big)^se(-Na/q),\qquad\mathfrak{J}_{s,Q}=\int_{-Q}^QV(\xi)^se(-\xi)\,\mathrm{d}\xi.$$

我们还定义一组扩大的优弧

$$\mathfrak{K}(Q)=\bigcup_{\substack{1\le a\le q\le Q\\ (a,q)=1}}\Big\{\alpha\in\mathbb{T}: \Big|\alpha-\frac{a}{q}\Big|\le Q/P^k\Big\}.$$

它们的宽度都相同，这将把我们引向奇异积分 $\mathfrak{J}_{s,Q}$。对 $f_P$ 使用引理 6.1 的 (c) 部分，对 $F$ 使用引理 6.2，我们得到

$$\int_{\mathfrak{K}(Q)}f_P(\alpha)^{s-r}F(\alpha)^re(-N\alpha)\,\mathrm{d}\alpha=c_\eta^s\tau^rP^s\mathfrak{S}_{s,Q}(N)\mathfrak{J}'_{s,Q}+o(P^{s-k}),$$

其中

$$\mathfrak{J}'_{s,Q}=\int_{|\beta|\le QP^{-k}}V(P^k\beta)^se(-N\beta)\,\mathrm{d}\beta=P^{-k}\mathfrak{J}_{s,Q}.$$

于是，

$$\int_{\mathfrak{K}(Q)}f_P(\alpha)^{s-r}F(\alpha)^re(-N\alpha)\,\mathrm{d}\alpha=c_\eta^s\tau^r\mathfrak{S}_{s,Q}(N)\mathfrak{J}_{s,Q}P^{s-k}+o(P^{s-k}).\tag{6.4}$$

结合 (6.2)、(6.3) 与 (6.4) 可得

$$R_{s,k}(N)\ge\tilde{R}(N)=c_\eta^s\tau^r\mathfrak{S}_{s,Q}(N)\mathfrak{J}_{s,Q}P^{s-k}+o(P^{s-k})+O(P^{s-k}Q^{-\kappa_k}).$$

经典理论 [21, Chapter 4] 告诉我们，当 $Q\to\infty$ 时，截断量 $\mathfrak{S}_{s,Q}(N)$、$\mathfrak{J}_{s,Q}$ 分别关于 $N$ 一致收敛到某个 $\mathfrak{S}_s(N)$ 与 $\mathfrak{J}_s>0$，并且 $\mathfrak{S}_s(N)\gg_s1$。$O(P^{s-k}Q^{-\kappa_k})$ 中的隐含常数不依赖于 $Q$。取 $Q$ 为充分大的常数，再取 $P$ 充分大，我们便得出

$$R_{s,k}(N)\gg P^{s-k}.$$

$\square$

## 参考文献（原文照录，未译）

[1] J. Bourgain, C. Demeter and L. Guth, Proof of the main conjecture in Vinogradov’s Mean Value
     Theorem for degrees higher than three, Ann. of Math. (2) 184 (2016), 633–682.
 [2] J. Bourgain, On the Vinogradov mean value, Proc. Steklov Inst. Math. 296 (2017), 30–40.
 [3] J. Brüdern and T. D. Wooley, On Waring’s problem for larger powers, J. Reine Angew. Math.
     805 (2023), 115–142.
 [4] J. Brüdern and T. D. Wooley, Estimates for smooth Weyl sums on major arcs, Int. Math. Res.
     Not. 2024, 14662–14688.
 [5] J. Brüdern and T. D. Wooley, Estimates for smooth Weyl sums on minor arcs, Bull. Lond. Math.
     Soc. 57 (2025), 657–668.
 [6] J. W. S. Cassels and R. C. Vaughan, Ivan Matveevich Vinogradov, Bull. London Math. Soc. 17
     (1985), 584–600.
 [7] H. Davenport, On sums of positive integral k th powers, Proc. Roy. Soc. London Ser. A 170 (1939),
     293–299.
 [8] H. Davenport, On sums of positive integral k th powers, Amer. J. Math. 64 (1942), 189–198.
 [9] P. J. Davis, Circulant Matrices, first edition, Wiley-Interscience, New York, 1979.
[10] G. H. Hardy and J. E. Littlewood, Some problems of ‘Partitio Numerorum’: IV. The singular
     series in Waring’s problem and the value of the number G(k), Math. Z. 12 (1922), 161–188.
[11] G. H. Hardy and J. E. Littlewood, Some problems of ‘Partitio Numerorum’ (VI): Further re-
     searches in Waring’s problem, Math. Z. 23 (1925), 1–37.
[12] G. H. Hardy and E. M. Wright, An introduction to the theory of numbers, sixth edition, Oxford
     University Press, Oxford, 2008.
[13] M. Hase-Liu, The asymptotic in Waring’s problem over function fields beyond twice the degree,
     arXiv:2609.11888.
[14] D. Hilbert, Beweis für Darstellbarkeit der ganzen Zahlen durch eine feste Anzahl nter Potenzen
     Waringsche Problem, Nach. Königl. Ges. Wiss. Göttingen math.-phys. Kl. (1909), 17–36, Math.
     Ann. 67 (1909), 281–300.
[15] L.-K. Hua, On Waring’s problem, Quart. J. Math. Oxford 9 (1938), 199–202.
[16] N. M. Korobov, Estimates of trigonometric sums and their applications, Uspekhi Mat. Nauk 13
     (1958), 185–192.
[17] J. Maynard, Sums of three positive cubes, J. London Math. Soc. (2) 113 (2026), e70554.
[18] H. L. Montgomery, Topics in multiplicative number theory, Lecture Notes in Math. 227, Springer–
     Verlag, Berlin–New York, 1971.
[19] W. Sawin, The asymptotic in Waring’s problem over function fields via a singular locus in the
     circle method, Geom. Funct. Anal. 36 (2026), 642–706.
[20] R. C. Vaughan, A new iterative method in Waring’s problem, Acta Math. 162 (1989), 1–71.
[21] R. C. Vaughan, The Hardy–Littlewood Method, second edition, Cambridge Tracts in Mathematics
     125, Cambridge University Press, Cambridge, 1997.
[22] R. C. Vaughan and T. D. Wooley, Waring’s Problem: A Survey, Number theory for the millen-
     nium III, 301–340, A. K. Peters, Natick, MA, 2002.
[23] I. M. Vinogradov, On the upper bound of G(n) in Waring’s problem, Izv. Akad. Nauk SSSR
     (1934), 1455–1469.
[24] I. M. Vinogradov, New estimates for Weyl sums, Dokl. Akad. Nauk SSSR 8 (1935), 195–198.
[25] I. M. Vinogradov, A new estimate of the function ζ(1 + it), Izv. Akad. Nauk SSSR Ser. Mat. 22
     (1958), 161–164.
[26] E. Waring, Meditationes algebraicae, Typis Academicis, J. Archdeacon, Cantabrigiae, 1770.
[27] H. Weyl, Über die Gleichverteilung von Zahlen mod Eins, Math. Ann. 77 (1916), 313–352.
[28] T. D. Wooley, Large improvements in Waring’s problem, Ann. of Math. (2) 135 (1992), 131–164.
[29] T. D. Wooley, The cubic case of the main conjecture in Vinogradov’s mean value theorem, Adv.
     Math. 294 (2016), 532–561.
[30] T. D. Wooley, Nested efficient congruencing and relatives of Vinogradov’s mean value theorem,
     Proc. London Math. Soc. (3) 118 (2019), 942–1016.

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
   - 第一批（导读层）只译到 §2 Setup 之前；§2 及以后的全文译文已补入本文件正文。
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

#### 2.2. 常数的来源（Where the constant comes from）

下述启发式计算解释了定理 2.3 的形状；它在各证明中不被使用。按 §1.2 的记号，设 $D(X,W)$ 为 $X^k$ 乘以这样的 $\alpha\in\mathbb{T}$ 所成集合的测度：在 $\alpha$ 处，一个取遍到 $X=P^x$ 为止的光滑数、系数模至多 $1$ 的和，其模至少为 $X/W$，其中 $W=P^{\lambda}$。平凡界是 $D(X,W)\leqslant X^k$；而对小的 $W$，真值应当是 $D(X,W)\approx W^{2k}$。记 $z:=\lambda/x$，于是 $W=X^z$；并设对某个函数 $\mathcal{G}$ 有 $D(X,W)\leqslant P^{k\lambda\mathcal{G}(z)}$。有两类信息可用。

(i) Chebyshev 不等式以及光滑 Weyl 和已知的最锐利中值给出
$$\mathcal{G}(z)\leqslant\Psi(z):=2+\log\frac{1-z}{z}\qquad (0<z\leqslant\tfrac12)$$
（引理 7.1）。

(ii) 用因子 $d\approx X^{\theta/k}$ 作一次纤维步骤，把量 $D(X,W)$ 界定为 $W^2D(X/d,W)$（引理 6.1）。当 $W^2$ 小于完全和中的节省量 $X^{\sigma(\theta)}$（命题 5.1）时，即当 $\sigma(\theta)\geqslant 2z$ 时，该步骤是允许的。该步骤把 $(x,\lambda)$ 换成 $(x(1-\theta/k),\lambda)$，因此若 $2\lambda+k\lambda\,\mathcal{G}\big(z/(1-\theta/k)\big)\leqslant k\lambda\,\mathcal{G}(z)$，它与界 $P^{k\lambda\mathcal{G}(z)}$ 相容；对大的 $k$，这意味着 $-z\mathcal{G}'(z)\geqslant 2/\theta$。最佳选择是允许的最大步长，即 $\theta=\theta^*(2z)$。

与 $\Psi$ 对应的量是 $-z\Psi'(z)=1/(1-z)$；由引理 10.1 可以验证，$2/\theta^*(2z)<1/(1-z)$ 恰好当 $z<\frac1{10}$ 时成立。因此最佳策略是：对 $z\geqslant\frac1{10}$ 用 (i)，对 $z<\frac1{10}$ 用 (ii)；这导致
$$\mathcal{G}(z)=\Psi\big(\tfrac1{10}\big)+2\int_z^{1/10}\frac{\mathrm{d}u}{u\,\theta^*(2u)}\longrightarrow 2+\log 9+2I\big(\tfrac15\big)=2+\log 9+2\Lambda\qquad (z\to0).$$
于是，只要 $r>k(2+\log 9+2\Lambda)$，就应有 $\int_{\mathbb{T}}|f|^r\mathrm{d}\alpha\ll P^{r-k+\varepsilon}$。由于光滑 Weyl 和的圆法除了这类中值估计之外不需要别的东西（§9），只需再添 $o(k)$ 个变量，这就给出 $G(k)\leqslant(C_0+o(1))k$，其中 $C_0=(2+\log 9)+2\Lambda$。

实际上只能使用满足 $\theta\leqslant\Theta$ 的步骤，而由于模的舍入，定理 2.3 中的 $\Theta$ 必须小于 $k^{1/2}$。此时对小 $z$ 有 $-z\mathcal{G}'(z)=2/\Theta$，于是 $\mathcal{G}(z)$ 像 $(2/\Theta)\log(1/z)$ 那样增长并且无界。然而，在极端劣弧上（其他弧通过重标度化归到那里），$t$ 个因子 $f$ 的乘积由 Weyl 型界节省一个因子 $P^{t\tau_k}$；而要利用这一点，只需对 $0<\lambda\leqslant 1$ 有 $k\lambda\,\mathcal{G}(\lambda)\leqslant r\lambda+b$，其中某个 $b<t\tau_k$。这就是项 $-2T(\Theta)$ 与 $W_k(\Theta)$ 的来源：前者是上述积分中通过停在 $\sigma(\Theta)$ 而节省下来的部分；后者是在最优选取 $b$ 与 $t$ 之后，$\mathcal{G}$ 的尾部以 $k$ 个变量为单位所付出的代价。结果很简单：$r+t$ 必须超过 $k\mathcal{G}(\tau_k)$，其中 $\tau_k$ 落在满足 $-z\mathcal{G}'(z)=2/\Theta$ 的范围 $z\leqslant\frac12\sigma(\Theta)$ 内：水平 $|f|>P^{1-\tau_k}$ 不出现在极端劣弧上，因此势函数只需用到 $z\geqslant\tau_k$。（当 $\tau_k$ 大于 $\frac12\sigma(\Theta)$ 时，定理 2.3 的界等于这样一个关于 $\log z$ 的线性函数在 $\tau_k$ 处的值的 $k$ 倍：该线性函数在 $z\leqslant\frac12\sigma(\Theta)$ 上与 $\mathcal{G}$ 重合；这大于 $k\mathcal{G}(\tau_k)$。）于是 Weyl 型界的指数只通过 $\mathcal{G}$ 在该指数处的值而进入变量个数；见 §11.2。

### 3. 设置（Setup）

在 [12] 中，变量是取自大量大小递增的不相交区间的素数之积（每个区间取一个），再乘上一个光滑数。我们直接使用光滑数本身：即所有素因子都不超过 $R=P^{\eta}$ 的整数 $n\leqslant P$，其中 $\eta$ 是一个小的正数。方法对一个变量 $n$ 所要求的，是一个任意指定大小、与其余因子互素、且由不太小的素数构成的因子。除一个稀疏集合之外，所有光滑数都有这样的因子（引理 3.1 与 3.2）。用这些因子对光滑数上的和作分解，所得并非我们所出发的那种和的形状，因为一个整数在给定大小下有许多因子；这涉及权（引理 3.3）。因此我们始终使用具有任意模至多 $1$ 的系数的光滑数上的和。

#### 3.1. 参数与集合（Parameters and sets）

在 §§3–9 中，我们固定一个整数 $k\geqslant 37$ 以及一个对 $k$ 容许的数 $\Theta$。参数的选取顺序如下。首先
$$0<\delta_0<\min\Big\{\frac1{40},\frac12\big(1-\eta_k(\Theta)\big)\Big\},\qquad 0<\varepsilon_2\leqslant\min\Big\{\frac1{100},\delta_0\Big\},$$
$$0<\gamma\leqslant\frac1{100k},\qquad 0<\varepsilon\leqslant\tfrac12\delta_0\sigma(\Theta).\tag{3.1}$$
在 §§3–8 中，$\gamma$ 与 $\varepsilon$ 是满足 (3.1) 的任意数；在 §9 中，它们按变量个数取得很小。界 $\gamma\leqslant 1/(100k)$ 只是为了方便而加；证明并不本质地用到它。其次，设 $\eta$ 是一个相对于 $k$、$\Theta$、$\delta_0$、$\varepsilon_2$、$\gamma$ 与 $\varepsilon$ 足够小的正数；特别地
$$\eta\leqslant\frac{3\gamma\varepsilon_2}{k}.\tag{3.2}$$
最后，设 $P$ 是一个相对于此前所有参数都足够大的实数，并令
$$R:=P^{\eta},\qquad L:=\log P,\qquad p_0:=L^3.$$
对实数 $X\geqslant 1$，设 $\mathcal{W}(X)$ 为满足下述条件的函数 $a:\mathbb{N}\to\mathbb{C}$ 的集合：对一切 $n$ 有 $|a(n)|\leqslant 1$，且除非 $n\in\mathcal{A}(X,R)$（即除非 $n\leqslant X$ 且 $n$ 没有超过 $R$ 的素因子），有 $a(n)=0$。对 $a\in\mathcal{W}(X)$，我们置
$$F_a(\alpha):=\sum_n a(n)e(\alpha n^k),$$
并对 $W>0$ 置
$$D(X,W):=\sup_{a\in\mathcal{W}(X)}X^k\,\mathrm{meas}\big\{\alpha\in\mathbb{T}:|F_a(\alpha)|\geqslant X/W\big\}.$$
我们各定理中的指数和是
$$f(\alpha):=\sum_{n\in\mathcal{A}(P,R)}e(\alpha n^k),$$
它是 $\mathcal{A}(P,R)$ 的指示函数 $a$ 所对应的 $F_a$。由于 $|F_a|\leqslant X$，有 $D(X,W)\leqslant X^k$；且当 $W<1$ 时 $D(X,W)=0$。类 $\mathcal{W}(X)$ 在下文出现的各种运算下封闭。设 $a\in\mathcal{W}(X)$、$e\in\mathbb{N}$，并设 $b:\mathbb{N}\to\mathbb{C}$ 满足 $|b|\leqslant 1$。则函数 $n\mapsto a(n)b(n)$ 属于 $\mathcal{W}(X)$，而 $y\mapsto a(ey)b(y)$ 属于 $\mathcal{W}(X/e)$，因为 $ey\in\mathcal{A}(X,R)$ 蕴含 $y\in\mathcal{A}(X/e,R)$。

#### 3.2. 可用素数，以及分解（Usable primes, and the decomposition）

若 $p_0<p\leqslant R$，我们称素数 $p$ 是**可用的**（usable）；对 $n\in\mathbb{N}$，令 $u(n)$ 表示恰好整除 $n$ 一次的那些可用素数之积。§§4 与 5 将要应用到的模是 $u(n)$ 的无平方因子因子。一个所有素因子都可用的无平方因子数 $d$ 整除 $u(n)$，当且仅当 $d\mid n$ 且 $(d,n/d)=1$。

**引理 3.1（窗口内的因子）.** 设 $1<A_1\leqslant A_2$ 且 $A_2\geqslant RA_1$。每个不含超过 $R$ 的素因子、且满足 $v\geqslant A_2$ 的无平方因子数 $v$ 都有一个因子 $d$ 满足 $A_1\leqslant d\leqslant A_2$。

**证明.** 设 $p_1<\cdots<p_t$ 是 $v$ 的素因子，并置 $\pi_i:=p_1\cdots p_i$（$0\leqslant i\leqslant t$）。则 $\pi_0=1<A_1$ 且 $\pi_t=v\geqslant A_2$。设 $i$ 是使 $\pi_i\geqslant A_1$ 的最小下标。则 $i\geqslant 1$，且 $\pi_i=\pi_{i-1}p_i<A_1R\leqslant A_2$。□

**引理 3.2（可用素数很少）.** 对 $X\geqslant 1$ 与 $A\geqslant 1$，有
$$\#\{n\in\mathcal{A}(X,R):u(n)<A\}\leqslant 228\,e^{10L^{3/4}}X^{3/4}A^{1/4}.$$

**证明.** 设 $n\in\mathcal{A}(X,R)$ 且 $v(n):=n/u(n)$。$v(n)$ 的每个素因子要么不超过 $p_0$，要么是至少整除 $v(n)$ 两次的可用素数。因此 $v(n)=bs$，其中 $b$ 没有超过 $p_0$ 的素因子，而 $s$ 是平方满的（squarefull，即每个素因子的指数至少为 $2$）。由于 $n\mapsto(u(n),v(n))$ 是单射，左边至多为 $\sum_{1\leqslant w<A}\mathcal{V}(X/w)$，其中 $\mathcal{V}(V)$ 是这种使得 $bs\leqslant V$ 的配对 $(b,s)$ 的个数。由 Rankin 技巧（Rankin's device），有
$$\mathcal{V}(V)\leqslant V^{3/4}\sum_b b^{-3/4}\sum_s s^{-3/4}=V^{3/4}\prod_{p\leqslant p_0}\big(1-p^{-3/4}\big)^{-1}\prod_p\Big(1+\frac{p^{-3/2}}{1-p^{-3/4}}\Big).$$
有 $p^{-3/4}\leqslant 2^{-3/4}<0.6$，且对 $0\leqslant t\leqslant 0.6$ 有 $-\log(1-t)\leqslant 2.5t$；此外 $1/(1-p^{-3/4})<2.5$。于是两个乘积分别至多为
$$\exp\Big(2.5\sum_{2\leqslant l\leqslant p_0}l^{-3/4}\Big)\leqslant e^{10p_0^{1/4}}=e^{10L^{3/4}}$$
与
$$\exp\Big(2.5\sum_{l\geqslant 2}l^{-3/2}\Big)=e^{2.5(\zeta(3/2)-1)}<57.$$
最后 $\sum_{1\leqslant w<A}w^{-3/4}\leqslant 4A^{1/4}$。□

对 $a\in\mathcal{W}(X)$ 与 $e\in\mathbb{N}$，记 $a^{[e]}(y):=a(ey)$，于是 $a^{[e]}\in\mathcal{W}(X/e)$；对 $d\in\mathbb{N}$，令当 $(n,d)=1$ 时 $a^{(d)}(n):=a(n)$，否则 $a^{(d)}(n):=0$。下一个引理取代了 [12] 中按给定大小的素因子对变量上的和作拆分的那一恒等式。

**引理 3.3（分解）.** 设 $X\geqslant 1$，设 $1<A_1\leqslant A_2$ 且 $A_2\geqslant RA_1$，设 $\mathcal{D}$ 为所有素因子都可用的无平方因子数 $d\in[A_1,A_2]$ 的集合，并对 $n\in\mathbb{N}$ 令 $\mathcal{D}(n):=\{d\in\mathcal{D}:d\mid u(n)\}$。设 $a\in\mathcal{W}(X)$。令当 $u(n)\geqslant A_2$ 时 $a_1(n):=a(n)$，否则 $a_1(n):=0$；并对 $d\in\mathcal{D}$ 令
$$a^{*d}(y):=\begin{cases}a(dy)/\#\mathcal{D}(dy), & (y,d)=1\ \text{且}\ u(dy)\geqslant A_2,\\ 0, & \text{其他情形}.\end{cases}$$
(a) 对 $d\in\mathcal{D}$ 有 $a^{*d}\in\mathcal{W}(X/d)$，且
$$F_{a_1}(\alpha)=\sum_{d\in\mathcal{D}}F_a^{*d}(d^k\alpha),\qquad |F_a(\alpha)-F_{a_1}(\alpha)|\leqslant 228\,e^{10L^{3/4}}X^{3/4}A_2^{1/4}\qquad(\alpha\in\mathbb{T}).$$
(b) 设 $d$ 为无平方因子数。则
$$F_a(\alpha)-F_a^{(d)}(\alpha)=\sum_{\substack{e\mid d\\ e>1}}\big(-\mu(e)\big)F_{a^{[e]}}(e^k\alpha).$$

**证明.** (a) 若 $u(n)\geqslant A_2$，则对 $v=u(n)$ 应用引理 3.1 得 $\mathcal{D}(n)\neq\varnothing$，因为 $u(n)$ 的每个因子都是无平方因子且由可用素数构成的。于是
$$F_{a_1}(\alpha)=\sum_{u(n)\geqslant A_2}a(n)e(\alpha n^k)\sum_{d\in\mathcal{D}(n)}\frac{1}{\#\mathcal{D}(n)}.$$
对 $d\in\mathcal{D}$，条件 $d\in\mathcal{D}(n)$ 意味着 $n=dy$ 且 $(y,d)=1$。交换求和次序即得该恒等式。若 $a^{*d}(y)\neq 0$，则 $a(dy)\neq 0$，于是 $dy\in\mathcal{A}(X,R)$ 且 $y\in\mathcal{A}(X/d,R)$；从而 $a^{*d}\in\mathcal{W}(X/d)$。最后，$F_a-F_{a_1}$ 是遍历那些 $u(n)<A_2$ 的 $n\in\mathcal{A}(X,R)$ 的和，其系数的模至多 $1$，故引理 3.2 适用。

(b) 由于 $1_{(n,d)>1}=-\sum_{e\mid(n,d),\,e>1}\mu(e)$，左端等于
$$\sum_{\substack{e\mid d\\ e>1}}\big(-\mu(e)\big)\sum_{e\mid n}a(n)e(\alpha n^k),$$
而内层和就是 $F_{a^{[e]}}(e^k\alpha)$。□

**约定（Convention）.** 从现在起，隐含常数可以依赖于 $k$、$\Theta$、$\delta_0$、$\varepsilon_2$、$\gamma$、$\varepsilon$ 与 $\eta$，但绝不依赖于 $P$、$X$、$W$ 与 $\alpha$，也不依赖于系数 $a\in\mathcal{W}(X)$。在 §4 中，依赖关系在每个引理中说明。在 §§4 与 5 中（它们不依赖于本节），字母 $m$ 表示一个无平方因子的模；这两节所要应用到的模是引理 3.3 中的数 $d\in\mathcal{D}$。这样的模有 $O(\log P/\log\log P)$ 个素因子，这就是为什么 §4 的常数对 $m$ 的素因子个数的依赖在那里被明确写出。

### 4. 到整除 $m^k$ 的模的指数和（Exponential sums to moduli dividing $m^k$）

本节的结果不依赖于 §3 中所作的选择：这里 $k\geqslant 3$ 与 $J\geqslant 1$ 是任意整数，数 $X\geqslant 2$ 是实数，而 $m$ 是一个至多有 $J$ 个素因子、且所有素因子都超过 $k$ 的无平方因子自然数。我们记
$$\vartheta:=\frac{\log m}{\log X}.$$
进一步，$q$ 是 $m^k$ 的一个满足 $q>X$ 的因子，记 $U:=\log q/\log X$（于是 $1<U\leqslant k\vartheta$），并对 $p\mid m$ 记 $e_p:=v_p(q)$；整数 $a$ 与 $q$ 互素，并且
$$\mathcal{S}:=\sum_{\substack{n\leqslant X\\ (n,m)=1}}e\Big(\frac{an^k}{q}\Big).$$
本节的隐含常数至多依赖于 $k$，在出现时也依赖于 $\varepsilon$，只是它们可能含有因子 $c^J$，其中 $c$ 只依赖于 $k$ 与 $\varepsilon$；这将在本节末尾说明。这些结果将要应用到的模有 $O(\log X/\log\log X)$ 个素因子，因此这样的因子是 $X^{o(1)}$。在 [12, Lemma 3.1] 中，和 $\mathcal{S}$ 是通过把它拆成模 $m$ 的某个幂的合适因子 $A$ 的剩余类、并对每个类应用一个 Weyl 型估计 [3, Theorem 5] 来界定的。我们使用另外两种手段。第一种是带平移的 van der Corput 差分，其中平移量是 $q$ 的因子的倍数，随后作完全化；这符合 van der Corput 方法的 $q$ 类比 [23, 17] 及其 $p$ 进版本 [28] 的精神。第二种也使用具有合适模 $A$ 的等差数列 $n_0+Ay$，如同 Postnikov 与 Gallagher [16] 关于到幂次模的特征和（character sums to powerful moduli）的工作，但同时对所有这些等差数列应用 Vinogradov 中值定理。此外，初始项 $n_0$ 并不局限于模 $A$ 剩余类的一个代表系：它在一个长度约为 $2X$ 的区间上变化，使得每个 $n$ 被表示约 $X/A$ 次，而由此产生的关于 $n_0$ 的平均把所涉及多项式的第二个系数带入其中。对大的 $U$，第二种手段是更好的；与 [12] 的方法的比较见 §12.1。

**引理 4.1（局部和）.** 设 $p>k$ 为素数，设 $e\geqslant 1$ 与 $d$ 为整数且 $2\leqslant d\leqslant k$，设 $\ell\in\mathbb{Z}$，并设 $f\in\mathbb{Z}[t]$ 是一个多项式，其所有系数模 $p$ 与 $ct^d$ 的系数同余，其中 $p\nmid c$。则
$$\sum_{\substack{n\bmod p^e\\ p\nmid n}}e\Big(\frac{f(n)+\ell n}{p^e}\Big)\leqslant dp^{e/2}.$$

**证明.** 置 $f_\ell:=f+\ell t$。则 $f_\ell'\equiv cdt^{d-1}+\ell$ 且 $f_\ell''\equiv cd(d-1)t^{d-2}\ (\mathrm{mod}\ p)$，并且 $p\nmid cd(d-1)$，因为 $2\leqslant d\leqslant k<p$。因此只要 $p\nmid y$ 就有 $f_\ell''(y)\not\equiv 0\ (\mathrm{mod}\ p)$，而同余式 $f_\ell'(y)\equiv 0\ (\mathrm{mod}\ p)$ 在 $p\nmid y$ 的解至多有 $d-1$ 个，且都是单根。

对 $e=1$，$f_\ell$ 模 $p$ 的约化次数为 $d$，其中 $2\leqslant d<p$，故由 Weil 界 [41]，完全和 $\sum_{n\bmod p}e(f_\ell(n)/p)$ 的模至多为 $(d-1)\sqrt{p}$；去掉 $n=0$ 这一项至多损失 $1$，而 $(d-1)\sqrt{p}+1\leqslant d\sqrt{p}$。

设 $e\geqslant 2$ 且 $u:=\lfloor e/2\rfloor$。写 $n=y+p^ut$，其中 $y$ 模 $p^u$、$p\nmid y$，而 $t$ 模 $p^{e-u}$。由于 $3u\geqslant e$，Taylor 公式给出 $f_\ell(n)\equiv f_\ell(y)+f_\ell'(y)p^ut+\frac12f_\ell''(y)p^{2u}t^2\ (\mathrm{mod}\ p^e)$；这里 $\frac12f_\ell''=f_\ell^{(2)}/2!$ 是整系数多项式，而给出 $i\geqslant 3$ 各项的多项式 $f_\ell^{(i)}/i!$ 也是整系数的，并且由于 $iu\geqslant 3u\geqslant e$，它们模 $p^e$ 为零。

若 $e=2u$，则关于 $t$ 的求和当 $p^u\mid f_\ell'(y)$ 时为 $p^u$，否则为 $0$。若 $e=2u+1$，写 $t=t_0+pt_1$，其中 $t_0$ 模 $p$，$t_1$ 模 $p^u$。关于 $t_1$ 的求和除非 $p^u\mid f_\ell'(y)$ 否则为零；而若 $f_\ell'(y)=p^uw$，则关于 $t$ 的求和等于 $p^u$ 乘以二次 Gauss 和 $\sum_{t_0\bmod p}e\big((wt_0+\frac12f_\ell''(y)t_0^2)/p\big)$，其模为 $\sqrt{p}$，因为 $p$ 是奇数且 $p\nmid f_\ell''(y)$。

由第一段，$f_\ell'$ 模 $p$ 在 $p\nmid y$ 时的根都是单根且至多有 $d-1$ 个；Hensel 引理表明，满足 $p\nmid y$ 且 $p^u\mid f_\ell'(y)$ 的剩余类 $y$ 模 $p^u$ 至多有 $d-1$ 个。在两种情形中，所讨论的和的模都至多为 $(d-1)p^{e/2}$。□

**引理 4.2（完全化）.** 设 $q_1\mid m^k$ 且 $(a_1,q_1)=1$，设 $d$ 为整数且 $2\leqslant d\leqslant k$，并设 $f\in\mathbb{Z}[t]$ 使得对每个素数 $p\mid q_1$，$f$ 的系数模 $p$ 与 $c_pt^d$ 的系数同余，其中 $p\nmid c_p$。则对每个长度至多 $X$ 的区间 $I$，有
$$\sum_{\substack{n\in I\\ (n,m)=1}}e\Big(\frac{a_1f(n)}{q_1}\Big)\ll Xq_1^{-1/2}+q_1^{1/2}\log(2q_1m).$$

**证明.** 设 $m_0$ 是整除 $m$ 但不整除 $q_1$ 的素数之积，并令 $q_2:=q_1m_0$。函数 $\psi(n):=e(a_1f(n)/q_1)1_{(n,m)=1}$ 的周期为 $q_2$，于是 $\psi(n)=\sum_{\ell\bmod q_2}\widehat{\psi}(\ell)e(\ell n/q_2)$，其中 $\widehat{\psi}(\ell)=q_2^{-1}\sum_{n\bmod q_2}\psi(n)e(-\ell n/q_2)$。由中国剩余定理，数 $q_2\widehat{\psi}(\ell)$ 是若干局部和之积，对每个素数 $p\mid m$ 有一个。对 $p\mid q_1$，该局部和属于引理 4.1 所处理的那一类，模为 $p^e$、$e=v_p(q_1)$，其中以 $f$ 乘以一个与 $p$ 互素的整数代替 $f$；它的模至多为 $kp^{e/2}$。对 $p\mid m_0$，它是 Ramanujan 和 $\sum_{n\bmod p,\,p\nmid n}e(\ell'n/p)$，其中 $(\ell',p)=(\ell,p)$，其模至多为 $(\ell,p)$。因此 $|\widehat{\psi}(\ell)|\leqslant k^Jq_1^{1/2}(\ell,m_0)/q_2$。我们取满足 $|\ell|\leqslant(q_2-1)/2$ 的代表 $\ell$，这是可能的，因为 $q_2$ 是奇数。由于
$$\Big|\sum_{n\in I}e\Big(\frac{\ell n}{q_2}\Big)\Big|\leqslant\min\Big\{X+1,\frac{1}{2\|\ell/q_2\|}\Big\}=\min\Big\{X+1,\frac{q_2}{2|\ell|}\Big\},$$
所讨论的和至多为
$$k^Jq_1^{1/2}\Big(\frac{X+1}{q_1}+\sum_{1\leqslant\ell\leqslant q_2/2}\frac{(\ell,m_0)}{\ell}\Big)\leqslant k^J\big((X+1)q_1^{-1/2}+2^Jq_1^{1/2}(1+\log q_2)\big),$$
这是因为 $\sum_{\ell\leqslant q_2/2}(\ell,m_0)/\ell\leqslant\sum_{g\mid m_0}\sum_{\ell'\leqslant q_2/(2g)}1/\ell'$，而 $m_0$ 至多有 $2^J$ 个因子。这给出该引理，因为 $X+1\leqslant 2X$ 且 $q_2\leqslant q_1m$。$q_1=1$ 的情形（此时关于 $f$ 的假设是空的）也包含在内；它在引理 4.3(ii) 中会用到。□

我们将使用下述形式的 Weyl–van der Corput 不等式。设 $(\xi_n)_{n\in\mathbb{Z}}$ 为复数，满足对 $n\notin[1,X]$ 有 $\xi_n=0$，并设 $A,Y\in\mathbb{N}$ 且 $AY\leqslant X$。则
$$\Big|\sum_n\xi_n\Big|^2\leqslant\frac{2X}{Y}\sum_{|y|<Y}\Big|\sum_n\xi_{n+yA}\overline{\xi_n}\Big|.\tag{4.1}$$
事实上，有 $Y\sum_n\xi_n=\sum_n\sum_{0\leqslant y<Y}\xi_{n+yA}$，其中 $n$ 取遍 $(-AY,X]$ 中的整数，这样的整数至多有 $2X$ 个。由 Cauchy 不等式，
$$Y^2\Big|\sum_n\xi_n\Big|^2\leqslant 2X\sum_n\Big|\sum_{0\leqslant y<Y}\xi_{n+yA}\Big|^2=2X\sum_{|y|<Y}(Y-|y|)\sum_n\xi_{n+yA}\overline{\xi_n},$$
这就给出 (4.1)。

**引理 4.3（差分）.** (i) 有 $\mathcal{S}\ll q^{1/2}\log(2qm)$。
(ii) 设 $1\leqslant j\leqslant k-2$ 且 $U\geqslant j+2^{-j}$，并置 $\varrho:=(j+2-U)/(2^{j+2}-2)$。若 $\varrho\geqslant\vartheta$，则
$$\mathcal{S}\ll X^{1-\varrho+\vartheta/2}\log(2qm).$$

**证明.** (i) 是引理 4.2 取 $q_1=q$、$a_1=a$、$f=t^k$ 的情形，因为 $X<q$。

(ii) 注意 $\varrho\geqslant\vartheta>0$。假设 $U\geqslant j+2^{-j}$ 等价于 $2^{j+1}\varrho\leqslant 1$，因此各数 $\mu_i:=(1-2^i\varrho)/U$（$1\leqslant i\leqslant j$）都是正的。置
$$s_{i,p}:=\max\{1,\lceil\mu_ie_p\rceil\},\qquad A_i:=\prod_{p\mid m}p^{s_{i,p}},\qquad Y_i:=\lfloor X/A_i\rfloor.$$
则 $A_i\leqslant q^{\mu_i}m=X^{1-2^i\varrho+\vartheta}\leqslant X^{1-\varrho}$，于是 $Y_i\geqslant 1$ 且 $Y_i\geqslant\frac12X^{2^i\varrho-\vartheta}$。整除 $m$ 的每个素数都整除每个 $A_i$；因此平移 $n\mapsto n+yA_i$ 保持条件 $(n,m)=1$。对 $0\leqslant i\leqslant j$ 以及整数元组 $\mathbf{y}=(y_1,\ldots,y_i)$，设 $\Delta_{\mathbf{y}}$ 为 $an^k/q$ 以步长 $y_1A_1,\ldots,y_iA_i$ 所作的 $i$ 重差分，即
$$\Delta_{\mathbf{y}}(n):=\frac{a}{q}\sum_{\boldsymbol{\epsilon}\in\{0,1\}^i}(-1)^{i-\epsilon_1-\cdots-\epsilon_i}\big(n+\epsilon_1y_1A_1+\cdots+\epsilon_iy_iA_i\big)^k,$$
设 $\mathcal{I}_{\mathbf{y}}$ 为使一切 $\boldsymbol{\epsilon}\in\{0,1\}^i$ 都满足 $n+\epsilon_1y_1A_1+\cdots+\epsilon_iy_iA_i\in[1,X]$ 的实数 $n$ 的集合，它是包含在 $[1,X]$ 中的一个区间；并置
$$\mathcal{S}_{\mathbf{y}}:=\sum_{\substack{n\in\mathcal{I}_{\mathbf{y}}\\ (n,m)=1}}e\big(\Delta_{\mathbf{y}}(n)\big);$$
于是当 $i=0$ 时 $\mathcal{S}_{\mathbf{y}}=\mathcal{S}$。我们用关于 $i$ 的归纳法证明
$$|\mathcal{S}|^{2^i}\ll X^{2^i}\sum_{l=1}^iY_l^{-2^{i-l}}+\frac{X^{2^i-1}}{Y_1\cdots Y_i}\sum_{\substack{\mathbf{y}=(y_1,\ldots,y_i)\\ 0<|y_l|<Y_l}}|\mathcal{S}_{\mathbf{y}}|\qquad(1\leqslant i\leqslant j).\tag{4.2}$$
设 $1\leqslant i\leqslant j$，并设 $\mathbf{y}'=(y_1,\ldots,y_{i-1})$。我们把 (4.1) 取 $A=A_i$、$Y=Y_i$ 应用于数 $\xi_n:=e(\Delta_{\mathbf{y}'}(n))$（$n\in\mathcal{I}_{\mathbf{y}'}$，$(n,m)=1$），而对所有其他 $n$ 取 $\xi_n:=0$。由于 $(n+y_iA_i,m)=(n,m)$，且 $\Delta_{\mathbf{y}'}(n+y_iA_i)-\Delta_{\mathbf{y}'}(n)=\Delta_{\mathbf{y}}(n)$（其中 $\mathbf{y}=(y_1,\ldots,y_i)$），(4.1) 右端的内层和在 $y_i\neq 0$ 时就是 $\mathcal{S}_{\mathbf{y}}$，而在 $y_i=0$ 时它等于 $\sum_n|\xi_n|^2\leqslant X$。于是
$$|\mathcal{S}_{\mathbf{y}'}|^2\leqslant\frac{2X^2}{Y_i}+\frac{2X}{Y_i}\sum_{0<|y_i|<Y_i}|\mathcal{S}_{(y_1,\ldots,y_i)}|.$$
对 $i=1$ 这就是 (4.2)。对 $2\leqslant i\leqslant j$，我们把 $i-1$ 时的 (4.2) 平方，对至多 $2^{i-1}Y_1\cdots Y_{i-1}$ 个元组 $\mathbf{y}'$ 上的和用 Cauchy 不等式，再代入上一个显示式；这就给出 $i$ 时的 (4.2)。从现在起在 (4.2) 中取 $i=j$，并令 $\mathbf{y}=(y_1,\ldots,y_j)$。按多项式定理展开 $\Delta_{\mathbf{y}}$，只有含每个步长 $y_iA_i$ 的那些单项式保留下来，于是
$$\Delta_{\mathbf{y}}(n)=\frac{ay_1\cdots y_jA_1\cdots A_j}{q}f_{\mathbf{y}}(n),\qquad f_{\mathbf{y}}\in\mathbb{Z}[t],$$
并且 $f_{\mathbf{y}}$ 的系数模每个素数 $p\mid m$ 与 $\frac{k!}{(k-j)!}t^{k-j}$ 的系数同余，因为其他每一项都多带一个因子 $y_iA_i$。注意 $p\nmid k!$ 且 $k-j\geqslant 2$。令 $q_A:=q/(q,A_1\cdots A_j)$。整除 $q_A$ 的素数不整除 $A_1\cdots A_j/(q,A_1\cdots A_j)$，因此 $ay_1\cdots y_jA_1\cdots A_j/q$ 的既约分母是 $q_A/(q_A,y_1\cdots y_j)$。取 $d=k-j$ 应用引理 4.2 得
$$\mathcal{S}_{\mathbf{y}}\ll X(q_A,y_1\cdots y_j)^{1/2}q_A^{-1/2}+q_A^{1/2}\log(2qm).$$
满足 $g\mid y_1\cdots y_j$ 的 $\mathbf{y}$ 的个数至多为 $d_j(g)2^jY_1\cdots Y_j/g$，其中 $d_j(g)$ 是把 $g$ 分解为 $j$ 个因子所得分解的个数；而 $q_A$ 至多有 $(k+1)^J$ 个因子；因此 $\sum_{\mathbf{y}}(q_A,y_1\cdots y_j)^{1/2}\ll Y_1\cdots Y_j$。于是
$$|\mathcal{S}|^{2^j}\ll X^{2^j}\sum_{i=1}^jY_i^{-2^{j-i}}+X^{2^j-1}\big(Xq_A^{-1/2}+q_A^{1/2}\log(2qm)\big).$$
现在 $v_p(q_A)=\max\{e_p-\sum_is_{i,p},0\}$ 介于 $e_p(1-\sum_i\mu_i)-j$ 与 $e_p(1-\sum_i\mu_i)$ 之间，并且
$$E:=U\Big(1-\sum_{i=1}^j\mu_i\Big)=U-j+(2^{j+1}-2)\varrho=2-2^{j+1}\varrho\geqslant 1,$$
最后一个等式正是 $\varrho$ 的定义。从而 $X^{E-j\vartheta}\leqslant q_A\leqslant X^E$，而上面三项分别至多为
$$2^{2j}jX^{2^j(1-\varrho)+2^{j-1}\vartheta},\qquad X^{2^j-1+2^j\varrho+j\vartheta/2},\qquad X^{2^j(1-\varrho)}\log(2qm).$$
中间一项不超过 $X^{2^j(1-\varrho)+2^{j-1}\vartheta}$，因为 $2^{j+1}\varrho\leqslant 1$ 且 $j\leqslant 2^j$。□

**引理 4.4（平移剩余类上的中值）.** 设 $D$ 为整数，$4\leqslant D\leqslant k-1$ 且 $U/(D+1)+\vartheta<1$。则对每个 $\varepsilon>0$，有
$$\mathcal{S}\ll X^{1+\varepsilon-\varrho'},\qquad \varrho':=\frac{1}{D(D+1)}\min\Big\{\frac{2U}{D+1}-2D\vartheta,\ 1-D\vartheta,\ D\Big(1-\frac{U}{D+1}\Big)-D\vartheta\Big\}.$$

**证明.** 设 $s_p:=\max\{1,\lceil e_p/(D+1)\rceil\}$，$A:=\prod_{p\mid m}p^{s_p}$，于是 $A\leqslant q^{1/(D+1)}m<X$；并置 $Y:=\lfloor X/A\rfloor$；于是 $Y\geqslant 1$ 且 $AY\leqslant X<2AY$。令当 $1\leqslant n\leqslant X$ 且 $(n,m)=1$ 时 $\xi(n):=e(an^k/q)$，而对所有其他整数 $n$ 令 $\xi(n):=0$。整除 $m$ 的每个素数都整除 $A$，因此对一切整数 $n_0$ 与 $y$ 有 $(n_0+Ay,m)=(n_0,m)$。于是每个满足 $\xi(n)\neq0$ 的 $n$ 都恰有 $Y$ 个表示 $n=n_0+Ay$（$0\leqslant y<Y$），且在每个表示中 $n_0$ 属于集合 $\mathcal{R}$——它由所有满足 $-AY<n_0\leqslant X$ 与 $(n_0,m)=1$ 的整数 $n_0$ 组成。从而
$$Y\mathcal{S}=\sum_{n_0\in\mathcal{R}}\sum_{0\leqslant y<Y}\xi(n_0+Ay),\qquad \#\mathcal{R}\leqslant 2X.\tag{4.3}$$
因此，等差数列 $n_0+Ay$ 并非限制为模 $A$ 的每个剩余类只取一个：每个类由同一个等差数列的约 $2Y$ 个平移来代表，而下面要利用的正是对这些平移的平均。

设 $n_0\in\mathcal{R}$。满足 $0\leqslant y<Y$ 与 $1\leqslant n_0+Ay\leqslant X$ 的整数 $y$ 构成一个区间。由于 $(D+1)s_p\geqslant e_p$，$a(n_0+Ay)^k/q$ 中 $y^i$ 的系数对 $i>D$ 是整数，因此对这些 $y$ 有
$$\xi(n_0+Ay)=e\Big(\sum_{i=0}^D\alpha_i(n_0)y^i\Big),\qquad \alpha_i(n_0):=\frac aq\binom ki A^in_0^{k-i}.$$
对 $\beta\in\mathbb{R}^D$ 与 $t\in\mathbb{N}$，令 $g_t(\beta):=\sum_{0\leqslant y<t}e(\beta_1y+\cdots+\beta_Dy^D)$，$g^*(\beta):=\max_{t\leqslant Y}|g_t(\beta)|$，并记 $\boldsymbol{\alpha}(n_0):=(\alpha_1(n_0),\ldots,\alpha_D(n_0))$。(4.3) 中的内层和是两个"从首段起求和"之差，故其模至多为 $2g^*(\boldsymbol{\alpha}(n_0))$。取 $2w:=D(D+1)$，由 Hölder 不等式得
$$Y^{2w}|\mathcal{S}|^{2w}\leqslant\Big(2\sum_{n_0\in\mathcal{R}}g^*(\boldsymbol{\alpha}(n_0))\Big)^{2w}\leqslant 2^{2w}(2X)^{2w-1}\sum_{n_0\in\mathcal{R}}g^*(\boldsymbol{\alpha}(n_0))^{2w}.\tag{4.4}$$
令 $\mathcal{Q}:=\prod_{i\leqslant D}[-Y^{-i},Y^{-i}]$，并设 $\beta\in\boldsymbol{\alpha}+\mathcal{Q}$。每个 $y^i$ 在 $[0,Y]$ 上单调，故多项式 $\sum_i(\alpha_i-\beta_i)y^i$ 在 $[0,Y]$ 上的全变差至多为 $\sum_i|\alpha_i-\beta_i|Y^i\leqslant D$；因此 $y\mapsto e(\sum_i(\alpha_i-\beta_i)y^i)$ 在 $[0,Y]$ 上的全变差至多 $2\pi D$，而分部求和给出 $g^*(\boldsymbol{\alpha})\leqslant(1+2\pi D)g^*(\beta)$。对 $\beta\in\boldsymbol{\alpha}(n_0)+\mathcal{Q}$ 作平均、对 $n_0$ 求和，并利用 $g^*$ 对每个变量以 $1$ 为周期，我们得到（对给定的 $n_0$，$\mathbb{R}^D$ 中的一点至多落在 $3^D$ 个形如 $\boldsymbol{\alpha}(n_0)+\mathcal{Q}+\mathbf{m}$（$\mathbf{m}\in\mathbb{Z}^D$）的集合中，因为 $\mathcal{Q}$ 的边长至多为 $2$）
$$\sum_{n_0\in\mathcal{R}}g^*(\boldsymbol{\alpha}(n_0))^{2w}\ll Y^{D(D+1)/2}\mathcal{N}\int_{\mathbb{T}^D}g^*(\beta)^{2w}\,\mathrm{d}\beta,\tag{4.5}$$
其中
$$\mathcal{N}:=\sup_{\beta\in\mathbb{R}^D}\#\{n_0\in\mathcal{R}:\beta\in\boldsymbol{\alpha}(n_0)+\mathcal{Q}+\mathbb{Z}^D\}.$$
其次，取 $\mathbf{e}_1:=(1,0,\ldots,0)$，有恒等式
$$g_t(\beta)=\int_0^1g_Y(\beta+u\mathbf{e}_1)\sum_{0\leqslant y<t}e(-uy)\,\mathrm{d}u\qquad(t\leqslant Y),$$
而界 $\big|\sum_{0\leqslant y<t}e(-uy)\big|\leqslant\min\{Y,1/(2\|u\|)\}$ 与 Hölder 不等式给出
$$\int_{\mathbb{T}^D}g^*(\beta)^{2w}\,\mathrm{d}\beta\ll(\log 2Y)^{2w}\int_{\mathbb{T}^D}|g_Y(\beta)|^{2w}\,\mathrm{d}\beta\ll Y^{w+\varepsilon},$$
最后一个界是 Bourgain、Demeter 与 Guth [5] 对次数 $D\geqslant 4$ 所证明、以及 Wooley [50] 借助嵌套有效同余法对所有次数所证明的 Vinogradov 中值定理；由平移不变性，$0\leqslant y<Y$ 上的和与 $1\leqslant y\leqslant Y$ 上的和具有相同的中值。（引理中 $D\geqslant 4$ 的限制在证明中并未用到；更小的 $D$ 不需要。）由于 $D(D+1)/2=w$，由 (4.4) 与 (4.5) 推得
$$|\mathcal{S}|^{2w}\ll X^{2w-1}\mathcal{N}Y^{\varepsilon},\qquad\text{即}\qquad \mathcal{S}\ll X^{1+\varepsilon}\Big(\frac{\mathcal{N}}{X}\Big)^{1/(D(D+1))}.\tag{4.6}$$

我们用两个首项系数来界定 $\mathcal{N}$。置 $q_D:=\prod_{p\mid m}p^{\max\{e_p-Ds_p,0\}}$。由于对 $p\mid m$ 有 $p\nmid a\binom kD$，有
$$\alpha_D(n_0)\equiv\frac{bn_0^{k-D}}{q_D}\ (\mathrm{mod}\ 1)\qquad\text{其中 }(b,q_D)=1.$$
此外 $q_D\mid A$，因为 $e_p-Ds_p\leqslant s_p$；于是 $\alpha_D(n_0)$ 只依赖于 $n_0$ 模 $q_D$ 的剩余类。其次，对整数 $\rho$ 与 $t$，二项式定理给出
$$\alpha_{D-1}(\rho+At)=\frac aq\binom{k}{D-1}A^{D-1}\sum_{i\geqslant 0}\binom{k-D+1}{i}\rho^{k-D+1-i}A^it^i\equiv\alpha_{D-1}(\rho)+D\alpha_D(\rho)t\ (\mathrm{mod}\ 1),$$
因为 $q$ 整除 $A^{D+1}$，故 $i\geqslant 2$ 的项都是整数；并且 $(k-D+1)\binom{k}{D-1}$ 等于 $D\binom kD$。若 $(\rho,m)=1$，则 $D\alpha_D(\rho)\equiv b'/q_D\ (\mathrm{mod}\ 1)$，其中 $(b',q_D)=1$，因为 $m$ 的任何素因子都不整除 $D$。于是，当 $t$ 取遍 $q_D$ 个连续整数时，各数 $\alpha_{D-1}(\rho+At)$ 模 $1$ 恰好取遍 $q_D$ 个点 $\alpha_{D-1}(\rho)+j/q_D$（$0\leqslant j<q_D$），每点一次。

现在固定 $\beta\in\mathbb{R}^D$，并把 $\mathcal{R}$ 中的元素写成 $n_0=\rho+At$，其中 $1\leqslant\rho\leqslant A$、$(\rho,m)=1$、$t\in\mathbb{Z}$。对每个 $\rho$，使 $\rho+At\in\mathcal{R}$ 的整数 $t$ 是连续的，且至多有 $2Y+1\leqslant 3Y$ 个，因为它们落在一个长度为 $X/A+Y<2Y+1$ 的半开区间内。条件 $\|\alpha_D(n_0)-\beta_D\|\leqslant Y^{-D}$ 只涉及 $\rho$。模 $q_D$ 的剩余类 $c$ 中至多有 $2q_DY^{-D}+1$ 个满足 $\|c/q_D-\beta_D\|\leqslant Y^{-D}$；映射 $r\mapsto r^{k-D}$ 在模 $q_D$ 的既约剩余类上是至多 $k^J$ 对一的（注意 $k-D\geqslant 1$，且 $q_D$ 至多有 $J$ 个素因子，它们都是奇数）；而模 $q_D$ 的每个剩余类含有 $A/q_D$ 个 $\rho$。因此该条件对至多 $k^J(A/q_D)(2q_DY^{-D}+1)$ 个 $\rho$ 成立。对其中的每个 $\rho$，使 $\rho+At\in\mathcal{R}$ 且 $\|\alpha_{D-1}(\rho+At)-\beta_{D-1}\|\leqslant Y^{1-D}$ 的 $t$ 的个数至多为 $3Y$。由上一段，它也至多为 $(3Y/q_D+1)(2q_DY^{1-D}+1)$：$t$ 的取值可以被至多 $3Y/q_D+1$ 个长为 $q_D$ 的连续整数块覆盖，而在每块中，点 $\alpha_{D-1}(\rho)+j/q_D$ 里至多有 $2q_DY^{1-D}+1$ 个落在 $\beta_{D-1}$ 模 $1$ 的 $Y^{1-D}$ 邻域内。因此
$$\mathcal{N}\leqslant k^J\frac{A}{q_D}\Big(\frac{2q_D}{Y^D}+1\Big)\min\Big\{3Y,\ \Big(\frac{3Y}{q_D}+1\Big)\Big(\frac{2q_D}{Y^{D-1}}+1\Big)\Big\}.$$
若 $q_D>Y^D$，我们用最小值中的第一项，得到 $\mathcal{N}\leqslant 9k^JAY^{1-D}$。若 $q_D\leqslant Y^D$，则第二项给出
$$\mathcal{N}\leqslant 3k^J\frac{A}{q_D}\Big(\frac{6}{Y^{D-2}}+\frac{3Y}{q_D}+\frac{2q_D}{Y^{D-1}}+1\Big).$$
由于 $AY\leqslant X$ 且 $D\geqslant 2$，我们断定在两种情形下都有
$$\frac{\mathcal{N}}{X}\ll\frac{1}{q_D^2}+\frac{1}{q_DY}+\frac{1}{Y^D}.\tag{4.7}$$
最后，$Y\geqslant X/(2A)\geqslant\frac12X^{1-U/(D+1)-\vartheta}$，而不等式 $e_p-Ds_p\geqslant e_p/(D+1)-D$ 给出 $q_D\geqslant q^{1/(D+1)}m^{-D}=X^{U/(D+1)-D\vartheta}$。此外 $A/q_D$ 整除 $m^D$：$p$ 在 $A/q_D$ 中的指数是 $\min\{s_p,(D+1)s_p-e_p\}$，而当 $e_p\geqslant 1$ 时 $(D+1)s_p-e_p\leqslant D$，当 $e_p=0$ 时 $s_p=1$。因此 $q_DY\geqslant q_DX/(2A)\geqslant\frac12Xm^{-D}=\frac12X^{1-D\vartheta}$。该引理现在由 (4.6) 与 (4.7) 推出。□

下一个引理把前面几个引理结合起来。回顾定义 2.1 与 2.2。

**引理 4.5.** 设 $k\geqslant 37$，$\Theta$ 对 $k$ 容许，设 $1<\theta\leqslant\Theta$，并设 $m\leqslant X^{\theta/k}$。则对每个 $\varepsilon>0$，有
$$\mathcal{S}\ll X^{1-(1-\eta_k(\theta))\varsigma(U)+\varepsilon}\leqslant X^{1-(1-\eta_k(\theta))\sigma(\theta)+\varepsilon}.$$

**证明.** 这里 $\vartheta\leqslant\theta/k\leqslant\varpi(\theta)$ 且 $1<U\leqslant k\vartheta\leqslant\theta$，这给出第二个不等式。此外由 (2.2) 有 $\vartheta\kappa(\theta)\leqslant\eta_k(\theta)<1$。我们断言：在表 2 所列的每个 $U$ 的范围内，表中指明的引理给出
$$\mathcal{S}\ll X^{1-(1-\vartheta\kappa(\theta))\varsigma(U)+\varepsilon}.\tag{4.8}$$
这就够了。注意一个范围只当 $\theta$ 超过其左端点时才含有满足 $U\leqslant\theta$ 的点。

**表 2.** 引理 4.5 证明中的各种情形。最后两行中 $D$ 取遍整数 $D\geqslant 4$。

| 行号 | $U$ 的范围 | 引理 | $\varsigma(U)$ | $\varsigma(U)\geqslant$ |
|---|---|---|---|---|
| 1 | $1<U\leqslant\frac32$ | 4.3(i) | $(2-U)/2$ | $\frac14$ |
| 2 | $\frac32<U\leqslant\frac94$ | 4.3(ii)，$j=1$ | $(3-U)/6$ | $\frac18$ |
| 3 | $\frac94<U\leqslant\frac{25}{8}$ | 4.3(ii)，$j=2$ | $(4-U)/14$ | $\frac1{16}$ |
| 4 | $\frac{25}{8}<U\leqslant\frac72$ | 4.3(ii)，$j=3$ | $(5-U)/30$ | $\frac1{20}$ |
| 5 | $\frac72<U\leqslant\frac{15}{4}$ | 4.4，$D=4$ | $\frac1{20}$ | $\frac1{20}$ |
| 6 | $D-\frac1D<U\leqslant\frac{(D+1)^2}{D+2}$ | 用 $D$ 的 4.4 | $(D+1-U)/(D+1)^2$ | $\frac1{(D+1)(D+2)}$ |
| 7 | $\frac{(D+1)^2}{D+2}<U\leqslant D+1-\frac1{D+1}$ | 用 $D+1$ 的 4.4 | $\frac1{(D+1)(D+2)}$ | $\frac1{(D+1)(D+2)}$ |

**第 1 至 4 行.** 在第 1 行，引理 4.3(i) 给出 $\mathcal{S}\ll X^{U/2}\log(2qm)$，而 $1-\varsigma(U)=U/2$。在第 2、3、4 行，引理 4.3(ii) 中的数 $\varrho$ 等于 $\varsigma(U)$，而假设 $U\geqslant j+2^{-j}$ 成立。在这些范围上 $\varsigma$ 递减，因此 $\varsigma(U)$ 分别至少为 $\frac18$、$\frac1{16}$ 与 $\frac1{20}$。第 3 行仅当 $\theta>\frac94$ 时才出现，第 4 行仅当 $\theta>\frac{25}{8}$ 时才出现；因此 $\kappa(\theta)$ 在第 2、3、4 行分别至少为 $4,8,10$，而 $\vartheta\leqslant\varpi(\theta)$ 至多分别为 $\frac1{16},\frac1{16},\frac1{20}$。于是在这三行中都有 $\varrho\geqslant\vartheta$ 且 $\kappa(\theta)\varsigma(U)\geqslant\frac12$。由于 $j\leqslant k-2$，引理 4.3(ii) 适用并给出 $\mathcal{S}\ll X^{1-\varsigma(U)+\vartheta/2}\log(2qm)$，其中 $\frac12\vartheta\leqslant\vartheta\kappa(\theta)\varsigma(U)$。因子 $\log(2qm)\ll\log X$ 被吸收到 $X^{\varepsilon}$ 中。

**第 5 至 7 行.** 设 $D'$ 表示应用引理 4.4 时的次数：第 5 行 $D'=4$，第 6 行 $D'=D$，第 7 行 $D'=D+1$。在这三行中都有
$$\max\Big\{\frac72,\frac{D'^2}{D'+1}\Big\}<U\leqslant\frac{(D'+1)^2}{D'+2},\tag{4.9}$$
因为 $D-\frac1D\geqslant\frac{D^2}{D+1}$ 且 $D'-\frac1{D'}\leqslant\frac{(D'+1)^2}{D'+2}$。置
$$V:=D'\Big(1-\frac{U}{D'+1}\Big)\qquad\text{与}\qquad T_0:=\min\{1,V\}.$$
则由 (4.9) 有 $V\geqslant D'/(D'+2)$，且 $D'(D'+1)\varsigma(U)=T_0$：事实上 $V\geqslant 1$ 恰好当 $U\leqslant D'-\frac1{D'}$ 时成立，而这在第 5 与第 7 行中是情形，那里 $\varsigma(U)=\frac1{D'(D'+1)}$；而在第 6 行中 $V\leqslant 1$ 且 $\varsigma(U)=V/(D'(D'+1))$。记 $\kappa:=\kappa(\theta)$；由于 $\theta\geqslant U>\frac72$，有 $\kappa\geqslant\theta+4\geqslant U+4$。由 (4.9) 得 $D'<U+1$，于是
$$\kappa>D'+2\qquad\text{且}\qquad \kappa U\geqslant U(U+4)>\frac{D'^2(D'+2)^2}{(D'+1)^2}\geqslant D'(D'+1),$$
最后一个不等式等价于 $D'(D'+2)^2\geqslant(D'+1)^3$。此外 $D'\geqslant 4$，且 $D'<\theta+1\leqslant k-1$，因为 $\theta\leqslant\Theta<\sqrt{k}$。最后，由 (4.9) 有 $1-U/(D'+1)\geqslant 1/(D'+2)$，且 $1/(D'+2)>1/\kappa>\vartheta$；因此引理 4.4 可以以 $D'$ 代替 $D$ 来应用。它给出 $\mathcal{S}\ll X^{1+\varepsilon-\varrho'}$，其中
$$D'(D'+1)\varrho'=\min\Big\{\frac{2U}{D'+1}-2D'\vartheta,\ 1-D'\vartheta,\ V-D'\vartheta\Big\},$$
而剩下的就是要证明右端三个数每一个都至少为 $T_0(1-\kappa\vartheta)$。回顾 $0<T_0\leqslant 1$ 且 $0<\vartheta<1/\kappa$。差 $\frac{2U}{D'+1}-2D'\vartheta-(1-\kappa\vartheta)$ 是关于 $\vartheta$ 的线性函数，它在 $\vartheta=0$ 处（因为由 (4.9) 有 $2U\geqslant D'+1$）与在 $\vartheta=1/\kappa$ 处（因为 $\kappa U\geqslant D'(D'+1)$）都非负。因此第一个数至少为 $1-\kappa\vartheta\geqslant T_0(1-\kappa\vartheta)$；第二个数也是如此，因为 $\kappa>D'$。最后，$V-D'\vartheta\geqslant T_0-D'\vartheta\geqslant T_0-T_0\kappa\vartheta$，因为 $T_0\kappa\geqslant D'\kappa/(D'+2)\geqslant D'$。这就证明了第 5 至 7 行中的 (4.8)。□

**对 $J$ 的依赖.** 我们指出数 $J$ 在引理 4.2–4.5 的隐含常数中出现在何处；所有其他常数只依赖于 $k$ 与 $\varepsilon$。在引理 4.2 中，证明给出的界是 $k^J\big((X+1)q_1^{-1/2}+2^Jq_1^{1/2}(1+\log q_2)\big)$，而 $1+\log q_2\leqslant 2\log(2q_1m)$；因此隐含常数至多为 $4(2k)^J$。在引理 4.3 中，第 (i) 部分是引理 4.2 的特殊情形。在第 (ii) 部分，不等式 (4.2) 的证明中所用常数只依赖于 $j<k$，因为它来自 (4.1)、Cauchy 不等式以及元组个数 $2^{i-1}Y_1\cdots Y_{i-1}$，而各和 $\mathcal{S}_{\mathbf{y}}$ 由引理 4.2 估计。此外
$$\sum_{\mathbf{y}}(q_A,y_1\cdots y_j)^{1/2}\leqslant\sum_{g\mid q_A}g^{1/2}\#\{\mathbf{y}:g\mid y_1\cdots y_j\}\leqslant 2^jY_1\cdots Y_j\sum_{g\mid q_A}d_j(g)g^{-1/2},$$
并且 $\sum_{g\mid q_A}d_j(g)\leqslant(k+1)^J\binom{2k}{k}^J$，因为 $q_A$ 整除 $m^k$，故至多有 $J$ 个素因子，每个的指数至多为 $k$，且对 $\nu\leqslant k$、$j<k$ 有 $d_j(p^\nu)=\binom{\nu+j-1}{j-1}\leqslant\binom{2k}{k}$。其余因子只依赖于 $k$。因此 $|\mathcal{S}|^{2^j}$ 的界所带的隐含常数至多为 $c(k)^J$，而 $|\mathcal{S}|$ 的界所带的至多为 $c(k)^{J/2^j}\leqslant c(k)^J$。在引理 4.4 中，$J$ 只通过 $\mathcal{N}$ 的界中的因子 $k^J$ 进入，它贡献因子 $k^{J/(D(D+1))}$。引理 4.5 把这些引理结合起来，其中因子 $\log X$ 与 $\log(2qm)\ll\log X$ 被吸收到 $X^{\varepsilon}$ 中，而其常数只依赖于 $k$ 与 $\varepsilon$（注意 $\theta\leqslant\Theta<\sqrt{k}$）。于是引理 4.5 中的隐含常数至多为 $c(k,\varepsilon)^J$，其中 $c(k,\varepsilon)\geqslant 1$ 只依赖于 $k$ 与 $\varepsilon$；特别地，它对 $\Theta$ 与 $\theta$ 一致，这正是引理 6.1 所需要的。

### 5. 纤维上的大值（Large values on a fibre）

下述命题是 [12, Proposition 3.2]，其中把关于完全指数和的假设单独分离出来，并给出显式常数。我们给出其证明。

该论证属于 Halász 与 Montgomery 在 Dirichlet 多项式理论 [18, 29] 中引入的类型；见 [30, Chapter 8]。在他们的方法中，Dirichlet 多项式 $\sum_{n\leqslant N}a_nn^{-it}$ 取大值的点数是借助对偶性来估计的：用双线性形式，其系数为各差 $t_r-t_{r'}$ 处的和 $\sum_{n\leqslant N}n^{-i(t_r-t_{r'})}$，而对 $r\neq r'$ 的系数逐个估计。这里，所讨论的点落在映射 $\alpha\mapsto m^k\alpha$ 的一个纤维上，系数是下文 (5.3) 中 Gram 矩阵 $K$ 的元素，而它们是这些点之差处的完全指数和，这些差是有理数，分母整除 $m^k$。分母 $q>X$ 的那些元素按假设很小，并像经典情形那样逐个估计。分母 $q\leqslant X$ 的那些元素并不小，但它们构成一个循环矩阵的主子矩阵，而该循环矩阵的范数可以算出来。如同经典情形，结果是关于大值个数的一个具有大筛法品质的界，此处为 $O(W^2)$，其适用的 $W$ 范围受逐项估计的限制。

**命题 5.1.** 设 $k,J,X,m$ 如 §4，并设 $W\geqslant 1$。假设存在数 $\delta_F>0$ 与 $C_F\geqslant 1$，使得只要 $q\mid m^k$、$q>X$ 且 $(a,q)=1$，就有
$$\Big|\sum_{\substack{n\leqslant X\\ (n,m)=1}}e\Big(\frac{an^k}{q}\Big)\Big|\leqslant C_FX^{1-\delta_F},\tag{5.1}$$
并且
$$8C_FW^2\leqslant X^{\delta_F}.\tag{5.2}$$
设 $(c_n)_{n\leqslant X}$ 为复数，满足 $\sum_n|c_n|^2\leqslant X$。则对每个 $\beta\in\mathbb{T}$，满足 $m^k\alpha=\beta$ 且
$$\Big|\sum_{\substack{n\leqslant X\\ (n,m)=1}}c_ne(\alpha n^k)\Big|\geqslant\frac{X}{2W}$$
的 $\alpha\in\mathbb{T}$ 的个数至多为 $C_1W^2$，其中 $C_1=C_1(J):=16k^J(2k+1)^J$。

**证明.** 设 $\beta_0\in[0,1)$ 代表 $\beta$。方程 $m^k\alpha=\beta$ 的解为 $\alpha_j:=(\beta_0+j)/m^k$，$j\in\mathbb{Z}/m^k\mathbb{Z}$。设 $H$ 为那些使所讨论的和的模至少为 $X/(2W)$ 的 $j$ 的集合。令 $U:=\{n\leqslant X:(n,m)=1\}$，并考虑矩阵 $V:=\big(e(\alpha_jn^k)\big)_{j\in H,\,n\in U}$ 与向量 $c:=(c_n)_{n\in U}$。则
$$\frac{\#H\cdot X^2}{4W^2}\leqslant\|Vc\|_2^2\leqslant\|V\|_{op}^2\|c\|_2^2\leqslant X\|VV^*\|_{op}.\tag{5.3}$$
Gram 矩阵 $K:=VV^*$ 的元素为
$$K_{ij}=\sum_{n\in U}e\big((\alpha_i-\alpha_j)n^k\big)=w(i-j),\qquad\text{其中 } w(h):=\sum_{n\in U}e\Big(\frac{hn^k}{m^k}\Big)$$
（$h\in\mathbb{Z}/m^k\mathbb{Z}$）。

对 $h\in\mathbb{Z}/m^k\mathbb{Z}$，令 $q(h):=m^k/(h,m^k)$ 为 $h/m^k$ 的既约分母。我们写 $w=w_{\leqslant}+w_{>}$，其中当 $q(h)\leqslant X$ 时 $w_{\leqslant}(h):=w(h)$，否则 $w_{\leqslant}(h):=0$；相应地 $K=K_{\leqslant}+K_{>}$；对角元素（$h=0$、$q(h)=1$）属于 $K_{\leqslant}$。由于 $w(-h)=w(h)$ 且 $q(-h)=q(h)$，矩阵 $K_{\leqslant}$ 与 $K_{>}$ 都是 Hermite 的。

$K_{>}$ 的每个元素要么是 $0$，要么是一个如 (5.1) 中的和，故其模至多为 $C_FX^{1-\delta_F}$。由于 $K_{>}$ 是 Hermite 的，其算子范数至多为各行 $\ell^1$ 范数的最大值，于是
$$\|K_{>}\|_{op}\leqslant\#H\cdot C_FX^{1-\delta_F}.\tag{5.4}$$
矩阵 $K_{\leqslant}$ 是循环矩阵 $\widetilde K:=\big(w_{\leqslant}(i-j)\big)_{i,j}$ 的一个主子矩阵，该循环矩阵的行与列以 $\mathbb{Z}/m^k\mathbb{Z}$ 为指标，且出于同样的理由是 Hermite 的。因此 $\|K_{\leqslant}\|_{op}\leqslant\|\widetilde K\|_{op}=\max_t|\lambda_t|$，其中 $\lambda_t$ 是 $\widetilde K$ 的特征值。向量 $(e(jt/m^k))_j$（$t\in\mathbb{Z}/m^k\mathbb{Z}$）构成特征向量的正交基，并且
$$\lambda_t=\sum_{h\bmod m^k}w_{\leqslant}(h)e\Big(-\frac{ht}{m^k}\Big)=\sum_{n\in U}\sum_{\substack{q\mid m^k\\ q\leqslant X}}\sum_{\substack{b\bmod q\\ (b,q)=1}}e\Big(\frac{b(n^k-t)}{q}\Big),$$
这里我们按 $q=q(h)$ 对 $h$ 排序，并写 $h/m^k=b/q$。最内层的和是 Ramanujan 和，它等于 $\sum_{d\mid(q,n^k-t)}d\mu(q/d)$。因此
$$\lambda_t=\sum_{\substack{q\mid m^k\\ q\leqslant X}}\sum_{d\mid q}\mu(q/d)\,d\,\#\{n\in U:n^k\equiv t\ (\mathrm{mod}\ d)\}.$$
设 $d\mid m^k$ 且 $d\leqslant X$。$d$ 的每个素因子都整除 $m$ 且为奇数，而每个 $n\in U$ 都与 $d$ 互素。由于奇素数幂的既约剩余类群是循环群，同余式 $y^k\equiv t\ (\mathrm{mod}\ d)$ 在 $(y,d)=1$ 时模 $d$ 至多有 $k^J$ 个解，而模 $d$ 的每个剩余类含有至多 $X/d+1$ 个整数 $n\leqslant X$。因此 $d\,\#\{n\in U:n^k\equiv t\ (\mathrm{mod}\ d)\}\leqslant k^J(X+d)\leqslant 2k^JX$。满足 $d\mid q\mid m^k$ 且 $q/d$ 无平方因子的配对 $(d,q)$ 的个数至多为 $(2k+1)^J$，因为对每个素数 $p\mid m$，$(v_p(d),v_p(q))$ 有 $2k+1$ 种可能。于是
$$\|K_{\leqslant}\|_{op}\leqslant\max_t|\lambda_t|\leqslant 2k^J(2k+1)^JX=\tfrac18C_1X.\tag{5.5}$$
把 (5.3)、(5.4)、(5.5) 与 (5.2) 结合起来，得到
$$\frac{\#H}{4W^2}\leqslant\frac{C_1}{8}+\#H\cdot C_FX^{-\delta_F}\leqslant\frac{C_1}{8}+\frac{\#H}{8W^2},$$
即 $\#H\leqslant C_1W^2$。□

若 $m\leqslant X^{1/k}$，则 $m^k$ 的任何因子都不超过 $X$，假设 (5.1) 是空的，而条件 (5.2) 可以通过取大的 $\delta_F$ 对每个 $W\geqslant 1$ 满足，于是命题 5.1 就是纤维上的一个大筛法不等式，对每个 $W\geqslant 1$ 成立。证明没有用到 $m$ 无平方因子，只用到其素因子都是奇数且个数至多 $J$。[12] 的关键之处在于：当 $W$ 小时 $m$ 可以取得大得多，因为此时很小的节省量 $\delta_F$ 就已足够。结合引理 4.5，我们得到下述结论。

**推论 5.2.** 设 $k\geqslant 37$，$\Theta$ 对 $k$ 容许，$\varepsilon>0$。存在数 $C_2=C_2(k,\varepsilon)\geqslant 1$，具有下述性质。设 $J\geqslant 1$，并设 $X\geqslant 2$ 满足 $X^{\varepsilon}\geqslant 8C_2^J$。设 $m$ 如 §4，且对某个 $\theta\in(1,\Theta]$ 有 $m\leqslant X^{\theta/k}$；并设 $W\geqslant 1$ 满足
$$W^2\leqslant X^{(1-\eta_k(\theta))\sigma(\theta)-2\varepsilon}.$$
则命题 5.1 的结论对 $X$、$m$ 与 $W$ 成立。

**证明.** 令 $C_2:=c(k,\varepsilon)$ 为 §4 末尾的数，并置 $C_F:=C_2^J$、$\delta_F:=(1-\eta_k(\theta))\sigma(\theta)-\varepsilon$。由引理 4.5 以及关于对 $J$ 的依赖的说明，假设 (5.1) 以这些数成立；这里 $\delta_F\geqslant\varepsilon>0$，因为 $W\geqslant 1$ 以及关于 $W$ 的假设给出 $(1-\eta_k(\theta))\sigma(\theta)\geqslant 2\varepsilon$。于是 $8C_FW^2\leqslant 8C_2^JX^{-\varepsilon}X^{\delta_F}\leqslant X^{\delta_F}$，这正是 (5.2)。□

### 6. 迭代不等式（The iterative inequality）

我们回到 §3 的设置。下一个引理是 [12, Lemma 4.1] 关于光滑数上的和的对偶物。令 $C_1(J):=16k^J(2k+1)^J$ 为命题 5.1 的常数，并置
$$\omega_1:=\Big\lfloor\frac{L}{6\log L}\Big\rfloor.$$

**引理 6.1.** 设 $4\gamma<x\leqslant 1$ 且 $X:=P^x$，并设 $W\geqslant 1$ 满足 $W\leqslant X^{1/9}$。设 $\theta$ 为实数，$\tfrac32\leqslant\theta\leqslant\Theta$ 且
$$W^2\leqslant X^{(1-\eta_k(\theta))\sigma(\theta)-2\varepsilon}.$$
设 $\mathcal{D}$ 为引理 3.3 中取 $A_1:=X^{\theta/((1+\varepsilon_2)k)}$、$A_2:=X^{\theta/k}$ 的集合，设 $\mathcal{E}$ 为整除某个 $d\in\mathcal{D}$ 的那些 $e>1$ 的集合，并置
$$S_D:=\sum_{d\in\mathcal{D}}\frac1d,\qquad N_W:=\max\{1,\lceil\log_2(4WS_D)\rceil\}.$$
则 $\mathcal{D}$ 非空，并且
$$D(X,W)\leqslant 2N_WC_1(\omega_1)\bigg(\sum_{l=0}^{N_W-1}\frac{W^3}{2^l}\sum_{d\in\mathcal{D}}\frac{D(X/d,2^{l+1})}{d}+\sum_{e\in\mathcal{E}}e^kD\Big(\frac Xe,\frac{2W}{e^{2/3}}\Big)\bigg).\tag{6.1}$$

**证明.** 在整个证明中，设 $P$ 大到使 $R>p_0>k$ 且 $\omega_1\geqslant 1$；下面关于 $P$ 的一切要求都对 $x$、$W$、$\theta$ 与 $a$ 一致，正如 §8 的归纳所需。

*模。* 由于 $\theta\geqslant 1$ 且 $x>4\gamma$，并且由 (3.2) 有 $\varepsilon_2\leqslant\frac1{100}$ 与 $\eta\leqslant 3\gamma\varepsilon_2/k$，我们有
$$\frac{A_2}{A_1}=X^{\theta\varepsilon_2/((1+\varepsilon_2)k)}\geqslant P^{3\gamma\varepsilon_2/k}\geqslant R,\tag{6.2}$$
于是引理 3.3 适用。把引理 3.1 应用于所有可用素数之积，可知 $\mathcal{D}$ 非空。每个 $d\in\mathcal{D}$ 都是无平方因子的，其素因子超过 $p_0=L^3>k$，且 $d\leqslant A_2\leqslant X^{1/2}$，因为 $\Theta<\sqrt{k}\leqslant\frac12k$；于是 $L^{3\omega(d)}<d\leqslant P^{1/2}$，即 $\omega(d)\leqslant\omega_1$。从而对 $d\in\mathcal{D}$ 有
$$\sum_{\substack{e\mid d\\ e>1}}e^{-1/3}=\prod_{p\mid d}\big(1+p^{-1/3}\big)-1\leqslant\Big(1+\frac1L\Big)^{\omega_1}-1\leqslant 1.\tag{6.3}$$
我们对每个 $d\in\mathcal{D}$ 以 $J=\omega_1$ 应用推论 5.2。其假设成立：$d\leqslant X^{\theta/k}$，关于 $W$ 的假设正是这里所作的，且对大的 $P$ 有 $X^{\varepsilon}\geqslant P^{4\gamma\varepsilon}\geqslant 8C_2^{\omega_1}$，因为 $C_2^{\omega_1}=P^{O(1/\log L)}$。于是命题 5.1 的结论对 $X$、$W$ 与 $m=d$ 成立，常数为 $C_1(\omega_1)$。

*分解。* 固定 $a\in\mathcal{W}(X)$，并令 $E^*:=\{\alpha\in\mathbb{T}:|F_a(\alpha)|\geqslant X/W\}$；我们要用 (6.1) 的右端来界定 $X^k\mathrm{meas}(E^*)$。设 $a_1$ 与 $a^{*d}$ 如引理 3.3。由于 $A_2\leqslant X^{1/2}$、$W\leqslant X^{1/9}$ 且 $X\geqslant P^{4\gamma}$，引理 3.3(a) 给出
$$|F_a(\alpha)-F_{a_1}(\alpha)|\leqslant 228\,e^{10L^{3/4}}X^{7/8}\leqslant\frac{X^{8/9}}4\leqslant\frac{X}{4W}\qquad(\alpha\in\mathbb{T})\tag{6.4}$$
对大的 $P$ 成立。我们把 $E^*$ 分成两部分：使某个 $d\in\mathcal{D}$ 满足 $|F_a^{(d)}(\alpha)|<X/(2W)$ 的那些 $\alpha$ 组成的集合 $E'$，以及其补集 $E:=E^*\setminus E'$。

*集合 $E'$。* 设 $\alpha\in E'$，$d\in\mathcal{D}$ 使 $|F_a^{(d)}(\alpha)|<X/(2W)$。则 $|F_a(\alpha)-F_a^{(d)}(\alpha)|>X/(2W)$。由引理 3.3(b) 与 (6.3)，$d$ 的某个因子 $e>1$ 满足 $|F_{a^{[e]}}(e^k\alpha)|>e^{-1/3}X/(2W)$，即
$$|F_{a^{[e]}}(e^k\alpha)|\geqslant\frac{X/e}{W_e},\qquad W_e:=\frac{2W}{e^{2/3}}.$$
这里 $a^{[e]}\in\mathcal{W}(X/e)$，而乘以 $e^k$ 保持 $\mathbb{T}$ 上的测度。因此由对 $e\in\mathcal{E}$ 的并集界，有
$$X^k\mathrm{meas}(E')\leqslant\sum_{e\in\mathcal{E}}X^k\Big(\frac Xe\Big)^{-k}D\Big(\frac Xe,W_e\Big),$$
这正是 (6.1) 中的第二项。

*集合 $E$。* 设 $\alpha\in E$。则对一切 $d\in\mathcal{D}$ 有 $|F_a^{(d)}(\alpha)|\geqslant X/(2W)$，且由 (6.4) 有 $|F_{a_1}(\alpha)|\geqslant\frac34X/W$。对 $d\in\mathcal{D}$ 置 $u_d(\alpha):=\frac dX|F_a^{*d}(d^k\alpha)|$，于是 $0\leqslant u_d(\alpha)\leqslant 1$。由引理 3.3(a)，有 $\sum_{d\in\mathcal{D}}u_d(\alpha)/d\geqslant\frac3{4W}$。由于 $2^{-N_W}S_D\leqslant\frac1{4W}$，那些 $u_d(\alpha)\leqslant 2^{-N_W}$ 的 $d$ 对这一和至多贡献 $\frac1{4W}$。把其余 $d$ 按 $2^{-l-1}<u_d(\alpha)\leqslant 2^{-l}$（$0\leqslant l<N_W$）分类，我们找到下标 $l<N_W$，使
$$\sum_{\substack{d\in\mathcal{D}\\ u_d(\alpha)>2^{-l-1}}}\frac1d\geqslant\frac{2^l}{2WN_W}.\tag{6.5}$$
设 $E_l$ 为使 (6.5) 成立的 $\alpha\in E$ 的集合。对 (6.5) 在 $E_l$ 上积分，得
$$\frac{2^l}{2WN_W}\mathrm{meas}(E_l)\leqslant\sum_{d\in\mathcal{D}}\frac1d\,\mathrm{meas}\{\alpha\in E:u_d(\alpha)>2^{-l-1}\}.\tag{6.6}$$

固定 $d\in\mathcal{D}$。条件 $u_d(\alpha)>2^{-l-1}$ 只依赖于 $\beta:=d^k\alpha$，且它蕴含 $\beta$ 属于集合 $\mathcal{L}:=\{\beta\in\mathbb{T}:|F_a^{*d}(\beta)|\geqslant(X/d)/2^{l+1}\}$，而后者作为 $a^{*d}\in\mathcal{W}(X/d)$ 的集合，测度至多为 $(X/d)^{-k}D(X/d,2^{l+1})$。另一方面，条件 $\alpha\in E$ 蕴含 $|F_a^{(d)}(\alpha)|\geqslant X/(2W)$，并且
$$F_a^{(d)}(\alpha)=\sum_{\substack{n\leqslant X\\ (n,d)=1}}a(n)e(\alpha n^k),\qquad\sum_{n\leqslant X}|a(n)|^2\leqslant X.$$
于是每个 $\beta\in\mathbb{T}$ 在映射 $\alpha\mapsto d^k\alpha$ 下在 $E$ 中至多有 $C_1(\omega_1)W^2$ 个原像。该映射局部地把长度乘以 $d^k$，因此对可测集 $M\subseteq\mathbb{T}$，$\beta$ 在 $M$ 中原像的个数在 $\mathbb{T}$ 上的积分等于 $d^k\mathrm{meas}(M)$。对 $M=\{\alpha\in E:u_d(\alpha)>2^{-l-1}\}$，这个原像个数至多为 $C_1(\omega_1)W^2$，而当 $\beta\notin\mathcal{L}$ 时它为零。因此
$$\mathrm{meas}\{\alpha\in E:u_d(\alpha)>2^{-l-1}\}\leqslant\frac{C_1(\omega_1)W^2}{d^k}\mathrm{meas}(\mathcal{L})\leqslant C_1(\omega_1)W^2X^{-k}D\Big(\frac Xd,2^{l+1}\Big).$$
把它代入 (6.6)，并将 $X^k\mathrm{meas}(E_l)$ 对 $l$ 求和，就得到 (6.1) 的第一项。□

在 [12] 中只用水平 $u_d\geqslant 1/(2W)$，而一步的代价是因子 $W^3$。在 (6.1) 中，当较短的和具有相对大小 $1/V$ 时，代价是 $W^3/V$；由于我们将要使用的 $D(\cdot,V)$ 的界至少随 $V$ 线性增长（引理 8.1(ii)），最坏情形是 $V\approx W$，代价为 $W^2$。因子 $N_W$、$S_D$ 与 $C_1(\omega_1)$ 都是 $P^{o(1)}$ 阶的。(6.1) 中的第二项来自纤维命题所要求的互素条件。它将证明是无害的：沿路径 $e\mapsto(X/e,2W/e^{2/3})$，§8 的势函数减少一个因子 $e^{-4k/3}$（引理 8.2），而每个 $e\in\mathcal{E}$ 都超过 $p_0=(\log P)^3$。这就是为什么可用素数从 $\log P$ 的一个幂开始，以及为什么引理 3.3(b) 的容斥在 (6.3) 中以 $e^{-1/3}$ 加权。若只对 $2^{\omega_1}$ 个因子 $e$ 取朴素的并集界，(6.1) 的第二项将带一个因子 $P^{o(1)}$，而在引理 8.4 的证明中，其界 (8.8) 将含有系数为 $P^{o(1)}$（而不是 $\frac12$）的 $B_j$；那时这一项的吸收就会失败（一条因子链 $e$ 可以有 $\asymp L/\log L$ 个成员）。

在引理内部，假设 $\theta\geqslant\frac32$ 只在 (6.2) 中用到，那里 $\theta\geqslant 1$ 就够；真正起作用的 $\theta$ 下界是 §8 中所用的那个，即 $\theta/(1+\varepsilon_2)>1$。另一方面，条件 $W\leqslant X^{1/9}$ 是 (6.4) 所需要的：仅关于 $W^2$ 的条件只给出 $W\leqslant X^{1/8}$。在 §8 中它以 $W\leqslant X^{1/10}$ 应用；更大的范围用于附录 A。

### 7. 光滑数上的大值与中值（Large values and mean values over smooth numbers）

对 $t\geqslant 0$，设 $\mathfrak{d}(t)\in(0,1]$ 表示方程
$$\mathfrak{d}(t)+\log\mathfrak{d}(t)=1-t/k$$
的解，并对 $0<z\leqslant\frac12$ 令 $\Psi(z):=2+\log\frac{1-z}{z}$。我们需要下述关于带权光滑数上指数和中值的事实：对每个实数 $v\geqslant 0$ 与每个 $\varepsilon'>0$，存在 $\eta'>0$，使得
$$\int_{\mathbb{T}}\Big|\sum_{n\in\mathcal{A}(Y,Z)}w(n)e(\alpha n^k)\Big|^v\mathrm{d}\alpha\ll Y^{v-k+k\mathfrak{d}(v)+\varepsilon'}\qquad(2\leqslant Z\leqslant Y^{\eta'}),\tag{7.1}$$
且该式对所有满足 $|w(n)|\leqslant 1$ 的函数 $w:\mathbb{N}\to\mathbb{C}$ 一致成立，其中隐含常数只依赖于 $k$、$v$ 与 $\varepsilon'$。对 $v\geqslant 4$，这就是 [11, Theorem 2.2]，它是对 $k\geqslant 6$ 陈述的（在本文的主要部分中 $k\geqslant 37$），涉及具有任意复权 $w(n)$ 的 $\mathcal{A}(Y,Z)$ 上的和，并用 $\max_{n\leqslant Y}|w(n)|^v$ 乘以 (7.1) 的右端来界定其 $v$ 阶中值。（对偶数 $v$ 与 $w=1$，该估计是 [44, Theorem 2.1]；另见 [7, §7]。）对 $0\leqslant v\leqslant 4$，我们诉诸 Hua 引理。四阶中值是 $w(n_1)w(n_2)w(n_3)w(n_4)$ 在 $n_1^k+n_2^k=n_3^k+n_4^k$、$n_i\in\mathcal{A}(Y,Z)$ 的解上的和；它至多是 $n_i\leqslant Y$ 的自然数解数，而后者由 [35, Lemma 2.5] 为 $\ll Y^{2+\varepsilon'}$。由 Hölder 不等式，(7.1) 的左端因此为 $\ll Y^{v/2+\varepsilon'}$。这就够了，因为 $\frac v2\leqslant v-k+k\mathfrak{d}(v)$：数 $y:=1-\frac v{2k}$ 落在 $(0,1]$ 中，并满足 $y+\log y\leqslant 2y-1=1-\frac vk$，从而 $y\leqslant\mathfrak{d}(v)$。

**引理 7.1.** 设 $0<z_*\leqslant\frac12$。设 $\eta$ 相对于 $k$、$\gamma$、$\varepsilon$ 与 $z_*$ 足够小。设 $X=P^x$，$\gamma\leqslant x\leqslant 1$，设 $W=P^{\lambda}\geqslant 1$ 且 $z:=\lambda/x$。则 $D(X,W)\leqslant X^k$，且若 $z_*\leqslant z\leqslant\frac12$，则
$$D(X,W)\ll P^{k\lambda\Psi(z)+\varepsilon}.$$

**证明.** 第一个界是平凡的。设 $a\in\mathcal{W}(X)$。系数 $a(n)$ 在 $\mathcal{A}(X,R)$ 之外为零，且 $R=P^{\eta}\leqslant X^{\eta_1}$，其中 $\eta_1:=\eta/\gamma$，因为 $x\geqslant\gamma$。设 $v\geqslant 0$ 为实数。由 Chebyshev 不等式，并利用 (7.1) 取 $Y=X$、$Z=R$、$w=a$、$\varepsilon'=\frac12\varepsilon$，若 $\eta_1\leqslant\eta'(v,\frac12\varepsilon)$，则
$$X^k\mathrm{meas}\{\alpha\in\mathbb{T}:|F_a(\alpha)|\geqslant X/W\}\leqslant W^vX^{k-v}\int_{\mathbb{T}}|F_a(\alpha)|^v\mathrm{d}\alpha\ll W^vX^{k\mathfrak{d}(v)}P^{\varepsilon/2},$$
且关于 $a$ 一致。现在设 $z_*\leqslant z\leqslant\frac12$。置 $\delta:=z/(1-z)\leqslant 1$ 与 $t:=k(1-\delta-\log\delta)\geqslant 0$，于是 $\mathfrak{d}(t)=\delta$；并设 $v$ 为 $\frac12\varepsilon$ 的最小整数倍且 $v\geqslant t$。则 $\mathfrak{d}(v)\leqslant\delta$ 且 $v\leqslant t+\frac12\varepsilon$，而 $\lambda\leqslant x\leqslant 1$，于是
$$W^vX^{k\mathfrak{d}(v)}\leqslant P^{(t+\varepsilon/2)\lambda+k\delta x}=P^{k\lambda(1-\delta-\log\delta+\delta/z)+\varepsilon\lambda/2}\leqslant P^{k\lambda\Psi(z)+\varepsilon/2},$$
因为 $1-\delta+\delta/z=2$ 且 $-\log\delta=\log\frac{1-z}{z}$。由于 $t\leqslant k(1+\log(1/z_*))$，数 $v$ 属于一个只依赖于 $k$、$\varepsilon$ 与 $z_*$ 的有限集合；当 $\eta$ 小时，$\eta_1=\eta/\gamma$ 对该集合的所有元素都足够小。□

此证明中 $t$ 的选取是最优的：对固定的 $x$ 与 $\lambda$，函数 $v\mapsto v\lambda+k\mathfrak{d}(v)x$ 是凸的，其导数 $\lambda-x\mathfrak{d}(v)/(1+\mathfrak{d}(v))$ 在 $v=t$ 处为零。正是在这里，(7.1) 对所有实阶 $v$（而不只是对偶整数）成立这一点起了作用。注意当 $z=\frac12$ 时 $k\lambda\Psi(z)=kx$，因此此时引理的界与平凡界相差因子 $P^{\varepsilon}$。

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

### 11. Weyl 型界与小分数部分（Bounds of Weyl type, and small fractional parts）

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

#### 11.3. $\alpha n^k$ 的小分数部分（Small fractional parts of $\alpha n^k$）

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

**(O1) 完全化.** 令 $\mu:=\mu(\mathfrak{F})$。则 $|\mathfrak{F}|\leqslant\mu(4X'r^{-1/2}+2r^{1/2}\log(3r))$；并且，若 $\mathfrak{F}$ 不扭曲且所有剩余 $\delta_p(c)$ 均非零，则 $|\mathfrak{F}|\leqslant2\mu r^{1/2}\log(3r)$。事实上，函数
$$\psi_c(n):=\mathbf{1}_{n\equiv\kappa(c)\bmod M}\prod_{p\mid M}e\Bigl(\frac{\Phi_{p,c}(n)}{p^{\epsilon_p}}\Bigr)$$
的周期为 $r$。设 $\bar u_p$ 是 $r/p^{\epsilon_p}$ 模 $p^{\epsilon_p}$ 的逆元；则 $1/r\equiv\sum_p\bar u_p/p^{\epsilon_p}\pmod 1$，而由中国剩余定理
$$\widehat{\psi}_c(\ell):=r^{-1}\sum_{n\bmod r}\psi_c(n)e(-\ell n/r)=r^{-1}\prod_pS_{p,c}(\bar u_p\ell),$$
其中 $S_{p,c}$ 是关于 $\Phi_{p,c}$ 与 $e=\epsilon_p$ 的断言中的和。由该断言，$|\widehat{\psi}_c(\ell)|\leqslant r^{-1/2}$，且除非 $\ell\equiv\kappa^*(c)\pmod M$，有 $\widehat{\psi}_c(\ell)=0$；这里 $\kappa^*(c)$ 是对所有 $p\mid M$ 满足 $\bar u_p\kappa^*(c)\equiv\delta_p(c)\pmod p$ 的类。置 $y:=-\alpha r$，并对 $\ell$ 取 $(y-\frac r2,y+\frac r2]$ 中的整数。则 $T_c=\sum_\ell\widehat{\psi}_c(\ell)G((\ell-y)/r)$，其中 $G(\zeta):=\sum_{n\in\mathcal{I}}e(\zeta n)$ 在 $|\zeta|\leqslant\frac12$ 时满足 $|G(\zeta)|\leqslant\min\{X'+1,1/(2|\zeta|)\}$。每个 $\ell$ 至多属于 $\mu$ 个指标 $c$，因此
$$|\mathfrak{F}|\leqslant\mu r^{-1/2}\sum_\ell\min\Bigl\{X'+1,\frac{r}{2|\ell-y|}\Bigr\}\leqslant\mu r^{-1/2}\bigl(2X'+2+r(1+\log r)\bigr).$$
若 $\alpha\in\mathbb{Z}$，则 $y\equiv0\pmod M$；而当剩余 $\delta_p(c)$ 非零时，对每个 $p\mid M$ 有 $\kappa^*(c)\not\equiv0$。于是所有非零项中 $\ell\neq y$，项 $2X'+2$ 可以略去。

**(O2) 差分.** 令 $\mu:=\mu(\mathfrak{F})$，设 $M\leqslant X'$，并设 $B_0$ 是满足 $M\mid B_0\leqslant X'$ 的自然数；置 $H:=\lfloor X'/B_0\rfloor$。对 $0<|h|<H$，令 $T_{c,h}$ 为
$$\prod_p e\Bigl(\frac{\Phi_{p,c}(n+hB_0)-\Phi_{p,c}(n)}{p^{\epsilon_p}}\Bigr)$$
在满足 $n\equiv\kappa(c)\pmod M$ 且 $n,n+hB_0\in\mathcal{I}$ 的整数 $n$ 上的和，并令 $V_h:=\sum_c|T_{c,h}|$。则
$$|\mathfrak{F}|^2\leqslant3\mu\frac{X'}{H}\Bigl(2\mu X'+\sum_{0<|h|<H}V_h\Bigr). \tag{A.15}$$
事实上，对 $n\in\mathcal{I}$ 令 $\xi_n:=\sum_ce(\alpha n)\psi_c(n)$，否则令 $\xi_n:=0$。如 (4.1) 的证明中那样，有 $H\sum_n\xi_n=\sum_n\sum_{0\leqslant h<H}\xi_{n+hB_0}$；又因 $M\mid B_0$，右端只出现模 $M$ 同余于某个 $\kappa(c)$、且落在长度 $2X'$ 的区间内的整数 $n$，其个数至多为 $3X'/M$。Cauchy 不等式给出 $|T_c|^2\leqslant(3X'/(MH))\sum_{|h|<H}|\sum_n\xi_{n+hB_0}\xi_n|$；$h=0$ 的项至多为 $2X'/M$，而对 $h\neq0$，内层和是 $e(\alpha hB_0)T_{c,h}$。现在对 $c$ 用 Cauchy 不等式（因 $|\mathcal{C}|\leqslant\mu M$）即得 (A.15)。设 $p\mid M$ 且 $j:=v_p(hB_0)\geqslant1$。若 $j<\epsilon_p$，则 $T_{c,h}$ 中属于 $p$ 的因子为 $e(\Psi(n)/p^{\epsilon_p-j})$，其中 $\Psi(x):=(\Phi_{p,c}(x+hB_0)-\Phi_{p,c}(x))p^{-j}$；展开 $(y+hB_0)^l$ 可见 $\Psi$ 是同一圆盘上系数属于 $\mathbb{Z}_p$ 的幂级数，其 $i$ 次系数模 $p$ 同余于 $u(i+1)\alpha_{i+1}$，其中 $u:=hB_0p^{-j}$。由于 $(i+1)\binom{v}{i+1}=v\binom{v-1}{i}$，级数 $\Psi$ 具有类型 $v-1$ 与阶 $N-1$，常数为 $uABv$ 与 $B$，其线性系数 $\equiv uAB^2v(v-1)\not\equiv0$，即它是乘积 $uABv\cdot B\cdot(v-1)$。若 $\epsilon_p-j\leqslant1$，则该因子在类 $\kappa(c)$ 上为常数，因为此时 $\Psi(n)$（或当 $j\geqslant\epsilon_p$ 时的 0）模 $p^{\epsilon_p-j}$ 在该类上为常数。

**(O3) 分离.** 设由 $\mathcal{C}$ 标号的一族成员具有形式
$$T_c=\xi_c\sum_{n\in\mathcal{I},\ n\equiv\kappa(c)\bmod M}\prod_{p\mid M_1}e\Bigl(\frac{\Phi_{p,c}(n)}{p^{\epsilon_p}}\Bigr),\qquad|\xi_c|=1,$$
其中 $M=M_1P$，类 $\kappa(c)$ 模 $M$ 取定，且在 $M_1$ 的素数处的数据是某个模 $r_1:=\prod_{p\mid M_1}p^{\epsilon_p}>1$ 的系统的数据（如上文的诸和 $T_{c,h}$ 那样）。对模 $P$ 的剩余 $y$，令 $\tilde y\in[0,P)$ 为其代表元并写 $n=\tilde y+Pn'$。则满足 $\kappa(c)\equiv y\pmod P$ 的成员，在相差模为 1 的因子之下，是某个系统 $\mathfrak{F}_y$ 的成员：该系统模为 $r_1$、长度为 $X'$、扭曲为 0，类为 $(\kappa(c)-\tilde y)\bar P$ 模 $M_1$（其中 $P\bar P\equiv1\pmod{M_1}$），幂级数为 $x\mapsto\Phi_{p,c}(\tilde y+Px)$，类型相同但 $B$ 换成 $BP$，剩余为 $P\delta_p(c)$。因此 $\sum_c|T_c|\leqslant P\max_y|\mathfrak{F}_y|$。

**(O4) 对偶.** 设 $\mathfrak{F}$ 是一个满足 $r\geqslant X'$ 的系统，并写 $\mathcal{I}=[a,b]\cap\mathbb{Z}$。对由连续整数构成的集合 $\mathcal{J}$ 与实数 $\beta$，令 $\mathfrak{F}^*_{\mathcal{J},\beta}$ 为如下系统：类型 $v/(v-1)$、阶 $N$、模 $r$、集合 $\mathcal{J}$、扭曲 $\beta$、指标集 $\mathcal{C}$、类 $\kappa^*(c)$ 如 (O1) 中那样，以及幂级数 $\ell\mapsto\Phi^*_{p,c}(\bar u_p\ell)$，其中 $\Phi^*_{p,c}$ 是关于 $\Phi_{p,c}$ 的断言中的函数。由该断言，其常数为 $(1-v)A$ 与 $\bar u_p/(vAB)$，其剩余 $\delta^*_p(c)$ 为 $-\bar u_p\kappa(c)$；故其重数至多为 $\mu(\mathfrak{F})$。对 $L\geqslant1$，令 $V^*(L)$ 为诸数 $|\mathfrak{F}^*_{\mathcal{J},\beta}|$（其中 $\beta\in\{a/r,(b+1)/r\}$，且 $\mathcal{J}$ 含于长度 $L$ 的区间内）中的最大者。则
$$|\mathfrak{F}|\leqslant50r^{-1/2}(1+\log X')\max_{r/X'\leqslant L\leqslant r}\frac rLV^*(L). \tag{A.16}$$
事实上，令 $y$ 与 $G$ 如 (O1) 中那样，并令 $\zeta_\ell:=(\ell-y)/r$。由该断言，有
$$T_c=r^{-1/2}g_c\sum_\ell\psi^*_c(\ell)G(\zeta_\ell),$$
其中 $|g_c|=1$，而 $\psi^*_c(\ell)$ 是 $\mathfrak{F}^*_{\mathcal{J},0}$ 的成员的和被加项。我们把 $\ell$ 的范围分成集合 $\mathcal{P}_0$（其中 $|\ell-y|\leqslant r/X'$）与集合 $\mathcal{P}_i^\pm$（其中 $2^{i-1}r/X'<\pm(\ell-y)\leqslant2^ir/X'$，对满足 $2^{i-1}r/X'<\frac r2$ 的整数 $i\geqslant1$）；这样的集合至多 $1+\log_2X'$ 个。在 $\mathcal{P}_i^\pm$ 上写 $G(\zeta)=(e((b+1)\zeta)-e(a\zeta))g(\zeta)$，其中 $g(\zeta):=1/(e(\zeta)-1)=-\frac12-\frac i2\cot\pi\zeta$；因子 $e((b+1)\zeta_\ell)$ 与 $e(a\zeta_\ell)$ 都是常数乘以扭曲 $e(\beta\ell)$（$\beta=(b+1)/r$ 与 $\beta=a/r$），而取 $L_i:=2^{i-1}r/X'$ 时，函数 $g(\zeta_\ell)$ 在 $\mathcal{P}_i^\pm$ 上的模至多为 $r/(4L_i)$、全变差至多为 $r/(2\pi L_i)$。在 $\mathcal{P}_0$ 上写 $G(\zeta)=e(a\zeta)g_0(\zeta)$，其中 $g_0(\zeta):=\sum_{0\leqslant n\leqslant b-a}e(\zeta n)$，它在彼处模至多 $X'+1\leqslant2X'$、全变差至多 $6\pi X'$；取 $L_0:=\min\{2r/X',r\}$，这两个界之和至多 $42r/L_0$。对每一块，对关于 $c$ 的模求和作部分求和，给出
$$\sum_c\Bigl|\sum_{\ell\in\mathcal{P}}f_c(\ell)g(\ell)\Bigr|\leqslant\bigl(\sup|g|+\operatorname{Var}g\bigr)\max_{\mathcal{J}}\sum_c\Bigl|\sum_{\ell\in\mathcal{J}}f_c(\ell)\Bigr|,$$
最大值取遍 $\mathcal{P}$ 的初始片段 $\mathcal{J}$；这些对所有的 $c$ 都相同，这正是为什么一个系统的成员具有共同的区间与共同的扭曲。$\mathcal{P}_i^\pm$ 与 $\mathcal{P}_0$ 中的片段落在长度 $L_i$ 与 $L_0$ 的区间内，而所有这些区间都落在 $[r/X',r]$ 中。相加即得 (A.16)，因为 $42+4(1+\log_2X')\leqslant50(1+\log X')$。

**正则系统.** 下面出现的系统按模 $M_0:=\operatorname{rad}(r_2)$ 的剩余类 $c$ 标号，其中 $r_2$ 是 $q$ 的一个在开头就固定下来的除子，而 $\mathcal{C}$ 由与 $M_0$ 互素的类组成；一个系统的模 $r$ 整除 $r_2$。若存在单位 $a_p,b_p$、$\mathbb{Z}/p\mathbb{Z}$ 的仿射双射 $\varphi_p,\varphi'_p$（它们依赖于系统与 $p$，但不依赖 $c$）以及整数 $t_p$（$0<|t_p|\leqslant K$），使得
（R1）对 $p\mid M$，$\Phi_{p,c}$ 的常数模 $p$ 分别同余于 $a_pc^{s_iv_i}$ 与 $b_pc^{-s_i}$，且 $\kappa(c)\equiv\varphi_p(c^{s_i})\pmod p$；
（R2）对 $p\mid M$，$\delta_p(c)\equiv\varphi'_p(c^{t_p})\pmod p$；
（R3）对 $p\mid M_0$ 且 $p\nmid M$，$c^{t_p}$ 模 $p$ 的剩余对所有 $c\in\mathcal{C}$ 都相同；
则称类型为 $v_i$ 的系统是**正则的**。由于 $c\mapsto c^t$ 在 $(\mathbb{Z}/p\mathbb{Z})^\times$ 上至多 $|t|$ 对一，正则系统的重数至多 $K^J$。若此外对 $p\mid M$ 有 $\delta_p(c)\equiv d_pc^{s_i(v_i-1)}$（$d_p$ 为单位），则称它是**第一种的**。这些操作保持正则性。在 (O2) 中，新的常数为 $a'_pc^{s_i(v_i-1)}$（$a'_p=ua_pb_pv_i$）与 $b_pc^{-s_i}$；由于 $s_{i+1}=s_i$ 且 $v_{i+1}=v_i-1$，这正是类型 $v_{i+1}$ 的 (R1)，而新的剩余为 $a'_pb_p(v_i-1)c^{s_i(v_i-2)}$，属于第一种。在 (O3) 中，常数 $b_p$ 乘以 $P$，映射 $\varphi_p$ 与一个仿射映射复合，剩余乘以 $P$；而对素数 $p\mid P$，条件 (R3) 以 $t_p=s_i$ 成立，因为 $\kappa(c)$ 在 $\mathfrak{F}_y$ 中模 $p$ 固定。在 (O4) 中（应用于一个第一种系统），新的常数为 $(1-v_i)a_pc^{s_iv_i}$ 与 $\bar u_p(v_ia_pb_p)^{-1}c^{-s_i(v_i-1)}$，新的类为 $\kappa^*(c)\equiv\bar u_p^{-1}d_pc^{s_i(v_i-1)}$，新的剩余为 $-\bar u_p\varphi_p(c^{s_i})$；由于 $s_{i+1}=s_i(v_i-1)$ 且 $s_{i+1}v_{i+1}=s_iv_i$，对偶系统是正则的。

**平移模.** 设 $\mathfrak{F}$ 是一个模为 $r$、长度为 $X'$ 的系统，并设 $0<b<1$ 满足 $M<X'^b\leqslant r$。我们按引理 A.14 的规则选取 $B_0$，优先级如下：从 $B_0:=M$ 出发，只要 $B_0<X'^b$，就把 $B_0$ 乘以一个使 $v_p(r/B_0)$ 最大的素数 $p$。于是 $M\mid B_0\mid r$ 且 $X'^b\leqslant B_0<X'^bX^\omega$。令 $\mu$ 为最后一次乘法之前 $r/B_0$ 的最大指数。于是 $r/B_0$ 的所有指数至多为 $\mu$，故 $r/B_0\leqslant m^\mu$；且每个 $p\mid M$ 满足 $v_p(r/B_0)\geqslant\min\{\epsilon_p-1,\mu-1\}$。设 $p_+\leqslant X^\omega$ 是 $m$ 的最大素因子；由于 $\vartheta\geqslant U/k>1/k>\omega$，有 $m>p_+$。从而，若整数 $a\geqslant0$ 满足 $\log(r/X'^b)\geqslant(3+a)\log m$，则 $\mu\log m\geqslant\log(r/B_0)>(3+a)\log m-\log p_+>(2+a)\log m$，故 $\mu\geqslant3+a$，且每个满足 $\epsilon_p\geqslant3+a$ 的素数都有 $v_p(r/B_0)\geqslant2+a$。


**归纳.** 对 $0\leqslant i<j\leqslant r$，令 $\Pi_{i,j}$ 为诸数 $\kappa_l/(1-\lambda_l)$ 在满足 $i<l<j$ 且 $w_l=B$ 的指标 $l$ 上的乘积；这些数落在 $(0,1)$ 中。对 $0\leqslant i\leqslant r$，所谓**第 $i$ 级的系统**，是指一个类型为 $v_i$、阶为 $N_i$ 的正则系统，其长度为 $X'=X^\ell$、指数为 $\nu$，并且满足
$$\ell\Pi_{i,j}\geqslant(3+a_j)\vartheta\qquad\text{对每个满足 }w_j=A\text{ 的 }j>i, \tag{A.17}$$
满足 $\nu\geqslant1$，或 $\mathfrak{F}$ 不扭曲且其所有剩余 $\delta_p(c)$ 均非零；并且，若 $i<r$ 且 $w_{i+1}=B$，则 $\mathfrak{F}$ 是第一种的。若 $i<r$，则因 $w_r=A$，对某个 $j$ 有 (A.17) 成立，并给出 $M\leqslant m\leqslant X'^{1/3}$。若素数 $p\mid M$ 满足 $\epsilon_p\geqslant a_i+2$，则称 $p$ 在第 $i$ 级的系统中是**安全的**；令 $\Xi(\mathfrak{F})$ 为诸数 $p^{1/2}$ 在不安全的素数 $p\mid M$ 上的乘积。置
$$g_i(\nu):=\max\bigl\{1-\tfrac12\nu,\ 1-\lambda_i-\kappa_i(\nu-1)\bigr\}\qquad(\nu\geqslant0),$$
它是非增函数；对 $i=r$ 它等于 $1-\frac12\nu$。我们通过关于 $i$ 的倒推归纳证明：对第 $i$ 级的系统，
$$|\mathfrak{F}|\ll X'^{1-g_i(\nu)}\Xi(\mathfrak{F})X^{(r-i)\omega+\varepsilon}. \tag{A.18}$$
若 $g_i(\nu)=1-\frac12\nu$，这由 (O1) 得到：若 $\nu\geqslant1$，则 $X'r^{-1/2}\leqslant r^{1/2}$，否则 (O1) 的第二个界适用。这也包括 $i=r$ 的情形。现在设 $i<r$ 且 $g_i(\nu)>1-\frac12\nu$；则 $|\mathfrak{F}|\leqslant K^J(X'+M)\leqslant2K^JX'$，故可假设 $X'^{g_i(\nu)}>X^{(r-i)\omega}$。记 $\kappa':=\kappa_{i+1}$、$\lambda':=\lambda_{i+1}$，并设 $\mathfrak{F}$ 的模为 $r$、长度为 $X'$。

**A 步.** 设 $w_{i+1}=A$，于是 $(\kappa_i,\lambda_i)=A(\kappa',\lambda')$ 且 $a_{i+1}=a_i-1$。置 $b:=(\lambda'+\kappa'(\nu-1))/(1+\kappa')$。一个简短的计算表明 $1-\lambda_i-\kappa_i(\nu-1)=\frac12(1-b)$、$1-b=1-\lambda'-\kappa'(\nu-b-1)$，且 $g_i(\nu)>1-\frac12\nu$ 等价于 $\nu>1+\lambda'$，这又等价于 $\nu-b>1$。于是 $\nu>\frac32$ 且 $\frac12\leqslant\lambda'\leqslant b<1$，且 $g_i(\nu)=\frac12(1-b)$。由于 $M\leqslant X'^{1/3}<X'^b<r$，我们可以按上面的方式选取 $B_0$。于是由我们的假设 $B_0<X'^bX^\omega<X'^{(1+b)/2}<X'$，故 $H\geqslant1$ 且 $X'/H\leqslant2B_0$。由 $j=i+1$ 时的 (A.17) 有 $\log(r/X'^b)=(\nu-b)\log X'>\log X'\geqslant(3+a_{i+1})\log m$，因此对安全素数（即满足 $\epsilon_p\geqslant a_i+2=a_{i+1}+3$ 的素数）有 $v_p(r_0)\geqslant a_{i+1}+2$，其中 $r_0:=r/B_0$。我们应用 (O2)。设 $0<|h|<H$ 与 $D_h:=(r_0,h)$。由 (O2)，$T_{c,h}$ 在素数 $p\mid M$ 处的因子属于模 $p^{v_p(r_0/D_h)}$，并且当 $v_p(r_0/D_h)\leqslant1$ 时它在类 $\kappa(c)$ 上为常数。令 $P_h$ 为这些素数之积，并令 $r_h:=\prod_{v_p(r_0/D_h)\geqslant2}p^{v_p(r_0/D_h)}$，于是 $r_h\leqslant r_0$。若 $r_h>1$，我们以 $P=P_h$ 应用 (O3)；所得系统 $\mathfrak{F}_{h,y}$ 具有类型 $v_{i+1}$、阶 $N_{i+1}$、模 $r_h$、长度 $X'$、无扭曲且剩余非零，它们是正则的，并且对 $i+1$ 满足 (A.17)，因为对 $j>i+1$ 的条件包含在对 $i$ 的那些条件之中（乘积相同）。故它们是第 $i+1$ 级的系统。它们的指数至多为 $\log r_0/\log X'\leqslant\nu-b$，且 $g_{i+1}(\nu-b)\geqslant1-\lambda'-\kappa'(\nu-b-1)=1-b$，因此归纳假设给出
$$V_h\leqslant P_h\max_y|\mathfrak{F}_{h,y}|\ll P_h\Xi(\mathfrak{F}_{h,y})X'^bX^{(r-i-1)\omega+\varepsilon}.$$
这里 $P_h\Xi(\mathfrak{F}_{h,y})\leqslant\Xi(\mathfrak{F})^2D_h$。确实，一个在 $\mathfrak{F}$ 中不安全素数 $p\mid M$ 在右端贡献 $p$，在左端至多贡献 $p$。而一个满足 $p\nmid h$ 的安全素数有 $v_p(r_0/D_h)=v_p(r_0)\geqslant a_{i+1}+2$，故它在 $\mathfrak{F}_{h,y}$ 中安全，两端各贡献 1；一个满足 $p\mid h$ 的安全素数整除 $D_h$，在左端至多贡献 $p\leqslant p^{v_p(D_h)}$。若 $r_h=1$，则 $V_h\leqslant2K^JX'$ 且 $D_h\geqslant r_0/m$。这样的 $h$ 的个数至多为 $2Hd(r_0)m/r_0$，并且
$$\frac{X'm}{r_0}<X'^{1-\nu+b}mX^\omega\leqslant X'^bX^\omega,$$
因为 $\nu>\frac32$ 且 $m\leqslant X'^{1/3}$。由于 $\sum_{0<|h|<H}(r_0,h)\leqslant2Hd(r_0)$ 且 $d(r_0)\leqslant(k+1)^J$，我们得到
$$\sum_{0<|h|<H}V_h\ll H\Xi(\mathfrak{F})^2X'^bX^{(r-i)\omega+\varepsilon}.$$
现在 (A.15) 连同不等式 $B_0H\leqslant X'$ 与 $X'/H\leqslant2B_0<2X'^bX^\omega$ 给出
$$|\mathfrak{F}|^2\ll X'^{1+b}\Xi(\mathfrak{F})^2X^{(r-i)\omega+\varepsilon}.$$
由于 $\frac12(1+b)=1-g_i(\nu)$，这正是 (A.18)。

**B 步.** 设 $w_{i+1}=B$，于是 $(\kappa_i,\lambda_i)=(\lambda'-\frac12,\kappa'+\frac12)$ 且 $a_{i+1}=a_i$。这里 $g_i(\nu)>1-\frac12\nu$ 意味着 $(\nu-1)(1-\lambda')>\kappa'$，故 $\nu>1$。由于 $\mathfrak{F}$ 是第一种的，我们可以应用 (O4)。对偶系统是正则的，类型为 $v_{i+1}$、阶为 $N_{i+1}=N_i$，模为 $r$，长度为满足 $r/X'\leqslant L\leqslant r$ 的 $L$，故其指数 $\nu_L:=\log r/\log L$ 至少为 1；它们的安全素数与 $\mathfrak{F}$ 的相同；并且它们对 $i+1$ 满足 (A.17)，因为 $\log L\geqslant(\nu-1)\log X'>\log X'\cdot\kappa'/(1-\lambda')$ 且 $\Pi_{i,j}=\Pi_{i+1,j}\kappa'/(1-\lambda')$。故它们是第 $i+1$ 级的系统。由 $g_{i+1}(\nu_L)\geqslant1-\lambda'-\kappa'(\nu_L-1)$，归纳假设给出
$$\frac rLV^*(L)\ll r^{1+\kappa'}L^{\lambda'-\kappa'-1}\Xi(\mathfrak{F})X^{(r-i-1)\omega+\varepsilon},$$
它在 $L=r/X'$ 处最大，因为 $\lambda'-\kappa'<1$。由 (A.16)，我们有
$$|\mathfrak{F}|\ll r^{\lambda'-1/2}X'^{1+\kappa'-\lambda'}\Xi(\mathfrak{F})X^{(r-i-1)\omega+\varepsilon}=X'^{1-g_i(\nu)}\Xi(\mathfrak{F})X^{(r-i-1)\omega+\varepsilon},$$
其中等式正是 $(\kappa_i,\lambda_i)$ 的定义。这完成了归纳。

**开端.** 我们用容斥去掉 $m$ 的满足 $p\nmid q$ 的素数处的条件 $(n,p)=1$：$\mathcal{S}=\sum_g\mu(g)\mathcal{S}_g$，其中 $\mathcal{S}_g:=\sum_{n\leqslant X/g,\,(n,q)=1}e(ag^kn^k/q)$，求和取遍这些素数之积的至多 $2^J$ 个除子 $g$。设 $r_1$ 是满足 $e_p=1$ 的素数之积，$r_2:=q/r_1$；则 $r_2>1$，因为 $r_1\leqslant m<X<q$。写 $ag^k/q\equiv a_1/r_1+\sum_{p\mid r_2}a_p/p^{e_p}\pmod1$，其中 $a_1$ 与 $a_p$ 是单位，并置 $M_0:=\operatorname{rad}(r_2)$。由引理 4.3(i)，可设 $\sigma':=1-\lambda_w-\kappa_w(U-1)>1-\frac12U$。

设 $w_1=A$。函数 $x\mapsto\mathbf{1}_{(x,r_1)=1}e(a_1x^k/r_1)$ 在 $\mathbb{Z}/r_1\mathbb{Z}$ 上的 Fourier 系数 $\widehat{\chi}(j)$ 满足 $\sum_j|\widehat{\chi}(j)|^2\leqslant1$，故 $\sum_j|\widehat{\chi}(j)|\leqslant r_1^{1/2}$ 且 $|\mathcal{S}_g|\leqslant r_1^{1/2}\max_j|\mathfrak{F}_j|$，其中 $\mathfrak{F}_j$ 是模为 $r_2$、长度为 $X$、扭曲为 $j/r_1$、指标集为 $(\mathbb{Z}/M_0\mathbb{Z})^\times$、类为 $\kappa(c)=c$、幂级数为 $\Phi_{p,c}(x)=a_px^k$ 的系统。它们具有类型 $k=v_0$，常数为 $a_pc^k$ 与 $c^{-1}$，且 $\delta_p(c)=ka_pc^{k-1}$；所以 $\mathfrak{F}_j$ 是正则的且属于第一种。由于 $w_1=A$，$\sigma'>1-\frac12U$ 意味着 $U>1+\lambda_1>\frac32$，而由 $\vartheta\leqslant\vartheta_w\leqslant\frac13$，$\mathfrak{F}_j$ 的指数至少为 $U-\vartheta>1$。$i=0$ 与 $\ell=1$ 时的 (A.17) 读作 $\Pi_{0,j}\geqslant(3+a_j)\vartheta$，而 $\Pi_{0,j}$ 正是 (A.14) 中的数 $\Pi_j$；故它由 $\vartheta\leqslant\vartheta_w$ 推出。因此 $\mathfrak{F}_j$ 是第 0 级的系统，而 (A.18) 给出
$$\mathcal{S}_g\ll r_1^{1/2}X^{1-g_0(\nu)}\Xi X^{r\omega+\varepsilon}\leqslant r_1^{1/2}\Xi X^{1-\sigma'+r\omega+\varepsilon},$$
其中 $\nu\leqslant U$ 是 $\mathfrak{F}_j$ 的指数，而 $\Xi$ 是诸数 $p^{1/2}$ 在满足 $2\leqslant e_p<a_0+2=E_w$ 的素数上的乘积；这里用到了 $1-g_0(\nu)\leqslant1-(1-\lambda_w-\kappa_w(\nu-1))\leqslant1-\sigma'$。

设 $w_1=B$。写 $n=\tilde y+r_1n'$，其中 $\tilde y\in[1,r_1]$ 且与 $r_1$ 互素。则 $e(a_1n^k/r_1)=e(a_1\tilde y^k/r_1)$，且 $|\mathcal{S}_g|\leqslant r_1\max_y|\mathfrak{F}_y|$，其中 $\mathfrak{F}_y$ 是模为 $r_2$、长度为 $X/r_1$、无扭曲、指标集为 $(\mathbb{Z}/M_0\mathbb{Z})^\times$、类为与 $n$ 的类 $c$ 相对应的 $n'$ 的类 $(c-\tilde y)\bar r_1$、幂级数为 $x\mapsto a_p(\tilde y+r_1x)^k$ 的系统，其常数为 $a_pc^k$ 与 $r_1c^{-1}$，剩余为 $ka_pr_1c^{k-1}$。它是正则的且属于第一种，且 $r_2\geqslant X/r_1$。我们对 $\mathfrak{F}_y$ 应用 (O4)：对偶系统的长度 $L\geqslant r_2r_1/X=q/X=X^{U-1}$，故由 $U\geqslant1+c_w\vartheta$ 与 $c_w$ 的定义（注意 $\Pi_{1,j}=\Pi_j$），它们对 $i=1$ 满足 (A.17)；它们也是第 1 级的系统。如 B 步中那样，归纳假设与 (A.16) 给出
$$|\mathfrak{F}_y|\ll r_2^{\lambda_1-1/2}(X/r_1)^{1+\kappa_1-\lambda_1}\Xi X^{(r-1)\omega+\varepsilon},\qquad\text{从而}\quad \mathcal{S}_g\ll r_1^{1-\lambda_w}\Xi X^{1-\sigma'+r\omega+\varepsilon},$$
因为 $r_1\cdot r_2^{\lambda_1-1/2}(X/r_1)^{1+\kappa_1-\lambda_1}=r_1^{1-\lambda_w}X^{\lambda_w-\kappa_w}q^{\kappa_w}$，且 $X^{\lambda_w-\kappa_w}q^{\kappa_w}=X^{1-\sigma'}$；这里 $\Xi$ 如前，因为 $a_1=a(w)$。
两种情形下都有 $r_1^{1/2}\Xi=m_\flat^{1/2}$，且 $\lambda_w\geqslant\frac12$；又因 $r\leqslant10$，命题得证。$\square$

**对计数中的抵消.** 对 $U>D$，推论 A.10 中的节省由引理 A.9 的最后一项控制。它来自那些使 $\alpha_D(n)-\alpha_D(n')$ 不是整数的对 $(n,n')$：这个差模 1 约有 $q_DY^{-D}$ 个可能值 $r/q_D$，而对每个这样的值，引理 A.8 允许约 $X$ 对。Davidson [14, §7] 观察到，对 $r\neq0$ 这个计数可以改进。对 $\alpha_{D-1}$ 的条件由加法特征检测；当对 $n$ 与 $n'$ 的两个所得和都完全化后，两个系数之间的关系 $\alpha'_{D-1}=(D/A)\alpha_D$ 把频率对限制在一条直线上；而沿这条直线，各项是一个 $p$ 进解析相位的值，故它们的和可用上面的方法估计。我们在自己的框架中实现这一点。在 [14] 中，整数 $n$ 与 $n'$ 被限制在模所论素数的一个剩余类中，而沿直线的和用指数对估计；我们保留引理 A.6 的类，因此对角项 $1/X$ 不受影响，并用一到两次差分步估计沿直线的和（见注记 A.43）。对 $\iota\in\{1,2\}$ 置
$$\varkappa_\iota:=\frac{1}{2^{\iota+2}-2},\qquad\text{于是}\ \varkappa_1=\tfrac16,\ \varkappa_2=\tfrac1{14};$$
诸对 $(\varkappa_\iota,1-(\iota+1)\varkappa_\iota)$ 是 $(\frac16,\frac23)$ 与 $(\frac1{14},\frac{11}{14})$，它们分别属于由一个字母 A 与由两个字母 A 组成的字。

**引理 A.16（关于幂级数的差分）.** 设 $0<\omega\leqslant1$，假设 $m\leqslant X$ 且 $m$ 的每个素因子都落在 $(11,X^\omega]$ 中。设 $\iota\in\{1,2\}$。设 $r>1$ 是一个自然数，其所有素因子都整除 $m$，且对每个素数 $p\mid r$ 有 $\epsilon_p:=v_p(r)\geqslant2$，并置 $M:=\operatorname{rad}(r)$。设 $y_0$ 为整数，并对每个素数 $p\mid M$ 设 $\Psi_p(y_0+y)=\sum_{l\geqslant0}\alpha_{p,l}y^l$ 是系数属于 $\mathbb{Z}_p$ 的幂级数，在圆盘 $y_0+p\mathbb{Z}_p$ 上考虑，使得 $\alpha_{p,l}$ 对 $2\leqslant l\leqslant\iota+2$ 是单位。设 $N$ 是满足 $m^3\leqslant N\leqslant r$ 的实数，并设 $\mathcal{J}$ 是由至多 $N$ 个连续整数构成的集合。则
$$\sum_{n\in\mathcal{J},\ n\equiv y_0\bmod M}\prod_{p\mid M}e\Bigl(\frac{\Psi_p(n)}{p^{\epsilon_p}}\Bigr)\ll N^{1-(\iota+2)\varkappa_\iota}r^{\varkappa_\iota}X^{\omega/2}\log(3r),$$
其中隐含常数是绝对的。


**证明（引理 A.16）.** 我们对只有一个成员、没有扭曲的系统使用断言以及命题 A.15 证明中的操作 (O1)–(O3)，因此那里 $\mu=1$；我们用 $N$ 表示长度 $X'$。在这些论证中，幂级数具有类型的假设只按如下方式进入。在断言的前两个结论中，从而在 (O1) 中，用到 $\alpha_2$ 是单位。在 (O2) 中，用到所论的系数 $\alpha_{l+1}$ 是单位；那里的计算表明，级数 $(\Psi_p(x+hB_0)-\Psi_p(x))p^{-j}$（其中 $j=v_p(hB_0)\geqslant1$）的 $l$ 次系数模 $p$ 同余于 $(hB_0p^{-j})(l+1)\alpha_{p,l+1}$。在 (O3) 中，$l$ 次系数乘以 $P^l$。由于 $p>11$，因子 $l+1\leqslant5$ 都是单位。我们说引理中那样的和（以模 $r'$ 代替 $r$）具有**阶** $i$，是指系数 $\alpha_{p,l}$（$2\leqslant l\leqslant i+2$）都是单位；若此外系数 $\alpha_{p,1}$ 也是单位，则称它是**非退化的**。于是：

(a) 一个模 $r'>1$ 的 0 阶非退化和，其模至多为 $2r'^{1/2}\log(3r')$，由 (O1) 的第二个界。

(b) 设 $T$ 是模 $r'$ 的 $i\geqslant1$ 阶和，并设 $B_0$ 是满足 $\operatorname{rad}(r')\mid B_0\mid r'$ 且 $B_0\leqslant N$ 的自然数；置 $H:=\lfloor N/B_0\rfloor$ 与 $r_0:=r'/B_0$。则由 (O2) 有
$$|T|^2\leqslant\frac{3N}{H}\Bigl(2N+\sum_{0<|h|<H}|T_h|\Bigr),$$
其中 $T_h$ 是 $\prod_p e\bigl((\Psi_p(n+hB_0)-\Psi_p(n))/p^{\epsilon_p}\bigr)$ 在满足 $n\equiv y_0\pmod{\operatorname{rad}(r')}$ 且 $n,n+hB_0\in\mathcal{J}$ 的整数 $n$ 上的和。令 $r_h$ 为诸数 $p^{\epsilon_p-v_p(hB_0)}$ 在满足 $v_p(hB_0)\leqslant\epsilon_p-2$ 的素数上的乘积；它整除 $r_0$。在其余素数处，$T_h$ 的因子在 $y_0$ 的类上为常数。若 $r_h>1$，则由 (O2) 与 (O3)，$T_h$ 在相差一个模为 1 的因子之下，是模 $r_h$、在至多 $N$ 个连续整数上的 $i-1$ 阶非退化和。若 $r_h=1$，则 $|T_h|\leqslant N/\operatorname{rad}(r')+1\leqslant N$，且因对所有 $p$ 有 $v_p(h)\geqslant v_p(r_0)-1$，$h$ 是 $r_0/\operatorname{rad}(r_0)$ 的倍数；这样的 $h$ 至多有 $2H\operatorname{rad}(r')/r_0$ 个，而由于 $\operatorname{rad}(r')\leqslant m\leqslant N$，它们对 $h$ 求和总共贡献至多 $4HN/r_0$。

我们对 $\iota=1$ 证明引理，形式如下：一个模 $r'$、满足 $m^3\leqslant N\leqslant r'$ 的 1 阶和 $T$ 满足 $|T|\leqslant6N^{1/2}r'^{1/6}X^{\omega/2}\log(3r')$。若 $r'^{1/3}X^\omega>N$，右端超过 $N\geqslant|T|$。否则按引理 A.14 选取 $B_0$：从 $\operatorname{rad}(r')\leqslant m\leqslant N^{1/3}\leqslant r'^{1/3}$ 出发，只要 $B_0<r'^{1/3}$ 就乘以 $r'/B_0$ 的素因子，得到 $r'^{1/3}\leqslant B_0<r'^{1/3}X^\omega\leqslant N$。在 (b) 中于是有 $N/H\leqslant2B_0$、$r_h\leqslant r_0\leqslant r'^{2/3}$ 与 $N/r_0\leqslant r'^{1/3}X^\omega$，且当 $r_h>1$ 时 (a) 给出 $|T_h|\leqslant2r'^{1/3}\log(3r')$。因此
$$|T|^2\leqslant12B_0N+3N\bigl(4r'^{1/3}\log(3r')+4r'^{1/3}X^\omega\bigr)\leqslant36Nr'^{1/3}X^\omega\log(3r').$$
现在设 $\iota=2$，$T$ 是引理中的和，并置 $B_*:=N^{3/7}r^{1/7}$，于是 $N^{1-4\varkappa_2}r^{\varkappa_2}=(NB_*)^{1/2}$。若 $B_*X^\omega>N$，断言是平凡的。否则选取 $B_0$ 使 $\operatorname{rad}(r)\mid B_0\mid r$ 且 $B_*\leqslant B_0<B_*X^\omega\leqslant N$；这是可能的，因为 $\operatorname{rad}(r)\leqslant m\leqslant N^{1/3}\leqslant B_*<r$。在 (b) 中，满足 $r_h>1$ 的诸和 $T_h$ 是 1 阶非退化的。若 $r_h\leqslant N$，则 (a) 给出 $|T_h|\leqslant2N^{1/2}\log(3r)\leqslant2B_*\log(3r)$，因为 $N\leqslant r^2$。若 $r_h>N$，则 $\iota=1$ 的情形适用于 $T_h$，且由 $r_h\leqslant r/B_*$ 给出
$$|T_h|\leqslant6N^{1/2}(r/B_*)^{1/6}X^{\omega/2}\log(3r)=6B_*X^{\omega/2}\log(3r).$$
$r_h=1$ 的诸和贡献至多 $4HN/r_0\leqslant4HB_*X^\omega$，因为 $N\leqslant r$。于是
$$|T|^2\leqslant12B_0N+3N\cdot16B_*X^\omega\log(3r)\leqslant60NB_*X^\omega\log(3r),$$
这证明了引理。$\square$

对素数 $p\mid m$ 置 $j_p:=(D+1)s_p-e_p\geqslant0$。由定义有
$$v_p(q_D)=\max\{s_p-j_p,0\},\qquad v_p(q_{D-1})=\max\{2s_p-j_p,0\},\qquad v_p(A/q_D)=\min\{j_p,s_p\}, \tag{A.19}$$
并且若 $e_p\geqslant1$ 则 $j_p\leqslant D$，而若 $e_p=0$ 则 $j_p=D+1$、$s_p=1$。特别地 $A/q_D\leqslant m^D$。

**引理 A.17（对计数中的抵消）.** 设 $3\leqslant D\leqslant k-2$，设 $u,A,q_D,q_{D-1}$ 如上，并置 $Y:=\lfloor X/A\rfloor$、$j:=A/q_D$ 与 $L:=A^2/(4X)$。假设 $(D+1)A\leqslant X$ 与 $m\leqslant X$，且 $m$ 的每个素因子都落在 $(3k,X^\omega]$ 中，其中 $0<\omega\leqslant1$。设 $\iota\in\{1,2\}$ 且 $\varkappa:=\varkappa_\iota$。则对每个 $\varepsilon>0$ 有
$$\mathcal{S}\ll X^{1+\varepsilon}\Bigl(\frac1X+\frac1{q_{D-1}}+\frac{q_{D-1}}{Y^{D-1}Xq_D^2}+\frac1{Y^{D-1}q_D}+\frac1{Y^{2D-1}}+\frac{q_D}{Y^DX}\mathcal{E}\Bigr)^{\frac1{D(D+1)}},$$
其中
$$\mathcal{E}:=X^{\varkappa+\omega/2}L^{-(\iota+1)\varkappa}\operatorname{rad}(q_D)j^{1+2(\iota+1)\varkappa}+j^2m^{3/2}L^{-1/2}+\frac{Xj^2}{A^2}.$$
隐含常数至多为 $c(k,\varepsilon)^J$。

**证明.** 本证明中 $c_1,c_2,\ldots$ 表示只依赖 $k$ 与 $\varepsilon$ 的数。如引理 A.9 的证明中那样，取同一个数 $Y$，有
$$\mathcal{S}\ll X^{1+\varepsilon}\max_{\mathcal{V}}\bigl(\mathcal{M}/X^2\bigr)^{\frac1{D(D+1)}},$$
其中 $\mathcal{V}$ 取遍至多 $(6k^5)^J$ 个两两等价的整数 $n$（满足 $(n,m)=1$ 且 $|n|\leqslant X$）的集合，而 $\mathcal{M}$ 是满足 $\|\alpha_i(n)-\alpha_i(n')\|\leqslant2Y^{-i}$（$i=D$ 与 $i=D-1$）的对 $(n,n')\in\mathcal{V}^2$ 的个数；这里 $\alpha_D(n)=b_1n^u/q_D$，$\alpha_{D-1}(n)=b_2n^{u+1}/q_{D-1}$，其中 $b_1/q_D$ 与 $b_2/q_{D-1}$ 是分数 $\frac aq\binom{k}{D}A^D$ 与 $\frac aq\binom{k}{D-1}A^{D-1}$ 的既约形式。由于 $(u+1)\binom{k}{D-1}=D\binom{k}{D}$，有
$$\frac{(u+1)b_2}{q_{D-1}}=\frac DA\cdot\frac{b_1}{q_D},\qquad\text{从而}\quad\alpha_{D-1}(x+Av)\equiv\alpha_{D-1}(x)+Dv\alpha_D(x)\pmod1 \tag{A.20}$$
对所有整数 $x,v$ 成立，因为 $q_{D-1}\mid A^2$。我们固定 $\mathcal{V}$，并对 $p\mid m$ 令 $\mathcal{X}_p$ 为引理 A.6 的划分中含 $\mathcal{V}$ 的元素剩余的那个集合；令 $\mathbf{1}_{\mathcal{X}}(n)$ 当 $n\bmod p\in\mathcal{X}_p$（对所有 $p\mid m$）时为 1，否则为 0。

**满足 $q_D\mid n-n'$ 的对.** 由引理 A.7，这些正是使 $\alpha_D(n)-\alpha_D(n')$ 为整数的对。引理 A.8 证明的第一部分（在那里取 $r_1=q_D$、$r_2=q_{D-1}$、$\delta=2Y^{1-D}$ 与 $L=3X$）表明它们的个数至多为
$$3X+c_1^JX^2\Bigl(\frac1{q_{D-1}}+\frac{q_{D-1}}{Y^{D-1}Xq_D^2}+\frac1{Y^{D-1}q_D}\Bigr).$$
对其余的对，令 $r$ 为 $b_1(n^u-n'^u)$ 模 $q_D$ 的绝对值最小的剩余；则 $0<|r|\leqslant H:=2q_DY^{-D}$。对整数 $r\neq0$，令 $\mathcal{N}(r)$ 是满足 $b_1(n^u-n'^u)\equiv r\pmod{q_D}$ 且 $\|\alpha_{D-1}(n)-\alpha_{D-1}(n')\|\leqslant2Y^{1-D}$ 的对 $(n,n')\in\mathcal{V}^2$ 的个数。剩下要证明
$$\sum_{0<|r|\leqslant H}\mathcal{N}(r)\leqslant c_2^JX^\varepsilon\Bigl(\frac{X^2}{Y^{2D-1}}+\frac{q_DX}{Y^D}\mathcal{E}\Bigr). \tag{A.21}$$
这里 $H<A\leqslant X/4$，因为 $q_D\leqslant A$ 且 $Y\geqslant D+1$。


**权重.** 对实数 $t$ 令 $w(t):=\frac{\pi^2}{4}\bigl(\frac{\sin(\pi t/4X)}{\pi t/4X}\bigr)^2$，并令 $w(0)=\frac{\pi^2}{4}$。则 $w\geqslant0$，且对 $|n|\leqslant X$ 有 $w(n)\geqslant2$。诸数 $w(n)/(\pi^2X)$ 是周期为 1、在 $|\theta|\leqslant\frac12$ 上等于 $(1-4X|\theta|)^+$ 的连续函数的 Fourier 系数，因此
$$\widehat{w}(\theta):=\sum_{n\in\mathbb{Z}}w(n)e(n\theta)=\pi^2X\bigl(1-4X\|\theta\|\bigr)^+.$$
置 $Z:=\lfloor Y^{D-1}/4\rfloor$；则 $Z\geqslant4$，因为 $Y\geqslant4$ 且 $D\geqslant3$。对满足 $\|t\|\leqslant2Y^{1-D}$ 的实数 $t$，有 $\|t\|\leqslant1/(2Z)$，因此
$$\sum_{|g|<Z}\Bigl(1-\frac{|g|}{Z}\Bigr)e(gt)=\frac1Z\Bigl(\frac{\sin\pi Zt}{\sin\pi t}\Bigr)^2\geqslant\frac{4Z}{\pi^2},$$
而左端对一切 $t$ 非负。故
$$\mathcal{N}(r)\leqslant\frac{\pi^2}{4Z}\sum_{|g|<Z}|K_r(g)|, \tag{A.22}$$
其中
$$K_r(g):=\sum_{\substack{n,n'\in\mathbb{Z}\\ b_1(n^u-n'^u)\equiv r\bmod q_D}}w(n)w(n')\mathbf{1}_{\mathcal{X}}(n)\mathbf{1}_{\mathcal{X}}(n')e\bigl(g(\alpha_{D-1}(n)-\alpha_{D-1}(n'))\bigr).$$

**$g=0$ 的项.** 在每个集合 $\mathcal{X}_p$ 上，映射 $x\mapsto x^u$ 是单射，因此由 Hensel 引理，对给定的 $n$ 与 $r$，满足 $\mathbf{1}_{\mathcal{X}}(n')=1$ 及 $b_1n'^u\equiv b_1n^u-r\pmod{q_D}$ 的整数 $n'$ 落在至多一个模 $q_D$ 的剩余类中。$w$ 在一个模 $q_D$ 的剩余类上的和是 $\widehat{w}(t/q_D)$ 对 $t$ 模 $q_D$ 的平均，而 $\widehat{w}(t/q_D)$ 的系数模为 1，故这个和至多为 $\pi^2X(2/(4X)+1/q_D)$。由于 $\widehat{w}(0)=\pi^2X$，得到 $K_r(0)\leqslant\pi^4X(X/q_D+1)$。由 (A.22) 与 $2H/Z\leqslant\frac32q_DY^{1-2D}$ 可知，$g=0$ 的诸项对 (A.21) 的贡献至多为 $c_3X^2Y^{1-2D}$，因为 $q_D\leqslant X$。

**完全化.** 设 $g\neq0$ 且 $r\neq0$。对模 $q_D$ 的 $c$，函数
$$\psi_c(n):=\mathbf{1}_{\mathcal{X}}(n)\mathbf{1}_{b_1n^u\equiv c\bmod q_D}e\bigl(g\alpha_{D-1}(n)\bigr)$$
的周期为 $A^2$，而 $K_r(g)$ 是 $\sum_nw(n)\psi_c(n)$ 与 $\sum_nw(n)\psi_{c-r}(n)$ 的复共轭之积对 $c$ 的和。令 $\widehat{\psi}_c(\ell):=A^{-2}\sum_{n\bmod A^2}\psi_c(n)e(-\ell n/A^2)$。则 $\sum_nw(n)\psi_c(n)=\sum_\ell\widehat{\psi}_c(\ell)\widehat{w}(\ell/A^2)$，其中 $\ell$ 取遍满足 $|\ell|\leqslant\frac12A^2$ 的整数，且 $\widehat{w}(\ell/A^2)=\pi^2X(1-|\ell|/L)^+$。写 $n=x+Av$（$x,v$ 模 $A$），并利用 (A.20) 与 $\alpha_D(x)=b_1x^uj/A$，我们发现对 $v$ 的求和为零，除非 $jgDb_1x^u\equiv\ell\pmod A$，从而
$$\widehat{\psi}_c(\ell)=\frac1A\mathbf{1}_{jgDc\equiv\ell\bmod A}\Lambda(c,\ell),\qquad \Lambda(c,\ell):=\sum_{\substack{x\bmod A\\ b_1x^u\equiv c\bmod q_D}}\mathbf{1}_{\mathcal{X}}(x)e\Bigl(g\alpha_{D-1}(x)-\frac{\ell x}{A^2}\Bigr);$$
当 $jgDc\equiv\ell\pmod A$ 时，被加项只依赖 $x$ 模 $A$。因此一对频率 $\ell,\ell_2$ 对 $K_r(g)$ 有贡献，仅当 $\ell-\ell_2\equiv\ell_0\pmod A$，其中 $\ell_0:=\mathrm{j}Dgr$。

现在 $|\ell_0|<\mathrm{j}DZH\leqslant DA/(2Y)$，且 $2L=A^2/(2X)$、$Y\geqslant DX/((D+1)A)$，故 $|\ell_0|+2L<(D+2)A^2/(2X)\leqslant A$。由于只出现 $|\ell|,|\ell_2|<L$，我们断定
$$K_r(g)=\frac{\pi^4X^2}{A^2}\sum_{|\ell|<L}W(\ell)\Omega(\ell),\qquad W(\ell):=\Bigl(1-\frac{|\ell|}{L}\Bigr)^+\Bigl(1-\frac{|\ell-\ell_0|}{L}\Bigr)^+, \tag{A.23}$$
其中 $\Omega(\ell)$ 是 $\Lambda(c,\ell)\overline{\Lambda(c-r,\ell-\ell_0)}$ 对满足 $jgDc\equiv\ell\pmod A$ 的模 $q_D$ 的剩余 $c$ 的和。函数 $W$ 取值于 $[0,1]$，其全变差至多为 4。

**局部因子.** 置 $\beta:=gb_2A^2/q_{D-1}$。则 $g\alpha_{D-1}(x)=\beta x^{u+1}/A^2$，且由 (A.20) 有 $(u+1)\beta=jgDb_1$。对 $p\mid m$ 写 $s:=s_p$ 与 $j:=j_p$，令 $\tau_p:=v_p(g)$、$\rho_p:=v_p(r)$，并置 $\gamma_p:=\tau_p+j_p$。由 (A.19)，并因 $v_p(b_1)=\max\{j-s,0\}$，有 $v_p(\beta)=\gamma_p$；且当 $j<s$ 时 $v_p(\ell_0)=\gamma_p+\rho_p$。设 $\bar a_p$ 是 $A^2/p^{2s}$ 模 $p^{2s}$ 的逆元。由中国剩余定理 $\Omega(\ell)=\prod_{p\mid m}\Omega_p(\ell)$，其中
$$\Omega_p(\ell):=\sum_{(x,x')}e\Bigl(\frac{\bar a_p(\beta x^{u+1}-\ell x-\beta x'^{u+1}+(\ell-\ell_0)x')}{p^{2s}}\Bigr),$$
求和取遍 $\mathcal{X}_p$ 的类中模 $p^s$ 的剩余对 $(x,x')$，并满足
$$(u+1)\beta x^u\equiv\ell,\qquad (u+1)\beta x'^u\equiv\ell-\ell_0\quad(\bmod p^s),\qquad b_1(x^u-x'^u)\equiv r\quad(\bmod p^{v_p(q_D)}).$$
函数 $\Omega_p$ 的周期为 $p^{2s}$。所论的剩余 $x$ 至多有 $p^{\min\{\gamma_p,s\}}$ 个，且除非 $p^{\min\{\gamma_p,s\}}\mid\ell$ 则没有；而对每个 $x$，如 $g=0$ 的情形那样，最后一个同余式留下至多 $p^{\min\{j,s\}}$ 个剩余 $x'$。故
$$|\Omega_p(\ell)|\leqslant p^{\min\{\gamma_p,s\}+\min\{j,s\}},\qquad \Omega_p(\ell)=0\ \text{除非}\ p^{\min\{\gamma_p,s\}}\mid\ell. \tag{A.24}$$
若 $s>\gamma_p$ 且 $s>\rho_p+j$，则称 $p$ 是（对 $g$ 与 $r$ 的）**核心素数**，并对这些素数计算 $\Omega_p$。设 $p$ 是其中之一，写 $\gamma:=\gamma_p$、$\rho:=\rho_p$、$f:=v_p(q_D)=s-j$、$\epsilon:=2s-\gamma$；于是 $f>\max\{\tau_p,\rho\}$ 且 $\epsilon\geqslant s+1$。用模 $p^f$ 的加法特征检测三个同余式中的最后一个，得到
$$\Omega_p(\ell)=p^{-f}\sum_{\xi\bmod p^f}e\Bigl(-\frac{\xi r}{p^f}\Bigr)T_\xi(\ell)\overline{T_\xi(\ell-\ell_0)},$$
其中
$$T_\xi(\ell):=\sum_{\substack{x\bmod p^s\\ (u+1)\beta x^u\equiv\ell\bmod p^s}}\mathbf{1}_{\mathcal{X}_p}(x)e\Bigl(\frac{\bar a_p(\beta x^{u+1}-\ell x)}{p^{2s}}+\frac{\xi b_1x^u}{p^f}\Bigr),$$
而 $\mathbf{1}_{\mathcal{X}_p}(x)$ 当 $x\bmod p\in\mathcal{X}_p$ 时为 1，否则为 0。如前，数 $p^sT_\xi(\ell)$ 是 $e((p^\gamma\Phi_\xi(n)-\bar a_p\ell n)/p^{2s})$ 在 $\mathcal{X}_p$ 的类中模 $p^{2s}$ 的剩余 $n$ 上的完全和，其中
$$\Phi_\xi(x):=\bar a_p\beta'x^{u+1}+\xi b_1p^{s-\tau_p}x^u,\qquad \beta':=\beta p^{-\gamma};$$
注意 $2s-f-\gamma=s-\tau_p\geqslant1$。替换 $n\mapsto n+p^\epsilon z$ 表明该和为 0，除非 $p^\gamma\mid\ell$。令 $\ell=p^\gamma\ell'$。则
$$T_\xi(\ell)=p^{\gamma-s}\sum_{y_0\in\mathcal{X}_p}\sum_{\substack{n\bmod p^\epsilon\\ n\equiv y_0\bmod p}}e\Bigl(\frac{\Phi_\xi(n)-\bar a_p\ell'n}{p^\epsilon}\Bigr).$$
在圆盘 $y_0+p\mathbb{Z}_p$ 上，多项式 $\Phi_\xi$ 具有类型 $u+1$，常数为 $\bar a_p\beta'y_0^{u+1}$ 与 $y_0^{-1}$（按命题 A.15 证明中的意义）；那里的断言及其证明适用于每个使 $p$ 不整除 $v$ 与 $v-1$ 的分子和分母的有理数 $v$，以及 $p>11$，我们取 $v=u+1$、$N=5$、$e=\epsilon$ 使用它。它表明内层和为零，除非 $(u+1)\beta'y_0^u\equiv\ell'\pmod p$——这至多对一个 $y_0\in\mathcal{X}_p$ 成立；且对这个 $y_0$，它等于 $p^{\epsilon/2}\mathfrak{g}\,e(\Phi^*_{\xi,y_0}(\bar a_p\ell')/p^\epsilon)$，其中 $|\mathfrak{g}|=1$，数 $\mathfrak{g}$ 只依赖 $p,\epsilon,y_0$，而 $\Phi^*_{\xi,y_0}$ 是关于 $\Phi_\xi$ 的断言中在这个圆盘上的函数 $\Phi^*$。由该断言的最后一个结论，函数 $z\mapsto\Phi^*_{\xi,y_0}(\bar a_pz)$ 在使 $z\equiv(u+1)\beta'y_0^u\pmod p$ 的数的圆盘上是系数属于 $\mathbb{Z}_p$ 的幂级数，且对 $2\leqslant l\leqslant5$ 其 $l$ 次系数模 $p$ 同余于
$$\upsilon_ly_0^{u+1-lu},\qquad\text{其中}\quad\upsilon_l:=-u\bar a_p\beta'\bigl((u+1)\beta'\bigr)^{-l}\binom{(u+1)/u}{l} \tag{A.25}$$
是一个不依赖 $y_0$ 与 $\xi$ 的单位。确实，该二项式系数是 $u+1$ 与诸数 $1-iu$（$1\leqslant i\leqslant l-2$）之积除以 $u^ll!$；而 $p>3k$ 不整除 $u$、$u+1$、$l!$ 以及满足 $i\leqslant3$ 的 $iu-1$，同时 $u\geqslant2$。同样的结论适用于 $T_\xi(\ell-\ell_0)$，只需以 $\ell'-\ell_0'$ 代替 $\ell'$，其中 $\ell_0':=\ell_0p^{-\gamma}$ 满足 $v_p(\ell_0')=\rho$；令 $y_0'$ 为 $\mathcal{X}_p$ 中相应的元素。由于 $\gamma-s+\frac12\epsilon=\frac12\gamma$，我们断定：若 $\Omega_p(\ell)\neq0$，则 $p^\gamma\mid\ell$，元素 $y_0,y_0'\in\mathcal{X}_p$ 存在，它们只依赖 $\ell'$ 模 $p$，并且
$$\Omega_p(\ell)=p^\gamma\mathfrak{g}\bar{\mathfrak{g}}p^{-f}\sum_{\xi\bmod p^f}e\Bigl(-\frac{\xi r}{p^f}\Bigr)e\Bigl(\frac{\Psi_\xi(\ell')}{p^{\epsilon-\rho}}\Bigr), \tag{A.26}$$
其中
$$\Psi_\xi(z):=p^{-\rho}\bigl(\Phi^*_{\xi,y_0}(\bar a_pz)-\Phi^*_{\xi,y_0'}(\bar a_p(z-\ell_0'))\bigr).$$
这里 $\epsilon-\rho=2s-\gamma-\rho\geqslant j+2\geqslant2$。我们断言：$\Psi_\xi$ 是关于 $\ell'$ 的圆盘上系数属于 $\mathbb{Z}_p$ 的幂级数，且其 2、3、4 次系数都是单位。若 $\rho\geqslant1$，则 $y_0'=y_0$，而由 (O2) 中的计算，$\Psi_\xi$ 的 $l$ 次系数同余于 $(\ell_0'p^{-\rho})(l+1)\upsilon_{l+1}y_0^{1-lu}$，对 $1\leqslant l\leqslant4$ 是单位。若 $\rho=0$，则 $\ell'\not\equiv\ell'-\ell_0'\pmod p$，故 $y_0^u\not\equiv y_0'^u$ 且 $y_0\neq y_0'$；由 (A.25)，$l$ 次系数同余于 $\upsilon_l(y_0^{-e}-y_0'^{-e})$，其中 $e:=(l-1)u-1$，而对 $l=2,3,4$，这些指数是 $u-1,2u-1$ 与 $3u-1$，对它们 $x\mapsto x^e$ 在 $\mathcal{X}_p$ 上是单射（由划分的选取）。这就证明了该断言。特别地 $|\Omega_p(\ell)|\leqslant p^\gamma$。

**沿直线的和.** 令 $A_n$ 是诸数 $p^{s_p}$ 在非核心素数上的乘积，并置
$$d_c:=\prod_{p\ \text{核心}}p^{\gamma_p},\quad M_c:=\prod_{p\ \text{核心}}p,\quad r_c:=\prod_{p\ \text{核心}}p^{2s_p-\gamma_p-\rho_p},\quad d_n:=\prod_{p\ \text{非核心}}p^{\min\{\gamma_p,s_p\}},$$
再令 $\mathrm{j}_n$ 是诸数 $p^{\min\{j_p,s_p\}}$ 在非核心素数上的乘积。我们把满足 $|\ell|<L$ 的整数 $\ell$ 按模 $R_0:=A_n^2d_c$ 的剩余类分裂。由 (A.24) 及上述，$\Omega$ 在一个类上为零，除非 $d_nd_c\mid\ell$，从而至多留下 $A_n^2/d_n$ 个类。在这样的类上写 $\ell=\ell_1+R_0n$。诸因子 $\Omega_p(\ell)$ 在非核心素数上的乘积不依赖 $n$，且其模至多为 $d_n\mathrm{j}_n$。我们再按 $n$ 模 $M_c$ 的类 $y$ 细分。对每个核心素数 $p$，数 $\ell'=\ell p^{-\gamma_p}$ 等于 $\ell_1p^{-\gamma_p}$ 加上 $n$ 的一个单位倍，故 $y$ 确定 $\ell'$ 模 $p$；而由 (A.26)，诸因子 $\Omega_p(\ell)$ 在核心素数上的乘积等于 $d_c$ 乘以一个模为 1 的数再乘以（对诸元组 $(\xi_p)$ 的、系数模为 1 的）平均，即乘积
$$\prod_{p\ \text{核心}}e\Bigl(\frac{\widetilde{\Psi}_p(n)}{p^{2s_p-\gamma_p-\rho_p}}\Bigr),\qquad \widetilde{\Psi}_p(n):=\Psi_{\xi_p}(\ell_1+R_0n)p^{-\gamma_p}$$
的平均；否则它对所有 $n\equiv y\pmod{M_c}$ 为零。诸级数 $\widetilde{\Psi}_p$ 在圆盘 $y+p\mathbb{Z}_p$ 上系数属于 $\mathbb{Z}_p$，且其 2、3、4 次系数是单位。所论的整数 $n$ 构成至多 $2L/R_0+1$ 个连续整数的集合。因此，若
$$N:=4L/R_0\geqslant m^3, \tag{A.27}$$
则 $r_c>1$，且引理 A.16 可以模 $r_c$ 应用于这个范围内的每个连续整数集合：注意 $r_c\geqslant A^2/(R_0|r|)\geqslant A^2/(R_0H)\geqslant N^2$，因为 $\prod_{p\ \text{核心}}p^{\rho_p}\leqslant|r|\leqslant H\leqslant X/4$。由部分求和（对权重 $W$ 付出因子 $1+4$ 的代价），并因 $N^{1-(\iota+2)\varkappa}r_c^{\varkappa}=N^{1-(\iota+1)\varkappa}(r_c/N)^{\varkappa}\leqslant N^{1-(\iota+1)\varkappa}X^{\varkappa}$，由 (A.23) 得到
$$|K_r(g)|\leqslant c_4\frac{X^2A_n^2}{A^2d_n}\cdot d_n\mathrm{j}_n\cdot M_cd_c\cdot N^{1-(\iota+1)\varkappa}X^{\varkappa+\omega/2}\log(3X)$$
$$\leqslant c_5X^{1+\varkappa+\omega/2}L^{-(\iota+1)\varkappa}M_c\mathrm{j}_nR_0^{(\iota+1)\varkappa}\log(3X),$$
因为 $A_n^2d_cN=4L$ 且 $X^2L/A^2=\frac14X$。在没有假设 (A.27) 时，由 (A.23)、(A.24) 以及核心素数的界 $|\Omega_p|\leqslant p^{\gamma_p}$，
$$|K_r(g)|\leqslant\frac{\pi^4X^2}{A^2}\Bigl(\frac{2L}{d}+1\Bigr)d\mathrm{j}\leqslant c_6\Bigl(X\mathrm{j}+\frac{X^2(g,A)\mathrm{j}^2}{A^2}\Bigr),\qquad d:=\prod_{p\mid m}p^{\min\{\gamma_p,s_p\}}\leqslant(g,A)\mathrm{j}. \tag{A.28}$$

**对 $g$ 与 $r$ 求和.** 令 $G:=(g,A)(r,q_D)$。若 $p$ 不是核心素数且 $s_p>j_p$，则 $v_p(q_D)=s_p-j_p\leqslant\max\{\tau_p,\rho_p\}$，故 $p^{s_p}$ 整除 $p^{j_p}(g,p^{s_p})(r,p^{v_p(q_D)})$；若 $s_p\leqslant j_p$，则 $p^{s_p}=p^{\min\{j_p,s_p\}}$。因此 $A_n\leqslant\mathrm{j}_nG_n$，其中 $G_n$ 是 $G$ 中属于非核心素数的部分；且 $d_c\leqslant(\mathrm{j}/\mathrm{j}_n)(G/G_n)$；从而 $R_0\leqslant\mathrm{j}^2G^2$。此外 $M_c\leqslant\operatorname{rad}(q_D)$，因为对核心素数有 $s_p>j_p$。故若 $4L\geqslant m^3\mathrm{j}^2G^2$，则 (A.27) 成立，且
$$|K_r(g)|\leqslant c_5X^{1+\varkappa+\omega/2}L^{-(\iota+1)\varkappa}\operatorname{rad}(q_D)\mathrm{j}^{1+2(\iota+1)\varkappa}G^{2(\iota+1)\varkappa}\log(3X).$$
这里 $2(\iota+1)\varkappa\leqslant\frac23$。对 $0<\theta\leqslant1$，$(g,A)^\theta$ 在 $0<|g|<Z$ 上的和至多为 $2Z\,d(A)$，而 $(r,q_D)^\theta$ 在 $0<|r|\leqslant H$ 上的和至多为 $2H\,d(q_D)$，其中 $d(\cdot)$ 是除子个数；且在这些范围内满足 $G>G_0$ 的对 $(g,r)$ 的个数对每个 $G_0>0$ 都至多为 $4ZH\,d(A)d(q_D)/G_0$。我们对 $G_0:=2L^{1/2}m^{-3/2}\mathrm{j}^{-1}$ 使用最后一个界，并对这些对使用 (A.28)。由于 $d(A)d(q_D)\leqslant(k+1)^{2J}$ 且 $\log(3X)\ll X^\varepsilon$，由 (A.22) 可知，$g\neq0$ 的诸项对 (A.21) 的贡献至多为
$$c_7^JX^\varepsilon H\Bigl(X^{1+\varkappa+\omega/2}L^{-(\iota+1)\varkappa}\operatorname{rad}(q_D)\mathrm{j}^{1+2(\iota+1)\varkappa}+X\mathrm{j}^2m^{3/2}L^{-1/2}+\frac{X^2\mathrm{j}^2}{A^2}\Bigr)=2c_7^JX^\varepsilon\frac{q_DX}{Y^D}\mathcal{E}.$$
这证明了 (A.21)，从而证明了引理。$\square$


**推论 A.18.** 设 $3\leqslant D\leqslant k-2$ 且 $\iota\in\{1,2\}$，置 $\varkappa:=\varkappa_\iota$，并假设 $U\geqslant D-\frac12$、$U/(D+1)+\vartheta<1$ 以及 $(D+3)\vartheta\leqslant\frac14$。设 $0<\omega\leqslant1$，并假设 $m$ 的每个素因子都落在 $(3k,X^\omega]$ 中。令 $U_1:=U/(D+1)$，设 $E_1$ 与 $E_2$ 如推论 A.10 中那样，并令
$$E_5:=D+1-U+\varkappa\bigl((\iota+1)(2U_1-1)-1\bigr)-\bigl(D+1+2(\iota+1)\varkappa D\bigr)\vartheta,$$
$$E_6:=(2D-1)(1-U_1-\vartheta).$$
则对每个 $\varepsilon>0$ 有
$$\mathcal{S}\ll X^{1+\varepsilon+\omega-\varrho},\qquad\text{其中}\quad\varrho:=\frac1{D(D+1)}\min\{1,E_1,E_2,E_5,E_6\}.$$
隐含常数至多为 $c(k,\varepsilon)^J$。

**证明.** 若最小值不为正，则无需证明；故设 $E_6>0$。由 (A.2) 有 $X^{U_1}\leqslant A\leqslant X^{U_1+\vartheta}$。若 $(D+1)A>X$，则 $X^{1-U_1-\vartheta}<D+1$，故 $X^\varrho\leqslant X^{E_6}<(D+1)^{2D}$，断言平凡。于是设 $(D+1)A\leqslant X$；则 $Y\geqslant\frac{D}{D+1}X/A\geqslant\frac12X^{1-U_1-\vartheta}$，且因 $\vartheta<1$ 有 $m\leqslant X$。如推论 A.10 的证明中那样，引理 A.17 中的前四项为 $\ll X^{-E}$，其中 $E$ 分别等于 $1$、$E_1$、$E_2+1-U_1$ 与 $E_2$；第五项为 $\ll X^{-E_6}$。此外还有 $Y^D\geqslant(\frac{D}{D+1})^D(X/A)^D$ 与 $q_DA^D=A^{D+1}/\mathrm{j}$，其中 $A^{D+1}=q\prod_pp^{j_p}$，于是
$$\frac{q_D}{Y^DX}\leqslant\frac3{\mathrm{j}}X^{U-D-1}\prod_{p\mid m}p^{j_p}.$$
在这个界与 $\mathcal{E}$ 的第一项的乘积中，素数 $p$ 以指数 $j_p+2(\iota+1)\varkappa\min\{j_p,s_p\}$ 出现；若 $p\mid q_D$（即 $s_p>j_p$）则再多 1。由 (A.19) 之后的说明，这在所有情形下都至多为 $D+1+2(\iota+1)\varkappa D$：若 $e_p=0$，则为 $D+1+2(\iota+1)\varkappa$。由于 $L\geqslant\frac14X^{2U_1-1}$，$\mathcal{E}$ 的第一项因此贡献 $\ll X^{-E_5+\omega/2}$。还需证明 $\mathcal{E}$ 的另外两项不超过第一项的常数倍；为此只需
$$m^{3/2}\mathrm{j}^{1-2(\iota+1)\varkappa}\leqslant L^{\frac12-(\iota+1)\varkappa}X^{\varkappa}\qquad\text{与}\qquad X^{1-\varkappa}L^{(\iota+1)\varkappa}\mathrm{j}^{1-2(\iota+1)\varkappa}\leqslant A^2.$$
我们有 $\mathrm{j}\leqslant m^D$、$L\leqslant A^2/X$、$L\geqslant\frac14X^{2U_1-1}$，且由于 $U\geqslant D-\frac12$ 与 $D\geqslant3$ 有 $U_1\geqslant\frac58$。对 $\iota=1$，这两个不等式（在常数因子范围内）由 $(\frac32+\frac13D)\vartheta\leqslant\frac13U_1$ 与 $\frac12+\frac13D\vartheta\leqslant\frac34U_1$ 推出；对 $\iota=2$，则由 $(\frac32+\frac47D)\vartheta\leqslant\frac1{14}(8U_1-3)$ 与 $\frac57+\frac47D\vartheta\leqslant\frac{11}{14}U_1$ 推出。只要 $U_1\geqslant\frac58$ 且 $(D+3)\vartheta\leqslant\frac14$，这四个不等式都成立。$\square$

对 $\vartheta=0$ 与 $D\leqslant U\leqslant D+\frac12$，有 $E_1\geqslant1$ 与 $E_2\geqslant1$，且
$$E_6-E_5=(D-2)(1-U_1)-\eta_{D,\iota}(U),$$
其中
$$\eta_{D,\iota}(U):=\varkappa_\iota\Bigl(\frac{2(\iota+1)U}{D+1}-\iota-2\Bigr),\qquad\text{即}\qquad \eta_{D,1}(U)=\frac{4U-3(D+1)}{6(D+1)},\quad\eta_{D,2}(U)=\frac{3U-2(D+1)}{7(D+1)}. \tag{A.29}$$
在这个范围上 $\eta_{D,\iota}(U)\leqslant\eta_{D,\iota}(D+\frac12)\leqslant\frac{D-2}{2(D+1)}\leqslant(D-2)(1-U_1)$；中间的不等式分别读作 $\iota=1$ 时的 $D-1\leqslant3(D-2)$ 与 $\iota=2$ 时的 $2D-1\leqslant7(D-2)$。于是推论 A.18 的节省为
$$\frac{\min\{1,D+1-U+\eta_{D,\iota}(U)\}}{D(D+1)}.$$
因此节省 $1/(D(D+1))$ 一直保持到 $U-D=\eta_{D,\iota}(U)$ 为止；超过这一点后，推论 A.10 的下降直线向右移动 $\eta_{D,\iota}(U)$。当沿直线所用的估计是一次差分步之后再完全化（$\iota=1$），或两次这样的步骤（$\iota=2$）时，这些就是 [14, (P1)] 中的数。恰当 $U\geqslant\frac9{10}(D+1)$ 时有 $\eta_{D,1}\geqslant\eta_{D,2}$。第三次差分步将以同样的方式导致用 $\frac1{30}\bigl(8U/(D+1)-5\bigr)$ 代替 $\eta_{D,\iota}(U)$；当 $U/(D+1)>\frac{25}{34}$ 时它小于 $\eta_{D,2}(U)$，特别地对 $U\geqslant D$ 如此，故不会有所得。

**带抵消的素数乘子.** 在引理 A.12 中，假设 $4q_D<Y^D$ 把两个中心的首系数条件化为同余式 (A.5)。它把乘子的指数 $\beta$ 限制为 $\beta<(D-U)/D$（推论 A.13），因此对 $U\geqslant D$ 乘子毫无用处。我们现在去掉这个假设，并用引理 A.17 的方法来计数满足 $\alpha_D(n,b)-\alpha_D(n',b')\equiv r/q_D\pmod1$（$r\neq0$）的中心对 $(n,b)$ 与 $(n',b')$。对 $b\neq b'$，频率对于是落在方向为 $(b',b)$ 的直线上，该直线短了因子 $B$，而沿它的相位是对偶相位的两个不同伸缩之差。这样的相位可能在其某些剩余类上使它的 2、3 或 4 次 Taylor 系数之一不是单位，因此引理 A.16 不适用；它被导数检验取代，其中只需 $\iota+2$ 或 $\iota+3$ 次系数在相差 $p$ 的一个公共幂之下是单位（引理 A.21），这些检验依赖于一个 Airy 型的局部引理（引理 A.19）。

对素数 $b\nmid m$ 与整数 $n$，如在引理 A.12 的证明中那样写
$$\alpha_D(n,b):=\frac{b_1b^Dn^u}{q_D},\qquad\alpha_{D-1}(n,b):=\frac{b_2b^{D-1}n^{u+1}}{q_{D-1}};$$
把 (A.20) 中的第一个关系乘以 $b^{D-1}$，如那里一样可得
$$\alpha_{D-1}(x+Av,b)\equiv\alpha_{D-1}(x,b)+Dv\frac{b_1b^{D-1}x^u}{q_D}\pmod1 \tag{A.30}$$
对所有整数 $x,v$ 成立。令 $\mathrm{j}:=A/q_D$ 与 $L:=A^2/(4X)$，如引理 A.17 中那样；并对实数 $\tilde b\geqslant1$ 与 $\iota\in\{1,2\}$，取 $\varkappa:=\varkappa_\iota$，置
$$\mathcal{E}_\iota(\tilde b):=X^{\omega/2}\operatorname{rad}(q_D)\Bigl(X^\varkappa L^{-(\iota+1)\varkappa}\mathrm{j}^{1+2(\iota+1)\varkappa}\tilde b^{-1+(\iota+2)\varkappa}+\mathfrak{s}_\iota(\tilde b)\Bigr)+\frac{\mathrm{j}^2N_\iota(\tilde b)^{1/2}}{(L\tilde b)^{1/2}}+\frac{X\mathrm{j}^2}{A^2},$$
$$\mathfrak{s}_1(\tilde b):=\frac{m^{1/6}\mathrm{j}^{11/9}}{(XL)^{1/9}\tilde b},\qquad\mathfrak{s}_2(\tilde b):=\frac{m^{1/4}\mathrm{j}^{22/21}}{X^{1/21}L^{1/42}\tilde b},\qquad N_1(\tilde b):=m^3,\quad N_2(\tilde b):=(m^7X\tilde b)^{1/3}. \tag{A.31}$$
对素数 $p$、整数 $e\geqslant1$ 与幂级数 $G\in\mathbb{Z}_p[[y]]$ 置
$$S_G(\lambda):=\sum_y e\Bigl(\frac{G(y)-\lambda y}{p^e}\Bigr)\qquad(\lambda\in\mathbb{Z}_p),$$
求和取遍满足 $p\mid y$ 的模 $p^e$ 的剩余 $y$。我们按如下形式使用命题 A.15 证明中断言的前两个结论（这正是其证明所表明的）：若 $\Phi(y_0+y)=\sum_i\alpha_iy^i$ 的系数属于 $\mathbb{Z}_p$，$p$ 为奇素数且 $\alpha_2$ 是单位，并且 $e\geqslant2$，则 $e((\Phi(x)-\ell x)/p^e)$ 在满足 $x\equiv y_0\pmod p$ 的模 $p^e$ 的 $x$ 上的和为零，除非 $\ell\equiv\alpha_1\pmod p$，否则其模为 $p^{e/2}$。

**引理 A.19（局部和）.** 设 $p\geqslant13$ 为素数，$e\geqslant2$ 为整数，并设 $G(y)=\sum_{l\geqslant2}g_ly^l$ 是 $\mathbb{Z}_p[[y]]$ 中的幂级数，其中 $g_2$ 或 $g_3$ 是单位。则存在一个数 $\lambda_*\in p\mathbb{Z}_p$ 以及有限多对 $(\varpi_i,d_i)$（其中 $\varpi_i>0$ 为实数，$d_i$ 为满足 $1\leqslant d_i\leqslant e$ 的整数），使得对所有 $\lambda\in\mathbb{Z}_p$ 有
$$|S_G(\lambda)|\leqslant\sum_i\varpi_i\mathbf{1}_{\lambda\equiv\lambda_*\bmod p^{d_i}},\qquad\sum_i\varpi_ip^{-d_i}\leqslant2p^{e/2-1},\qquad\sum_i\varpi_i\leqslant2p^{(2e+1)/3}.$$
若 $g_2$ 是单位，则可以取 $\lambda_*=0$ 与单对 $(p^{e/2},1)$。

**证明.** 若 $g_2$ 是单位，这就是刚引用的断言（取 $y_0=0$ 与 $\alpha_1=0$）。设 $p\mid g_2$，于是 $g_3$ 是单位。级数 $G''(y)=2g_2+6g_3y+\cdots$ 满足 $G''(0)\equiv0\pmod p$，且以单位 $6g_3$ 为 1 次系数；故它有唯一的零点 $y_*\in p\mathbb{Z}_p$（映射 $y\mapsto-(G''(y)-6g_3y)/(6g_3)$ 是 $p\mathbb{Z}_p$ 上的压缩映射）。在 $y_*$ 附近展开得 $G(y_*+t)=g_0^*+g_1^*t+G^*(t)$，其中 $G^*(t)=\sum_{l\geqslant3}g_l^*t^l$，$g_l^*\in\mathbb{Z}_p$ 且 $g_3^*\equiv g_3\pmod p$；这里 $g_1^*=G'(y_*)\in p\mathbb{Z}_p$。置 $\lambda_*:=g_1^*$。则 $|S_G(\lambda)|=|\mathcal{A}(\lambda-\lambda_*)|$，其中 $\mathcal{A}(\lambda'):=\sum_te((G^*(t)-\lambda't)/p^e)$，求和取遍满足 $p\mid t$ 的模 $p^e$ 的 $t$。令 $i_1:=\lfloor(e+1)/3\rfloor$，于是 $3i_1\geqslant e-1$ 且 $3(i_1-1)\leqslant e-2$。我们按 $i:=v_p(t)$ 对 $i<i_1$ 求和分裂，并把满足 $p^{i_1}\mid t$ 的 $t$ 收进一个和 $\mathcal{R}$。

**$v_p(t)=i$ 的项（$1\leqslant i<i_1$）.** 写 $t=p^i\tau$，其中 $\tau$ 取遍模 $p^{e-i}$ 的单位。则 $G^*(t)=p^{3i}\Gamma(\tau)$，其中 $\Gamma(\tau):=\sum_{l\geqslant3}g_l^*p^{(l-3)i}\tau^l$ 是系数属于 $\mathbb{Z}_p$、在 $\mathbb{Z}_p$ 上收敛的级数。写 $\tau=\tau_0+p^{e-3i}z$（$\tau_0$ 模 $p^{e-3i}$，$z$ 模 $p^{2i}$）。则 $p^{3i}\Gamma(\tau)\equiv p^{3i}\Gamma(\tau_0)\pmod{p^e}$，而 $e(-\lambda'z/p^{2i})$ 对 $z$ 的和，当 $p^{2i}\mid\lambda'$ 时为 $p^{2i}$，否则为 0。故所论诸项贡献 $p^{2i}$ 乘以 $e((\Gamma(\tau_0)-\lambda''\tau_0)/p^{e-3i})$ 在模 $p^{e-3i}$ 的单位 $\tau_0$ 上的和，其中 $\lambda'':=\lambda'p^{-2i}$；且除非 $p^{2i}\mid\lambda'$ 则为零。在圆盘 $c+p\mathbb{Z}_p$（$c$ 为单位）上，$\Gamma$ 的 1 次与 2 次系数模 $p$ 分别同余于 $3g_3^*c^2$ 与 $3g_3^*c$。由 $e-3i\geqslant2$，所引用的断言表明：和中满足 $\tau_0\equiv c\pmod p$ 的部分为零，除非 $3g_3^*c^2\equiv\lambda''\pmod p$（这至多对两个类 $c$ 成立），否则其模为 $p^{(e-3i)/2}$。因此这些项贡献的模至多为 $2p^{(e+i)/2}$，且除非 $p^{2i}\mid\lambda'$ 则贡献为零。

**和 $\mathcal{R}$.** 若 $3i_1\geqslant e$，则对 $p^{i_1}\mid t$ 有 $G^*(t)\equiv0\pmod{p^e}$，而 $\mathcal{R}$ 当 $p^{e-i_1}\mid\lambda'$ 时为 $p^{e-i_1}$，否则为 0。若 $3i_1=e-1$，则 $G^*(p^{i_1}\tau)\equiv p^{e-1}g_3^*\tau^3\pmod{p^e}$，因为 $4i_1\geqslant e$；这里 $\tau$ 模 $p^{2i_1+1}$，写 $\tau=\tau_0+pz$（$z$ 模 $p^{2i_1}$）如前可见 $|\mathcal{R}|\leqslant p^{2i_1+1}$，且除非 $p^{2i_1}\mid\lambda'$ 则 $\mathcal{R}=0$。

于是第一个不等式以诸对 $(2p^{(e+i)/2},2i)$（$1\leqslant i<i_1$）以及额外一对 $(\varpi,d)$ 成立：当 $e\not\equiv1\pmod3$ 时它是 $(p^{e-i_1},e-i_1)$，当 $e\equiv1\pmod3$ 时它是 $(p^{2i_1+1},2i_1)$。第一种情形下 $\varpi p^{-d}=1$ 且 $\varpi\leqslant p^{2e/3}$；第二种情形下有 $e\geqslant4$、$\varpi p^{-d}=p\leqslant p^{e/2-1}$，且 $\varpi=p^{(2e+1)/3}$。其余诸对对第二个和贡献至多 $2p^{e/2-3/2}/(1-p^{-3/2})\leqslant0.57p^{e/2-1}$，而对第三个和（因 $i_1-1\leqslant\frac13(e-2)$）至多 $2p^{(2e-1)/3}/(1-p^{-1/2})\leqslant0.51p^{(2e+1)/3}$。相加即得第二与第三个不等式。所有 $d_i$ 都落在 $[1,e]$ 中。$\square$

**引理 A.20（完全化）.** 设 $r>1$ 是一个素因子都至少为 13 的整数，置 $\epsilon_p:=v_p(r)$ 与 $M:=\operatorname{rad}(r)$，并设 $y_0\in\mathbb{Z}$。对每个素数 $p\mid M$，设
$$\Phi_p(y_0+y)=\beta_{p,0}+\beta_{p,1}y+p^{c_p}G_p(y),$$
其中 $\beta_{p,0},\beta_{p,1}\in\mathbb{Z}_p$，$c_p\geqslant0$ 为整数，$G_p(y)=\sum_{l\geqslant2}g_{p,l}y^l\in\mathbb{Z}_p[[y]]$。设 $A$ 是满足 $c_p\leqslant\epsilon_p-2$ 的素数之集，并假设对 $p\in A$，$g_{p,2}$ 与 $g_{p,3}$ 之一是单位；对 $p\in A$ 置 $e_p:=\epsilon_p-c_p$，并设 $A'$ 是 $A$ 中使 $g_{p,2}$ 不是单位的那些 $p$ 的集合。设 $N\geqslant1$，并设 $\mathcal{J}$ 是由至多 $N$ 个连续整数构成的集合。则
$$\sum_{\substack{n\in\mathcal{J}\\ n\equiv y_0\bmod M}}\prod_{p\mid M}e\Bigl(\frac{\Phi_p(n)}{p^{\epsilon_p}}\Bigr)\leqslant2N\prod_{p\in A\setminus A'}p^{-e_p/2}\prod_{p\in A'}2p^{-(e_p-1)/3}+(2+\log r)\prod_{p\in A}2p^{e_p/2-1}.$$


**证明（引理 A.20）.** 令 $\psi(n)$ 在 $n\equiv y_0\pmod M$ 时取被加项、否则为 0；它的周期为 $r$。如命题 A.15 的 (O1) 中那样，系数 $\widehat{\psi}(\ell):=r^{-1}\sum_{n\bmod r}\psi(n)e(-\ell n/r)$ 等于 $r^{-1}\prod_pS_p(\bar u_p\ell)$，其中 $\bar u_p$ 是 $r/p^{\epsilon_p}$ 模 $p^{\epsilon_p}$ 的逆元，而 $S_p(\ell)$ 是 $e((\Phi_p(x)-\ell x)/p^{\epsilon_p})$ 在满足 $x\equiv y_0\pmod p$ 的模 $p^{\epsilon_p}$ 的 $x$ 上的和；引理中的和等于 $\sum_\ell\widehat{\psi}(\ell)G(\ell/r)$，其中 $\ell$ 取遍 $(-\frac r2,\frac r2]$ 中的整数，且 $|G(\zeta)|\leqslant\min\{N+1,1/(2|\zeta|)\}$。

固定 $p$，并分别以 $\epsilon,c,G,\beta_1$ 表示 $\epsilon_p,c_p,G_p,\beta_{p,1}$。令 $x=y_0+y$，则 $|S_p(\ell)|$ 是 $e(((\beta_1-\ell)y+p^cG(y))/p^\epsilon)$ 在满足 $p\mid y$ 的模 $p^\epsilon$ 的 $y$ 上的和的模。若 $p\notin A$，则 $p^cG(y)\in p^{c+2}\mathbb{Z}_p\subseteq p^{\epsilon+1}\mathbb{Z}_p$，故当 $\ell\equiv\beta_1\pmod{p^{\epsilon-1}}$ 时 $|S_p(\ell)|=p^{\epsilon-1}$，否则 $S_p(\ell)=0$。设 $p\in A$，并写 $y=y_1+p^{\epsilon-c}z$（$y_1$ 模 $p^{\epsilon-c}$，$z$ 模 $p^c$）。则 $p^cG(y)\equiv p^cG(y_1)\pmod{p^\epsilon}$，对 $z$ 的求和当 $\ell\equiv\beta_1\pmod{p^c}$ 时为 $p^c$，否则为 0；而对 $\ell=\beta_1+p^c\lambda$ 得到 $|S_p(\ell)|=p^c|S_G(\lambda)|$，其中 $S_G$ 的定义中 $e=\epsilon-c\geqslant2$。由引理 A.19，存在诸对 $(\varpi_{p,i},d_{p,i})$ 与一个类 $\kappa_p$，使得
$$p^{-\epsilon}|S_p(\bar u_p\ell)|\leqslant p^{-e_p}\sum_i\varpi_{p,i}\mathbf{1}_{\ell\equiv\kappa_p\bmod p^{c_p+d_{p,i}}},$$
并且若 $p\notin A'$ 则取单对 $(p^{e_p/2},1)$。相乘可知 $|\widehat{\psi}(\ell)|$ 至多为诸元组 $i=(i_p)_{p\in A}$ 上 $w_i\mathbf{1}_{\ell\equiv\kappa_i\bmod Q_i}$ 的和，其中
$$w_i:=\prod_{p\notin A}p^{-1}\prod_{p\in A}p^{-e_p}\varpi_{p,i_p},\qquad Q_i:=\prod_{p\notin A}p^{\epsilon_p-1}\prod_{p\in A}p^{c_p+d_{p,i_p}},$$
且 $Q_i$ 整除 $r$。一个模 $Q$ 的剩余类中至多有一个整数 $\ell$ 满足 $|\ell|<\frac12Q$；而对 $t\geqslant1$，至多有两个满足 $(t-\frac12)Q\leqslant|\ell|<(t+\frac12)Q$；因此对 $Q\mid r$ 有
$$\sum_{\substack{|\ell|\leqslant r/2\\ \ell\equiv\kappa\bmod Q}}\min\Bigl\{N+1,\frac r{2|\ell|}\Bigr\}\leqslant N+1+\frac{2r}{Q}\sum_{1\leqslant t\leqslant\frac r{2Q}+\frac12}\frac1{2t-1}\leqslant2N+(2+\log r).$$
由于 $r/Q_i=\prod_{p\notin A}p\prod_{p\in A}p^{e_p-d_{p,i_p}}$，引理中的和至多为
$$2N\prod_{p\in A}p^{-e_p}\sum_i\varpi_{p,i}+(2+\log r)\prod_{p\in A}\sum_i\varpi_{p,i}p^{-d_{p,i}},$$
而引理 A.19 的界给出断言。$\square$

**引理 A.21（幂级数的导数检验）.** 设 $0<\omega\leqslant1$，假设 $m\leqslant X$ 且 $m$ 的每个素因子都落在 $[13,X^\omega]$ 中。设 $\iota\in\{1,2\}$ 与 $l_0:=\iota+2$。设 $r>1$ 是一个自然数，其所有素因子都整除 $m$，且对 $p\mid r$ 有 $\epsilon_p:=v_p(r)\geqslant2$，并置 $M:=\operatorname{rad}(r)$。设 $y_0\in\mathbb{Z}$，并对每个素数 $p\mid M$ 设 $\Psi_p(y_0+y)=\sum_{l\geqslant0}\alpha_{p,l}y^l$ 是系数属于 $\mathbb{Z}_p$ 的幂级数，且 $a_p\geqslant0$ 为整数，使得
(i) 对一切 $l\geqslant l_0$ 有 $p^{a_p}\mid\alpha_{p,l}$；
(ii) 若 $a_p\leqslant\epsilon_p-2$，则 $\alpha_{p,l_0}p^{-a_p}$ 或 $\alpha_{p,l_0+1}p^{-a_p}$ 是单位。
设 $r_*$ 是诸数 $p^{\epsilon_p-a_p}$ 在满足 $a_p\leqslant\epsilon_p-2$ 的素数上的乘积。设 $N\geqslant1$，$\mathcal{J}$ 是由至多 $N$ 个连续整数构成的集合，并令
$$T:=\sum_{\substack{n\in\mathcal{J}\\ n\equiv y_0\bmod M}}\prod_{p\mid M}e\Bigl(\frac{\Psi_p(n)}{p^{\epsilon_p}}\Bigr).$$
(a) 设 $\iota=1$。对每个满足 $M\mid B_0$ 与 $B_0\leqslant N$ 的自然数 $B_0$，有
$$|T|^2\leqslant\frac{12NB_0}{M^2}+4^J\Bigl(12N^2M^{1/3}R^{-1/3}+6N(2+\log r)R^{1/2}\Bigr),\qquad R:=\frac{r_*}{(r_*,B_0)}.$$
(b) 设 $\iota=1$，并假设对所有 $p\mid M$ 有 $a_p\leqslant\epsilon_p-2$ 且 $m^3\leqslant N\leqslant r_*$。则
$$|T|^2\leqslant4^J12\log(3r)X^\omega\bigl(Nr_*^{1/3}+N^2m^{1/3}r_*^{-2/9}\bigr).$$
(c) 设 $\iota=2$，并假设对所有 $p\mid M$ 有 $a_p\leqslant\epsilon_p-2$，$m^7\leqslant N\leqslant r_*$ 且 $m^7r_*\leqslant N^4$。则
$$|T|^2\leqslant4^J42\log(3r)X^\omega\bigl(N^{10/7}r_*^{1/7}+N^{43/21}m^{1/2}r_*^{-2/21}\bigr).$$

当所有满足 $2\leqslant l\leqslant\iota+2$ 的系数 $\alpha_{p,l}$ 都是单位时，(i) 与 (ii) 在 $a_p=0$ 时成立，而 (b) 与 (c) 中的第一项在相差因子 $4^J$ 之下就是引理 A.16 的界的平方；第二项来自差分和的驻定点，引理 A.16 通过其关于低次系数的假设排除了这些点。

**证明.** 由命题 A.15 中 (O2) 的证明（在尚未对 $c$ 使用 Cauchy 不等式之前）应用于单个和 $T$：若 $M\mid B_0\leqslant N$ 且 $H:=\lfloor N/B_0\rfloor$，则
$$|T|^2\leqslant\frac{3N}{MH}\Bigl(\frac{2N}{M}+\sum_{0<|h|<H}|T_h|\Bigr)\leqslant\frac{12NB_0}{M^2}+\frac{3N}{H}\sum_{0<|h|<H}|T_h|, \tag{A.32}$$
其中 $T_h$ 是 $\prod_pe((\Psi_p(n+hB_0)-\Psi_p(n))/p^{\epsilon_p})$ 在满足 $n\equiv y_0\pmod M$ 且 $n,n+hB_0\in\mathcal{J}$ 的整数 $n$ 上的和。固定 $h$ 与 $p$，并置 $j:=v_p(hB_0)\geqslant1$、$a:=a_p$。则
$$\Psi_p(y_0+y+hB_0)-\Psi_p(y_0+y)=\sum_{i\geqslant0}\gamma_iy^i,\qquad\gamma_i=\sum_{l>i}\binom li\alpha_{p,l}(hB_0)^{l-i}.$$
由 (i)，对 $i\geqslant l_0-1$，$\gamma_i$ 的每一项都被 $p^{a+j}$ 整除，而除第一项外都被 $p^{a+2j}$ 整除；故对这些 $i$ 有 $p^{a+j}\mid\gamma_i$，且 $\gamma_ip^{-a-j}\equiv(i+1)\alpha_{p,i+1}p^{-a}(hB_0p^{-j})\pmod p$。这里对 $i\leqslant l_0$ 有 $i+1\leqslant5<p$。因此，若 (ii) 适用于 $p$：
$$\gamma_{l_0-1}p^{-a-j}\ \text{或}\ \gamma_{l_0}p^{-a-j}\ \text{是单位，且对一切}\ i\geqslant l_0-1\ \text{有}\ p^{a+j}\mid\gamma_i. \tag{A.33}$$
确实，若 $\alpha_{p,l_0}p^{-a}$ 不是单位，则 $\gamma_{l_0-1}p^{-a-j}\equiv0$，而
$$\gamma_{l_0}p^{-a-j}\equiv(l_0+1)\alpha_{p,l_0+1}p^{-a}(hB_0p^{-j})$$
是单位。

(a) 设 $\iota=1$。由 (A.33)，$T_h$ 在 $p$ 处的级数具有引理 A.20 的形式，其中 $c_p:=a_p+j_p$、$j_p:=v_p(hB_0)$：对适用 (ii) 的素数，$g_{p,2},g_{p,3}$ 之一是单位；对其他素数，$c_p\geqslant\epsilon_p$。于是引理 A.20 适用，其中 $A$ 是满足 $a_p+j_p\leqslant\epsilon_p-2$ 的素数之集。置 $\beta_p:=v_p(B_0)\geqslant1$ 与 $E_p:=\epsilon_p-a_p-\beta_p$，于是 $R=\prod_{E_p\geqslant1}p^{E_p}$，而对 $p\in A$ 有 $e_p=E_p-v_p(h)$。在引理 A.20 的第一项中，$p\in A$ 的因子至多为 $2p^{-(e_p-1)/3}=2p^{1/3}p^{-(E_p-v_p(h))/3}$；而若 $p\notin A$ 且 $E_p\geqslant1$，则 $v_p(h)\geqslant E_p-1$，故 $1\leqslant2p^{1/3}p^{-(E_p-\min\{v_p(h),E_p\})/3}$。在第二项中，$p\in A$ 的因子至多为 $2p^{E_p/2}$。因此
$$|T_h|\leqslant2N\,2^JM^{1/3}R^{-1/3}(h,R)^{1/3}+(2+\log r)2^JR^{1/2}.$$
$(h,R)^{1/3}$ 在 $0<|h|<H$ 上的和至多为 $2H\,d(R)^{2/3}\leqslant2H\,2^J$，而 (a) 由 (A.32) 得到。

(b) 若 $r_*^{1/3}X^\omega>N$，则该界超过 $N^2$。否则 $\operatorname{rad}(r_*)=M\leqslant m\leqslant N^{1/3}\leqslant r_*^{1/3}$；把 $M$ 乘以 $r_*$ 的素因子直到乘积不小于 $r_*^{1/3}$，得到 $B_0$，满足 $M\mid B_0\mid r_*$ 且 $r_*^{1/3}\leqslant B_0<r_*^{1/3}X^\omega\leqslant N$。于是 $r_*^{2/3}X^{-\omega}<R=r_*/B_0\leqslant r_*^{2/3}$，而 (a) 给出界
$$4^JX^\omega(24+6\log r)Nr_*^{1/3}+12N^2m^{1/3}r_*^{-2/9};$$
这里 $24+6\log r\leqslant12\log(3r)$。

(c) 置 $B_*:=N^{3/7}r_*^{1/7}$。若 $B_*X^\omega>N$，则该界超过 $N^2$；故设 $B_*X^\omega\leqslant N$。假设给出
$$M\leqslant m\leqslant N^{1/7}\leqslant B_*\leqslant r_*^{4/7},\qquad mB_*\leqslant N,\qquad MN\leqslant B_*^2,\qquad(r_*/B_*)^{1/3}=B_*^2/N; \tag{A.34}$$
第二个是 $m^7r_*\leqslant N^4$，第三个由 $M^7N\leqslant N^2\leqslant r_*^2$ 推出。如在 (b) 中那样，存在 $B_0$ 满足 $M\mid B_0\mid r_*$ 且 $B_*\leqslant B_0<B_*X^\omega\leqslant N$；置 $r_0:=r_*/B_0$，则 $r_0\leqslant B_*^2/N$ 且 $r_0>r_*/(B_*X^\omega)$，并置 $E_p:=v_p(r_0)$。我们使用 (A.32)。由取 $l_0=4$ 的 (A.33)，和 $T_h$ 对 $\iota=1$ 满足 (i) 与 (ii)，其中以 $a_p+j_p$ 代替 $a_p$，而相应的数 $r_*$ 为
$$r_h:=\prod_{p:\,E_p-v_p(h)\geqslant2}p^{E_p-v_p(h)},$$
它是 $r_0$ 的除子。我们对 $T_h$ 应用 (a)，取数 $B'=MB''$，其中 $B''$ 整除 $r_h/\operatorname{rad}(r_h)$，选取如下：若 $r_h=1$ 则 $B''=1$；否则从 $B''=1$ 出发，只要 $\operatorname{rad}(r_h)B''<r_h^{2/3}/r_0^{2/3}$ 就乘以素因子。于是 $R'=r_h/(r_h,B')=r_h/(\operatorname{rad}(r_h)B'')\leqslant r_0$；此外 $B''\leqslant\max\{1,X^\omega r_0^{1/3}\}\leqslant\max\{1,X^\omega B_*^2/N\}$，并且或者 $B''=1$ 且 $R'\geqslant r_h/M$，或者 $R'>r_0^{2/3}X^{-\omega}$。由 (A.34) 有
$$B'\leqslant\max\{m,(mB_*)(X^\omega B_*)/N\}\leqslant N,\qquad12NB'/M^2\leqslant12NB''\leqslant12B_*^2X^\omega,$$
且 $R'^{1/3}\leqslant r_0^{1/3}\leqslant B_*^2/N$。故 (a) 给出
$$|T_h|^2\leqslant12X^\omega+4^J6(2+\log r)B_*^2+4^J12N^2M^{1/3}r_0^{-2/9}X^{\omega/3}+M^{1/3}r_h^{-1/3}.$$
其次，$r_0/r_h=\prod_pp^{c_p(h)}$，其中当 $v_p(h)\leqslant E_p-2$ 时 $c_p(h)=v_p(h)$，否则 $c_p(h)=E_p$。满足 $E_p\leqslant1$ 的素数对这个乘积贡献至多 $M$。对其余素数，条件 $c_p(h)=d\geqslant1$ 蕴含 $p^{\max\{d-1,1\}}\mid h$；故诸数 $p^{c_p(h)/6}$（在 $E_p\geqslant2$ 的素数上）之积对 $0<|h|<H$ 的和至多为
$$2H\prod_p\Bigl(1+\sum_{d\geqslant1}p^{d/6-\max\{d-1,1\}}\Bigr)\leqslant2H\,2^J,\qquad\text{从而}\quad\sum_{0<|h|<H}r_h^{-1/6}\leqslant2H\,2^JM^{1/6}r_0^{-1/6}.$$
取平方根并求和（因 $12X^\omega+12+6\log r\leqslant12X^\omega\log(3r)$ 且 $r_0^{-1/6}\leqslant r_0^{-1/9}$）得到
$$\frac{3N}{H}\sum_{0<|h|<H}|T_h|\leqslant4^J\Bigl(21NB_*X^{\omega/2}\log^{1/2}(3r)+42N^2m^{1/2}r_0^{-1/9}X^{\omega/6}\Bigr).$$
最后 $r_0^{-1/9}<(B_*X^\omega/r_*)^{1/9}=N^{1/21}r_*^{-2/21}X^{\omega/9}$ 且 $NB_*=N^{10/7}r_*^{1/7}$，而 (c) 由 (A.32) 得到。$\square$


**引理 A.22（两个乘子的抵消）.** 设 $3\leqslant D\leqslant k-2$ 且 $B\geqslant2$，置 $Y:=\lfloor X/(2AB)\rfloor$，并假设 $(2D+2)AB\leqslant X$、$m^{14}\leqslant X$，且 $m$ 的每个素因子都落在 $(3k,X^\omega]$ 中，其中 $0<\omega\leqslant1$。设 $b,b'$ 是 $[B,2B)$ 中不整除 $m$ 的素数，并置当 $b\neq b'$ 时 $\tilde b:=B$，当 $b=b'$ 时 $\tilde b:=1$。设 $\mathcal{V}$ 是两两等价、满足 $(n,m)=1$ 与 $|n|\leqslant X$ 的整数的集合，置 $H:=2q_DY^{-D}$，并对整数 $r\neq0$ 令 $\mathcal{N}(r)$ 是满足
$$b_1(b^Dn^u-b'^Dn'^u)\equiv r\ \ (\bmod q_D)\qquad\text{与}\qquad\|\alpha_{D-1}(n,b)-\alpha_{D-1}(n',b')\|\leqslant2Y^{1-D}$$
的对 $(n,n')\in\mathcal{V}^2$ 的个数。设 $\iota\in\{1,2\}$。则对每个 $\varepsilon>0$，以 (A.31) 中的 $\mathcal{E}_\iota$，有
$$\sum_{0<|r|\leqslant H}\mathcal{N}(r)\leqslant c_1^JX^\varepsilon\Bigl(\frac{X^2}{Y^{2D-1}}+\frac{q_DX}{Y^D}\mathcal{E}_\iota(\tilde b)\Bigr).$$

**证明.** 我们指出引理 A.17 的证明中需要作何改动。这里 $Y\geqslant D+1\geqslant4$，且 $Y\geqslant DX/(2(D+1)AB)$ 与 $H<A\leqslant X/8$。

**权重与 $g=0$ 的项.** 取与那里相同的 $w$、$Z$ 与 $\mathbf{1}_{\mathcal{X}}$，其中 $Z=\lfloor Y^{D-1}/4\rfloor$；有
$$\mathcal{N}(r)\leqslant\frac{\pi^2X}{4Z}\sum_{|g|<Z}|K_r(g)|,$$
其中现在
$$K_r(g):=\sum_{\substack{n,n'\in\mathbb{Z}\\ b_1(b^Dn^u-b'^Dn'^u)\equiv r\bmod q_D}}w(n)w(n')\mathbf{1}_{\mathcal{X}}(n)\mathbf{1}_{\mathcal{X}}(n')e\bigl(g(\alpha_{D-1}(n,b)-\alpha_{D-1}(n',b'))\bigr).$$
对给定的 $n$ 与 $r$，所出现的满足 $\mathbf{1}_{\mathcal{X}}(n')=1$ 的整数 $n'$ 落在模 $q_D$ 的一个剩余类中，因为对 $p\mid m$ 有 $p\nmid b'$；故 $K_r(0)\leqslant\pi^4X(X/q_D+1)$，而 $g=0$ 的诸项如前对 $r$ 的和贡献至多 $c_2X^2Y^{1-2D}$。

**完全化.** 设 $g\neq0$ 且 $r\neq0$。对素数 $b\nmid m$ 与模 $q_D$ 的 $c$，令
$$\psi_c^{b}(n):=\mathbf{1}_{\mathcal{X}}(n)\mathbf{1}_{b_1b^Dn^u\equiv c\bmod q_D}e\bigl(g\alpha_{D-1}(n,b)\bigr),\qquad \widehat{\psi}_c^{b}(\ell):=\frac1{A^2}\sum_{n\bmod A^2}\psi_c^{b}(n)e\Bigl(-\frac{\ell n}{A^2}\Bigr);$$
函数 $\psi_c^{b}$ 的周期为 $A^2$。写 $n=x+Av$ 并利用 (A.30)，我们发现对 $v$ 的求和为零，除非 $jgDb_1b^{D-1}x^u\equiv\ell\pmod A$；乘以 $b$，并因 $jq_D=A$，这就是条件 $jgDc\equiv b\ell\pmod A$。于是
$$\widehat{\psi}_c^{b}(\ell)=\frac1A\mathbf{1}_{jgDc\equiv b\ell\bmod A}\Lambda_{b}(c,\ell),\qquad \Lambda_{b}(c,\ell):=\sum_{\substack{x\bmod A\\ b_1b^Dx^u\equiv c\bmod q_D}}\mathbf{1}_{\mathcal{X}}(x)e\Bigl(g\alpha_{D-1}(x,b)-\frac{\ell x}{A^2}\Bigr).$$
由于 $K_r(g)$ 是诸数
$$\Bigl(\sum_nw(n)\psi_c^{b}(n)\Bigr)\overline{\Bigl(\sum_nw(n)\psi_{c-r}^{b'}(n)\Bigr)}$$
对 $c$ 的和，一对频率 $(\ell,\ell_2)$ 有贡献，仅当 $b\ell-b'\ell_2\equiv\ell_0\pmod A$，其中 $\ell_0:=\mathrm{j}Dgr$。只出现满足 $|\ell|<L$ 与 $|\ell_2|<L$ 的频率，故
$$|b\ell-b'\ell_2|<4BL=A^2B/X,\qquad|\ell_0|<\mathrm{j}DZH\leqslant DA/(2Y)\leqslant(D+1)A^2B/X.$$
由于 $(D+2)AB<X$，该同余式是一个等式，并且
$$K_r(g)=\frac{\pi^4X^2}{A^2}\sum_{\substack{|\ell|,|\ell_2|<L\\ b\ell-b'\ell_2=\ell_0}}W(\ell,\ell_2)\Omega(\ell,\ell_2),\qquad W(\ell,\ell_2):=\Bigl(1-\frac{|\ell|}{L}\Bigr)\Bigl(1-\frac{|\ell_2|}{L}\Bigr), \tag{A.35}$$

其中 $\Omega(\ell,\ell_2)$ 是 $\Lambda_b(c,\ell)\Lambda_{b'}(c-r,\ell_2)$ 对满足 $jg_Dc\equiv b\ell\pmod A$ 的 $c\bmod q_D$ 之和。方程 $b\ell-b'\ell_2=\ell_0$ 的解为 $(\ell,\ell_2)=(\ell_*,\ell_{*2})+t(\tilde b',\tilde b'')$，$t\in\mathbb Z$，其中当 $b\ne b'$ 时 $(\tilde b',\tilde b'')=(b',b)$，当 $b=b'$ 时 $(\tilde b',\tilde b'')=(1,1)$（若 $b=b'\nmid\ell_0$ 则无解）。于是在 (A.35) 中参数 $t$ 取遍由少于 $2L/\tilde b+1$ 个连续整数组成的集合 $T$，而作为 $t$ 的函数，权 $W$ 取值于 $[0,1]$ 且全变差至多为 4。

**局部因子。** 置 $\beta:=gb^2A^2/q^{D-1}$，$\tau_p:=v_p(g)$，$\rho_p:=v_p(r)$，$\gamma_p:=\tau_p+j_p$，并按引理 A.17 证明中的方式取 $\bar a_p$；于是 $v_p(\beta)=\gamma_p$ 且 $(u+1)\beta=jg_Db_1$。则 $\Omega=\prod_{p\mid m}\Omega_p$，其中
$$\Omega_p(\ell,\ell_2):=\sum_{(x,x')}e\Big(\frac{\bar a_p\beta b^{D-1}x^{u+1}-\ell x-\beta b'^{D-1}x'^{u+1}+\ell_2x'}{p^{2s}}\Big),$$
求和取遍模 $p^s$ 的、落在 $\mathcal X_p$ 的类中的剩余对 $(x,x')$，且满足
$$(u+1)\beta b^{D-1}x^u\equiv\ell,\qquad (u+1)\beta b'^{D-1}x'^u\equiv\ell_2\pmod{p^s},$$
$$b_1\big(b^Dx^u-b'^Dx'^u\big)\equiv r\pmod{p^{v_p(q_D)}};$$
第二个同余式由另外两个以及 $b\ell-b'\ell_2=\ell_0$ 推出。如前，我们有
$$|\Omega_p|\leqslant p^{\min\{\gamma_p,s\}+\min\{j,s\}},\qquad \Omega_p(\ell,\ell_2)=0\ \text{除非}\ p^{\min\{\gamma_p,s\}}\mid\ell\ \text{且}\ p^{\min\{\gamma_p,s\}}\mid\ell_2. \tag{A.36}$$
设 $p$ 是核心素数，即满足 $s>\gamma_p$ 与 $s>\rho_p+j$ 的素数，并照那里的做法写 $\gamma,\rho,f=s-j$ 与 $\epsilon=2s-\gamma$。用特征检测第三个同余式，并照那里的做法对两个乘子分别论证，我们得到：若 $\Omega_p(\ell,\ell_2)\ne0$，则 $\ell=p^\gamma\ell'$ 且 $\ell_2=p^\gamma\ell_2'$，存在唯一的 $y_0,y_0'\in\mathcal X_p$ 使 $(u+1)\beta'b^{D-1}y_0^u\equiv\ell'$ 与 $(u+1)\beta'b'^{D-1}y_0'^u\equiv\ell_2'\pmod p$，其中 $\beta'=\beta p^{-\gamma}$，并且
$$\Omega_p(\ell,\ell_2)=p^\gamma gg'p^{-f}\sum_{\xi\bmod p}e\Big(-\frac{\xi r}{p^f}\Big)e\Big(\frac{\Phi^{b,*}_{\xi,y_0}(\bar a_p\ell')-\Phi^{b',*}_{\xi,y_0'}(\bar a_p\ell_2')}{p^{\epsilon}}\Big), \tag{A.37}$$
其中 $|g|=|g'|=1$，这两个数不依赖于 $\xi$，且只通过 $y_0$ 与 $y_0'$ 依赖于 $\ell'$ 与 $\ell_2'$；而 $\Phi^{b,*}_{\xi,y}$ 是命题 A.15 的断言中函数 $\Phi^*$ 对多项式
$$\Phi_\xi^b(x):=\bar a_p\beta'b^{D-1}x^{u+1}+\xi b_1b^Dp^{s-\tau_p}x^u$$
在圆盘 $y+p\mathbb Z_p$ 上的取值。特别地 $|\Omega_p|\leqslant p^\gamma$。

**两个对偶相位。** 设 $\Phi_\xi:=\Phi_\xi^1$ 为引理 A.17 证明中的多项式。则 $\Phi_\xi^b(x)=b^k\Phi_\xi(x/b)$，因为 $k-u-1=D-1$。若 $x$ 是 $(\Phi_\xi^b)'-z$ 在 $y+p\mathbb Z_p$ 中的零点，则 $\hat x:=x/b$ 是 $\Phi_\xi'-b^{1-k}z$ 在圆盘 $\hat y:=y/b$ 中的零点，因此
$$\Phi^{b,*}_{\xi,y}(z)=b^k\big(\Phi_\xi(\hat x)-zb\hat x\big)=b^k\Phi^*_{\xi,\hat y}(b^{1-k}z).$$
对单位 $\hat y$ 置 $F_{\hat y}(\zeta):=\Phi^*_{\xi,\hat y}(\bar a_p\zeta)$。如引理 A.17 的证明中那样（那里断言现在取 $N=6$ 使用），可以看出 $F_{\hat y}$ 在满足 $\zeta\equiv(u+1)\beta'\hat y^u\pmod p$ 的数 $\zeta$ 所成的圆盘上是系数属于 $\mathbb Z_p$ 的幂级数，且它在圆盘上任一点 $\zeta$ 处的 $l$ 次 Taylor 系数 $f_{l\hat y}(\zeta)$ 满足
$$f_{l\hat y}(\zeta)\equiv\upsilon_l\hat y^{-e_l}\pmod p\quad(2\leqslant l\leqslant 6),\qquad e_l:=lu-u-1, \tag{A.38}$$
其中数 $\upsilon_l=-u\bar a_p\beta'\big((u+1)\beta'\big)^{-l}\binom{(u+1)/u}{l}\in\mathbb Z_p$ 取自 (A.25)；当 $l\leqslant5$ 时它们是单位，且 $(l+1)(u+1)\beta'\upsilon_{l+1}=(\kappa_u-l)\upsilon_l$，其中 $\kappa_u:=(u+1)/u$。置 $\hat y:=y_0/b$ 与 $\hat y':=y_0'/b'$，并设
$$z_1:=b^{1-k}\ell',\qquad z_2:=b'^{1-k}\ell_2',\qquad \theta:=(b'/b)^k,\qquad \mu:=b^{-k}\ell_0p^{-\gamma},$$
于是 $z_1=\theta z_2+\mu$ 且 $v_p(\mu)=\rho$，而 $z_2\equiv(u+1)\beta'\hat y'^u$ 是单位。(A.37) 中的相位为
$$b^k\big(F_{\hat y}(\theta z_2+\mu)-\theta F_{\hat y'}(z_2)\big). \tag{A.39}$$

**沿直线的 Taylor 系数。** 若把 $z_2$ 换成 $z_2+\sigma w$（$\sigma$ 为单位），则 (A.39) 中 $w^l$ 的系数为 $b^k\sigma^l\theta\Gamma_l$，其中
$$\Gamma_l:=\theta^{l-1}f_{l\hat y}(z_1)-f_{l\hat y'}(z_2).$$
我们断言：存在整数 $a$（$0\leqslant a\leqslant\rho$），它只依赖于 $p,b,b',r,g$ 以及 $z_2\bmod p$，使得对所有 $l\geqslant1$ 都有 $p^a\mid\Gamma_l$，并且对每个 $l\in\{2,3,4\}$，$\Gamma_lp^{-a}$ 与 $\Gamma_{l+1}p^{-a}$ 中总有一个是单位。

**情形 A：$\hat y\not\equiv\hat y'\pmod p$。** 取 $a:=0$。由 (A.38)，当 $2\leqslant l\leqslant5$ 时 $\Gamma_l\equiv\upsilon_l(\theta^{l-1}\hat y^{-e_l}-\hat y'^{-e_l})$。若对某个 $l\in\{2,3,4\}$ 有 $\Gamma_l\equiv\Gamma_{l+1}\equiv0$，则由 $e_{l+1}=e_l+u$，作除法给出 $\theta\equiv(\hat y/\hat y')^u$，于是第一个同余式说明 $(\hat y/\hat y')^{u(l-1)-e_l}=\hat y/\hat y'\equiv1$，矛盾。

**情形 B：$\hat y\equiv\hat y'\pmod p$。** 此时 $F_{\hat y}=F_{\hat y'}=:F$，其 Taylor 系数为 $f_l$，而 $\Delta:=z_1-z_2=(\theta-1)z_2+\mu$ 被 $p$ 整除。由 $f_l$ 的 Taylor 展开，我们得到
$$\Gamma_l=(\theta^{l-1}-1)f_l(z_2)+\theta^{l-1}(l+1)f_{l+1}(z_2)\Delta+\Delta^2R_l,\qquad R_l\in\mathbb Z_p. \tag{A.40}$$

设 $a_1:=v_p(\theta-1)\in[0,\infty]$。由 (A.40)，数 $p^{\min\{a_1,v_p(\Delta)\}}$ 整除每个 $\Gamma_l$。

(B0) $a_1=0$。取 $a:=0$。则 $\Gamma_l\equiv(\theta^{l-1}-1)f_l(z_2)\pmod p$，而当 $l\leqslant5$ 时 $f_l(z_2)$ 是单位；若 $\Gamma_l\equiv\Gamma_{l+1}\equiv0$，则 $\theta^{l-1}\equiv\theta^l\equiv1$，从而 $\theta\equiv1$，矛盾。

(B1) $1\leqslant a_1<\rho$。取 $a:=a_1$，并写 $\theta=1+p^a\tilde\theta$。则 $\Delta\equiv p^a\tilde\theta z_2$，且 $\theta^{l-1}-1\equiv(l-1)p^a\tilde\theta\pmod{p^{a+1}}$，于是由 (A.38) 以及 $\upsilon_l$ 与 $\upsilon_{l+1}$ 之间的关系，
$$\Gamma_lp^{-a}\equiv\tilde\theta\big((l-1)f_l(z_2)+(l+1)z_2f_{l+1}(z_2)\big)\equiv\tilde\theta\upsilon_l\hat y^{-e_l}\big((l-1)+(\kappa_u-l)\big)=\tilde\theta\upsilon_l\hat y^{-e_l}/u,$$
当 $l\leqslant5$ 时这是单位。

(B2) $\rho<a_1$（此时 $\rho\geqslant1$）。取 $a:=\rho$。则 $\Delta\equiv\mu\pmod{p^{\rho+1}}$，且 $\Gamma_lp^{-\rho}$ 同余于 $(l+1)f_{l+1}(z_2)\mu p^{-\rho}$，当 $l\leqslant4$ 时这是单位。

(B3) $a_1=\rho=:a\geqslant1$。取 $\tilde\mu:=\mu p^{-a}$，同样得到，对 $2\leqslant l\leqslant5$，
$$\Gamma_lp^{-a}\equiv\tilde\theta(l-1)f_l(z_2)+(l+1)f_{l+1}(z_2)(\tilde\theta z_2+\tilde\mu)\equiv\upsilon_l\hat y^{-e_l}\Big(\frac{\tilde\theta}{u}+(\kappa_u-l)\frac{\tilde\mu}{z_2}\Big).$$
对相邻的 $l$，括号相差单位 $\tilde\mu/z_2$，故它们不能同时模 $p$ 消失。

这就证明了该断言。（当 $b=b'$ 时，$\theta=1$，只出现 A 与 B2 两种情形；且由划分的选取，所有 $l\leqslant4$ 的 $\Gamma_lp^{-a}$ 都是单位；这正是引理 A.17 的情形。）

**沿直线的和。** 按引理 A.17 的证明定义 $A_n$、$d_c$、$M_c$、$d_n$、$j_n$ 以及 $R_0=A_n^2d_c$，并把 $T$ 按模 $R_0$ 的剩余类划分。由于 $\tilde b'$ 与 $\tilde b''$ 都与 $m$ 互素，界 (A.36) 与上述结果说明：$\Omega$ 在至多 $A_n^2/d_n$ 个类之外全为零；并且在某个类 $t=t_1+R_0n$ 上，非核心素数处的因子 $\Omega_p$ 之积不依赖于 $n$，且其模至多为 $d_nj_n$。对一个核心素数 $p$，有 $z_2=\zeta_0+\sigma n$，其中 $\sigma:=b'^{1-k}\tilde b''R_0p^{-\gamma_p}$ 是单位。再按 $n$ 模 $M_c$ 的类 $y$ 细分；它确定 $z_2$ 与 $z_1$ 模 $p$，从而确定 $\hat y,\hat y'$、情形以及该断言中的数 $a=:a_p$。由 (A.37) 与 (A.39)，对 $n\equiv y\pmod{M_c}$，核心素数处的 $\Omega_p$ 之积等于 $d_c$ 乘以一个模为 1 的数，再乘以（对元组 $(\xi_p)$、系数模为 1 的）乘积 $\prod_{p\ \mathrm{core}}e(\Psi_p(n)/p^{\epsilon_p})$ 的均值，或者对所有这些 $n$ 都为零；这里 $\epsilon_p=2s_p-\gamma_p\geqslant2$，而 $\Psi_p$ 是 $y+p\mathbb Z_p$ 上系数属于 $\mathbb Z_p$ 的幂级数，其 $l$ 次系数是 $\Gamma_l$ 的单位倍。由该断言，这些级数对 $\iota=1$ 与 $\iota=2$ 满足引理 A.21 的 (i) 与 (ii)，其中 $a_p\leqslant\rho_p\leqslant\epsilon_p-2$（回想对核心素数有 $\epsilon_p-\rho_p\geqslant j_p+2$）。模为 $r:=\prod p^{\epsilon_p}=A^2/R_0$，而该引理中的数 $r_*$ 满足
$$\frac{A^2}{R_0\varrho}\leqslant r_*\leqslant\frac{A^2}{R_0},\qquad \varrho:=\prod_{p\ \mathrm{core}}p^{\rho_p}\leqslant|r|\leqslant H.$$
所讨论的整数 $n$ 构成少于 $2L/(\tilde bR_0)+1$ 个连续整数。置 $N:=4L/(\tilde bR_0)$，使 $A^2/R_0=X\tilde bN$，并假设
$$N\geqslant N_\iota(\tilde b). \tag{A.41}$$
则 $N\geqslant2$；$N\leqslant X\tilde bN/\varrho\leqslant r_*$，因为 $\varrho\leqslant H\leqslant X$；若 $\iota=1$，则 $m^3\leqslant N$；若 $\iota=2$，则 $m^7\leqslant N_2(\tilde b)\leqslant N$，因为 $X\geqslant m^{14}$，且 $m^7r_*\leqslant m^7X\tilde bN\leqslant N^4$。于是引理 A.21(b) 或 (c) 适用于此范围内任一连续整数集合，而由 $\log(3r)\leqslant3\log(3X)$ 它给出
$$|T|\leqslant c_32^J\log^{1/2}(3X)X^{\omega/2}\cdot\begin{cases}N^{2/3}(X\tilde b)^{1/6}+N^{8/9}m^{1/6}(\varrho/(X\tilde b))^{1/9}&(\iota=1),\\ N^{11/14}(X\tilde b)^{1/14}+N^{41/42}m^{1/4}(\varrho/(X\tilde b))^{1/21}&(\iota=2).\end{cases}$$
由分部求和（如引理 A.17 的证明中那样），并由于 $X^2R_0/A^2=X/(\tilde bN)$，我们从 (A.35) 得到
$$|K_r(g)|\leqslant5\pi^4\frac{X^2}{A^2}\cdot\frac{A_n^2}{d_n}\cdot d_nj_n\cdot M_cd_c\cdot\max|T|=5\pi^4\frac{X}{\tilde bN}j_nM_c\max|T|.$$
代入 $N^{-1}=\tilde bR_0/(4L)$，我们发现在 (A.41) 之下
$$|K_r(g)|\leqslant c_4^J\log(3X)X^{1+\omega/2}M_cj_n\Big(X^{\varkappa}L^{-(\iota+1)\varkappa}R_0^{(\iota+1)\varkappa}\tilde b^{-1+(\iota+2)\varkappa}+s'\Big), \tag{A.42}$$
其中对 $\iota=1$ 有 $s':=m^{1/6}(R_0\varrho)^{1/9}/((XL)^{1/9}\tilde b)$，对 $\iota=2$ 有 $s':=m^{1/4}R_0^{1/42}\varrho^{1/21}/(X^{1/21}L^{1/42}\tilde b)$（这里用到 $\tilde b^{-43/42}\leqslant\tilde b^{-1}$）。在没有假设 (A.41) 时，界 (A.35) 与 (A.36) 给出，取 $d:=\prod_p p^{\min\{\gamma_p,s_p\}}\leqslant(g,A)j$，
$$|K_r(g)|\leqslant\frac{\pi^4X^2}{A^2}\Big(\frac{2L}{\tilde bd}+2\Big)dj\leqslant c_5\Big(\frac{Xj}{\tilde b}+\frac{X^2(g,A)j^2}{A^2}\Big). \tag{A.43}$$

**对 $g$ 与 $r$ 求和。** 置 $G:=(g,A)(r,q_D)$。如引理 A.17 的证明中那样，有 $R_0\leqslant j^2G^2$、$M_c\leqslant\operatorname{rad}(q_D)$、$j_n\leqslant j$；故当 $G\leqslant G_0:=(4L/(\tilde bj^2N_\iota(\tilde b)))^{1/2}$ 时 (A.41) 成立。设 $\varrho_+(r)$ 为 $r$ 的、由 $q_D$ 的素因子组成的最大除子；则 $(r,q_D)\leqslant\varrho_+(r)$ 且 $\varrho\leqslant\varrho_+(r)$，并且对 $0<\theta\leqslant\frac32$，$\varrho_+(r)^\theta$ 在 $0<|r|\leqslant H$ 上的和至多 $2H\prod_{p\mid q_D}(1-p^{\theta-1})^{-1}\leqslant2H\,2^J$，而 $(g,A)^\theta$ 在 $0<|g|<Z$ 上的和至多 $2Zd(A)$。在 (A.42) 中，$r$ 与 $g$ 通过因子 $G^{2(\iota+1)\varkappa}$ 以及 $G^{2/9}\varrho^{1/9}$ 或 $G^{1/21}\varrho^{1/21}$ 进入，它们的指数加起来至多 $\frac23$。对 $G>G_0$ 的那些对（至多 $4ZHd(A)d(q_D)/G_0$ 个），我们用 (A.43)。由 $\mathcal N(r)\leqslant\frac{\pi^2}{4Z}\sum_g|K_r(g)|$ 推出：$g\ne0$ 的项至多贡献
$$c_6^JX^{\varepsilon}H\Big(X^{1+\omega/2}\operatorname{rad}(q_D)\big(X^{\varkappa}L^{-(\iota+1)\varkappa}j^{1+2(\iota+1)\varkappa}\tilde b^{-1+(\iota+2)\varkappa}+s_\iota(\tilde b)\big)+\frac{Xj}{\tilde bG_0}+\frac{X^2j^2}{A^2}\Big),$$
且 $Xj/(\tilde bG_0)=\frac12Xj^2N_\iota(\tilde b)^{1/2}(L\tilde b)^{-1/2}$。这是 $2c_6^JX^{\varepsilon}(q_DX/Y^D)\mathcal E_\iota(\tilde b)$。 $\square$

**引理 A.23（带相消的素数乘子）。** 设 $3\leqslant D\leqslant k-2$，$B\geqslant2$ 且 $Y:=\lfloor X/(2AB)\rfloor$，$j$ 与 $L$ 同引理 A.17，并假设 $(2D+2)AB\leqslant X$、$B\leqslant q_D\leqslant X/B$、$m^{14}\leqslant X$，且 $m$ 的每个素因子都落在 $(3k,X^{\omega}]$ 中，其中 $0<\omega\leqslant1$。设 $\mathcal P$ 为 $[B,2B)$ 中不整除 $m$ 的素数之集，并假设 $\#\mathcal P\geqslant B/(4\log2B)$。设 $\iota\in\{1,2\}$ 且 $\varkappa:=\varkappa_\iota$。则对每个 $\varepsilon>0$，
$$\mathcal S\ll X^{1+\varepsilon}\Big(\frac{1}{BX}+\frac{q_D-1}{Y^{D-1}q_D^3}+\frac{1}{B}\Big(\frac{1}{q_D-1}+\frac{q_D-1}{Y^{D-1}Xq_D^2}+\frac{1}{Y^{D-1}q_D}\Big)+\frac{1}{Y^{2D-1}}+\frac{q_D}{Y^DX}\mathcal E_\iota(B)\Big)^{\frac{1}{D(D+1)}},$$
其中 $\mathcal E_\iota$ 如 (A.31)。隐含常数至多 $c(k,\varepsilon)^J$。

前五项是引理 A.12 中的那些项，但没有作假设 $4q_D<Y^D$。项 $Y^{1-2D}$ 是满足大小分别为 $Y^{-D}$ 与 $Y^{1-D}$ 的两个条件的对的占比。在最后一项中，因子 $q_D/(Y^DX)$ 乘以 $X/B$ 会是平凡界，而 $\mathcal E_\iota(B)$ 的第一个成员节省了因子 $(XB)^{\varkappa}(L/B)^{-(\iota+1)\varkappa}$，这正是形如引理 A.16 的估计对长度为 $L/B$、模的大小为 $A^2$ 的和所能给出的。数 $s_\iota$ 来自退化类；除因子 $m$ 与 $j$ 外，项 $s_1$ 小于第一个成员，而当 $L\leqslant X^{5/8}$ 时 $s_2$ 更小。

*证明.* 如引理 A.12 的证明中那样，我们有
$$\mathcal S\ll X^{1+\varepsilon}\max_V\big(\mathcal M/(X\#\mathcal P)^2\big)^{1/(D(D+1))},\qquad \mathcal M=\sum_{b,b'\in\mathcal P}\mathcal M(b,b'),$$
其中 $\mathcal M(b,b')$ 是满足对 $i=D$ 与 $i=D-1$ 有 $\|\alpha_i(n,b)-\alpha_i(n',b')\|\leqslant2Y^{-i}$ 的对 $(n,n')\in V^2$ 的个数。对这样的对，令 $r$ 为 $b_1(b^Dn^u-b'^Dn'^u)$ 模 $q_D$ 的绝对值最小的剩余；则 $|r|\leqslant H=2q_DY^{-D}$。

*$r=0$ 的对。* 它们满足 (A.5) 与 (A.6)。对 $b=b'$，它们是满足 $q_D\mid n-n'$ 的对，而引理 A.8 证明的第一部分表明（如引理 A.17 的证明中那样）这样的对至多有 $3X+c_7^JX^2\mathcal B$ 个，把 $2Y^{1-D}$ 换成 $4Y^{1-D}$ 也一样；这里 $\mathcal B$ 是该引理内层括号中三项之和。对任意的 $b,b'$，把引理 A.12 证明中的盒子论证应用于取定 $\alpha_D$ 值的点以及 $\alpha_{D-1}$ 的弧，即知 $r=0$ 的对的个数至多 $9c_7^JX^2(1/X+\mathcal B)$。该证明中“不同乘子”部分只用 (A.5)、(A.6) 与 $B\leqslant q_D\leqslant X/B$。因此恰如那里，$r=0$ 的对对 $\mathcal M/(X\#\mathcal P)^2$ 的贡献至多为 $c_8^JX^{2\varepsilon}$ 乘以该引理前五项之和。

*$r\ne0$ 的对。* 由引理 A.22，它们的个数至多
$$c_1^JX^{\varepsilon}\Big((\#\mathcal P)^2\Big(\frac{X^2}{Y^{2D-1}}+\frac{q_DX}{Y^D}\mathcal E_\iota(B)\Big)+\#\mathcal P\frac{q_DX}{Y^D}\mathcal E_\iota(1)\Big),$$
且 $\mathcal E_\iota(1)/\#\mathcal P\leqslant4\log(2B)\,\mathcal E_\iota(B)$，因为 $\mathcal E_\iota(1)/B$ 的每个成员都至多是对应于 $\mathcal E_\iota(B)$ 的成员。引理得证。 $\square$

**推论 A.24.** 设 $3\leqslant D\leqslant k-2$ 且 $\iota\in\{1,2\}$，置 $\varkappa:=\varkappa_\iota$，设 $0<\omega\leqslant1$，并假设 $m$ 的每个素因子都落在 $(3k,X^{\omega}]$ 中，$(D+3)\vartheta\leqslant\frac14$ 且 $U\geqslant\frac12(D+1)(1+(D-1)\vartheta)$。置 $U_1:=U/(D+1)$，设 $\varepsilon>0$ 且 $\varepsilon\leqslant\beta\leqslant1-U_1-\vartheta-\varepsilon$，并假设 $J\leqslant X^{\varepsilon/2}$。设 $G_1$ 与 $G_3$ 如推论 A.13，并置
$$E_5':=D+1-U+\varkappa\big((\iota+1)(2U_1-1)-1\big)-\big(D-1+(\iota+2)\varkappa\big)\beta-\big(D+1+2(\iota+1)\varkappa D\big)\vartheta,$$
$$E_6':=(2D-1)(1-U_1-\vartheta-\beta),$$
$$E_7:=\begin{cases}D+1-U+\frac29U_1-(D-1)\beta-\big(\frac{11}9D+\frac76\big)\vartheta&(\iota=1),\\ D+1-U+\frac1{42}(2U_1+1)-(D-1)\beta-\big(\frac{22}{21}D+\frac54\big)\vartheta&(\iota=2),\end{cases}$$
$$E_8:=\begin{cases}D+1-U+U_1-\frac12-\big(D-\frac12\big)\beta-\big(2D+\frac23\big)\vartheta&(\iota=1),\\ D+1-U+U_1-\frac32-\big(D-\frac13\big)\beta-\big(2D+\frac67\big)\vartheta&(\iota=2),\end{cases}$$
$$E_9:=D-U+2U_1-D\beta-2D\vartheta.$$
则 $\mathcal S\ll X^{1+2\varepsilon+\omega-\varrho}$，其中 $\varrho:=\min\{1+\beta,G_1,G_3,E_5',E_6',E_7,E_8,E_9\}/(D(D+1))$，而隐含常数至多 $c(k,\varepsilon)^J$。

*证明.* 置 $B:=X^{\beta}$，并令 $G_2:=2U_1+\beta-(D-1)\vartheta$ 如推论 A.13。由于 $2U_1\geqslant1+(D-1)\vartheta$，有 $G_2\geqslant1+\beta$ 以及 $U_1-D\vartheta\geqslant1-U_1-\vartheta\geqslant\beta+\varepsilon$。如推论 A.13 的证明中那样，对 $X\geqslant X_0(k,\varepsilon)$，引理 A.23 的假设成立：有 $(2D+2)AB\leqslant(2D+2)X^{U_1+\vartheta+\beta}\leqslant X$ 与 $B\leqslant X^{U_1-D\vartheta}\leqslant q_D\leqslant X^{U_1}\leqslant X/B$，同时 $m^{14}\leqslant X$（因为 $\vartheta\leqslant\frac1{24}$），且 $\#\mathcal P\geqslant B/(4\log2B)$。我们有 $Y\geqslant X/(3AB)\geqslant\frac13X^{1-U_1-\vartheta-\beta}$、$L\geqslant\frac14X^{2U_1-1}$、$A\geqslant X^{U_1}$ 与 $j\leqslant m^D$，并且如推论 A.18 的证明中那样，
$$\frac{q_D}{Y^DX}\leqslant\frac{3^D}{j}X^{U-D-1+D\beta}\prod_{p\mid m}p^{j_p}.$$
引理 A.23 的前六项 $\ll X^{-E}$，其中 $E$ 依次取 $1+\beta$、$G_1$、$G_2\geqslant1+\beta$、$G_3$、$G_1+\beta+D\vartheta\geqslant G_1$ 与 $E_6'$。在最后一个显示式与 $\mathcal E_\iota(B)$ 中含 $\operatorname{rad}(q_D)j^{1+\theta}$ 的成员之积中，素数 $p$ 以指数 $j_p+\theta\min\{j_p,s_p\}$ 出现，若 $s_p>j_p$ 再增加 1，故由 (A.19) 之后的评注，至多出现 $D+1+\theta D$ 次；在与 $j^2$ 的乘积中它至多出现 $2D$ 次。数指数可知四个成员分别给出 $\ll X^{-E+\omega/2}$，其中 $E$ 依次为 $E_5'$、$E_7$、$E_8$ 与 $E_9$。 $\square$

当 $\vartheta=0$ 时，条件 $E_5'\geqslant1+\beta$ 读作
$$\big(D+(\iota+2)\varkappa_\iota\big)\beta\leqslant D-U+\eta_{D,\iota}(U), \tag{A.44}$$
其中 $\eta_{D,\iota}$ 取自 (A.29)，它取代了推论 A.13 的条件 $D\beta\leqslant D-U$；而 $E_6'\geqslant1+\beta$ 读作 $2D\beta\leqslant(2D-1)(1-U_1)-1$。于是乘子现在对 $U\geqslant D$ 也给出大于 $1/(D(D+1))$ 的节省，本质上直到 $U-D=\eta_{D,\iota}(U)$ 为止；$\vartheta=0$ 时的节省在 §A.3 中 (A.45) 之后描述。

#### A.3 节省函数、舍入与链（The saving function, rounding, and chains）

在引理 4.5 中，§4 的每个估计被指定给 $U$ 的一个固定范围，而模的舍入造成的损失由公因子 $1-\eta_k(\theta)$ 控制。这很方便但有浪费。例如，引理 A.14 在引理 4.3(ii) 节省 $\varrho-\frac12\vartheta$ 的 $U$ 范围内节省指数 $\varrho=(j+2-U)/(2^{j+2}-2)$，而引理 4.5 用的是 $\varrho-\kappa(\theta)\vartheta\varrho$；定义 2.2 的条件只是为了使每个估计在其被指定的整个范围内适用。现在我们让这些估计相互竞争。

**定义 A.25.** 设 $k\geqslant5$。对 $U>1$ 与 $\vartheta\geqslant0$，用 $\varsigma^\star(U,\vartheta)$ 表示下列数中的最大者，一个数只有在与其一并陈述的条件成立时才被计入：

(a) $0$ 与 $1-\frac12U$；

(b) $s_j(U,\vartheta)$，其中 $s_j$ 如 (A.9)，对满足 $1\leqslant j\leqslant k-2$ 的整数 $j$；

(c) $\min\{1,E_1,E_2,E_3,E_4\}/(D(D+1))$，其中 $E_1,\ldots,E_4$ 如推论 A.10，对满足 $3\leqslant D\leqslant k-1$ 且 $U/(D+1)+\vartheta<1$ 的整数 $D$；

(d) 对每个关于 $k$ 可容许的字 $w\in W$，在 $\vartheta\leqslant\vartheta_w$ 与 $U\geqslant1+c_w\vartheta$ 之下（$c_w$ 与 $\vartheta_w$ 如 (A.14)）：数 $1-\lambda_w-\kappa_w(U-1)-\frac12\vartheta$，并且当 $\kappa_w(k-E_w+1)\geqslant1$ 时还有数
$$1-\lambda_w-\kappa_w(U-1)-\frac{(k\vartheta-U)^+}{2(k-E_w+1)},$$
其中 $x^+:=\max\{x,0\}$；

(e) 对满足 $3\leqslant D\leqslant k-1$ 且 $\beta_D^*\geqslant0$ 的整数 $D$（$\beta_D^*$ 如推论 A.13）：数
$$\max_{0\leqslant\beta\leqslant\beta_D^*}\frac{\min\{1+\beta,G_1,G_2,G_3,E_3,E_4\}}{D(D+1)},$$
其中 $G_1,G_2,G_3$ 如推论 A.13（它们依赖于 $\beta$），$E_3,E_4$ 如推论 A.10；

(f) 对满足 $3\leqslant D\leqslant k-2$ 的整数 $D$ 与 $\iota\in\{1,2\}$，在 $U\geqslant D-\frac12$、$U/(D+1)+\vartheta<1$ 且 $(D+3)\vartheta\leqslant\frac14$ 之下：数
$$\frac{\min\{1,E_1,E_2,E_5,E_6\}}{D(D+1)},$$
其中 $E_1,E_2$ 如推论 A.10，$E_5,E_6$ 如推论 A.18（其中数 $E_5$ 依赖于 $\iota$）；

(g) 对满足 $3\leqslant D\leqslant k-2$ 的整数 $D$ 与 $\iota\in\{1,2\}$，在 $(D+3)\vartheta\leqslant\frac14$、$U/(D+1)+\vartheta\leqslant1$ 且 $2U\geqslant(D+1)(1+(D-1)\vartheta)$ 之下：数
$$\max_{0\leqslant\beta\leqslant1-U/(D+1)-\vartheta}\frac{\min\{1+\beta,G_1,G_3,E_5',E_6',E_7,E_8,E_9\}}{D(D+1)},$$
其中 $G_1,G_3$ 如推论 A.13，$E_5',\ldots,E_9$ 如推论 A.24（它们依赖于 $\beta$，而 $E_5',E_7$ 与 $E_8$ 依赖于 $\iota$）。

此外置
$$\sigma_k(\theta):=\inf\{\varsigma^\star(U,\theta/k):1<U\leqslant\theta\}\quad(1<\theta\leqslant\tfrac12k),\qquad\sigma_k(1):=\tfrac12,$$
$$\theta_k(t):=\sup\{\theta\in[1,\tfrac12k]:\sigma_k(\theta)\geqslant t\}\quad(0<t\leqslant\tfrac12).$$
$\theta_k$ 定义中的集合包含 1。下文引理 A.27 表明 $\sigma_k$ 非增且左连续，故上确界可达且 $\theta_k$ 非增。数 $\sigma_k(\theta)$ 是对所有模 $q$（当 $m\leqslant X^{\theta/k}$ 且 $m$ 的素因子是 $X$ 的小幂时）在和 $S$ 中所保证的节省，所有损失都计入（引理 A.27(i)）；它取代 $(1-\eta_k(\theta))\sigma(\theta)$，而 $\theta_k(t)$ 是保证节省 $t$ 的最大步长。

为看出常数 $C_0^\star$ 如何产生，令 $\vartheta=0$。对 $U\geqslant1$ 置
$$\varsigma^\star(U):=\begin{cases}1-\frac12U,&1\leqslant U\leqslant\frac{11}{10},\\ 1-\lambda_w-\kappa_w(U-1),& U \text{ 落在表 6 中 } w \text{ 的区间内},\\ (6-U)/36,&\frac{264}{95}\leqslant U\leqslant3,\\ \max\{\varsigma_D^Q(U),\varsigma_D^M(U)\},&U\geqslant3,\end{cases} \tag{A.45}$$
只是当 $U\geqslant\frac{264}{95}$ 时，该值被替换为它与下文定义的数 $\omega_{D'}^\sharp(U)$ 中的最大者，其中 $D'\geqslant3$ 为满足 $U-1<D'\leqslant U+1$ 的整数；最后一行中 $D\geqslant3$ 是满足 $D\leqslant U\leqslant D+1$ 的整数，而我们置
$$\varsigma_D^Q(U):=\frac{\min\{1,D+1-U+\eta_D(U)\}}{D(D+1)},\qquad \varsigma_D^M(U):=\frac{2D+2-U}{(D+1)^2(D+2)},$$
且 $\eta_D(U):=\max\{\eta_{D,1}(U),\eta_{D,2}(U)\}$，其中 $\eta_{D,\iota}$ 如 (A.29)。此外，对 $D\geqslant3$ 与 $\iota\in\{1,2\}$，置 $U_1:=U/(D+1)$，令 $\beta_{D,\iota}^\sharp(U)$ 为下列六个数中的最小者
$$\frac{(D-2)(1-U_1)}{D},\quad\frac{(2D-1)(1-U_1)-1}{2D},\quad\frac{D-U+\eta_{D,\iota}(U)}{D+(\iota+2)\varkappa_\iota}, \tag{A.46}$$
$$\frac{D-U+e_\iota(U)}{D},\quad\frac{D-c_\iota-U+U_1}{D+c_\iota},\quad\frac{D-1-U+2U_1}{D+1},$$
其中 $e_1(U):=\frac29U_1$，$e_2(U):=\frac1{42}(2U_1+1)$，$c_1:=\frac12$，$c_2:=\frac23$；令 $\beta_D^\sharp:=\max\{\beta_{D,1}^\sharp,\beta_{D,2}^\sharp\}$，并置：当 $\frac12(D+1)\leqslant U\leqslant D+1$ 且 $\beta_D^\sharp(U)\geqslant0$ 时 $\omega_D^\sharp(U):=(1+\beta_D^\sharp(U))/(D(D+1))$，否则 $\omega_D^\sharp(U):=0$。

表 6 的区间覆盖 $[\frac{11}{10},\frac{264}{95}]$，相邻区间有公共端点，在端点处两个线性函数一致；在 $\frac{11}{10}$ 与 $\frac{264}{95}$ 处的两种描述也一致。在整数 $D\geqslant3$ 处，(A.45) 中适用的那些描述（在计入数 $\omega_{D'}^\sharp$ 之前）给出值 $1/(D(D+1))$。确实有 $\eta_D(D)\geqslant0$，因为 $\eta_{D,1}(D)=\frac{D-3}{6(D+1)}$ 且 $\eta_{3,2}(3)=\frac1{28}$，故 $\varsigma_D^Q(D)=1/(D(D+1))>\varsigma_D^M(D)$；而对 $D\geqslant4$ 有 $\varsigma_{D-1}^M(D)=1/(D(D+1))$ 以及
$$\varsigma_{D-1}^Q(D)=\frac{\eta_{D-1}(D)}{(D-1)D}=\frac{1}{6(D-1)D}\leqslant\frac{1}{D(D+1)}.$$
在上述区间上，表达式 $(6-U)/36$ 正是 (A.8) 中的函数 $\omega_3$。此外，当 $U\geqslant\frac23(D+2)$ 时 $\varsigma_D^M$ 与 $\omega_{D+1}$ 一致，即当 $D\geqslant4$ 时在整个 $[D,D+1]$ 上一致。数 $\varsigma_D^Q(U)$ 是推论 A.18 在 $\iota$ 的两种选择中取较优者时的节省（见该推论之后的评注）；它一直为常数，直到 $U-D=\eta_D(U)$ 之处。类似地，数 $\omega_D^\sharp(U)$ 是推论 A.24 在 $\vartheta=0$ 时取 $\iota$ 的较优选择与 $\beta$ 的最佳选择所得的节省，只要该节省至少为 $1/(D(D+1))$：当 $\vartheta=0$ 时，对定义 A.25 的 (g) 中的项 $X=G_1,E_6',E_5',E_7,E_8,E_9$，条件 $X\geqslant1+\beta$ 就是说 $\beta$ 不超过 (A.46) 中相应的数（见引理 A.26 的证明）。这六个数随 $U$ 增大而减小，而 $\beta_D^\sharp(U)>\beta_D(U)$ 在一个以 $D$ 为内点的区间上成立；引理 A.23 的乘子正是在这里改进了引理 A.12 的乘子。例如，由 $\iota=2$ 的第三个数，当 $\frac{48}{17}\leqslant U\leqslant\frac{76}{25}$ 时 $\omega_3^\sharp(U)=(168-25U)/1104$，当 $\frac{40}{11}\leqslant U\leqslant\frac{65}{16}$ 时 $\omega_4^\sharp(U)=(35-4U)/375$；在这些区间上 $\varsigma^\star=\omega_3^\sharp$ 与 $\varsigma^\star=\omega_4^\sharp$。对 $D\geqslant6$，$\iota=1$ 的第三个数在 $U=D$ 附近是最小者，故 $\beta_D^\sharp(D)=(D-3)/(3(D+1)(2D+1))$，而 $\beta_D^\sharp$ 在点 $(D+1)(6D-3)/(6D+2)$ 处消失，该点满足 $U-D=\eta_{D,1}(U)$；于是 $\varsigma^\star$ 直到该点都超过 $1/(D(D+1))$，而该点介于 $D$ 与 $D+\frac16$ 之间。

**引理 A.26.** 设 $k\geqslant5$。

(i) (A.45) 中的函数 $\varsigma^\star$ 连续且非增。

(ii) 对 $U>1$ 有 $\varsigma^\star(U,0)\leqslant\varsigma^\star(U)$，且当 $U\leqslant k-2$ 时取等号。

(iii) 当 $\vartheta=0$ 时，引理 4.4 以及引理 4.3(ii)（$j\geqslant4$）所节省的指数不超过 $\varsigma^\star(U)$。因此 $\varsigma\leqslant\varsigma^\star$。

*证明.* 部分 (i) 由 (A.45)、表 6 与刚才的评注得出，适用于由 (A.45) 去掉数 $\omega_{D'}^\sharp$ 所定义的函数 $\varsigma_\circ^\star$；在 (A.45) 的最后一行中，函数 $D+1-U+\eta_{D,\iota}(U)$ 的斜率均为 $-1+2(\iota+1)\varkappa_\iota/(D+1)<0$。函数 $\omega_D^\sharp$ 非增且连续，除了在 $\beta_D^\sharp$ 消失的点处

或在 $U=\frac12(D+1)$ 处，此时它降到 0。在满足 $U\geqslant D$ 且 $\beta_D^\sharp(U)=0$ 的点处，由 (A.46) 中的第三个数，对某个 $\iota$ 有 $D+1-U+\eta_{D,\iota}(U)\geqslant1$，故 $\varsigma_\circ^\star(U)=1/(D(D+1))=\omega_D^\sharp(U)$；而对 $D\geqslant3$，当 $\frac12(D+1)\leqslant U\leqslant D$ 时 $\beta_D^\sharp(U)>0$，而当 $U\geqslant D+1$ 时第二个数为负。此外，由 (A.46) 中的第三个数（因为 $\eta_{D+1,\iota}\leqslant\frac16$ 于 $[D,D+2]$ 上），有
$$\omega_{D+1}^\sharp(D)\leqslant\frac{1+7/(6(D+1))}{(D+1)(D+2)}<\frac{1}{D(D+1)}.$$
由于对 $U-1<D'\leqslant U+1$，区间 $[\frac12(D'+1),D'+1]$ 包含 $[D'-1,D'+1]$，由此可知 $\varsigma^\star$ 连续且非增，并且对每个整数 $D\geqslant3$ 有 $\varsigma^\star(D)=\omega_D^\sharp(D)$。我们先对 $\vartheta=0$ 考虑定义 A.25 中的 (a)、(b) 与 (c) 三类数。对整数 $D'\geqslant3$ 与 $1<U<D'+1$，置
$$c_{D'}(U):=\frac{1}{D'(D'+1)}\min\Big\{1,\frac{2U}{D'+1},D'+1-U\Big\}.$$
由推论 A.10 之后的评注，这正是定义 A.25 的 (c) 中对应于 $\vartheta=0$ 与次数 $D'$ 的数；当 $U\geqslant D'+1$ 时该数不被计入。设 $D\geqslant3$ 且 $D\leqslant U\leqslant D+1$。则当 $U<D+1$ 时 $c_D(U)=(D+1-U)/(D(D+1))$，而 $c_{D+1}(U)=1/((D+1)(D+2))$，且对 $D'\geqslant D+2$ 有 $c_{D'}(U)\leqslant1/((D+2)(D+3))$。对 $1<U\leqslant3$ 有 $c_3(U)=\min\{1,\frac12U\}/12$，且对 $D'\geqslant4$ 有 $c_{D'}(U)\leqslant\frac1{20}$。对 $\vartheta=0$ 与 $U>1$，$s_j$ 定义中最小值的第一项至少为 $2^{-j-1}$，故 (b) 中属于 $j$ 的数为 $\min\{\varrho_j,2^{-j-1}\}$，其中 $\varrho_j:=(j+2-U)/(2^{j+2}-2)$（只要它为正）；当 $U\geqslant j+2^{-j}$ 时它等于 $\varrho_j$，而当 $U<j+2^{-j}$ 时取 $\varrho_j$ 在 $j+2^{-j}$ 处的值 $2^{-j-1}$。对 $j\leqslant3$ 与 $U\geqslant j+2^{-j}$，这些数依次为：$U\geqslant\frac32$ 时的 $\frac16(3-U)$，然后 $U\geqslant\frac94$ 时的 $\frac1{14}(4-U)$，再是 $U\geqslant\frac{25}8$ 时的 $\frac1{30}(5-U)$（只要它们为正）。在 $[1,\frac{17}6]$ 上，这些数与 (a) 中数 $1-\frac12U$ 的最大者是 $\varsigma(U)$，它在那里至少为 $\varsigma(\frac{17}6)=\frac1{12}$。比较表明，迄今列出的那些数的最大者是数 $\varsigma_\circ(U)$，它等于：$\varsigma(U)$ 于 $1\leqslant U\leqslant\frac{17}6$；$\frac1{12}$ 于 $\frac{17}6\leqslant U\leqslant3$；$\frac1{12}(4-U)$ 于 $3\leqslant U\leqslant\frac{10}3$；$\frac1{30}(5-U)$ 于 $\frac{10}3\leqslant U\leqslant\frac72$；最后是 $\max\{(D+1-U)/(D(D+1)),1/((D+1)(D+2))\}$（其中 $D\geqslant3$、$D\leqslant U\leqslant D+1$）于 $U\geqslant\frac72$；点 $\frac{17}6$、$\frac{10}3$ 与 $\frac72$ 分别是 $\frac1{14}(4-U)=\frac1{12}$、$\frac1{12}(4-U)=\frac1{30}(5-U)$ 以及 $\frac1{30}(5-U)=\frac1{20}$ 之处；而对 $U\geqslant4$ 有 $\frac1{30}(5-U)\leqslant\frac1{20}(5-U)=c_4(U)$。对 $j\geqslant4$ 与 $U\geqslant j+2^{-j}$，数 $\varrho_j$ 至多为 $\varsigma_\circ(U)$，这将在下文 (iii) 的证明中说明。最后，对每个 $j$ 与 $U<j+2^{-j}$，由上所述数 $2^{-j-1}$ 至多为 $\varsigma_\circ(j+2^{-j})$，从而至多为 $\varsigma_\circ(U)$，因为 $\varsigma_\circ$ 非增。于是 (a)、(b)、(c) 中诸数的最大者至多为 $\varsigma_\circ(U)$，而当定义 A.25 中次数 $D'=D$ 与 $D'=D+1$ 以及 $j\leqslant3$ 的 (b) 中诸数被计入时（即当 $D+1\leqslant k-1$ 时，注意 $k\geqslant5$）它等于 $\varsigma_\circ(U)$；对 $U\leqslant k-1$ 这可做到。对 $\vartheta=0$，(d) 中两个数都是 $1-\lambda_w-\kappa_w(U-1)$，因为 $(k\vartheta-U)^+=0$，而附于它们的条件成立。

其次看 $\vartheta=0$ 时 (e) 中的数。设 $D'\geqslant3$，$U_1:=U/(D'+1)$。属于 $D'$ 的数只有在 $U\leqslant D'$ 时才被计入，因为对 $\vartheta=0$ 有 $\beta_{D'}^*=\min\{(D'-U)/D',U_1\}$。若 $\frac12(D'+1)\leqslant U\leqslant D'$，它等于 $\omega_{D'}(U)$：由推论 A.13 之后的评注，因为 $E_4=D'+1-U\geqslant1+(D'-U)/D'$ 且
$$E_3-1-\frac{D'-U}{D'}=\frac{D'^2-3D'+(D'-U)(2D'^2-3D'-1)}{D'(D'+1)}\geqslant0,$$
故 $E_3$ 与 $E_4$ 都至少为 $1+\beta_{D'}(U)$。若 $1<U<\frac12(D'+1)$，则 $G_2=2U_1+\beta<1+\beta$，而由 $\beta\leqslant(D'-U)/D'$ 知该数至多
$$\omega_{D'}^\flat(U):=\frac{2U_1+(D'-U)/D'}{D'(D'+1)}.$$
两种情形下它都至多 $(2D'-U)/(D'^2(D'+1))$，因为 $\beta_{D'}(U)\leqslant(D'-U)/D'$ 且 $2U_1<1$。现在设 $U\geqslant4$，并设 $D\geqslant4$ 是满足 $D\leqslant U\leqslant D+1$ 的整数。对 $D'=D+1$，该数为 $\omega_{D+1}(U)=(2D+2-U)/((D+1)^2(D+2))$，因为 $U\geqslant\frac23(D+2)$，故 (A.8) 中的最小值取其第一项。对 $D'=D+j$（$j\geqslant2$），它至多 $(2D'-D)/(D'^2(D'+1))\leqslant1/((D+1)(D+2))$：关于 $j$ 的函数 $(D+j)^2(D+j+1)-(D+2j)(D+1)(D+2)$ 在 $j=2$ 时等于 $2D+4$，并随 $j$ 增大。对 $D'\leqslant D$，它只在 $D'=U=D$ 时被计入，而此时它至多 $1/(D(D+1))=\varsigma^\star(D)$，因为 $\beta_D^*=0$。于是对 $U\geqslant4$，(c) 与 (e) 中诸数的最大者为 $\max\{c_D(U),\omega_{D+1}(U)\}$，且当次数 $D$ 与 $D+1$ 都被计入时取到。对 $U<4$ 与 $D'\geqslant12$，该数至多 $2/(D'(D'+1))<\frac1{20}\leqslant\varsigma^\star(U)$。

再看 $\vartheta=0$ 时 (f) 中的数。设 $D'\geqslant3$，$\iota\in\{1,2\}$。属于 $D'$ 与 $\iota$ 的数只有在 $D'-\frac12\leqslant U<D'+1$ 时才被计入。若 $U\leqslant D'$，它至多 $1/(D'(D'+1))=c_{D'}(U)$。设 $D'\leqslant U<D'+1$。则 $E_5=D'+1-U+\eta_{D',\iota}(U)$，且由推论 A.18 之后的评注，当 $U\leqslant D'+\frac12$ 时该数等于 $\min\{1,E_5\}/(D'(D'+1))$。若 $U\geqslant D'+\frac12$，它至多 $E_5/(D'(D'+1))$，而后者不超过 $\omega_{D'+1}(U)=(2D'+2-U)/((D'+1)^2(D'+2))$（注意 $U\geqslant\frac23(D'+2)$）：两边关于 $U$ 都是线性的；在 $U=D'+1$ 处该不等式读作 $\iota\varkappa_\iota(D'+2)\leqslant D'$，而在 $U=D'+\frac12$ 处读作
$$\frac{2D'+1}{3D'}\leqslant\frac{2D'+3}{2(D'+2)}\ (\iota=1),\qquad\frac{3(3D'+2)}{14D'}\leqslant\frac{2D'+3}{2(D'+2)}\ (\iota=2),$$
即不等式 $2D'^2-D'-4\geqslant0$ 与 $10D'^2-6D'-24\geqslant0$。再设 $U\geqslant4$，$D\leqslant U\leqslant D+1$，其中整数 $D\geqslant4$。(f) 中的数此时只对 $D'=D$ 被计入，而当 $U\geqslant D+\frac12$ 时也对 $D'=D+1$ 被计入。$D'=D+1$ 的那些数不超过 $1/((D+1)(D+2))$，而后者至多 $\omega_{D+1}(U)$。由于 $c_D(U)\leqslant\varsigma_D^Q(U)$，可知对 $U\geqslant4$，(c)、(e)、(f) 中诸数的最大者就是 (A.45) 最后一行中的数，并且当次数 $D$ 在 (f) 中被计入、次数 $D+1$ 在 (e) 中被计入（即 $D\leqslant k-2$）时取到。

再看 $\vartheta=0$ 时 (g) 中的数。设 $D'\geqslant3$，$\iota\in\{1,2\}$，置 $U_1:=U/(D'+1)$，并假设属于 $D'$ 与 $\iota$ 的数被计入，即 $\frac12(D'+1)\leqslant U\leqslant D'+1$。对 $\vartheta=0$ 有 $G_2\geqslant1+\beta$，而条件 $X\geqslant1+\beta$（对 $X=G_1,E_6',E_5',E_7,E_8,E_9$）说的是 $\beta$ 不超过 (A.46) 中相应的数（把其中的 $D$ 换成 $D'$）；条件 $G_3\geqslant1+\beta$ 说的是 $\beta\leqslant1-U_1$，这由 $E_6'\geqslant1+\beta$ 推出。除 $1+\beta$ 外的所有项都随 $\beta$ 增大而减小。因此当 $\beta_{D',\iota}^\sharp(U)\geqslant0$ 时该数等于 $(1+\beta_{D',\iota}^\sharp(U))/(D'(D'+1))$，最大值在 $\beta=\beta_{D',\iota}^\sharp(U)\leqslant1-U_1$ 处取到；否则它是 $\beta=0$ 时各项中的最小者，而后者更小

于 $1/(D'(D'+1))$。在第二种情形该数至多 $\varsigma^\star(U)$：若 $U\leqslant D'$，因为 $\varsigma^\star(U)\geqslant\varsigma^\star(D')\geqslant1/(D'(D'+1))$；若 $U>D'$，因为此时 (f) 中属于 $D'$ 与 $\iota$ 的数被计入且至少同样大，这是由于当 $\beta=0$ 时 $1\leqslant E_1$、$G_1=E_2$、$E_5'=E_5$、$E_6'=E_6$。在第一种情形该数至多 $\omega_{D'}^\sharp(U)$。设 $U\geqslant4$，并设 $D\geqslant4$ 是满足 $D\leqslant U\leqslant D+1$ 的整数。对 $D'\in\{D,D+1\}$，数 $\omega_{D'}^\sharp(U)$ 出现在 (A.45) 中。若 $D'\leqslant D-1$，第一种情形只在 $U=D'+1$ 时出现，而此时 (A.46) 中的第二个数为负。设 $D'=D+j$，$j\geqslant2$。由于 $\eta_{D',\iota}(U)\leqslant\eta_{D',\iota}(D'+1)\leqslant\frac16$，(A.46) 中的第三个数至多 $(D'-U+\frac16)/D'$，故
$$\omega_{D'}^\sharp(U)\leqslant f(U):=\frac{2D'-U+\frac16}{D'^2(D'+1)}.$$
在 $[D,D+1]$ 上，函数 $\varsigma^\star$ 至少是
$$g_1(U):=\frac{D+1-U}{D(D+1)}\qquad\text{与}\qquad g_2(U):=\omega_{D+1}(U)$$
中较大者，因为 $\eta_D(U)\geqslant0$。这两条直线交于点
$$U_c:=D+1-\frac{D(D+1)}{D^2+2D+2},$$
在该点两者都等于 $1/(D^2+2D+2)$。对 $j=2$，不等式 $f\leqslant\max\{g_1,g_2\}$ 在 $U=D$、$U=U_c$ 与 $U=D+1$ 处成立，在这些点处乘开分母后它读作
$$(D+\tfrac{25}{6})D(D+1)\leqslant(D+2)^2(D+3),$$
$$(2D+4-U_c+\tfrac16)(D^2+2D+2)\leqslant(D+2)^2(D+3),$$
$$(D+\tfrac{19}{6})(D+1)\leqslant(D+2)(D+3),$$
而中间一个由 $U_c\geqslant D$ 与 $(D+\frac{25}{6})(D^2+2D+2)\leqslant(D+2)^2(D+3)$ 推出；由于 $f$ 线性而 $\max\{g_1,g_2\}$ 凸且分段线性、只有一个拐角 $U_c$，该不等式在 $[D,D+1]$ 上成立。对 $j\geqslant3$，只需 $f(D)\leqslant g_2(D+1)=1/((D+1)(D+2))$，即 $(D+2j+\frac16)(D+1)(D+2)\leqslant(D+j)^2(D+j+1)$；这对 $j=3$ 成立，且右端随 $j$ 增长更快。对 $U<4$ 与 $D'\geqslant12$，该数至多 $2/(D'(D'+1))<\frac1{20}\leqslant\varsigma^\star(U)$。于是对 $U\geqslant4$，(g) 中的数不超过 $\varsigma^\star(U)$，而当次数 $D$ 与 $D+1$ 在 (g) 中被计入（即 $D\leqslant k-3$）时 $\omega_D^\sharp(U)$ 与 $\omega_{D+1}^\sharp(U)$ 被取到。

把 (d) 中 133 个字 $w$ 的线性函数彼此比较，并与 $\varsigma_\circ$、与 $\omega_{D'}$ 在 $[\frac12(D'+1),D']$ 上的线性片段及 $\omega_{D'}^\flat$ 在 $[1,\frac12(D'+1)]$ 上的线性片段（$3\leqslant D'\leqslant11$）、与 (f) 中诸数在 $[D'-\frac12,D'+1]$ 上的线性片段及 (g) 中诸数在 $[\frac12(D'+1),D'+1]$ 上的线性片段（$3\leqslant D'\leqslant11$）比较，在 $1\leqslant U\leqslant10$ 上用有理算术计算，表明所有这些数中的最大者是 $\varsigma^\star(U)$（$1\leqslant U\leqslant10$），并且表 6 之外的字可以从这个最大值中略去。表 6 的端点是相邻函数相合的点，而每个数 $1-\lambda_w-\kappa_w(U-1)$ 在 $U>\frac{19}{2}$ 时为负（§10.4 的程序执行这一比较）。对 $U\geqslant4$，已证内容已足够。由于表 6 的 43 个字对每个 $k\geqslant5$ 都可容许（其中没有一个以三个字母 A 开头），由于给出 $\omega_3$ 与 $\omega_3^\sharp$ 的次数 $D'=3$ 至多为 $k-2$，且对 $3\leqslant U\leqslant k-2$，(A.45) 最后一行的整数 $D$ 可取为满足 $D\leqslant k-3$ 者，这就证明了 (ii)。

(iii) 设 $4\leqslant D'\leqslant k-1$ 且 $U<D'+1$，并置 $U_1:=U/(D'+1)$。对 $\vartheta=0$，引理 4.4 的指数为 $\min\{2U_1,1,D'(1-U_1)\}\big/(D'(D'+1))$，它至多 $c_{D'}(U)$，因为 $D'(1-U_1)\leqslant D'+1-U$；而 $c_{D'}(U)\leqslant\varsigma_\circ(U)\leqslant\varsigma^\star(U)$。现设 $j\geqslant4$ 且 $U\geqslant j+2^{-j}$。引理 4.3(ii) 的指数 $\varrho=(j+2-U)/(2^{j+2}-2)$ 至多 $2^{-j-1}$，当 $U=j+2^{-j}$ 时取等号，且 $2^{j+1}\geqslant(j+1)(j+2)$。由于当 $U\leqslant j+1$ 时 $\varsigma_\circ(U)\geqslant1/((j+1)(j+2))$，而当 $j+1\leqslant U\leqslant j+2$ 时 $\varsigma_\circ(U)\geqslant(j+2-U)/((j+1)(j+2))$，我们得到 $\varrho\leqslant\varsigma_\circ(U)\leqslant\varsigma^\star(U)$。最后，定义 2.1 中函数 $\varsigma$ 的每个值都是 $\vartheta=0$ 时由引理 4.3(i)、引理 4.3(ii) 或引理 4.4 所节省的指数（比较表 2），而对其中的第一个以及对 $j\leqslant3$ 的第二个，该指数是 (a) 与 (b) 中的数之一。在刚才所作的比较中，限制 $D'\leqslant k-1$ 不起作用，故 $\varsigma\leqslant\varsigma_\circ\leqslant\varsigma^\star$。 $\square$

函数 $\varsigma^\star$ 在 $U>\frac{11}{10}$ 时大于 $\varsigma$。对 $0<t\leqslant\frac12$，令 $\theta^\star(t)$ 为使 $\varsigma^\star(U)\geqslant t$ 的最大 $U$；并把引理 A.26 证明中的函数 $\varsigma_\circ^\star$（即去掉数 $\omega_{D'}^\sharp$ 后的 (A.45)）代替 $\varsigma^\star$，以同样的方式定义 $\theta_\circ^\star(t)$。对 $D\geqslant3$ 置 $p_D:=1/(D(D+1))$，
$$\varphi_{D,1}(t):=\frac{3(D+1)}{3D+1}\Big(D+\frac12-D(D+1)t\Big),\qquad\varphi_{D,2}(t):=\frac{7(D+1)}{7D+4}\Big(D+\frac57-D(D+1)t\Big),$$
$$\varphi_{D,0}(t):=(D+1)\big(2-(D+1)(D+2)t\big),\quad\text{以及}$$
$$t_D^{(1)}:=\frac{6D+1}{2(D+1)(3D^2+4D+2)},\qquad t_D^{(2)}:=\frac{7D+3}{(D+1)(7D^2+11D+8)}. \tag{A.47}$$
数 $\varphi_{D,\iota}(t)$ 是方程 $D+1-U+\eta_{D,\iota}(U)=D(D+1)t$ 的解 $U$，而 $t_D^{(\iota)}$ 是 $\varphi_{D,\iota}(t)=\varphi_{D,0}(t)$ 的点；有 $p_{D+1}<t_D^{(\iota)}<p_D$。设 $D\geqslant3$ 且 $p_{D+1}<t\leqslant p_D$。则 $D\leqslant\theta_\circ^\star(t)<D+1$，且由 (A.45) 的最后一行
$$\theta_\circ^\star(t)=\max\{\varphi_{D,0}(t),\varphi_{D,1}(t),\varphi_{D,2}(t)\};$$
注意 $\varphi_{D,1}(t)\geqslant\varphi_{D,1}(p_D)\geqslant D$。函数 $\varphi_{D,0}$ 的斜率最陡，故它恰在 $t<t_D^{(\iota)}$ 时超过 $\varphi_{D,\iota}(t)$；而 $\varphi_{D,1}(t)\geqslant\varphi_{D,2}(t)$ 恰在
$$t\leqslant t_D^\times:=\frac{D+2}{10D(D+1)}$$
时成立，该点是两函数都等于 $\frac9{10}(D+1)$ 之处。当 $D\geqslant8$ 时 $t_D^\times\geqslant p_D$，而当 $D\leqslant6$ 时 $t_D^{(2)}\leqslant t_D^\times$，因为此时 $7D^3-45D^2+16\leqslant0$。对 $D=7$ 有 $t_7^\times=\frac9{560}$ 以及 $t_7^{(1)}=\frac{43}{2832}<t_7^{(2)}<\frac9{560}$。因此
$$\theta_\circ^\star(t)=\begin{cases}\varphi_{D,2}(t),&t_D^{(2)}<t\leqslant p_D,\ 3\leqslant D\leqslant6,\\ \varphi_{7,2}(t),&\frac9{560}<t\leqslant\frac1{56},\\ \varphi_{7,1}(t),&\frac{43}{2832}<t\leqslant\frac9{560},\\ \varphi_{D,1}(t),&t_D^{(1)}<t\leqslant p_D,\ D\geqslant8,\\ \varphi_{D,0}(t),&\text{对 }(p_{D+1},p_D]\text{ 中其余的 }t,\ D\geqslant3.\end{cases} \tag{A.48}$$

在点 $p_D$（$D\geqslant3$）处函数 $\theta_\circ^\star$ 不连续：$\theta_\circ^\star(p_D)$ 是 $\varsigma_\circ^\star$ 保持常数的那个点，而当 $t$ 从上方趋于 $p_D$ 时 $\theta_\circ^\star(t)\to D$。

数 $\omega_{D'}^\sharp$ 消除了这些跳跃的大部分。对 $D\geqslant3$ 置
$$\varphi_{D,1}^\sharp(t):=\frac{3D(D+1)}{3D+1}\Big(2-\big(D+\tfrac12\big)(D+1)t\Big),$$
$$\varphi_{D,2}^\sharp(t):=\frac{D(D+1)}{7D+4}\Big(14-(7D+2)(D+1)t\Big),$$
$$\varphi_{D,3}^\sharp(t):=\frac{D+1}{42D+40}\Big(84D+1-42D^2(D+1)t\Big). \tag{A.49}$$
对 $\iota\in\{1,2\}$，数 $\varphi_{D,\iota}^\sharp(t)$ 是方程
$$D-U+\eta_{D,\iota}(U)=\big(D+(\iota+2)\varkappa_\iota\big)D(D+1)t-1$$
的解 $U$，而 $\varphi_{D,3}^\sharp(t)$ 是方程 $D-U+\frac1{42}(2U/(D+1)+1)=D\big(D(D+1)t-1\big)$ 的解；故对 $t\geqslant p_D$，它们分别是使 (A.46) 中 $\iota=1$ 的第三个数、$\iota=2$ 的第三个数以及 $\iota=2$ 的第四个数至少为 $D(D+1)t-1$ 的最大 $U$。设 $D\geqslant3$ 且 $p_{D+1}<t\leqslant p_D$，并令 $\Theta_{D+1}^\sharp(t)$ 为使 $\omega_{D+1}^\sharp(U)\geqslant t$ 的最大 $U$（若不存在则取 $0$）。则
$$\theta^\star(t)=\max\{\theta_\circ^\star(t),\Theta_{D+1}^\sharp(t)\},\qquad D\leqslant\theta^\star(t)<D+\tfrac76. \tag{A.50}$$
确实，有 $\varsigma^\star(D)\geqslant p_D\geqslant t$。对 $U\geqslant D$，(A.45) 中的数 $\omega_{D'}^\sharp(U)$ 满足 $D'\geqslant D$ 且 $D'\geqslant U-1$。现在 $\omega_{D'}^\sharp(U)\geqslant t$ 仅当 $\beta_{D'}^\sharp(U)\geqslant0$，而由 (A.46) 中的第三个数，这蕴涵对某个 $\iota$ 有 $U\leqslant\varphi_{D',\iota}^\sharp(p_D)\leqslant\varphi_{D',\iota}^\sharp(t)$；并且对 $D'\geqslant D+2$ 有 $\omega_{D'}^\sharp(U)\leqslant\omega_{D'}^\sharp(D-1)<p_{D'-1}\leqslant p_{D+1}$（见引理 A.26 的证明）。对 $U\geqslant D+1$，$\varsigma_\circ^\star$ 的值至多 $p_{D+1}<t$。最后，不等式 $\omega_{D+1}^\sharp(U)\geqslant t>p_{D+1}$ 蕴涵 $\beta_{D+1}^\sharp(U)>0$，从而对某个 $\iota$ 有 $U-(D+1)<\eta_{D+1,\iota}(U)\leqslant\frac16$。由于 (A.46) 中每个数随 $U$ 增大而减小，数 $\Theta_{D+1}^\sharp(t)$ 等于（对 $\iota\in\{1,2\}$ 取较大者）使这些数（把 $D$ 换成 $D+1$）等于 $(D+1)(D+2)t-1$ 的六个 $U$ 值中的最小者；特别地 $\Theta_{D+1}^\sharp(t)\leqslant\max\{\varphi_{D+1,1}^\sharp(t),\varphi_{D+1,3}^\sharp(t)\}$。

对 $3\leqslant D\leqslant14$，$\theta^\star$ 在 $(p_{D+1},p_D]$ 上的片段列于表 7。对 $D\geqslant15$ 有 $p_{D+1}<t_D^{(1)}<t_D^N<p_D$，其中
$$t_D^N:=\frac{6D^2+17D+4}{6D^4+29D^3+57D^2+48D+12}$$
是 $\varphi_{D+1,1}^\sharp(t)=\varphi_{D,1}(t)$ 的点，并且
$$\theta^\star(t)=\varphi_{D+1,1}^\sharp(t)\ (p_{D+1}<t\leqslant t_D^N),\qquad \theta^\star(t)=\varphi_{D,1}(t)\ (t_D^N<t\leqslant p_D). \tag{A.51}$$
为看出这一点，注意对 $D\geqslant8$ 有 $\theta_\circ^\star=\max\{\varphi_{D,0},\varphi_{D,1}\}$，$\varphi_{D+1,1}^\sharp$ 的斜率比 $\varphi_{D,1}$ 更陡，且 $\varphi_{D,0}(p_{D+1})=D+1<\varphi_{D+1,1}^\sharp(p_{D+1})$。因此只需证明：对 $p_{D+1}<t\leqslant t_D^N$ 与 $U=\varphi_{D+1,1}^\sharp(t)$，(A.46) 中 $\iota=1$、把 $D$ 换成 $D+1$ 后的其余五个数都至少是第三个数（从而 $\Theta_{D+1}^\sharp(t)\geqslant U$）；以及 $\varphi_{D+1,3}^\sharp\leqslant\varphi_{D+1,1}^\sharp$ 于 $(p_{D+1},t_D^N]$ 上、$\varphi_{D+1,3}^\sharp\leqslant\varphi_{D,1}$ 于 $(t_D^N,p_D]$ 上。这些是区间上线性函数之间的不等式，故只需在端点处验证，而在端点处它们是 $D$ 的有理函数之间的不等式。清分母后所得的关于 $D-15$ 的多项式具有正系数（程序验证了这一点）；不等式 $\varphi_{D+1,3}^\sharp(t_D^N)\leqslant\varphi_{D+1,1}^\sharp(t_D^N)$ 对 $D=14$ 不成立。特别地，对 $D\geqslant8$ 有 $\theta^\star(p_D)=\varphi_{D,1}^\sharp(p_D)=\varphi_{D,1}(p_D)$，并且 $\theta^\star$ 在 $(0,\frac12]$ 上连续，唯有在点 $p_5$、$p_6$ 与 $p_7$ 处例外，它在那里分别下降 $\frac{21}{1625}$、$\frac7{874}$ 与 $\frac2{583}$。

**表 7. 函数 $\theta^\star$ 在 $(p_{D+1},p_D]$ 上（$3\leqslant D\leqslant14$）：其从左到右的线性片段、相邻片段相合的点，以及该范围对 $\Lambda^\star$ 的贡献 $\Lambda_D^\dagger$（见 (A.1)）。$D\geqslant15$ 的情形见 (A.51)。**

| $D$ | 片段 | 内端点 | $\Lambda_D^\dagger$ |
|---|---|---|---|
| 3 | $\varphi_{4,2}^\sharp,\ \varphi_{3,0},\ \varphi_{3,2}$ | $\frac3{55},\ \frac3{52}$ | |
| 4 | $\varphi_{5,3}^\sharp,\ \varphi_{5,2}^\sharp,\ \varphi_{4,0},\ \varphi_{4,2}$ | $\frac{1081}{31800},\ \frac1{27},\ \frac{31}{820}$ | 0.093377852675... |
| 5 | $\varphi_{6,1}^\sharp,\ \varphi_{6,3}^\sharp,\ \varphi_{6,2}^\sharp,\ \varphi_{5,2}$ | $\frac{131}{5436},\ \frac{649}{26376},\ \frac{991}{37212}$ | 0.062960622165... |
| 6 | $\varphi_{7,1}^\sharp,\ \varphi_{7,3}^\sharp,\ \varphi_{7,2}^\sharp,\ \varphi_{6,2}$ | $\frac{535}{29316},\ \frac{505}{27104},\ \frac{887}{44854}$ | 0.045325327436... |
| 7 | $\varphi_{8,1}^\sharp,\ \varphi_{8,3}^\sharp,\ \varphi_{8,2}^\sharp,\ \varphi_{7,1},\ \varphi_{7,2}$ | $\frac{1223}{85536},\ \frac{433}{29664},\ \frac{79}{5182},\ \frac9{560}$ | 0.034191925112... |
| 8 | $\varphi_{9,1}^\sharp,\ \varphi_{9,3}^\sharp,\ \varphi_{9,2}^\sharp,\ \varphi_{8,1}$ | $\frac{688}{59805},\ \frac{1949}{165960},\ \frac{3583}{296056}$ | 0.026711284764... |
| 9 | $\varphi_{10,1}^\sharp,\ \varphi_{10,3}^\sharp,\ \varphi_{10,2}^\sharp,\ \varphi_{9,1}$ | $\frac{139}{14700},\ \frac{361}{37400},\ \frac{2203}{223956}$ | 0.021444283625... |
| 10 | $\varphi_{11,1}^\sharp,\ \varphi_{11,3}^\sharp,\ \varphi_{11,2}^\sharp,\ \varphi_{10,1}$ | $\frac{841}{106326},\ \frac{2383}{295152},\ \frac{1771}{217284}$ | 0.017596748713... |
| 11 | $\varphi_{12,1}^\sharp,\ \varphi_{12,3}^\sharp,\ \varphi_{12,2}^\sharp,\ \varphi_{11,1}$ | $\frac{1835}{273312},\ \frac{25}{3648},\ \frac{788}{114827}$ | 0.014700317437... |
| 12 | $\varphi_{13,1}^\sharp,\ \varphi_{13,3}^\sharp,\ \varphi_{12,1}$ | $\frac{142}{24609},\ \frac{280499}{47909472}$ | 0.012465096843... |
| 13 | $\varphi_{14,1}^\sharp,\ \varphi_{14,3}^\sharp,\ \varphi_{13,1}$ | $\frac{2141}{427140},\ \frac{29177}{5773964}$ | 0.010703841143... |
| 14 | $\varphi_{15,1}^\sharp,\ \varphi_{15,3}^\sharp,\ \varphi_{14,1}$ | $\frac{1147}{261000},\ \frac{430393}{97694100}$ | 0.009291352789... |

对 $\frac1{12}<t\leqslant\frac3{34}$ 有 $\theta^\star(t)=\varphi_{3,2}^\sharp(t)=(168-1104t)/25$，对 $\frac3{34}<t\leqslant\frac{17}{190}$ 有 $\theta^\star(t)=6-36t$，而对 $\frac{17}{190}<t\leqslant\frac12$ 有 $\theta^\star(t)=(P_w-t)/\kappa_w$，其中 $P_w:=1-\lambda_w+\kappa_w$，而 $w$ 是表 6 中使 $t$ 落在其区间端点处 $1-\lambda_w-\kappa_w(U-1)$ 的值之间的那个字，只是当 $t\geqslant\frac9{20}$ 时 $\theta^\star(t)=2-2t$。对 $\frac{17}{190}<t\leqslant\frac{41}{191}$ 出现十六个字，即从 BABAABAAA 到 ABABAAA 的那些；$t$ 在 $\frac1{20}$ 与 $\frac{41}{191}$ 之间的二十一个范围的端点是数 $\frac1{20},\frac3{55},\frac3{52},\frac1{12},\frac3{34},\frac{17}{190},\frac5{54},\frac5{166},\frac5{46},\frac4{33},\frac{17}{132},\frac{41}{300},\frac9{64},\frac7{47},\frac{11}{72},\frac{11}{68},\frac16,\frac{93}{544},\frac5{28},\frac8{41},\frac{17}{83}$ 与 $\frac{41}{191}$。由引理 10.2(ii) 的公式，$1/(t\theta^\star(t))$ 在 $(0,\frac{41}{191}]$ 上的积分等于 (A.1) 中二十一个对数项（按 $t$ 递减的次序）与诸数 $\Lambda_D^\dagger$（$D\geqslant4$）之和，其中每个 $\Lambda_D^\dagger$ 是范围 $(p_{D+1},p_D]$ 的贡献；也就是说它等于 $\Lambda^\star$。若以 $\theta_\circ^\star$ 代替 $\theta^\star$（即去掉定义 A.25 中 (g) 的诸数），则 $(p_{D+1},p_D]$ 的贡献将是 $\Lambda_D^\sharp$。若去掉 (f) 与 (g) 中的数，则当 $D\geqslant4$ 时对 $1/(D^2+2D+2)<t\leqslant p_D$ 有 $\theta^\star(t)=(D+1)(1-Dt)$、对 $p_{D+1}<t\leqslant1/(D^2+2D+2)$ 有 $\theta^\star(t)=\varphi_{D,0}(t)$，而 $(p_{D+1},p_D]$ 的贡献将是 $\Lambda_D^\star$；若只有帐篷函数，则其贡献为 $\Lambda_D$。

以 $\varsigma^\star$ 代替 $\varsigma$，§2.2 的启发式论证（在点 $z_0$ 处改变区制）给出常数
$$2+\log\frac{1-z_0}{z_0}+2\int_0^{2z_0}\frac{dt}{t\,\theta^\star(t)}.$$

它关于 $z_0$ 的导数是 $z_0^{-1}\big(2/\theta^\star(2z_0)-1/(1-z_0)\big)$。函数 $\theta^\star$ 非增，且其每个线性片段的斜率都小于 $-1$（当 $t>\frac{41}{191}$ 时，这些片段是表 6 中以 B 开头的那些字所对应直线的反函数，以及 $t\geqslant\frac9{20}$ 时的 $2-2t$），故 $\theta^\star(t)+t$ 递减。由于 $\theta^\star(\frac{41}{191})=\frac{341}{191}$，可知当 $t<\frac{41}{191}$ 时 $\theta^\star(t)>2-t$，而当 $t>\frac{41}{191}$ 时 $\theta^\star(t)<2-t$；也就是说，当 $u<\frac{41}{382}$ 时 $2/\theta^\star(2u)<1/(1-u)$，而当 $u>\frac{41}{382}$ 时不等号反向。于是该常数在 $z_0=\frac{41}{382}$ 处最小，那里它等于 $C_0^\star$。若像 §8 那样在 $z_0=\frac1{10}$ 处改变区制，则得到 $2+\log9+2\int_0^{1/5}dt/(t\theta^\star(t))=6.220804\ldots$。在下面的势函数中，区制改变取在点 $z_0<\frac{13}{120}$ 处（引理 A.30），故引理 6.1 以 $W\leqslant X^{1/9}$ 应用。

**引理 A.27.** 设 $k\geqslant5$。

(i) 设 $p_1(k)$ 为 $3k$ 与命题 A.15 中关于 $k$ 可容许的那些字 $w\in W$ 的数 $p_1$ 的最大者。在 §4 的情形中，设 $0<\omega<1/k$，并假设 $m\leqslant X$ 且 $m$ 的每个素因子都落在 $(p_1(k),X^{\omega}]$ 中。则对每个 $\varepsilon>0$ 有 $\mathcal S\ll X^{1-\varsigma^\star(U,\vartheta)+10\omega+\varepsilon}$，其隐含常数至多 $c(k,\varepsilon)^J$，其中 $c(k,\varepsilon)$ 只依赖于 $k$ 与 $\varepsilon$。

(ii) 函数 $\varsigma^\star$ 关于 $\vartheta$ 非增且上半连续，并且 $\varsigma^\star\leqslant\frac12$。函数 $\sigma_k$ 在 $[1,\frac12k]$ 上非增且左连续。

(iii) 对 $\frac32\leqslant\theta\leqslant\min\{\frac94,\frac k2\}$ 有 $\sigma_k(\theta)\geqslant\frac16(3-\theta)$。此外 $\frac18\leqslant\sigma_k(\frac94)\leqslant\frac{271}{1944}$，故对 $0<t\leqslant\frac18$ 有 $\theta_k(t)\geqslant\frac94$。

*证明.* (i) 数 $1-\frac12U$ 是引理 4.3(i) 所节省的指数，(b) 中的数是引理 A.14 的那些，(c) 中的数是推论 A.10 的那些，而由命题 A.15 的最后一个断言，当 $U\leqslant k\vartheta$ 时 (d) 中的数至多是命题 A.15 的那些。(f) 中的数是推论 A.18 的那些；其关于 $m$ 的素因子的假设成立，因为 $p_1(k)\geqslant3k$。(e) 中的数：设 $\beta_D^*\geqslant0$，并令 $f(\beta)$ 为 (e) 中的最小值。若 $\beta=0$，则 $G_2=E_1$ 且 $G_1\leqslant E_2$，故 $f(0)/(D(D+1))$ 不超过 (c) 中的数，而后者被计入，因为 $U/(D+1)+\vartheta\leqslant(D+\vartheta)/(D+1)<1$。若 $0<\beta<\beta_D^*$，则 $f(\beta)/(D(D+1))\leqslant\varrho_\beta$，且由于 $f$ 连续，推论 A.13 对小的 $\varepsilon$ 适用；其假设 $J\leqslant X^{\varepsilon/2}$ 对大 $X$ 成立，因为 $m$ 的素因子超过 $p_1(k)\geqslant11$ 且 $m\leqslant X$。引理 4.3(i) 中的因子 $\log(2qm)\ll\log X$，因为 $q\leqslant m^k$ 且 $m\leqslant X$。(g) 中的数同样地是推论 A.24 的那些：若 $0<\beta<1-U/(D+1)-\vartheta$，则对小的 $\varepsilon$ 该推论适用，其关于 $m$ 的素因子的假设成立，因为 $p_1(k)\geqslant3k$；(g) 中的最小值是 $\beta$ 的连续函数，故可从内部逼近区间的端点（若区间为单点 $\beta=0$，则 $E_6'=0$）。对给定的 $k$ 与 $\varepsilon$ 只涉及有限多个估计；由连续性，在 (e) 与 (g) 中取有限多个 $\beta$ 即可。

(ii) (b)–(g) 中每个数关于 $\vartheta$ 非增，且当 $\vartheta$ 减小时，(c)–(g) 诸数所附的条件仍成立；在 (e) 中 $G_i,E_3,E_4$ 与 $\beta_D^*$ 随 $\vartheta$ 减小，而在 (g) 中最小值中的各项与端点 $1-U/(D+1)-\vartheta$ 也随 $\vartheta$ 减小。把其中一个数看作 $(U,\vartheta)$ 的函数，在未被计入或为负处取值为 0。在情形 (b) 中，由其为 0 与若干线性函数的最小值之较大者的定义，该函数连续。在情形 (c) 中它连续，因为当 $U/(D+1)+\vartheta=1$ 时 $E_3=-(D+1)\vartheta\leqslant0$。在情形 (d)–(g) 中，它是某个闭集上连续函数的正部、并在该集之外为 0，故上半连续；在 (e) 与 (g) 中，关于其端点连续依赖于 $(U,\vartheta)$ 的 $\beta$ 区间取最大值仍连续；在 (f) 中条件 $U/(D+1)+\vartheta<1$ 可以换成 $U/(D+1)+\vartheta\leqslant1$，因为等号情形下 $E_6=0$。因此 $\varsigma^\star$ 上半连续。(a)–(g) 中的数分别小于 $\frac12$、至多 $\frac14$、至多 $\frac1{12}$、小于 $1-\lambda_w\leqslant\frac12$、至多 $2/(D(D+1))\leqslant\frac16$、至多 $\frac1{12}$，以及至多 $2/(D(D+1))\leqslant\frac18$（因 (g) 中 $1-U/(D+1)\leqslant\frac12$）。若 $1<\theta<\theta'$，则 $\sigma_k(\theta')\leqslant\inf_{U\leqslant\theta}\varsigma^\star(U,\theta'/k)\leqslant\sigma_k(\theta)$。最后，设 $\theta_n\uparrow\theta$（$\theta>1$），并设 $1<U\leqslant\theta$。则 $U_n:=\min\{U,\theta_n\}$ 趋于 $U$，且 $\limsup\sigma_k(\theta_n)\leqslant\limsup\varsigma^\star(U_n,\theta_n/k)\leqslant\varsigma^\star(U,\theta/k)$。对 $U$ 取下确界得 $\lim\sigma_k(\theta_n)\leqslant\sigma_k(\theta)$，而反向不等式由 $\sigma_k$ 非增得到。

(iii) 设 $\frac32\leqslant\theta\leqslant\min\{\frac94,\frac k2\}$，置 $\vartheta:=\theta/k$，并设 $1<U\leqslant\theta$；则 $\vartheta\leqslant\frac12$。若 $U\leqslant\frac32$，则 $\varsigma^\star(U,\vartheta)\geqslant1-\frac12U\geqslant\frac14\geqslant\frac16(3-\theta)$。若 $U>\frac32$，则 $\frac14(U-\vartheta)\geqslant\frac14$ 且 $\frac12(1-\vartheta)\geqslant\frac14\geqslant\frac16(3-U)$，故 $s_1(U,\vartheta)=\frac16(3-U)\geqslant\frac16(3-\theta)$。这证明了第一个断言，它给出 $\sigma_k(\frac94)\geqslant\frac18$，因为 $\frac94\leqslant\frac12k$。由 (ii) 与引理 A.26(ii)，有 $\sigma_k(\frac94)\leqslant\varsigma^\star(\frac94,\frac4{9k})\leqslant\varsigma^\star(\frac94,0)\leqslant\varsigma^\star(\frac94)$，而后者的值为 $\frac{271}{1944}$，即字 ABAABAAA 的直线（表 6）在 $\frac94$ 处的值。最后一个断言由 $\theta_k$ 的定义得到。 $\square$

$\theta_k$ 的下界由下述引理给出，其中各估计被排成一条链。它的最后两部分涉及从 $v$ 开始的一步的端点 $v/(1-\theta_k(2v)/k)$（见 §A.6）。

**引理 A.28（链）。** 设 $k\geqslant5$ 且 $t>0$，并设 $0\leqslant\vartheta\leqslant\frac12$。令 $I_0:=(1,2-2t]$；对满足 $1\leqslant j\leqslant k-2$ 且 $2^{j+1}t\leqslant1$ 的整数 $j$，令
$$I_j:=\big[j\vartheta+2^{j+1}t,\ j+2-(2^{j+2}-2)t\big];$$
并对满足 $3\leqslant D\leqslant k-1$ 且 $t_D:=D(D+1)t\leqslant1$ 的整数 $D$，令 $T_D:=[l_D,r_D]$（我们称这些区间为帐篷），其中
$$l_D:=\frac12\big((D+1)t_D+(D-1)\vartheta\big),$$
$$r_D:=\min\Big\{\frac{(D+1)\big(D-1-t_D-(2D-1)\vartheta\big)}{D-2},\ (D+1)\Big(1-\frac{t_D+(3D-1)\vartheta}{2D-2}\Big),\ D+1-t_D-D\vartheta\Big\}.$$
对满足 $3\leqslant D\leqslant k-1$ 的整数 $D$，令 $M_D:=[(D+1)\mu_D^-,(D+1)\mu_D^+]$，其中记 $T:=D(D+1)t$，
$$\mu_D^-:=\max\Big\{T-1+D\vartheta,\ D\vartheta,\ T-\frac{D-1}{D}+(D+1)\vartheta,\ \frac{D(T-1+D\vartheta)}{D-1},\ \frac{T+(2D-1)\vartheta}{3},\ \frac{(D-1)T-D+(D^2-D+1)\vartheta}{D-3}\Big\},$$
$$\mu_D^+:=\min\Big\{\frac{2D-2-DT-(3D-1)\vartheta}{D-2},\ 2-T-\frac{(2D-1)\vartheta}{D-1},\ \frac{D(2-T-\vartheta)}{D+1},\ \frac{D-1-T-(3D-1)\vartheta}{D-2},\ \frac{D-T-(2D-1)\vartheta}{D-1},\ \frac{D(1-\vartheta)}{D+1},\ 1-\frac{T+(3D-1)\vartheta}{2D-2},\ 1-\frac{T+D\vartheta}{D+1}\Big\};$$

对 $D=3$，$\mu_3^-$ 的最后一项略去；且若 $2T+7\vartheta>3$，则 $M_3:=\varnothing$。对满足 $3\leqslant D\leqslant k-2$ 与 $t_D\leqslant1$ 的整数 $D$，以及 $\iota\in\{1,2\}$，若 $(D+3)\vartheta\leqslant\frac14$，令 $Q_{D,\iota}:=[\max\{l_D,D-\frac12\},r_{D,\iota}^Q]$，否则令 $Q_{D,\iota}:=\varnothing$，其中记 $\varkappa:=\varkappa_\iota$，
$$r_{D,\iota}^Q:=\min\Big\{\frac{(D+1)\big(D-1-t_D-(2D-1)\vartheta\big)}{D-2},\ (D+1)\Big(1-\vartheta-\frac{t_D}{2D-1}\Big),\ \frac{(D+1)\big(D+1-(\iota+2)\varkappa-t_D-(D+1+2(\iota+1)\varkappa D)\vartheta\big)}{D+1-2(\iota+1)\varkappa}\Big\}.$$
对满足 $3\leqslant D\leqslant k-2$ 的整数 $D$ 与 $\iota\in\{1,2\}$，若 $(D+3)\vartheta\leqslant\frac14$ 则令 $N_{D,\iota}:=[l_D^N,r_{D,\iota}^N]$，否则令 $N_{D,\iota}:=\varnothing$，其中 $l_D^N:=\frac12(D+1)(1+(D-1)\vartheta)$，而 $r_{D,\iota}^N$ 为下列十四个数中的最小者
$$\frac{x_0+x_\beta L+x_\vartheta\vartheta-T}{-x_U}\qquad(L\in\{0,T-1\}),$$
对定义 A.25 的 (g) 中最小值里除 $1+\beta$ 外的七个项 $x_0+x_UU+x_\beta\beta+x_\vartheta\vartheta$ 各取一对，即对该 $D$ 与 $\iota$ 下的 $G_1,G_3,E_5',E_6',E_7,E_8$ 与 $E_9$。此外，对满足 $0\leqslant J\leqslant k-2$ 且 $2^{J+1}t\leqslant1$ 的整数 $J$，置 $R_J(t):=J+2-(2^{J+2}-2)t$。最后，对每个关于 $k$ 可容许的字 $w\in W$，若 $\vartheta\leqslant\vartheta_w$，置 $P_w:=1-\lambda_w+\kappa_w$ 与 $(\gamma_1,\delta_1):=(\kappa_w,\frac12)$；并且，若 $c:=k-E_w+1$ 满足 $\kappa_wc\geqslant1$，置 $(\gamma_2,\delta_2):=(\kappa_w-\frac1{2c},\frac{k}{2c})$；对使 $(\gamma_\nu,\delta_\nu)$ 有定义的指标 $\nu$，令
$$P_{w,\nu}:=\big[1+c_w\vartheta,\ R_{w,\nu}(t)\big],\qquad\text{其中}\ R_{w,\nu}(t):=\frac{P_w-t-\delta_\nu\vartheta}{\gamma_\nu}.$$

(i) 满足 $1<U\leqslant k\vartheta$ 的数 $U$ 使 $\varsigma^\star(U,\vartheta)\geqslant t$，当且仅当它落在上述某个区间中。因此，若 $\theta:=k\vartheta>1$，则 $\sigma_k(\theta)\geqslant t$ 当且仅当这些区间覆盖 $(1,\theta]$。

(ii) 设 $J$ 如上。则 $I_0\cup\cdots\cup I_J\supseteq(1,R_J(t)]$。

(iii) 设 $\theta:=k\vartheta>1$。令 $J_0$ 或为某个如上 $J$ 的 $(1,R_J(t)]$，或为某个 $c_w=0$ 的区间 $P_{w,\nu}$；并令 $J_1,\ldots,J_m$（$m\geqslant0$）为 $P_{w,\nu},T_D,M_D,Q_{D,\iota}$ 与 $N_{D,\iota}$ 型（在它们有定义时）的区间。假设对 $1\leqslant i\leqslant m$，$J_i$ 的左端点不超过 $J_{i-1}$ 的右端点，且 $\theta$ 不超过 $J_m$ 的右端点。则 $\sigma_k(\theta)\geqslant t$，从而 $\theta_k(t)\geqslant\theta$。我们称这样的序列为一条链。

(iv) 固定一条链中各区间的类型，即诸数 $J$、诸字 $w$ 与指标 $\nu$、帐篷与区间 $M_D$ 的次数 $D$、以及区间 $Q_{D,\iota}$ 与 $N_{D,\iota}$ 的配对 $(D,\iota)$（按其次序），并假设没有区间 $Q_{D,\iota}$ 直接接在区间 $(1,R_J(t)]$ 之后。则 (iii) 中关于 $\vartheta$ 的每个条件，连同区间 $P_{w,\nu}$ 的条件 $\vartheta\leqslant\vartheta_w$、区间 $Q_{D,\iota}$ 与 $N_{D,\iota}$ 的条件 $(D+3)\vartheta\leqslant\frac14$，以及当 $M_3$ 出现时的条件 $2T+7\vartheta\leqslant3$，都等价于有限多个形如 $\vartheta\leqslant a_1-a_2t$ 的条件，其中实数 $a_1$ 与 $a_2\geqslant0$ 不依赖于 $t$ 与 $\vartheta$。令 $\hat\theta(t)$ 为 $\frac12k$ 与 $k$ 乘以相应于这些条件的数 $\min\{a_1,1\}-a_2t$ 中最小者的较小者。则对每个使这些类型可容许（即对所出现的数 $J$ 有 $2^{J+1}t\leqslant1$，对帐篷 $T_D$ 与区间 $Q_{D,\iota}$ 有 $t_D\leqslant1$）的 $t>0$，有 $\theta_k(t)\geqslant\hat\theta(t)$。在这样的 $t$ 的每个区间上，函数 $\hat\theta$ 凹、分段线性且非增，而 $t\mapsto t/(1-\hat\theta(t)/k)$ 为正且非减。

(v) 设 $I$ 是这样的区间，且设 $0<a<b$ 使 $[2a,2b]\subseteq I$。则
$$\frac{v}{1-\theta_k(2v)/k}\geqslant\frac{a}{1-\hat\theta(2a)/k}\qquad(a\leqslant v\leqslant b).$$

*证明.* (i) 由于 $t>0$，定义 A.25 中 (a) 里的数 $0$ 无关紧要；只需证明所列每个区间都是这样的 $U>1$ 之集：在该处定义中另一个数被计入且至少为 $t$。对 $I_0$ 与数 $1-\frac12U$ 这是显然的。对 $I_j$ 与 $s_j(U,\vartheta)$，它由 (A.9) 得出，因为那里的条件 $2^jt\leqslant1-\vartheta$ 由 $2^{j+1}t\leqslant1$ 蕴涵（因 $\vartheta\leqslant\frac12$）。对 $T_D$ 与该 $D$ 对应的 (c) 中的数，不等式 $U\geqslant l_D$ 等价于 $E_1\geqslant t_D$，而 $U\leqslant r_D$ 等价于 $\min\{E_2,E_3,E_4\}\geqslant t_D$；此外 $E_3\geqslant t_D>0$ 蕴涵 $U/(D+1)+\vartheta<1$，而 $\min\{1,E_1,\ldots,E_4\}\geqslant t_D$ 要求 $t_D\leqslant1$。对 $P_{w,\nu}$ 与 (d) 中第 $\nu$ 个数，条件 $\vartheta\leqslant\vartheta_w$ 与 $U\geqslant1+c_w\vartheta$ 正是 (d) 的条件；并且由于 $U\leqslant k\vartheta$，该数与 $t$ 之间的不等式读作 $\gamma_\nu U\leqslant P_w-t-\delta_\nu\vartheta$，即 $U\leqslant R_{w,\nu}(t)$；这里 $\gamma_\nu>0$，因为 $\gamma_2\geqslant\frac12\kappa_w$。对 $M_D$ 与该 $D$ 对应的 (e) 中的数，令 $U_1:=U/(D+1)$。(e) 中的最大值可达到，故该数被计入且至少为 $t$，当且仅当存在满足 $0\leqslant\beta\leqslant\beta_D^*$ 的 $\beta$ 使 $1+\beta\geqslant T$、$G_1\geqslant T$、$G_2\geqslant T$、$G_3\geqslant T$，并且 $E_3\geqslant T$、$E_4\geqslant T$。就 $\beta$ 解出后，这些条件说的是：$\beta$ 至少是 $0$、$T-1$ 与 $T-2U_1+(D-1)\vartheta$ 这三个数中的每一个，至多是 $1-\frac{D}{D+1}U_1-\vartheta$ 与 $U_1-D\vartheta$ 这四个数（其最小者为 $\beta_D^*$）、由 $G_1\geqslant T$ 得来的数 $((D-1)(1-U_1)+U_1-(3D-1)\vartheta-T)/(D-1)$、以及由 $G_3\geqslant T$ 得来的数 $(1+(D-1)(1-U_1)-(2D-1)\vartheta-T)/(D-2)$ 中的每一个。这样的 $\beta$ 存在，当且仅当三个下界中的每一个都不超过四个上界中的每一个。这十二个不等式以及 $E_3\geqslant T$、$E_4\geqslant T$ 关于 $U_1$ 都是线性的。对 $D\geqslant4$，其中六个说明 $U_1$ 至少是 $\mu_D^-$ 六项之一，另外八个说明 $U_1$ 至多是 $\mu_D^+$ 八项之一；例如条件 $T-1\leqslant U_1-D\vartheta$ 给出 $\mu_D^-$ 的第一项，而 $T-1\leqslant1-\frac{D}{D+1}U_1-\vartheta$ 给出 $\mu_D^+$ 的第三项。对 $D=3$ 同样成立，只是 $T-2U_1+2\vartheta$ 与由 $G_3\geqslant T$ 所得界之间的不等式不含 $U_1$，它读作 $2T+7\vartheta\leqslant3$。因此 (e) 中的数被计入且至少为 $t$，恰好当 $U\in M_D$。对 $Q_{D,\iota}$ 与该 $D,\iota$ 对应的 (f) 中的数，不等式 $U\geqslant l_D$ 等价于 $E_1\geqslant t_D$，而 $r_{D,\iota}^Q$ 的三项分别是使 $E_2\geqslant t_D$、$E_6\geqslant t_D$ 与 $E_5\geqslant t_D$ 的最大数 $U$；此外 $E_6\geqslant t_D>0$ 蕴涵 $U/(D+1)+\vartheta<1$，(f) 的另外两个条件是 $U\geqslant D-\frac12$ 与 $(D+3)\vartheta\leqslant\frac14$，而 $t_D\leqslant1$ 的要求与帐篷情形相同。对 $N_{D,\iota}$ 与该 $D,\iota$ 对应的 (g) 中的数，上述七个项 $X$ 的每一个都满足 $x_U<0$ 与 $x_\beta<0$。因此 (g) 中的最大值至少为 $T$，当且仅当七个项在 $\beta=\max\{0,T-1\}$（使 $1+\beta\geqslant T$ 的最小 $\beta$）处都至少为 $T$；(g) 的条件 $\beta\leqslant1-U/(D+1)-\vartheta$ 随后由 $E_6'\geqslant T>0$ 推出，后者还给出 $U/(D+1)+\vartheta<1$。由于各项随 $\beta$ 递减，这成立当且仅当它们在 $\beta=0$ 与 $\beta=T-1$ 处都至少为 $T$，即当且仅当 $U\leqslant r_{D,\iota}^N$；(g) 的另外两个条件是 $U\geqslant l_D^N$ 与 $(D+3)\vartheta\leqslant\frac14$。(i) 的第二个断言由此推出，因为 $\theta\leqslant\frac12k$，而 $\sigma_k(\theta)\geqslant t$ 意味着对 $1<U\leqslant\theta$ 有 $\varsigma^\star(U,\vartheta)\geqslant t$。

(ii) 我们对 $J$ 作归纳；$J=0$ 时断言显然，因为 $R_0(t)=2-2t$。设 $J\geqslant1$。则 $2^Jt\leqslant1$，且由归纳假设，区间 $I_0,\ldots,I_{J-1}$ 覆盖 $(1,R_{J-1}(t)]$。区间 $I_J$ 止于 $R_J(t)$，其起点不超过 $R_{J-1}(t)$，即 $J\vartheta\leqslant J+1-(2^{J+2}-2)t$：当 $J=1$ 时这读作 $\vartheta\leqslant2-6t$，而此式

在 $t\leqslant\frac14$ 时成立；且对 $J\geqslant2$，右端至少为 $J-1+2t$，因为 $2^{J+1}t\leqslant1$，而 $J\vartheta\leqslant\frac12J\leqslant J-1$。

(iii) 由 (ii)，每个区间 $(1,R_J(t)]$ 都包含在 $I_0\cup\cdots\cup I_J$ 中，而满足 $c_w=0$ 的区间 $P_{w,\nu}$ 从 1 开始。按假设，每个 $i\geqslant1$ 的 $J_i$ 都从不超过其前驱右端点的一点开始；故对 $i$ 归纳可知，$J_0,\ldots,J_i$ 的并包含从 1（不含）到这些区间的右端点中最大者为止的区间（一个区间可以是空的，但此时它的右端点小于其左端点，该步是平凡的）。于是所有这些区间的并包含 $(1,\theta]$，而 (i) 与 (ii) 给出该断言。

(iv) (iii) 中的每个左端点都是有限多个项 $\lambda_0+\lambda_1t+\lambda_2\vartheta$ 中的最大者，而每个右端点都是有限多个项 $\rho_0-\rho_1t-\rho_2\vartheta$ 中的最小者，其中系数为实数；于是左端点与右端点之间、或 $\theta$ 与右端点之间的条件，等价于各个项之间的条件。由定义可以读出：$\lambda_1,\lambda_2,\rho_1\geqslant0$ 且 $\rho_2>0$，只有两个例外：右端点 $R_J(t)$ 有 $\rho_2=0$，而 $P_{w,\nu}$ 的左端点 $1+c_w\vartheta$ 有 $\lambda_2=c_w$；对右端点 $R_{w,\nu}(t)$，注意 $\gamma_\nu$ 与 $\delta_\nu$ 为正。对帐篷与区间 $M_D$ 的左端点有 $\lambda_2>0$，$N_{D,\iota}$ 的左端点 $l_D^N$ 亦然；$Q_{D,\iota}$ 的左端点含 $l_D$ 的各项以及项 $D-\frac12$，对后者 $\lambda_1=\lambda_2=0$。$r_{D,\iota}^N$ 的各项满足 $\rho_1=D(D+1)/(-x_U)$ 或 $\rho_1=(1-x_\beta)D(D+1)/(-x_U)$，且 $\rho_2=x_\vartheta/x_U>0$，因为每个 $x_\vartheta$

为负。因此，左端点的一项与右端点的一项之间的条件可写成

$$(\lambda_2+\rho_2)\vartheta\leqslant\rho_0-\lambda_0-(\lambda_1+\rho_1)t,$$

其中 $\lambda_2+\rho_2>0$：若 $\rho_2=0$，则右端点是 $R_J(t)$，而左端点属于某个帐篷、某个区间 $\mathcal{M}_D$ 或 $\mathcal{N}_{D,\iota}$，或属于某个满足 $c_w>0$ 的区间 $\mathcal{P}_{w,\nu}$，因为 $\mathcal{J}_0$ 的左端点没有被比较，且 $(1,R_J(t)]$ 之后不接任何区间 $\mathcal{Q}_{D,\iota}$。$\theta=k\vartheta$ 与右端点的一项之间的条件可写成 $(k+\rho_2)\vartheta\leqslant\rho_0-\rho_1t$。所以所有这些条件都具有 $\vartheta\leqslant a_1-a_2t$ 的形式，其中 $a_2\geqslant0$；条件 $\vartheta\leqslant\vartheta_w$、$(D+3)\vartheta\leqslant\frac14$ 与 $2T+7\vartheta\leqslant3$ 也是如此，因为最后一个中 $T=12t$。例如，条件 $l_{D_1}\leqslant R_J(t)$ 可写成

$$\vartheta\leqslant\frac{2(J+2)}{D_1^2-1}-\frac{t}{D_1-1}\Big(\frac{2(2^{J+2}-2)}{D_1+1}+D_1(D_1+1)\Big),$$

而这里的数 $a_1=2(J+2)/(D_1^2-1)$ 可能超过 $1$。对于 $(1,R_J(t)]$ 之后的区间 $\mathcal{P}_{w,\nu}$，条件 $1+c_w\vartheta\leqslant R_J(t)$ 可写成 $c_w\vartheta\leqslant J+1-(2^{J+2}-2)t$；条件 $\theta\leqslant R_{w,\nu}(t)$ 可写成 $(k\gamma_\nu+\delta_\nu)\vartheta\leqslant P_w-t$；而条件 $l_{D_1}\leqslant R_{w,\nu}(t)$ 可写成

$$\bigl(\tfrac12\gamma_\nu(D_1^2-1)+\delta_\nu\bigr)\vartheta\leqslant P_w-\bigl(1+\tfrac12\gamma_\nu D_1(D_1+1)^2\bigr)t.$$

对于帐篷之间的条件 $l_{D+1}\leqslant r_D$ 与 $\theta\leqslant r_D$，有 $a_1<1$：$r_D$ 的三项满足 $\rho_2\geqslant3$ 且 $\rho_0\leqslant\rho_2+1$，而 $l_{D+1}$ 满足 $\lambda_0=0$ 且 $\lambda_2=\frac12(D+2)D\geqslant4$，于是对第一个条件有 $a_1=\rho_0/(\lambda_2+\rho_2)\leqslant(\rho_2+1)/(\rho_2+4)$，对第二个条件有 $a_1=\rho_0/(k+\rho_2)<1$。由于 $\min\{a_1,1\}-a_2t\leqslant a_1-a_2t$，数 $\theta:=\hat\theta(t)$ 满足 (iii) 的所有条件，且 $\theta\leqslant\frac12k$；所以当 $\hat\theta(t)>1$ 时有 $\theta_k(t)\geqslant\hat\theta(t)$，否则有 $\theta_k(t)\geqslant1\geqslant\hat\theta(t)$。$\frac12$ 与有限多个形如 $\min\{a_1,1\}-a_2t$（$a_2\geqslant0$）的函数的最小值是凹的、分段线性的且非增的。最后，

$$\frac{t}{1-\hat\theta(t)/k}=\min\Big\{2t,\ \min\frac{t}{1-\min\{a_1,1\}+a_2t}\Big\},$$

其中内层最小值取遍满足 $1-\min\{a_1,1\}+a_2t>0$ 的那些条件（其余条件不影响 $\hat\theta(t)$，因为 $\hat\theta(t)\leqslant\frac12k$）；右端每个函数对 $t>0$ 都是正的非降函数，因为 $1-\min\{a_1,1\}\geqslant0$。

(v) 设 $a\leqslant v\leqslant b$。由 (iv)，我们有 $\theta_k(2v)\geqslant\hat\theta(2v)$；又因 $\theta_k(2v)\leqslant\frac12k$，(v) 中不等式的左端至少为 $v/(1-\hat\theta(2v)/k)$。由 (iv)，这个数至少等于它在 $v=a$ 处的值。$\square$

#### A.4. 势函数（Potentials）

在 §8 中，势函数 $\mathcal{G}$ 通过引理 8.1 进入归纳论证，而那里的证明依赖于它的特殊形状、$\Theta$ 的容许性以及假设 $k\geqslant37$。在本附录中，还使用了另外两个势函数，对一切 $k\geqslant6$ 都适用。因此我们先记录当 $k<37$ 时 §§3–9 中要用到的东西，然后分离出命题 8.3 所依赖的势函数的性质（引理 A.30）。

**$k$ 的范围。** 设 $k\geqslant6$。§§3–7 与 §9 是为 $k\geqslant37$ 以及为对 $k$ 容许的数 $\Theta$ 而写的。除 §8 以及 §9.2 中对那一节势函数的求值之外，$\Theta$ 的容许性用在了 (3.1)、引理 4.5、推论 5.2 与引理 6.1 中，最后一处是通过不等式 $\Theta\leqslant\frac12k$。假设 $k\geqslant37$ 只用在下列地方：§9.1 中的不等式 $s>4.19k\geqslant4k+1$，它要求 $k\geqslant6$；命题 9.2 证明中的不等式 $s>4.19k\geqslant2k+3$，它在下面并不需要；定理 2.5 之后及其证明中的不等式 $\varrho^\dagger>1.5$，它要求 $k\geqslant27$，同样也不需要（见定理 A.36 的证明）；以及不等式 $h_k\leqslant\frac15$，定理 2.3 的第二个断言依赖于它。这些节中引用的本文之外的结果对 $k\geqslant6$ 成立：[11, Theorem 2.2] 对 $k\geqslant6$ 与一切实阶 $t\geqslant4$ 陈述，且带有任意权，因此 (7.1) 如 §7 所解释的那样可用；§4 对 $k\geqslant3$ 成立；而 §9.1 及以下所引用的 [7, 8, 34] 的结果在那里用于 $k\geqslant4$。在 §8 中，两个假设还在另外若干处被用到；该节由下面的引理 A.30 代替。

**参数。** 设 $\Theta$ 为实数，满足 $1<\Theta\leqslant\frac12k$ 且 $\sigma_k(\Theta)>0$。代替 (3.1)，我们假设

$$0<\delta_0<\tfrac{1}{40},\qquad 0<\varepsilon_2\leqslant\min\{\tfrac{1}{100},\delta_0\},\qquad 0<\gamma\leqslant\frac{1}{100k},\qquad 0<\varepsilon\leqslant\tfrac14\delta_0\sigma_k(\Theta);\tag{A.52}$$

于是 $\sigma(\Theta)$ 被 $\frac12\sigma_k(\Theta)$ 代替，而条件 $\delta_0<\frac12(1-\eta_k(\Theta))$ 被略去。其他参数按 §3.1 选取；特别地 (3.2) 成立，并且我们另外假设 $\eta\leqslant\gamma\varepsilon/(4k)$。在这些参数下，推论 5.2 对 $1<\theta\leqslant\Theta$ 成立，其中以 $\sigma_k(\theta)$ 代替 $(1-\eta_k(\theta))\sigma(\theta)$，对每个素因子都落在 $(p_1(k),X^{\varepsilon/(16k)}]$ 中的模数 $m$ 成立，其中 $p_1(k)$ 如引理 A.27(i)；这覆盖了引理 6.1 中所用的那些 $d\in\mathcal{D}$，因为它们的素因子都可用，从而当 $P$ 很大时它们超过 $p_0=L^3>p_1(k)$，而在那里它们至多为 $R=P^\eta\leqslant X^{\eta/(4\gamma)}\leqslant X^{\varepsilon/(16k)}$。的确，若 $m\leqslant X^{\theta/k}$，且 $q$ 是 $m^k$ 的一个满足 $q>X$ 的因子，则 $\vartheta\leqslant\theta/k\leqslant\frac12$ 且 $1<U\leqslant k\vartheta\leqslant\theta$，于是由引理 A.27(ii) 有 $\varsigma^\star(U,\vartheta)\geqslant\varsigma^\star(U,\theta/k)\geqslant\sigma_k(\theta)$；而引理 A.27(i)（取 $\omega=\varepsilon/(16k)$、并以 $\frac12\varepsilon$ 代替 $\varepsilon$）在证明中代替引理 4.5，因为 $10\omega<\frac12\varepsilon$。引理 A.27(i) 中的隐含常数至多为 $c(k,\varepsilon)^J$，如 §4 中那样，其中 $J$ 是 $m$ 的素因子个数：该引理取引理 4.3 与 A.14、推论 A.10 与 A.13、命题 A.15 中各指数中的最大者；在引理 A.14、推论 A.13 与命题 A.15 的证明中，数 $J$ 只通过形如 $c(k,\varepsilon)^J$ 的常数进入，而在引理 A.8、A.9 与推论 A.10 的证明中，它只通过等价整数类的个数 $(6k^5)^J$、常数 $C_1'=4k^J(k+1)^J$、引理 A.8 中的因子 $u^J$ 与 $d(r_2)\leqslant(k+1)^J$，以及只依赖于 $k$ 的因子进入，所有这些因子都只升到至多为 $1$ 的正幂（数 $(6k^5)^J$ 在引理 A.9 的根号之外以 $1$ 次幂出现）。因此，引理 6.1 对 $\frac32\leqslant\theta\leqslant\Theta$ 成立，其中以 $\sigma_k(\theta)$ 代替 $(1-\eta_k(\theta))\sigma(\theta)$。下面置

$$M(\theta):=\tfrac12(1-\delta_0)\sigma_k(\theta)\quad(1\leqslant\theta\leqslant\Theta),\qquad u_\Theta:=M(\Theta),$$
$$\theta(z):=\max\{\theta\in[1,\Theta]:\ M(\theta)\geqslant z\}\quad(0<z\leqslant\tfrac{13}{60}).$$

由引理 A.27(ii)，函数 $M$ 是正的、非增的且左连续的，并且 $M(1)=\frac14(1-\delta_0)>\frac{13}{60}$。所以 $\theta(z)$ 有定义，函数 $\theta(\cdot)$ 非增、取值于 $[1,\Theta]$，有 $M(\theta(z))\geqslant z$，且 $\theta(z)=\Theta$ 恰好当 $z\leqslant u_\Theta$。由 $\theta_k$ 的定义，我们有

$$\theta(z)=\min\{\Theta,\ \theta_k(2z/(1-\delta_0))\}\quad(0<z\leqslant\tfrac{13}{60}).\tag{A.53}$$

代替 (8.1)，我们有

$$\sigma_k(\theta(z))\geqslant2z+2\delta_0u_\Theta\geqslant2z+2\varepsilon\quad(0<z\leqslant\tfrac{13}{60}),\tag{A.54}$$

因为当 $z\geqslant u_\Theta$ 时 $\sigma_k(\theta(z))\geqslant2z/(1-\delta_0)\geqslant2z+2\delta_0z$，而当 $z<u_\Theta$ 时 $\sigma_k(\Theta)=2u_\Theta/(1-\delta_0)\geqslant2u_\Theta+2\delta_0u_\Theta$；此外由 (A.52) 有 $2\delta_0u_\Theta\geqslant\frac12\delta_0\sigma_k(\Theta)\geqslant2\varepsilon$。

**先验界。** 我们用 $(\Psi^\circ,\tau^\circ)$ 表示下列两对之一。第一种情形：$\Psi^\circ:=\Psi$ 在 $(0,\frac12]$ 上，其中 $\Psi(z)=2+\log\frac{1-z}{z}$ 如 §7 中那样，而 $\Psi^\circ(z):=1/z$ 对 $z>\frac12$，且 $\tau^\circ:=\tau_k$。第二种情形：$7\leqslant k\leqslant20$，而 $\Psi^\circ$ 与 $\tau^\circ$ 由 Vaughan 与 Wooley [38, §§9–22] 所列表的许可指数构成，具体如下。对 [38] 中 $k$ 所对应的表中记录的数，我们记 $\lambda_s=\lambda_s^{(k)}$（$3\leqslant s\leqslant S_k$）；这里

$$S_k=16,\ 20,\ 22,\ 26,\ 29,\ 32,\ 36,\ 40,\ 43,\ 47,\ 50,\ 54,\ 58,\ 62\qquad(k=7,8,\ldots,20).$$

对 $k=8$，最后一个数即 $\lambda_{20}$ 是在 [38, §10] 中通过 [38, §8] 的 $D_s$ 过程得到的；其余条目连同产生它们的迭代的参数 $\phi_1$ 一起给出（见 §A.11）。再令 $\lambda_0:=0$、$\lambda_1:=1$ 与 $\lambda_2:=2$。这些数在 [38, §2] 的意义下是许可指数：对每个 $\varepsilon'>0$ 存在 $\eta'>0$，使得方程

$$n_1^k+\cdots+n_s^k=n_{s+1}^k+\cdots+n_{2s}^k\qquad(n_i\in\mathcal{A}(Y,Z))$$

的解的个数在 $2\leqslant Z\leqslant Y^{\eta'}$ 时 $\ll Y^{\lambda_s+\varepsilon'}$。对 $s\leqslant2$ 这是平凡的，或由 Hua 引理得到，如 §7 中那样；对 $s\geqslant3$，[38, §8] 中说明所记录的数是在那里计算出的指数的上界。置

$$\Delta_s:=\lambda_s-2s+k\quad(0\leqslant s\leqslant S_k),\qquad z^{(s)}:=\tfrac12(\Delta_s-\Delta_{s+1})\quad(0\leqslant s<S_k),$$
$$\Psi_k^{\mathrm{VW}}(z):=\frac1k\min_{0\leqslant s\leqslant S_k}\Big(2s+\frac{\Delta_s}{z}\Big)\ (z>0),\qquad\tau_k^{\mathrm{VW}}:=\frac1{T_k},$$

其中 $k=7,8,\ldots,20$ 对应的数 $T_k$ 为

$$48.47,\quad 58.01,\quad 67.51,\quad 76.95,\quad 86.40,\quad 95.66,\quad 104.95,$$
$$114.19,\quad 123.40,\quad 132.60,\quad 141.78,\quad 150.95,\quad 160.07,\quad 169.18,$$

并令 $\Psi^\circ:=\Psi_k^{\mathrm{VW}}$ 且 $\tau^\circ:=\tau_k^{\mathrm{VW}}$。第一种情形我们置 $\zeta^\circ:=\frac{13}{60}$，第二种情形置 $\zeta^\circ:=\frac15$。下列事实由 §10.4 的程序以精确有理算术验证：

(V1) 序列 $(\lambda_s)_{0\leqslant s\leqslant S_k}$ 是凸的，且 $\lambda_{s+1}-\lambda_s<2$，$\Delta_{S_k}>0$；

(V2) $\lambda_k-\lambda_{k-1}\leqslant\frac85$，等价地 $z^{(k-1)}\geqslant\frac15$；

(V3) 取 $u:=k-1$，有 $\tau_k^{\mathrm{VW}}<(k-2\Delta_u)/(4u^2)$。

这里 $\Delta_s$ 以方程每侧的变量个数 $s$ 为下标；它就是 §9.1 与下文引理 A.29(iii) 中记作 $\Delta_{2s}$ 的指数，那里的下标是矩的阶 $2s$。由 (V1)，数 $\Delta_s$ 为正且递减，数 $z^{(s)}$ 为正且不随 $s$ 增大，而定义 $\Psi_k^{\mathrm{VW}}(z)$ 的最小值在 $z^{(s)}\leqslant z\leqslant z^{(s-1)}$ 时于 $s$ 处取到，其中 $z^{(-1)}:=\infty$ 且 $z^{(S_k)}:=0$；注意 $z^{(0)}=\frac12$，故 $\Psi_k^{\mathrm{VW}}(z)=1/z$ 对 $z\geqslant\frac12$ 成立。数 $T_k$ 是 $4u^2/(k-2\Delta_u)$ 的向上取整值；例如 $1/\tau_{17}=153.47\ldots$，而 $T_{17}=141.78$。

**引理 A.29.** 设 $k\geqslant6$，并设 $(\Psi^\circ,\tau^\circ)$ 如上。

(i) 函数 $\Psi^\circ$ 在 $(0,\infty)$ 上连续、递减且局部 Lipschitz 连续，并且对 $z\geqslant\frac12$ 有 $\Psi^\circ(z)=1/z$。函数 $\mathfrak{g}^\circ(z):=-z\frac{d}{dz}\Psi^\circ(z)$ 几乎处处满足 $0\leqslant\mathfrak{g}^\circ\leqslant\Psi^\circ$，且

$$\Psi^\circ(z)-\mathfrak{g}^\circ(z)\geqslant2\qquad\text{对几乎所有的 }z\in(0,\zeta^\circ].\tag{A.55}$$

特别地 $\Psi^\circ\geqslant2$ 在 $(0,\zeta^\circ]$ 上。

(ii) 设 $0<z_\ast\leqslant\frac12$。在引理 7.1 的情形下，对一切 $z=\lambda/x\geqslant z_\ast$ 有 $D(X,W)\ll P^{k\lambda\Psi^\circ(z)+\varepsilon}$。

(iii) §9.1 中 (B1) 的容许指数 $\Delta_{2w}$ 可以这样选取，使得 $\tau(k)\geqslant\tau^\circ$。

**证明.** (i) 第一种情形，$\mathfrak{g}^\circ(z)$ 在 $z<\frac12$ 时等于 $1/(1-z)$，在 $z>\frac12$ 时等于 $1/z$。所以 $\Psi^\circ-\mathfrak{g}^\circ$ 在 $z>\frac12$ 时为零，而在 $z<\frac12$ 时等于 $\Psi(z)-\frac{1}{1-z}$，后者递减，在 $z=\frac12$ 处为零，且对 $z\leqslant\frac{13}{60}$ 至少为 $2+\log\frac{47}{13}-\frac{60}{47}>2$。第二种情形设 $z^{(s)}<z<z^{(s-1)}$。则

$$\mathfrak{g}^\circ(z)=\frac{\Delta_s}{kz}\geqslant0\qquad\text{且}\qquad\Psi^\circ(z)-\mathfrak{g}^\circ(z)=\frac{2s}{k}\geqslant0,$$

并且若 $z<\frac15$，则由 (V2) 有 $s\geqslant k$。由 (V1)，每个函数 $2s+\Delta_s/z$ 都是递减的，因此它们的最小值也递减。

(ii) 第一种情形，当 $z\leqslant\frac12$ 时这是引理 7.1；当 $z\geqslant\frac12$ 时这是平凡界 $D(X,W)\leqslant X^k=P^{kx}$，因为 $k\lambda\Psi^\circ(z)=kx$。第二种情形设 $0\leqslant s\leqslant S_k$ 且 $a\in\mathcal{W}(X)$。由于 $|a(n)|\leqslant1$，$F_a$ 的 $2s$ 阶均值至多是上面展示的方程在 $n_i\in\mathcal{A}(X,R)$ 时的解的个数。所以当 $\eta$ 很小时，它在 $a$ 上一致地 $\ll X^{2s-k+\Delta_s+\varepsilon'}$，因为 $R\leqslant X^{\eta/\gamma}$；而把引理 7.1 证明中的论证以 $v=2s$ 应用，给出 $D(X,W)\ll W^{2s}X^{\Delta_s}P^{\varepsilon/2}=P^{\lambda(2s+\Delta_s/z)+\varepsilon/2}$。剩下只需选取使指数最小的 $s$。

(iii) 第一种情形这是 (B1)。第二种情形 $7\leqslant k\leqslant20$；令 $u:=k-1$，于是 $\Delta_u=\lambda_u-2u+k$。对 $1\leqslant R'\leqslant P$，$f(\cdot;P,R')$ 的 $2u$ 阶均值是上面展示的方程在 $n_i\in\mathcal{A}(P,R')$ 时的解的个数，而当 $R'\leqslant P^{\eta'}$ 时它 $\ll P^{\lambda_u+\varepsilon'}=P^{2u-k+\Delta_u+\varepsilon'}$。所以 $\Delta_u$ 是 $2u$ 阶矩的容许指数，而 $\tau(k)$ 定义中的项 $w=u$ 给出 $\tau(k)\geqslant(k-2\Delta_u)/(4u^2)>\tau^\circ$，由 (V3)。$\square$

**引理 A.30（势函数）.** 设 $k\geqslant6$，设 $(\Psi^\circ,\tau^\circ)$ 如上，并设 $\Theta$、各参数与函数 $\theta(\cdot)$ 如"参数"一段中那样。设 $u$ 与 $z_0$ 为实数，满足

$$0<u\leqslant z_0<\tfrac12\zeta^\circ\qquad\text{且}\qquad\theta(z_0)\geqslant\tfrac32,$$

并设 $\mathcal{G}$ 是 $(0,\infty)$ 上的实函数，具有以下性质：

(G1) $\mathcal{G}(z)=\Psi^\circ(z)$ 对 $z\geqslant z_0$；

(G2) $\mathcal{G}$ 非增且局部 Lipschitz 连续，并且对几乎所有的 $z\in(0,z_0)$ 有 $-z\mathcal{G}'(z)\leqslant\mathcal{G}(z)-2$；

(G3) 只要 $0<z<z_0$ 且 $z'\geqslant z/\bigl(1-\theta(z)/((1+\varepsilon_2)k)\bigr)$，就有 $\mathcal{G}(z')\leqslant\mathcal{G}(z)-\frac{2}{k}$。

对 $\gamma\leqslant x\leqslant1$ 置 $\Phi(x,\lambda):=k\lambda\mathcal{G}(\max\{\lambda,\gamma u\}/x)$（$\lambda>0$）与 $\Phi(x,0):=0$，并令 $\mathcal{G}_\gamma:=\mathcal{G}(\gamma u)$。

(i) 对 $\gamma\leqslant x\leqslant1$，函数 $\lambda\mapsto\Phi(x,\lambda)$ 与 $\lambda\mapsto\mathcal{G}_\gamma k\lambda-\Phi(x,\lambda)$ 在 $[0,\infty)$ 上非降，且函数 $\lambda\mapsto\Phi(x,\lambda)-2k\lambda$ 在 $[0,\zeta^\circ x]$ 上非降。

(ii) 设 $\gamma\leqslant x\leqslant1$ 与 $\lambda\geqslant0$，假设 $z:=\lambda/x<z_0$，置 $\theta:=\theta(z)$，并设 $(1+\varepsilon_2)^{-1}\theta x/k\leqslant y\leqslant\min\{\theta x/k,\ x-\gamma\}$。则 $\Phi(x,\lambda)-\Phi(x-y,\lambda)\geqslant2\lambda$。

(iii) 当 $\eta$ 充分小时，命题 8.3 的断言对此函数 $\Phi$ 成立。

(i) 与 (ii) 就是引理 8.1(ii) 与 (iii) 在命题 8.3 证明中所用形式下的断言；$z_0$ 起 $z_c$ 的作用，$u$ 起 $u_\Theta$ 的作用。

**证明.** (i) 令 $\mathfrak{g}(z):=-z\mathcal{G}'(z)$（几乎处处有定义且非负），$\mathfrak{h}(z):=z\mathcal{G}(z)$。函数 $\mathfrak{h}$ 局部 Lipschitz 连续，且几乎处处 $\mathfrak{h}'=\mathcal{G}-\mathfrak{g}$。由 (G1) 与引理 A.29(i)，在 $(z_0,\infty)$ 上几乎处处有 $\mathcal{G}-\mathfrak{g}=\Psi^\circ-\mathfrak{g}^\circ\geqslant0$；而在 $(z_0,\zeta^\circ)$ 上几乎处处有 $\mathcal{G}-\mathfrak{g}\geqslant2$；由 (G2)，后者在 $(0,z_0)$ 上也成立。因此几乎处处 $0\leqslant\mathfrak{h}'\leqslant\mathcal{G}$，且 $\mathfrak{h}'\geqslant2$ 在 $(0,\zeta^\circ)$ 上几乎处处成立。此外对 $z\leqslant\zeta^\circ$ 有 $\mathcal{G}(z)\geqslant\mathcal{G}(\zeta^\circ)=\Psi^\circ(\zeta^\circ)\geqslant2$。现在固定 $x$。对 $0\leqslant\lambda\leqslant\gamma u$，函数 $\Phi(x,\lambda)=k\lambda\mathcal{G}(\gamma u/x)$ 是线性的，其斜率介于 $2k$ 与 $\mathcal{G}_\gamma k$ 之间，因为 $\gamma u\leqslant\gamma u/x\leqslant u<\zeta^\circ$。对 $\lambda\geqslant\gamma u$ 有 $\Phi(x,\lambda)=kx\,\mathfrak{h}(\lambda/x)$，它是 $\lambda$ 的局部 Lipschitz 连续函数，其导数 $k\mathfrak{h}'(\lambda/x)$ 几乎处处介于 $0$ 与 $k\mathcal{G}(\lambda/x)\leqslant\mathcal{G}_\gamma k$ 之间，而对几乎所有的 $\lambda<\zeta^\circ x$ 至少为 $2k$。局部 Lipschitz 连续函数是其导数的积分，于是 (i) 得证。

(ii) 令 $z_1:=\max\{\lambda,\gamma u\}/x$，$z_1':=\max\{\lambda,\gamma u\}/(x-y)=z_1/(1-y/x)$。由于 $0<y\leqslant x-\gamma$，有 $x>\gamma$，从而 $\gamma u/x<u\leqslant z_0$；于是 $z\leqslant z_1<z_0$。由于 $\theta(\cdot)$ 非增，有

$$\frac{y}{x}\geqslant\frac{\theta(z)}{(1+\varepsilon_2)k}\geqslant\frac{\theta(z_1)}{(1+\varepsilon_2)k},\qquad\text{从而}\qquad z_1'\geqslant\frac{z_1}{1-\theta(z_1)/((1+\varepsilon_2)k)}.$$

在 $z_1$ 处应用 (G3) 即得 $\mathcal{G}(z_1')\leqslant\mathcal{G}(z_1)-\frac{2}{k}$，亦即

$$\Phi(x,\lambda)-\Phi(x-y,\lambda)=k\lambda\bigl(\mathcal{G}(z_1)-\mathcal{G}(z_1')\bigr)\geqslant2\lambda.$$

(iii) 我们遵循命题 8.3 即引理 8.4 的证明，以 $z_0$ 代替 $z_c$、以 $u$ 代替 $u_\Theta$；函数 $\mathfrak{n}$ 与数 $\mathfrak{B}_m$、$\Upsilon$ 按那里的方式定义，而从引理 8.4 推出命题 8.3 的推导不变。常数 $C_3$ 现在取为引理 A.29(ii) 在 $z_\ast:=z_0$ 时的隐含常数，并且 $\eta$ 取得足够小，使得该引理在 $z_\ast=z_0$ 时适用，此外再加上 §3.1 的要求。情形 1 不变。情形 2 现在是 $x>4\gamma$ 且 $z\geqslant z_0$ 的情形。于是 $\lambda=zx\geqslant z_0\gamma\geqslant\gamma u$，从而由 (G1) 有 $\Phi(x,\lambda)=k\lambda\Psi^\circ(z)$；当 $z\leqslant\frac12$ 时断言是引理 A.29(ii) 取 $z_\ast=z_0$，当 $z>\frac12$ 时是平凡界。情形 3 是 $x>4\gamma$ 且 $z<z_0$。这里 $\theta=\theta(z)\in[\frac32,\Theta]$，因为 $\theta(\cdot)$ 非增且 $\theta(z_0)\geqslant\frac32$，而 $\Theta\leqslant\frac12k$，所以 (8.7) 成立。由 (A.54) 有 $W^2=X^{2z}\leqslant X^{\sigma_k(\theta)-2\varepsilon}$，且 $W\leqslant X^{1/9}$，因为 $z<z_0<\frac12\zeta^\circ\leqslant\frac{13}{120}$；所以引理 6.1 以"参数"一段所述的形式适用，并给出 (6.1)。(6.1) 的两项按引理 8.4 的证明来估计。对第二项使用引理 8.2，该引理关于 $\mathcal{G}$ 的假设由 (G1)、(G2) 与引理 A.29(i) 成立（如 (i) 的证明所示），并以本引理的部分 (i) 代替引理 8.1(ii)；$l>L^3$ 上的和 $\sum l^{-k/3}$ 很小，因为 $k>3$。对第一项用部分 (i) 与 (ii) 代替引理 8.1(ii) 与 (iii)。此外还需要不等式 $\lambda'\leqslant\frac15x$ 与 $\lambda^+/(x-y_d)\leqslant\zeta^\circ$，第二个代替引理 8.4 证明中的界 $\frac15$；它们对大 $P$ 成立，因为 $\lambda'\leqslant zx+\log2/L$ 且 $\lambda^+/(x-y_d)\leqslant2z+\log(16L)/(2\gamma L)$，而 $z<z_0<\frac12\zeta^\circ\leqslant\frac{13}{120}$，且 $z_0$ 不依赖于 $P$。$\square$

#### A.5. 具有最大步长的势函数与大 $k$（A potential with a largest step, and large k）

我们两个势函数中的第一个是 §8 中那个的类似物。设 $k\geqslant37$，设 $\tau_k=1/(9.027901\,k)$ 如 §2，并置 $\Theta_k:=\theta_k(2\tau_k)$；于是由引理 A.27(iii) 有 $\Theta_k\geqslant\frac94$。状态的改变将在我们称为**种子**（seed）的点 $z_k$ 处进行：满足 $\frac{1}{10}\leqslant z_\star\leqslant\frac{41}{382}$ 的数 $z_\star$ 称为 $k$ 的种子，如果存在数 $c>0$ 使得

$$\theta_k(t)\geqslant2-t+c(2z_\star-t)\qquad(2z_\star-c\leqslant t\leqslant2z_\star).\tag{A.56}$$

也就是说，在 $t=2z_\star$ 处，长度为 $\theta_k(t)$ 的一步至少与 $2-t$ 一样长——后者是 $\Psi(z)=2+\log\frac{1-z}{z}$ 中两项与下面积分中的项相平衡时的长度——而在此点左侧，它以正速率追赶 $2-t$。数 $\frac{1}{10}$ 对每个 $k\geqslant37$ 都是种子，取 $c=\frac{1}{20}$：由引理 A.27(iii) 有 $\sigma_k(3-6t)\geqslant t$，从而对 $\frac18\leqslant t\leqslant\frac14$ 有 $\theta_k(t)\geqslant3-6t=2-t+5(\frac15-t)$。在引理 A.32 中我们将证明 $\frac{41}{382}$ 对每个 $k\geqslant5000$ 都是种子，并置

$$z_k:=\tfrac{1}{10}\ (37\leqslant k<5000),\qquad z_k:=\tfrac{41}{382}\ (k\geqslant5000).$$

对满足 $\frac94\leqslant\Theta\leqslant\Theta_k$ 的实数 $\Theta$，置

$$\mathcal{Y}_k(\Theta):=k\Big(\Psi(z_k)+2\int_{\tau_k}^{z_k}\frac{dv}{v\min\{\Theta,\theta_k(2v)\}}\Big)-\log\frac{z_k}{\tau_k},\qquad\text{其中 }\Psi(z)=2+\log\frac{1-z}{z}.$$

数 $\mathcal{Y}_k(\Theta)$ 关于 $\Theta$ 非增；当 $\Theta=\Theta_k$ 时被积函数中的最小值等于 $\theta_k(2v)$。项 $-\log(z_k/\tau_k)=-\log(9.027901\,k\,z_k)$ 在 $k<5000$ 时约为 $-\log(0.90k)$，在 $k\geqslant5000$ 时约为 $-\log(0.97k)$；它在定理 2.3 中没有对应项：它来自势函数中各步的精确长度（见定理 A.31 证明之后的注记）。

**定理 A.31.** 设 $k\geqslant37$ 且 $\frac94\leqslant\Theta\leqslant\Theta_k$，并设 $z_k$ 是 $k$ 的种子。

(i) 有 $G(k)\leqslant\lfloor\mathcal{Y}_k(\Theta)\rfloor+1$。

(ii) 当在定理 2.4 与 2.5 中处处以 $\mathcal{Y}_k(\Theta)$ 代替数 $k(C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta))$ 时，这两个定理对 $k$ 与 $\Theta$ 成立。

(iii) 当把关于 $s_0$ 的条件换成

$$2s_0>\mathcal{Y}_k(\Theta)-\frac{2k}{\Theta'}\Big(1+\log\frac{9.027901\,\Theta'b}{2}\Big),\qquad\text{其中 }\Theta':=\frac{\Theta}{1-\Theta/(2k)}$$

时，定理 2.7 对 $k$ 与 $\Theta$ 成立。

在这些陈述中，$\Theta$ 不必在定义 2.2 的意义下容许。任何在 $[2\tau_k,2z_k]$ 上满足 $\tilde\theta\leqslant\theta_k$ 的正函数 $\tilde\theta$ 都给出 $\mathcal{Y}_k(\Theta)$ 的一个上界，即在积分中以 $\tilde\theta$ 代替 $\theta_k$ 所得的数；并且它表明 $\tilde\theta(2\tau_k)\leqslant\Theta_k$。定理将以这种方式应用。对 $k\leqslant5000$，部分 (i) 与 (ii) 被定理 A.36 取代；我们对 $k\geqslant5000$ 使用它们（命题 A.33），而部分 (iii) 对所有 $k\geqslant37$ 使用（§A.8）。

**证明.** 我们以定理中的 $k$ 与 $\Theta$ 逐节复核 §§3–11。在这些节中，§3.1 与 §11 开头所作"$\Theta$ 对 $k$ 容许"的假设被替换为 $\frac94\leqslant\Theta\leqslant\Theta_k$。该假设曾用于 (3.1)；引理 4.5、推论 5.2 与引理 6.1；整个 §8.1 以及引理 8.1 与命题 8.3（即引理 8.4）的证明中，即用于 $M$ 的正性与严格单调性、(8.1)、(8.2) 与 (8.3)、不等式 $2\varepsilon\leqslant\delta_0\sigma(\Theta)$，以及不等式 $\theta\leqslant\Theta<\sqrt{k}\leqslant\frac12k$（该不等式也用于引理 6.1 与 §4 末尾）；还用于引理 8.1(i)，它被 §§9.2、11.1 与 11.3 引用。我们有 $\Theta\leqslant\Theta_k\leqslant\frac12k$ 且 $\sigma_k(\Theta)\geqslant\sigma_k(\Theta_k)\geqslant2\tau_k>0$。因此 §A.4 关于参数的那一段适用：参数满足 (A.52)，推论 5.2 与引理 6.1 以其所述形式成立，且 $M$、$u_\Theta$ 与 $\theta(\cdot)$ 按那里的方式定义。

**势函数。** 设 $c>0$ 为使 (A.56) 在 $z_\star=z_k$ 时成立的数，并置

$$\eta:=\frac{(1+c)\delta_0+2\varepsilon_2}{c},\qquad z_c:=z_k-\eta,\qquad \theta_0:=2(1+\varepsilon_2)(1-z_c),\qquad t_c:=\frac{2z_c}{1-\delta_0}.$$

我们可以假设 $\delta_0$ 与 $\varepsilon_2$ 足够小，使得 $\eta\leqslant\min\{\frac12c,\frac{1}{100}\}$。由于 $\eta\geqslant\delta_0\geqslant\delta_0z_k$，有 $t_c\leqslant2z_k$ 且

$$2z_k-t_c=\frac{2\eta-2\delta_0z_k}{1-\delta_0}\geqslant2\eta-2\delta_0,$$

又 $t_c\geqslant2z_c\geqslant2z_k-c$。所以 (A.56) 给出

$$\theta_k(t_c)\geqslant2-2z_k+(1+c)(2z_k-t_c)\geqslant2-2z_k+2\eta+2c\eta-2(1+c)\delta_0=2-2z_k+2\eta+4\varepsilon_2\geqslant\theta_0,$$

因为 $\theta_0=2-2z_k+2\eta+2\varepsilon_2(1-z_c)$。由 $\theta_k$ 的定义与 $\sigma_k$ 的左连续性推出 $\sigma_k(\theta_0)\geqslant t_c$，等价地 $M(\theta_0)\geqslant z_c$；且 $\theta_0<\frac94\leqslant\Theta$。因此 $\theta(z_c)\geqslant\theta_0$，从而 (8.2) 成立，且 $\theta_0\geqslant2(1-\frac{41}{382})>1.78$。此外 $z_c\geqslant\frac{1}{10}-\frac{1}{100}$，而由引理 A.27(iii) 有 $u_\Theta\leqslant M(\frac94)\leqslant\frac12\sigma_k(\frac94)\leqslant\frac{271}{3888}<0.07$，且 $z_c<z_k\leqslant\frac{41}{382}<\frac{13}{120}$。代替 (8.3)，我们使用不等式 $u_\Theta<z_c<\frac{13}{120}$、$\tau_k<z_c$ 与 $u_\Theta\leqslant\frac15$；(8.3) 的其余内容都不需要。我们按 §8.1 定义 $\mathcal{G}$，但作一处改动：对 $0<z\leqslant z_c$ 置

$$\mathcal{G}(z):=\mathcal{G}(z_c)+\int_z^{z_c}\Big(\frac{2(1+\varepsilon_2)}{\theta(v)}-\frac1k\Big)\frac{dv}{v},\qquad\text{相应地}\qquad c_\Theta:=\frac{2(1+\varepsilon_2)}{\Theta}-\frac1k$$

用于 (8.4)。被积函数为正，因为 $\theta(v)\leqslant\frac12k$，且它比 §8.1 中的那个更小。项 $-\frac1k$ 表示：长度为 $y$ 的一步把比 $z=\lambda/x$ 换成 $z/(1-y/x)$，而后者大于 $z(1+y/x)$。函数 $\theta(\cdot)$ 是单调的，因此除一个可数集外连续；在每个连续点 $z<z_c$ 处函数 $\mathcal{G}$ 可微，且

$$\mathfrak{g}(z):=-z\mathcal{G}'(z)=\frac{2(1+\varepsilon_2)}{\theta(z)}-\frac1k.$$

我们验证引理 A.30 的假设（第一种情形），取 $z_0:=z_c$、$u:=u_\Theta$。如刚才所示，有 $u_\Theta<z_c<\frac12\zeta^\circ$ 且 $\theta(z_c)\geqslant\theta_0>\frac32$，而 (G1) 由 $\mathcal{G}$ 的定义成立。函数 $\mathcal{G}$ 非增且局部 Lipschitz 连续。对几乎所有 $z<z_c$ 有 $\mathfrak{g}(z)\leqslant2(1+\varepsilon_2)/\theta_0\leqslant\frac{2.02}{1.78}<1.14$，而 $\mathcal{G}(z)\geqslant\Psi(z_c)\geqslant\Psi(\frac{13}{120})>4.1$；这给出 (G2)。为证 (G3)，设 $0<z<z_c$，置 $\theta:=\theta(z)$、$w_0:=\theta/((1+\varepsilon_2)k)$、$z':=z/(1-w_0)$；由于 $\mathcal{G}$ 非增，只需考虑这个数 $z'$。这里 $0<w_0\leqslant\frac12$，故 $z'\leqslant2z<2z_c$。对 $0\leqslant w<1$ 有

$$-\log(1-w)\geqslant\frac{2w}{2-w},$$

因为两边在 $w=0$ 处为零，而两边之差有导数 $w^2/((1-w)(2-w)^2)$。因此 $\log(z'/z)\geqslant2w_0/(2-w_0)$。另一方面，对几乎所有 $v\in(z,z')$ 有

$$\mathfrak{g}(v)\geqslant\frac{2(1+\varepsilon_2)}{\theta}-\frac1k=\frac{2-w_0}{kw_0}:$$

若 $v<z_c$，这成立是因为 $\theta(v)\leqslant\theta$；而若 $z_c<v<2z_c$，则由 (8.2) 有 $\mathfrak{g}(v)=1/(1-v)\geqslant1/(1-z_c)$，且不小于 $2(1+\varepsilon_2)/\theta(z_c)\geqslant2(1+\varepsilon_2)/\theta$。因此

$$\mathcal{G}(z)-\mathcal{G}(z')=\int_z^{z'}\mathfrak{g}(v)\frac{dv}{v}\geqslant\frac{2-w_0}{kw_0}\cdot\frac{2w_0}{2-w_0}=\frac2k,$$

这就是 (G3)。于是引理 A.30 适用：引理 8.1 的部分 (ii) 与 (iii) 以其所用形式成立，命题 8.3 也成立。引理 8.1 的部分 (iv) 以同样的证明成立。该证明只通过三条性质用到 $(0,z_c)$ 上的函数 $\mathfrak{g}$：它非降、至多为 $2(1+\varepsilon_2)/\theta(z_c)$、且至少为 $c_\Theta$。此外它还要求 $\Theta\geqslant\frac94$ 且 $\mathcal{G}$ 是其导数的积分。该引理的部分 (i) 不需要：由 $\mathcal{G}$ 的定义，有

$$\mathcal{G}(u_\Theta)=\Psi(z_c)+\int_{u_\Theta}^{z_c}\Big(\frac{2(1+\varepsilon_2)}{\theta(v)}-\frac1k\Big)\frac{dv}{v}.\tag{A.57}$$

推论 8.5 的证明不变。

**§9 与 §11。** 这些节只通过引理 8.1(iv)、推论 8.5、(8.3) 以及数 $\mathcal{G}(u_\Theta)$、$u_\Theta$ 与 $c_\Theta$ 用到势函数。所以它们照原样适用，而 §§9.2–9.4 与 §11.3 中的证明表明：当 $\delta_0$ 与 $\varepsilon_2$ 趋于 $0$ 时，定理 2.3、2.4 与 2.5 的断言在把数 (9.3) 的上极限代替 $k(C(h_k)-2T(\Theta)+2R_k(\Theta)+W_k(\Theta))$ 后成立；且当 $2s_0$ 超过 $k(\mathcal{G}(u_\Theta)+a_*(b))$ 的上极限时，定理 2.7 成立。（在 §9.2 中用到不等式 $c_\Theta\leqslant1$；它对新数 $c_\Theta$ 也成立。）剩下只需计算这些极限。我们有 $z_c\to z_k$ 与 $c_\Theta\to\frac2\Theta-\frac1k=\frac{2}{\Theta'}$（其中 $\Theta'$ 如 (iii)），且 $u_\Theta\to\bar u:=\frac12\sigma_k(\Theta)$，其中 $\bar u\geqslant\tau_k$。由 (A.53)，当 $\delta_0$ 减至 $0$ 时数 $\theta(v)$ 不减少，且除一个可数集外对所有 $v$ 趋于 $\min\{\Theta,\theta_k(2v)\}$，因为 $\theta_k$ 单调。在 (A.57) 的积分范围上，由 (8.2) 被积函数至多为 $\frac{2.02}{1.78v}$，且 $v\geqslant u_\Theta\geqslant\frac{39}{80}\sigma_k(\Theta)$。由控制收敛，数 (9.3) 因此趋于

$$k\Big(\Psi(z_k)+\int_{\bar u}^{z_k}\Big(\frac{2}{\min\{\Theta,\theta_k(2v)\}}-\frac1k\Big)\frac{dv}{v}+\Big(\frac2\Theta-\frac1k\Big)\log\frac{\bar u}{\tau_k}\Big)=\mathcal{Y}_k(\Theta);$$

最后一个等式成立是因为对 $\tau_k\leqslant v\leqslant\bar u$ 有 $\theta_k(2v)\geqslant\Theta$。类似地，由 (8.11)，$a_*(b)$ 趋于 $\frac2{\Theta'}\big(\log\frac{\bar u}{\tau_k}-1-\log\frac{9.027901\Theta'b}{2}\big)$，于是 $k(\mathcal{G}(u_\Theta)+a_*(b))$ 趋于 (iii) 中条件的右端。$\square$

新出现的项 $-\log(z_k/\tau_k)$ 之所以出现，是因为在 §8 中，长度为 $\theta$ 的一步被看作与长度为 $\theta'=\theta/(1-\theta/(2k))$ 的一步同样有效：有 $\frac{2}{\theta'}=\frac2\theta-\frac1k$。如果在 (G3) 的证明中保留对数而不取其下界，则被积函数 $2/\theta-1/k$ 会变成 $2/(-k\log(1-\theta/k))$，其中 $\theta=\min\{\Theta,\theta_k(2v)\}$。用由定义 A.25 计算 $\theta_k$ 的数值求积表明，对 $\Theta=\Theta_k$，这会把 $\mathcal{Y}_k(\Theta_k)$ 分别降低 $0.068$、$0.046$、$0.018$ 与 $0.008$（对应 $k=37,100,1000,5000$）；我们宁可取较简单的表达式，而且 §A.6 的递推无论如何都会把各步的精确长度考虑进去。

当 $\sigma_k(\Theta)=2\tau_k$ 时，最大步所能获得的节省是 Weyl 指数的两倍，此时 $\mathcal{Y}_k(\Theta)$ 等于势函数的极限在 $\tau_k$ 处的值乘以 $k$，与 §2.2 末尾的注记一致。定理 2.3 中的项 $W_k(\Theta)$ 对应于积分在 $\theta_k(2v)>\Theta$ 的范围上的部分。

**大 $k$。** 现在我们借助引理 A.28 的链，对 $k\geqslant5000$ 使定理 A.31 的界变为显式。设 $D_\star=D_\star(k)$ 为使 $D^2+6D+32\leqslant k$ 的最大整数 $D$，设 $D_M=D_M(k)$ 为使 $2D^2+11D+57\leqslant\sqrt{k}$ 的最大整数 $D$，并设 $D_Q=D_Q(k)$ 为使 $(2D+1)(2D+6)\leqslant k$ 的最大整数 $D$。则 $D_\star=\lfloor\sqrt{k-23}\rfloor-3$；此外对 $k\geqslant5000$ 有 $D_\star\geqslant67$、$D_M\geqslant47$ 与 $D_Q\geqslant33$，且 $D_Q<D_M\leqslant D_\star$。对 $D\geqslant3$，设 $p_D$、$\phi_{D,\iota}$（$0\leqslant\iota\leqslant2$）与 $t_D^{(\iota)}$ 如 §A.3，并置

$$\gamma_{D,1}:=\frac{(D+1)(5D+3)}{3D+1},\qquad \gamma_{D,2}:=\frac{(D+1)(10D+7)}{7D+4}.$$

再令 $q_3:=\frac{3}{52}$，并对 $D\geqslant4$ 令 $q_D:=1/(D^2+2D+2)$（若 $D<D_M$），$q_D:=p_{D+1}$（若 $D\geqslant D_M$）。对 $p_{D_Q}<t\leqslant\frac{17}{190}$，设 $\gamma^\star(t)$ 是 $\theta^\star$ 的含 $t$ 的线性片段所对应的数（表 7 与 (A.51)，端点归于其左侧的片段）：在片段 $6-36t$ 上 $\gamma^\star(t):=3$；在片段 $\phi_{D,\iota}$ 与 $\phi^\sharp_{D,\iota}$（$\iota\in\{1,2\}$）上 $\gamma^\star(t):=\gamma_{D,\iota}$；在片段 $\phi_{D,0}$ 上 $\gamma^\star(t):=D+1$；在片段 $\phi^\sharp_{D,3}$ 上 $\gamma^\star(t):=\gamma_{D,2}$；例外的是，在 $3\leqslant D\leqslant5$ 的片段 $\phi^\sharp_{D,2}$ 上 $\gamma^\star(t):=(D+1)(12D+7)/(6D)$。

**引理 A.32.** 设 $k\geqslant5000$，并置 $\Theta:=D_\star/(1+D_\star/k)$。则 $\Theta\leqslant\Theta_k$，数 $\frac{41}{382}$ 是 $k$ 的种子，且

$$\theta_k(t)\geqslant\begin{cases}\theta^\star(t), & \frac{17}{190}<t\leqslant\frac{41}{191},\\[2pt] \theta^\star(t)/(1+\gamma^\star(t)/k), & p_{D_Q}<t\leqslant\frac{17}{190},\\[2pt] \phi_{D,\iota}(t)/(1+\gamma_{D,\iota}/k), & t_D^{(\iota)}<t\leqslant p_D,\ 3\leqslant D\leqslant D_Q,\ \iota\in\{1,2\},\\[2pt] (D+1)(1-Dt)/(1+\frac{D}{k}), & q_D<t\leqslant p_D,\ 4\leqslant D<D_\star,\\[2pt] \phi_{D,0}(t)/(1+\frac{D+1}{k}), & p_{D+1}<t\leqslant q_D,\ 3\leqslant D<D_M,\\[2pt] \Theta, & 0<t\leqslant p_{D_\star}.\end{cases}$$

例如，第二行给出 $\theta_k(t)\geqslant(6-36t)/(1+\frac{3}{k})$ 对 $\frac34<t\leqslant\frac{17}{190}$，以及 $\theta_k(t)\geqslant(168-1104t)/(25+\frac{2150}{9k})$ 对 $\frac{1}{12}<t\leqslant\frac34$ 与 $\theta_k(t)\geqslant(104-336t)/(25+\frac{148}{k})$ 对 $\frac{3}{52}<t\leqslant\frac{1}{12}$；第二行中的片段 $\phi_{D,\iota}$ 与 $\phi_{D,0}$ 分别由第三行与第五行覆盖。

**证明.** 设 $\theta$ 表示给定 $t$ 时右端的数，$\vartheta:=\theta/k$。所有情形下 $\theta<D_\star\leqslant\sqrt{k}-3$，故 $\vartheta<k^{-1/2}<0.0142$；此外对 $t>\frac{1}{20}$ 有 $\theta<4$，故 $\vartheta<0.0008$，但第二行的片段 $\phi^\sharp_{4,2}$ 例外，那里 $\theta<\frac{65}{16}$；在第三行中 $\theta<D+\frac12$（下面将会证明），而在第二行中当 $t\leqslant p_D$ 时由 (A.50) 有 $\theta<D+\frac76$，且 $D_Q<D_\star$。我们应用引理 A.28(iii)。令 $\check t_3:=(k+18)/(12k+126)$；则 $\frac{1}{12}<\check t_3<\frac34$，因为 $k\geqslant118$；又因 $2D^2+11D+57>D^2+6D+32$ 有 $D_M\leqslant D_\star$，而 $D_Q<D_M$，因为对 $D\geqslant6$ 有

$$2(D+1)^2+11(D+1)+57\leqslant(2D+1)(2D+6).$$

**词。** 第一行中 $\theta=(P_w-t)/\kappa_w$，其中 $w$ 是表 6 中以引理 A.26 命名的十六个词之一。这些词对 $k$ 容许，且 $\kappa_w(k-E_w+1)\geqslant1$，因为 $\kappa_w\geqslant\frac{4}{49}$ 且 $E_w\leqslant9$；所以只要 $\vartheta\leqslant\vartheta_w$，$P_{w,2}$ 就有定义。对以 A 开头的十二个词，这成立，因为 $\vartheta_w\geqslant\frac{2}{435}>0.0008$；对以 B 开头的四个词，有 $\vartheta_w=\frac12$ 且 $c_w\leqslant113$，故 $1+c_w\vartheta<1.1<2-2t=R_0(t)$。于是若 $w$ 以 A 开头，可用链 $P_{w,2}$；若 $w$ 以 B 开头，可用链 $(1,R_0(t)],P_{w,2}$。条件 $\theta\leqslant R_{w,2}(t)$ 可写成 $(k\gamma_2+\delta_2)\vartheta\leqslant P_w-t$，而 $k\gamma_2+\delta_2=k\kappa_w$，故它可写成 $\theta\leqslant(P_w-t)/\kappa_w$。

**种子。** 取 $w$ 为词 BABAABAAA，对此 $P_w=\frac{145}{243}$ 且 $\kappa_w=\frac{52}{243}$。由第一行，对 $\frac{17}{83}<t\leqslant\frac{41}{191}$ 有 $\theta_k(t)\geqslant(P_w-t)/\kappa_w$。这条线经过点 $(\frac{41}{191},\frac{341}{191})$，因为 $\frac{341}{191}$ 是 $w$ 在表 6 中的区间的端点，于是

$$\theta_k(t)-(2-t)\geqslant\Big(\frac{1}{\kappa_w}-1\Big)\Big(\frac{41}{191}-t\Big)=\frac{191}{52}\Big(\frac{41}{191}-t\Big)\qquad\Big(\frac{17}{83}<t\leqslant\frac{41}{191}\Big).$$

由于 $\frac{41}{191}-\frac{17}{83}>\frac{1}{102}$，条件 (A.56) 对 $z_\star=\frac{41}{382}$ 且 $c=\frac{1}{102}$ 成立。

**片段 $6-36t$。** 设 $\frac{1}{12}<t\leqslant\frac{17}{190}$。我们使用链 $(1,R_2(t)],M_3$。这里 $1<T=12t\leqslant\frac{102}{95}$，而 $\mu_3^-$ 的五个项至多为 $0.08$、$0.003$、$0.42$、$0.12$ 与 $0.36$，故 $4\mu_3^-<1.7<R_2(t)$；且 $2T+7\vartheta<3$。$\mu_3^+$ 的项中，第三与第七个分别是 $\frac34(2-T-\vartheta)$ 与 $1-\frac14(T+8\vartheta)$；第一、二、四、五项分别比第三个大 $\frac14(10-9T-29\vartheta)$、$\frac14(2-T-7\vartheta)$、$\frac14(2-T-29\vartheta)$ 与 $\frac14(T-7\vartheta)$，第六个比第三个大 $\frac34(T-1)$，而第八个比第七个大 $\frac54\vartheta$。由于 $T\leqslant\frac{102}{95}$ 且 $\vartheta<0.0008$，推出 $\theta\leqslant4\mu_3^+$ 当且仅当 $\theta\leqslant3(2-T-\vartheta)$ 且 $\theta\leqslant4-T-8\vartheta$，亦即当且仅当 $\theta\leqslant(6-36t)/(1+\frac3k)$ 且 $\theta\leqslant(4-12t)/(1+\frac8k)$。这两个数中第一个较小恰好当 $t\geqslant\check t_3$，这给出片段 $6-36t$ 上的第二行，即对 $\frac34<t\leqslant\frac{17}{190}$。

**关于 $D=3$ 的第五行。** 设 $\frac{1}{20}<t\leqslant\frac{3}{52}$。我们使用链 $(1,R_3(t)],M_4$。这里 $1<T=20t\leqslant\frac{13}{15}<\frac{319}{370}$，且对 $1<T\leqslant\frac{319}{370}$，$\mu_4^-$ 的六个项分别至多为 $0.17$、$0.004$、$0.42$、$0.22$、$0.39$ 与 $-0.5$，故 $5\mu_4^-<2.1<5-30t=R_3(t)$。又 $\theta=4(2-T-\vartheta)$ 是 $\mu_4^+$ 第三个项的 $5$ 倍，而其余七项分别比第三个大

$$\frac{1}{10}(14-12T-47\vartheta),\quad \frac{1}{15}(6-3T-23\vartheta),\quad \frac{1}{10}(3T-1-47\vartheta),\quad \frac{1}{15}(7T-4-23\vartheta),$$
$$\frac45(T-1),\quad \frac{1}{30}(19T-18-31\vartheta),\quad \frac35(T-1),$$

它们都为正，因为 $12T\leqslant\frac{4440}{319}<13.92$ 且 $\vartheta<0.0008$。

**帐篷。** 设 $4\leqslant D\leqslant D_\star$ 且 $\frac{1}{(D+1)(D+2)}<t\leqslant\frac{1}{D(D+1)}$，于是 $\frac{D}{D+2}<t_D\leqslant1$，并设 $\theta:=(D+1-t_D)/(1+D/k)$；对 $D<D_\star$，这正是第四行中 $q_D<t\leqslant p_D$ 时的数。我们要证明：当 $D<D_\star$ 时，以及当 $D=D_\star$ 且 $t_D=1$ 时，引理 A.28(iii) 的条件对链 $(1,R_3(t)],T_4,\ldots,T_D$ 成立。在后一情形 $\theta=\Theta$，且由于 $t$ 减小而 $\vartheta$ 固定时右端点不降、左端点不升，引理的最后一行对一切 $t\leqslant p_{D_\star}$ 成立。特别地 $\theta_k(2\tau_k)\geqslant\Theta$，因为 $D_\star(D_\star+1)<k$。

这里 $16t\leqslant1$，且由 $t\leqslant\frac{1}{20}$ 有 $l_4=50t+\frac{15}{2}\vartheta\leqslant5-30t=R_3(t)$。设 $4\leqslant D'<D$。当 $t$ 增大时，数 $l_{D'+1}$ 不降而 $r_{D'}$ 不升，且 $t\leqslant1/((D'+1)(D'+2))$。所以只需验证 $t_{D'+1}=1$ 且 $t_{D'}=D'/(D'+2)$ 时 $l_{D'+1}\leqslant r_{D'}$。计算表明这成立当且仅当

$$\vartheta\leqslant\min\Big\{\frac{D'^3+4}{(D'+2)(D'^3+4D'^2-2D'-2)},\ \frac{D'(D'^2-3)}{(D'+2)(D'^3+4D'^2-1)},\ \frac{D'}{(D'+2)(D'+4)}\Big\},$$

这三个项对应于 $r_{D'}$ 的三项。对 $4\leqslant D'\leqslant7$ 该最小值超过 $0.066$；对 $D'\geqslant8$ 它至少为 $1/(D'+8)$：对这三个项而言，这分别等价于 $2D'^3-6D'^2+10D'+36\geqslant0$、$2D'^3-11D'^2-23D'+2\geqslant0$ 与 $D'\geqslant4$。因此只须证明 $\vartheta\leqslant1/(D+7)$，因为由证明第一段有 $\vartheta<0.0142<0.066$。对 $D<D_\star$ 这成立，因为 $\theta(D+7)<(D+1)(D+7)\leqslant D_\star(D_\star+6)<k$；对 $D=D_\star$ 且 $t_D=1$ 有 $\vartheta=D_\star/(k+D_\star)$，且 $D_\star(D_\star+7)\leqslant k+D_\star$。

剩下要证明 $\theta\leqslant r_D$。由 $\theta$ 的选取，$r_D$ 的第三项等于 $\theta$。代入 $\theta=D+1-t_D-D\vartheta$ 后，$\theta$ 与 $r_D$ 的第二、第一项之间的不等式变成

$$(D^2+4D-1)\vartheta\leqslant(D-3)t_D\qquad\text{与}\qquad(D^2+3D-1)\vartheta\leqslant D+1-3t_D.$$

由于 $\vartheta=(D+1-t_D)/(k+D)$，第一个不等式在 $t_D$ 最小时最严格，第二个在 $t_D=1$ 时最严格；对第二个注意两边都随 $t_D$ 增大而减小，右端以速率 $3$，左端以速率 $(D^2+3D-1)/(k+D)<3$，因为 $D^2<k$。对 $t_D=1$，这两个不等式成为 $k+D\geqslant D(D^2+4D-1)/(D-3)$ 与 $k+D\geqslant D(D^2+3D-1)/(D-2)$，即

$$k\geqslant D^2+6D+20+\frac{60}{D-3}\qquad\text{与}\qquad k\geqslant D^2+4D+9+\frac{18}{D-2}.$$

右端对 $D\geqslant5$ 随 $D$ 增大，其导数为 $2D+6-60/(D-3)^2$ 与 $2D+4-18/(D-2)^2$；且两个不等式对 $D=D_\star$ 成立，因为 $k\geqslant D_\star^2+6D_\star+32$ 且 $D_\star\geqslant67$；对 $D=4$，右端分别为 $120$ 与 $50$。所以两者对 $4\leqslant D\leqslant D_\star$ 都成立。这解决了 $D=D_\star$ 的情形以及一般情形下的第二个不等式。对 $D<D_\star$ 且 $t_D=D/(D+2)$，第一个不等式成为

$$k+D\geqslant\frac{(D^2+2D+2)(D^2+4D-1)}{D(D-3)}=D^2+9D+36+\frac{114D-2}{D(D-3)}.$$

若 $D\geqslant41$，右端的分数小于 $3$，且 $D^2+8D+39\leqslant D_\star^2+6D_\star+32\leqslant k$，因为 $D\leqslant D_\star-1$。若 $D\leqslant40$，右端小于 $2000$。

**关于 $D\geqslant4$ 的第五行。** 设 $4\leqslant D<D_M$ 且 $p_{D+1}<t\leqslant q_D$，置 $D':=D+1$，于是 $5\leqslant D'\leqslant D_M$ 且 $2D'^2+11D'+57\leqslant k$，并令 $T':=D'(D'+1)t$。则 $1<T'\leqslant T'_{\max}:=D'(D'+1)/(D'^2+1)$，且 $\theta=D'(2-T')/(1+D'/k)$，等价地 $\theta=D'(2-T'-\vartheta)$ 且 $\vartheta=D'(2-T')/(k+D')\leqslant D'/(k+D')$；特别地 $D'\vartheta<\frac12$。我们使用链 $(1,R_3(t)],T_4,\ldots,T_D,M_{D'}$。到 $T_D$ 为止的条件由前面各段成立，因为它们对 $\vartheta\leqslant1/(D+7)$ 且 $\theta(D+7)<D'(D'+6)\leqslant k$ 成立。

**末尾条件 $\theta\leqslant(D'+1)\mu_{D'}^+$。** 数 $\theta$ 是 $\mu_{D'}^+$ 第三个项的 $D'+1$ 倍。按定义顺序记 $\mu_{D'}^+$ 的各项为 $\rho_1,\ldots,\rho_8$。可得

$$\rho_6-\rho_3=\frac{D'(T'-1)}{D'+1},\qquad \rho_8-\rho_3=\frac{(D'-1)(T'-1)}{D'+1},\qquad \rho_4-\rho_1=\frac{(D'-1)(T'-1)}{D'-2},$$
$$(D'^2-1)(\rho_5-\rho_3)=(D'^2-2D'-1)(T'-1)+D'-1-(D'^2+2D'-1)\vartheta,$$
$$(D'^2-1)(\rho_2-\rho_3)=(D'-1)(2-T')-(D'^2+2D'-1)\vartheta,$$
$$2(D'^2-1)(\rho_7-\rho_3)=(2D'^2-3D'-1)(T'-1)+D'-3-(D'^2+4D'-1)\vartheta,$$
$$(D'-2)(D'+1)(\rho_1-\rho_3)=4D'-2-3D'T'-(2D'^2+4D'-1)\vartheta.$$

由于 $T'\geqslant1$ 且 $(D'-1)(2-T')\geqslant(D'-1)(D'^2-D'+2)/(D'^2+1)\geqslant D'-3$，若 $(D'^2+4D'-1)\vartheta\leqslant D'-3$，则项 $\rho_5$、$\rho_2$ 与 $\rho_7$ 都至少为 $\rho_3$；而这成立是因为 $\vartheta\leqslant D'/(k+D')$ 且 $k\geqslant D'^2+6D'+20+60/(D'-3)$，如前。剩下要证 $\rho_1\geqslant\rho_3$。该条件关于 $t$ 是线性的，故只需对 $T'=1$ 与 $T'=T'_{\max}$ 检验。对 $T'=1$ 它成为 $k\geqslant2D'^2+7D'+15+30/(D'-2)$。对 $T'=T'_{\max}$ 有 $\vartheta=D'(D'^2-D'+2)/((D'+1)(k+D'))$，而条件成为

$$k\geqslant2D'^2+11D'+51+\epsilon(D'),\qquad \epsilon(D'):=\frac{220D'^2-182D'+102}{D'^3-5D'^2+4D'-2}.$$

对 $D'\geqslant42$ 有 $\epsilon(D')\leqslant6$，因为 $6D'^3-250D'^2+206D'-114>0$；对 $5\leqslant D'\leqslant41$ 有 $\epsilon(D')<261$，所以右端小于 $4200$。在所有情形下，该条件都由 $k\geqslant2D'^2+11D'+57$ 与 $k\geqslant5000$ 推出。

**衔接 $(D'+1)\mu_{D'}^-\leqslant r_D$。** 由于 $T'-1\leqslant(D'-1)/(D'^2+1)<1/D'$ 且 $D'\vartheta<\frac12$，$\mu_{D'}^-$ 的六个项分别至多为

$$\frac12+\frac1{D'},\quad \frac{1}{2},\quad \frac{1}{2D'},\quad \frac{D'+5}{2D'},\quad \frac{D'+2}{2(D'-1)},\quad \frac{2+1/D'}{3},\quad \frac{D'}{2(D'-3)},$$

对 $D'\geqslant14$ 它们至多为 $0.7$。另一方面 $t_D<1$ 且 $\vartheta<1/(2D')$，而 $r_D$ 的三项至少为 $D-3/(D-2)$、$D+1-\frac54(D+1)/(D-1)$ 与 $D-\frac12$，从而 $r_D\geqslant D-\frac32$。对 $D\geqslant13$ 有 $0.7(D+2)<D-\frac32$，故衔接条件成立。对 $4\leqslant D\leqslant12$ 有 $\vartheta\leqslant13/5013<0.0026$；此时 $\mu_{D'}^-$ 的六个项至多为 $0.24$、$0.04$、$0.44$、$0.36$、$0.43$ 与 $0.22$，而 $r_D$ 的三项至少为 $0.99(D+1)$、$0.82(D+1)$ 与 $0.99D$，于是同样有 $(D'+1)\mu_{D'}^-\leqslant0.44(D+2)<0.82D\leqslant r_D$。

**第三行。** 设 $3\leqslant D\leqslant D_Q$ 且 $\iota\in\{1,2\}$，并设 $t_D^{(\iota)}<t\leqslant p_D$。记 $T:=t_D=D(D+1)t$ 与 $\varkappa:=\varkappa_\iota$，并置 $P:=(\iota+1)\varkappa$ 与 $c:=D+1+2PD$。则

$$\phi_{D,\iota}(t)=\frac{(D+1)(D+1-P-\varkappa-T)}{D+1-2P},\qquad \gamma_{D,\iota}=\frac{(D+1)c}{D+1-2P},$$

于是 $\theta=\phi_{D,\iota}(t)/(1+\gamma_{D,\iota}/k)$ 是 $r_{D,\iota}^Q$ 的第三项，其中 $\vartheta=\theta/k$。因为 $D(D+1)t_D^{(\iota)}\geqslant\frac12$，有 $\frac12<T\leqslant1$；这对 $\iota=1$ 等价于 $3D^2-3D-2\geqslant0$，对 $\iota=2$ 等价于 $7D^2-5D-8\geqslant0$。此外 $\theta<\phi_{D,\iota}(t_D^{(\iota)})$，而这个数为

$$D+\frac{(D+2)(D+3)}{2(3D^2+4D+2)}\quad(\iota=1),\qquad D+\frac{(D+2)(D+5)}{7D^2+11D+8}\quad(\iota=2),$$

它至多为 $D+\frac12$。于是 $\vartheta<(D+\frac12)/k$，且由 $D_Q$ 的定义有 $(D+3)\vartheta<(2D+1)(2D+6)/(4k)\leqslant\frac14$；特别地 $\vartheta\leqslant1/(D+7)$。我们使用链：若 $D=3$，用 $(1,R_2(t)],T_3,Q_{3,\iota}$；若 $D\geqslant4$，用 $(1,R_3(t)],T_4,\ldots,T_D,Q_{D,\iota}$。对 $D=3$ 有 $8t\leqslant1$ 且 $l_3=24t+4\vartheta\leqslant4-14t=R_2(t)$，因为 $38t+4\vartheta\leqslant4$。对 $D\geqslant4$，直到 $T_D$ 的条件由关于帐篷的那一段成立，因为它们对 $t\leqslant p_D$ 且 $\vartheta\leqslant1/(D+7)$ 成立。

**衔接 $\max\{l_D,D-\frac12\}\leqslant r_D$。** 由于 $T\leqslant1$ 且 $(D+3)\vartheta\leqslant\frac14$，有

$$l_D\leqslant\tfrac12(D+1)\bigl(1+(D-1)\vartheta\bigr)\leqslant D-\tfrac12,$$

因为 $D^2-1\leqslant4(D+3)(D-2)$。$r_D$ 的三项至少为

$$D+1-\frac{(D+1)(2D-1)}{D-2}\vartheta,\qquad D+\frac12-\frac{1}{D-1}-\frac{(D+1)(3D-1)}{2D-2}\vartheta,\qquad D-D\vartheta,$$

而当 $\vartheta$ 分别至多为 $\frac{3(D-2)}{2(D+1)(2D-1)}$、$\frac{2(D-2)}{(D+1)(3D-1)}$ 与 $\frac{1}{2D}$ 时，这些量至少为 $D-\frac12$。这三个界都至少为 $1/(4(D+3))$；对前两个，这分别等价于 $4D^2+5D-35\geqslant0$ 与 $5D^2+6D-47\geqslant0$。

**末尾条件 $\theta\leqslant r_{D,\iota}^Q$。** $r_{D,\iota}^Q$ 的第二项超过第三项

$$\frac{(D+1)\bigl((D-2+2P)T-(P-\varkappa)(2D-1)\bigr)}{(2D-1)(D+1-2P)}+\frac{2P(D+1)^2}{D+1-2P}\vartheta,$$

该式非负：$P-\varkappa$ 为 $\frac16$ 或 $\frac17$，故

$$(P-\varkappa)(2D-1)\leqslant\tfrac12(D-2+2P)\leqslant(D-2+2P)T.$$

第一项超过第三项

$$\frac{(D+1)\bigl(D+1-(P-\varkappa)D-2\varkappa-(3-2P)T\bigr)}{(D-2)(D+1-2P)}-\Big(\frac{(D+1)(2D-1)}{D-2}-\gamma_{D,\iota}\Big)\vartheta.$$

由于 $T\leqslant1$，第一个分式对 $\iota=1$ 至少为 $\frac{5(D+1)}{2(3D+1)}$，对 $\iota=2$ 至少为 $\frac{6(D+1)}{7D+4}$，而 $\vartheta$ 的系数为

$$\frac{(D+1)^2(D+5)}{(D-2)(3D+1)}\quad(\iota=1),\qquad \frac{2(D+1)^2(2D+5)}{(D-2)(7D+4)}\quad(\iota=2).$$

所以当 $\vartheta$ 分别至多为 $\frac{5(D-2)}{2(D+1)(D+5)}$ 与 $\frac{3(D-2)}{(D+1)(2D+5)}$ 时，差非负；而这两个界都至少为 $1/(4(D+3))$，因为 $9D^2+4D-65\geqslant0$ 与 $10D^2+5D-77\geqslant0$。

**第二行。** 设 $p_{D_Q}<t\leqslant\frac{17}{190}$，并设 $A-Bt$ 是 $\theta^\star$ 的含 $t$ 的线性片段，于是 $\theta=(A-Bt)/(1+\gamma/k)$，其中 $\gamma:=\gamma^\star(t)$。对片段 $6-36t$ 这已证明。$\iota\in\{1,2\}$ 的片段 $\phi_{D,\iota}$ 位于 $(t_D^{(\iota)},p_D]$ 中且 $D<D_Q$；片段 $\phi_{D,0}$ 只对 $D\in\{3,4\}$ 出现，位于 $(p_{D+1},q_D]$；这些分别由第三行与第五行覆盖。还剩下片段 $\phi^\sharp_{D',\iota}$ 与 $\phi^\sharp_{D',3}$。这样的片段位于 $(p_{D+1},p_D]$ 中，其中 $D':=D+1$，或者当 $t>\frac{1}{20}$ 时 $D'\in\{3,4\}$（表 7），并且它是右端点 $r_{D',\iota'}^N$ 的一项，其中 $\iota'=\iota$，而对 $\phi^\sharp_{D',3}$ 有 $\iota'=2$：即来自 $E_5'$（或来自 $E_7$，在 $\vartheta=0$ 时形成）的、$L=T-1$ 的那一项。我们使用链：若 $D'=3$ 用 $(1,R_2(t)],N_{3,2}$；若 $D'=4$ 用 $(1,R_3(t)],N_{4,2}$；若 $D'\geqslant5$ 用 $(1,R_3(t)],T_4,\ldots,T_D,N_{D+1,\iota'}$。直到 $T_D$ 的条件由关于帐篷的那一段成立，因为 $t\leqslant p_D$ 且 $\vartheta\leqslant1/(D+7)$，而 $\theta(D+7)<(D+\frac67)(D+7)<k$。所有其他条件关于 $t$ 与 $\vartheta$ 都是线性的，且 $0\leqslant\vartheta=\theta/k\leqslant(A-Bt)/5000$。对 $r_{D',\iota'}^N$ 的一项的末尾条件 $\theta\leqslant\rho_0-\rho_1t-\rho_2\vartheta$，它可写成 $(A-Bt)(k+\rho_2)/(k+\gamma)\leqslant\rho_0-\rho_1t$，故只需

$$(A-Bt)\bigl(1+\max\{\rho_2-\gamma,0\}/5000\bigr)\leqslant\rho_0-\rho_1t;$$

这关于 $t$ 是线性的。对 $D'\leqslant15$ 有 $31$ 个这样的片段，程序在片段端点处以 $\vartheta=0$ 与 $\vartheta=(A-Bt)/5000$ 验证这些条件、衔接条件以及条件 $(D'+3)\vartheta\leqslant\frac14$，使用的是有理算术。（因子 $(D+1)(12D+7)/(6D)$ 是来自 $E_8$ 的项的系数 $\rho_2$；对 $3\leqslant D\leqslant5$，这一项经过片段 $\phi^\sharp_{D,2}$ 的右端点，而片段 $6-36t$、$\phi_{3,0}$ 或 $\phi_{4,0}$ 分别在该点开始。）

现在设 $15\leqslant D<D_Q$ 且 $p_{D+1}<t\leqslant t_D^N$，于是该片段为 $\phi^\sharp_{D+1,1}$，且 $\gamma=\gamma_{D+1,1}$，即该片段来源的 $r_{D+1,1}^N$ 的项的系数 $\rho_2$。由于 $\theta<D+\frac76$ 且 $k\geqslant(2D+3)(2D+8)$（因为 $D+1\leqslant D_Q$），有

$$\vartheta\leqslant\vartheta_D:=\frac{D+\frac76}{(2D+3)(2D+8)},$$

故 $(D+4)\vartheta\leqslant\frac14$ 且 $D\vartheta<\frac14$。因此

$$l_{D+1}^N=\tfrac12(D+2)(1+D\vartheta)\leqslant\tfrac58(D+2)\leqslant D-\tfrac32\leqslant r_D,$$

其中最后一个不等式如关于第五行的那一段中对 $D\geqslant4$ 所证，因为 $t_D<1$ 且 $\vartheta<1/(2D+2)$。最后，$r_{D+1,1}^N$ 的其余十三项中每一项减去等于 $\theta$ 的那一项（两者取同一 $\vartheta$）都是 $(t,\vartheta)$ 的线性函数，而在 $t\in\{p_{D+1},t_D^N\}$ 与 $\vartheta\in\{0,\vartheta_D\}$ 的四个点上，它是 $D$ 的有理函数，且对 $D\geqslant15$ 非负：程序验证它为零，或者把它写成 $D-15$ 的多项式后分子与分母的系数同号。$\square$

**命题 A.33.** 设 $k\geqslant5000$，并设 $D_\star$、$D_M$、$D_Q$ 与 $\Theta$ 如引理 A.32。对 $D\geqslant4$ 置

$$\Lambda_D^{\mathrm{T}}:=\frac{1}{D+1}\log\frac{D^2+D+2}{D^2},\qquad \Lambda_D^{\mathrm{M}}:=\Lambda_D^\star-\Lambda_D^{\mathrm{T}}.$$

对 $D\geqslant8$ 令 $\rho_D:=\gamma_{D,1}a_D+(D+1)b_D$，其中 $a_D$ 与 $b_D$ 表示 $\Lambda_D^{(1)}$ 定义中的第一项与第二项。设 $\rho_3$ 为 (A.1) 中最后五个对数项之和，每项乘以它所在片段的数 $\gamma^\star$，即

$$\rho_3:=\tfrac12\log\tfrac{34}{33}+\tfrac{1075}{756}\log\tfrac{57}{50}+\tfrac{37}{26}\log\tfrac{275}{171}+\tfrac12\log\tfrac{25}{22}+\tfrac{55}{42}\log\tfrac{39}{32},$$

并且对 $D\geqslant4$ 设 $\rho_D^\dagger$ 为 $\Lambda_D^\dagger$ 的项 $c\log x$ 之和，每项乘以它所在片段的数 $\gamma^\star$；于是对 $D\geqslant15$ 有 $\rho_D^\dagger=\gamma_{D+1,1}a_D^\dagger+\gamma_{D,1}b_D^\dagger$，其中 $a_D^\dagger$ 与 $b_D^\dagger$ 表示 $\Lambda_D^\dagger$ 定义中的第一项与第二项。则

$$\begin{aligned}\mathcal{Y}_k(\Theta)\leqslant k\Big(&C_0^\star+2\sum_{D\geqslant D_Q}(\Lambda_D^\sharp-\Lambda_D^\dagger)+2\sum_{D>D_Q}(\Lambda_D^\star-\Lambda_D^\sharp)-2\sum_{D\geqslant D_\star}\Lambda_D^\star\\ &+2\sum_{D=D_M}^{D_\star-1}(\Lambda_D-\Lambda_D^\star)+\frac2\Theta\log\frac{9.027901\,k}{2D_\star(D_\star+1)}\Big)+2\rho_3+2\sum_{D=4}^{D_Q-1}\rho_D^\dagger\\ &+2\rho_{D_Q}+2\sum_{D=D_Q+1}^{D_M-1}\bigl(D\Lambda_D^{\mathrm{T}}+(D+1)\Lambda_D^{\mathrm{M}}\bigr)+2\sum_{D=D_M}^{D_\star-1}D\Lambda_D-\log\frac{z_k}{\tau_k}\\ &<C_0^\star k-c_\star\sqrt{k}+\tfrac73\log k+11,\end{aligned}$$

其中 $c_\star:=4-2\log\frac{9.027901}{2}=0.98565\ldots$。于是 $G(k)\leqslant C_0^\star k-0.9856\sqrt{k}+\frac73\log k+12$。

**证明.** 由引理 A.32 有 $\Theta\leqslant\Theta_k$，数 $z_k=\frac{41}{382}$ 是 $k$ 的种子，且那里右端的各函数是 $\min\{\Theta,\theta_k(t)\}$ 在 $[2\tau_k,2z_k]$ 上的下界；注意 $2\tau_k<p_{D_\star}$，且前五行中的数都小于 $\Theta$：第二行是因为 $\gamma^\star(t)\geqslant\theta^\star(t)$ 且 $\theta^\star(t)<D_Q+1<D_\star$（因为 $x/(1+x/k)$ 随 $x$ 增大），第三、四、五行是因为它们小于 $(D+1)/(1+\frac{D+1}{k})\leqslant\Theta$（因为 $t>p_{D+1}$ 且 $\gamma_{D,\iota}>D+1$，以及 $D+1\leqslant D_\star$）。把这些界代入 $\mathcal{Y}_k(\Theta)$ 的定义，并在代换 $t=2v$ 之后，如下进行。在 $(p_{D_Q},\frac{41}{191}]$ 上我们用前两行。对 $D=D_Q$，我们在 $(t_D^{(1)},p_D]$ 上用第三行（取 $\iota=1$），而在 $(p_{D+1},t_D^{(1)}]$ 上用第五行，后者含于 $(p_{D+1},q_D]$ 中，因为 $t_D^{(1)}\leqslant1/(D^2+2D+2)$ 等价于 $D^2-2D+2\geqslant0$。对 $D_Q<D<D_M$ 我们用第四行与第五行，而对 $D_M\leqslant D<D_\star$ 用第四行。由于

$$\int\frac{dt}{t(c-c't)}=\frac1c\log\frac{t}{c-c't},$$

$\frac{17}{190}$ 以上的十六个词的范围对 $2\int dt/(t\theta_k(t))$ 的贡献恰好是 (A.1) 中前十六个对数项的两倍；$\theta^\star$ 在 $(p_{D_Q},\frac{17}{190}]$ 中的每个片段贡献其 $\Lambda^\star$ 项的两倍（乘以 $1+\gamma/k$，其中 $\gamma$ 是该片段的数），所以这些片段给出 (A.1) 第一部分最后五项的两倍、数 $\Lambda_D^\dagger$（$4\leqslant D<D_Q$）的两倍，以及 $2\rho_3/k$ 与 $2\rho_D^\dagger/k$。区间 $(p_{D+1},p_D]$（$D=D_Q$）由导致 $\Lambda_D^{(1)}$ 的计算贡献 $2\Lambda_D^\sharp+2\rho_D/k$。区间 $(q_D,p_D]$ 与 $(p_{D+1},q_D]$ 在 $D_Q<D<D_M$ 时分别贡献 $2(1+\frac{D}{k})\Lambda_D^{\mathrm{T}}$ 与 $2(1+\frac{D+1}{k})\Lambda_D^{\mathrm{M}}$，如引理 10.2 的证明中那样；而在 $D_M\leqslant D<D_\star$ 时贡献 $2(1+\frac{D}{k})\Lambda_D$；区间 $2\tau_k\leqslant t\leqslant p_{D_\star}$ 贡献 $\frac2\Theta\log\frac{9.027901k}{2D_\star(D_\star+1)}$。由于 $\Lambda_D^{\mathrm{T}}+\Lambda_D^{\mathrm{M}}=\Lambda_D^\star$，把与 $C_0^\star$ 中的数 $\Lambda_D^\dagger$ 的差写成 $\Lambda_D^\star-\Lambda_D^\dagger=(\Lambda_D^\star-\Lambda_D^\sharp)+(\Lambda_D^\sharp-\Lambda_D^\dagger)$，并顺带保留 $\mathcal{Y}_k(\Theta)$ 的最后一项，即得第一个不等式。

对第二个不等式，记 $n:=D_\star$、$m:=D_M$、$\xi:=k/n$，并置 $L_1:=\log(9.027901/2)=1.50717\ldots$，于是 $c_\star=4-2L_1$。由 $n$ 的定义有

$$n^2+6n+32\leqslant k<(n+1)^2+6(n+1)+32,$$

且因 $n\geqslant67$ 推出

$$n+6<\xi<\bar\xi:=n+8+\frac{39}{n}\qquad\text{与}\qquad \sqrt{k}-4.164<n<\sqrt{k}-3;$$

对最后一个断言注意 $n+4>\sqrt{k-23}>\sqrt{k}-0.164$。此外 $m\geqslant47$，且由 $m$ 的定义有 $k<2(m+1)^2+11(m+1)+57=2m^2+15m+70$。最后令 $d:=D_Q$。则 $d\geqslant33$ 且

$$(2d+1)(2d+6)\leqslant k<(2d+3)(2d+8),$$

故 $2d+1<\sqrt{k}$；且 $2d\leqslant n$，因为 $(2d+\frac72)^2\leqslant k+\frac{25}{4}$ 给出 $2d<\sqrt{k}-3.45<n+0.72$。

**级数。** 有 $\Lambda_D\geqslant\frac{2}{D^2}-\frac{2}{D^3}-\frac{2}{D^4}$，因为对 $x\geqslant0$ 有 $\log(1+x)\geqslant x-\frac12x^2$，且

$$\Lambda_D-\Lambda_D^\star=\frac{1}{2(D+1)}\log\Big(1+\frac{D^2}{(D^2+D+2)(D^2+3D+2)}\Big)\leqslant\frac{1}{2D^3}.$$

因此 $\Lambda_D^\star\geqslant\frac{2}{D^2}-\frac{5}{2D^3}-\frac{2}{D^4}$。函数 $x^{-2}$ 是凸的，故与梯形法则比较有 $\sum_{D\geqslant n}D^{-2}\geqslant\frac1n+\frac{1}{2n^2}$，而与中点法则比较，和 $\sum_{D\geqslant n}D^{-3}$ 与 $\sum_{D\geqslant n}D^{-4}$ 分别至多为 $\frac12(n-\frac12)^{-2}$ 与 $\frac13(n-\frac12)^{-3}$。对 $n\geqslant67$，这给出 $\sum_{D\geqslant n}\Lambda_D^\star\geqslant\frac2n-\frac{4}{n^2}-\frac{2}{n^3}$，从而

$$-2k\sum_{D\geqslant n}\Lambda_D^\star\leqslant-4\xi+\frac{\xi}{2n}+\frac{4\xi}{n^2}<-4\xi+0.64.$$

【译注：源 txt 自第 140 页（约本文件上一段起）至第 142 页的公式层提取质量较差；凡下文中标注"（重构）"的式子，以及上一段末尾由 txt 重排的若干估计，均建议总装时对照 PDF 第 140–142 页复核。】

同理，由于 $k<2m^2+15m+70$ 且 $k\geqslant n^2+6n+32$，有

$$2k\sum_{D=m}^{n-1}(\Lambda_D-\Lambda_D^\star)\leqslant k\Big(\frac{1}{2(m-\frac12)^2}-\frac{1}{2(n-\frac12)^2}\Big)<\frac{2m^2+15m+70}{2(m-\frac12)^2}-\frac12<0.71.$$

下面我们证明

$$0\leqslant\Lambda_D^\star-\Lambda_D^\sharp\leqslant\frac{1}{5D^3}\qquad(D\geqslant14).$$

数 $\Lambda_D^\sharp$ 与 $\Lambda_D^\star$ 分别是 $1/(t\theta(t))$ 在 $(p_{D+1},p_D]$ 上的积分，其中 $\theta$ 分别是 (A.48) 中的函数 $\theta^\star$ 与 (A.48) 之后所描述的函数。这两个函数在 $t\leqslant t_D^{(1)}$ 时一致。当 $t_D^{(1)}<t\leqslant p_D$ 时，前者是 $\phi_{D,1}(t)$，后者至少为 $(D+1)(1-Dt)\geqslant D$ 且至多为前者；并且有

$$\phi_{D,1}(t)-(D+1)(1-Dt)=\frac{2}{3D+1}\Big(D+\frac12-t_D^{(1)}-\frac{D-1}{2}\Big)\leqslant\frac{D-1}{2(3D+1)}<\frac16\quad\text{（重构）}.$$

于是两个被积函数之差至多为 $1/(6D^2t)$。由 $p_D/t_D^{(1)}=1+\frac{7D+4}{D(6D+1)}$，得到

$$\Lambda_D^\star-\Lambda_D^\sharp\leqslant\frac{7D+4}{6D^3(6D+1)}\leqslant\frac{1}{5D^3}\qquad(D\geqslant14).$$

因此

$$2k\sum_{D>d}\bigl(\Lambda_D^\star-\Lambda_D^\sharp\bigr)\leqslant\frac{k}{5(d+\frac12)^2}<\frac{(2d+3)(2d+8)}{5(d+\frac12)^2}\leqslant0.91,$$

最后一个分式关于 $d$ 递减，且对 $d=33$ 小于 $0.91$。类似地，对 $D\geqslant15$ 有 $0\leqslant\Lambda_D^\sharp-\Lambda_D^\dagger\leqslant1/(6D^3)$。这里两个被积函数是 $1/(t\theta^{\circ\star}(t))$ 与 $1/(t\theta^\star(t))$；由 (A.48) 与 (A.51)，它们在 $t_D^N<t\leqslant p_D$ 时一致，而对 $p_{D+1}<t\leqslant t_D^N$ 有 $D\leqslant\theta^{\circ\star}(t)\leqslant\theta^\star(t)=\phi^\sharp_{D+1,1}(t)$ 且 $\theta^{\circ\star}(t)\geqslant\phi_{D,0}(t)$。差 $\phi^\sharp_{D+1,1}-\phi_{D,0}$ 随 $t$ 增大而减小，因为 $\phi^\sharp_{D+1,1}$ 的斜率更陡；而在 $p_{D+1}$ 处它等于 $(D+2)(6D+3)/(6D+8)-(D+1)=(D-2)/(6D+8)$。于是两个被积函数之差至多为 $(D-2)/((6D+8)D^2t)$；又因 $\log(t_D^N/p_{D+1})\leqslant t_D^N/p_{D+1}-1$，该断言可由 $D$ 的有理函数之间的一个不等式推出，而程序按与上面相同的方式（$D-15$ 的多项式）验证了它。因此同理有

$$2k\sum_{D\geqslant d}\bigl(\Lambda_D^\sharp-\Lambda_D^\dagger\bigr)\leqslant\frac{k}{6(d-\frac12)^2}<\frac{(2d+3)(2d+8)}{6(d-\frac12)^2}\leqslant0.81.$$

**各和。** 对 $D\geqslant4$ 有 $D\Lambda_D\leqslant\frac{2}{D}-\frac{2}{D^2}+\frac{4}{D^3}$?? （重构），并且同样的界对 $D\Lambda_D^{\mathrm{T}}+(D+1)\Lambda_D^{\mathrm{M}}=\frac12\log(1+y_2)+\frac{D-1}{2(D+1)}\log(1+y_1)$ 成立，其中 $y_1:=(D+2)/D^2$ 与 $y_2:=(3D+2)/D^2$。两者都由 $\log(1+x)\leqslant x-\frac12x^2+\frac13x^3$ 推出；对第二个，在乘以 $12(D+1)D^6$ 后，两边之差成为 $37s^4+507s^3+2340s^2+3776s+640$，其中 $s:=D-4$。此外

$$\rho_D\leqslant\frac{25}{9D}+\frac{1}{2D^2}\quad(D\geqslant8),\qquad \rho_D^\dagger\leqslant\frac{10}{3D}+\frac{5}{4D^2}\quad(D\geqslant15).$$

这里 $\rho_D=\frac{2(5D+3)}{3(2D+1)}\log(1+y_3)+\frac12\log(1+y_4)$，其中 $y_3:=(14D^2+15D+4)/(D(6D+1)(2D-1))$ 与 $y_4:=(10D-4)/(3(2D^2+D+2))$。用关于对数的同一不等式，该断言化为 $D$ 的有理函数之间的不等式；在乘以 $72D^2(2D+1)^3\bigl(D(6D+1)(2D-1)\bigr)^3\bigl(3(2D^2+D+2)\bigr)^3$ 之后，两边之差成为 $s:=D-8$ 的 $16$ 次多项式，其系数为正（§10.4 的程序验证了这一点）。对 $\rho_D^\dagger$，把关于对数的同一不等式应用于 $\log x_{D,1}$ 与 $\log x_{D,2}$（其中 $x_{D,1}$ 与 $x_{D,2}$ 是 $\Lambda_D^\dagger$ 定义中对数的自变量），便得到 $D$ 的有理函数之间的不等式，而两边之差写成 $s:=D-15$ 的多项式之商后系数为正（程序验证了这一点）。此外 $2\rho_3+2\sum_{D=4}^{14}\rho_D^\dagger<11.416$。由于 $D^{-1}$ 是凸的，推出

$$2\rho_3+2\sum_{D=4}^{d-1}\rho_D^\dagger+2\rho_d+2\sum_{D=d+1}^{m-1}\bigl(D\Lambda_D^{\mathrm{T}}+(D+1)\Lambda_D^{\mathrm{M}}\bigr)+2\sum_{D=m}^{n-1}D\Lambda_D$$

$$\leqslant11.416+\frac{20}{3}\log\frac{d-\frac12}{14.5}+\frac{5}{29}+\frac{50}{9d}+\frac{1}{d^2}+4\log\frac{n-\frac12}{d+\frac12}\Big(1-\frac13\Big)-\frac{13}{d+1}+\frac{3}{n}+\frac{1}{4(d+\frac12)^2}.$$

【译注：以上两式（重构）按 txt 提取重排，结构可能有误，建议对照 PDF 第 141 页复核。】

这里 $-\frac{3}{d+1}+\frac{3}{n}\leqslant-\frac{3}{d+1}+\frac{3}{2d}<0$，因为 $n\geqslant2d$；而 $\frac{50}{9d}+\frac{1}{d^2}+\frac{13}{4(d+\frac12)^2}<0.1722$，因为 $d\geqslant33$。由于 $d-\frac12<d+\frac12<2\sqrt{k}$ 且 $n-\frac12<\sqrt{k}$，以及

$$11.416+\frac{5}{29}+0.1722-\frac{20}{3}\log14.5-\frac83\log2<-7.91,$$

这些和合起来小于 $\frac{10}{3}\log k-7.91$。

**最后一项。** 这里 $2k/\Theta=2\xi+2$ 且 $k/(n(n+1))=\xi/(n+1)$。函数

$$F(\xi):=-4\xi+(2\xi+2)\Big(L_1+\log\frac{\xi}{n+1}\Big)$$

对 $\xi>\frac{n+1}{2}$ 是递增的，因为 $F'(\xi)=2L_1-2+2\log\frac{\xi}{n+1}+\frac{2\xi}{n+1}>0$。故 $F(\xi)<F(\bar\xi)$；又因 $\xi/(n+1)=1+\frac{7n+39}{n(n+1)}$ 与 $2\bar\xi+2=(2n^2+18n+78)/n$，有

$$F(\bar\xi)\leqslant-c_\star n+\Big(8+\frac{39}{n}\Big)+2L_1+14+\frac{190n^2+1248n+3042}{n^2(n+1)}$$

$$<-c_\star n-7.885+3.015+14+2.505;$$

这里 $-39c_\star/n+(190n^2+1248n+3042)/(n^2(n+1))$ 随 $n$ 增大而减小，且对 $n=67$ 小于 $2.505$。最后 $-c_\star n<-c_\star\sqrt{k}+4.105$，且

$$-\log\frac{z_k}{\tau_k}=-\log\Big(9.027901\cdot\frac{41}{382}k\Big)<-\log k+0.0316.$$

相加得到

$$\mathcal{Y}_k(\Theta)<C_0^\star k-c_\star\sqrt{k}+\tfrac73\log k+0.64+0.71+0.91+0.81-7.91+11.635+4.105+0.0316,$$

这就给出第二个不等式，因为该常数小于 $11$。关于 $G(k)$ 的断言由定理 A.31(i) 推出，因为 $c_\star>0.9856$。$\square$

系数 $c_\star$ 对应于选择 $\Theta=(1+o(1))\sqrt{k}$：依赖于 $\Theta$ 的三项分别约为来自级数尾部的 $-4k/\Theta$、来自取整的 $4\log\Theta$，以及 $(2k/\Theta)\log(9.027901k/(2\Theta^2))$；其中第二项约为 $2\log k$。区间 $Q_{D,\iota}$ 与 $N_{D,\iota}$（$D\leqslant D_Q$）的取整损失比帐篷的更大，它们附加约 $\frac43\log k$，而项 $-\log(z_k/\tau_k)$ 去掉 $\log k$。在定理 2.3 中，当 $\Theta$ 为 $\sqrt{k}$ 阶时项 $2R_k(\Theta)$ 是 $k^{-1/2}$ 阶的，且当 $\Theta(\Theta+4)\to k$ 时变为无穷；这里它的位置由一个 $k^{-1}\log k$ 阶的项代替。更大的步在注记 A.40 中考虑。

#### A.6. 势函数各步的递推（The steps of the potential as a recursion）

引理 A.30 的条件 (G3) 要求：势函数在一步的两端之间，即在 $z$ 与 $z/(1-\theta(z)/k)$ 之间，降低 $\frac2k$（不计参数 $\delta_0$ 与 $\varepsilon_2$ 的影响）。§8 与定理 A.31 的势函数通过一个微分不等式来实现这一点：它们在点 $v$ 处的对数导数由 $\theta(v)$ 控制，而由于 $\theta(\cdot)$ 沿一步递减，它们在大多数步上降低得比 $\frac2k$ 更多。本节则照字面施加该要求。势函数在 $z$ 处的值定义为 $\frac2k$ 加上从 $z$ 开始的一步的终点处的值；更确切地说，加上从任一点 $v\geqslant z$ 开始的所有步的终点中最小的那个处的值，因为势函数必须是单调的。此时 $z\mathcal{G}(z)$ 不再是凹的，引理 8.1(iv) 与推论 8.5 的第二个断言随之失效。它们在 §9 中只用于引理 9.1，而引理 9.1 用 $f$ 的一个矩与 Weyl 型界给出剪去高度 $Q\geqslant P^{1/2}$ 的弧所需的容许指数（比较注记 11.5）。我们以另一种方式剪去这些弧。经过 [7, Lemma 3.4] 的变量替换后，Weyl 型界 [7, (5.6)] 对每个较短的求和成立，于是只需考虑这些求和在该界以下的值，而这样的和取大值的集合的测度由命题 8.3 本身（引理 A.34 与命题 A.35）控制。这样，$f$ 节省因子 $Y^\tau$ 的弧就可以用超过 $k\mathcal{G}(z_\ast)$（对某个 $z_\ast<\tau$）的任意变量个数剪去，无论 $z\mathcal{G}(z)$ 是否凹。结果便是定理 A.36：它用单个步序列来界定 $G(k)$，该序列从略低于 Weyl 型界的指数处开始，止于 $\frac{1}{10}$ 以下，且不需要估计任何积分。该定理对一切 $k\geqslant6$ 成立；其数值推论在 §A.7 中给出。

**按大值剪枝。** 我们转向高度 $Q\geqslant P^{1/2}$ 的弧。下面的结果代替引理 9.1 与命题 9.2；(9.1) 中的数 $b$、$r$ 与 $t$ 在其中不出现。设 $k\geqslant6$，并设 $(\Psi^\circ,\tau^\circ)$ 是 §A.4 的两对之一；两种情形下都有 $\tau^\circ<\frac{1}{40}$，因为 $\tau_k\leqslant\tau_6<\frac{1}{54}$ 且 $T_k\geqslant T_7>48$。

[7] 的容许指数如引理 A.29(iii) 所取，于是 $\tau(k)\geqslant\tau^\circ$。对 $1\leqslant Y\leqslant P$ 与 $1\leqslant\pi\leqslant R$，记
$$f(\alpha;Y,\pi):=\sum_{n\in\mathcal{A}(Y,\pi)}e(\alpha n^k),$$
并对 $q\in\mathbb{N}$ 置 $\mathfrak{N}_q(Q;P):=\mathfrak{M}_q(Q;P)\setminus\mathfrak{M}_q(Q/2;P)$，使得 $\mathfrak{N}(Q;P)\subseteq\bigcup_{q\leqslant Q}\mathfrak{N}_q(Q;P)$。我们用到 [7] 的如下结果。在 (C1)–(C4) 中，数 $\varepsilon_3>0$ 任意，数 $s>1$ 为实数，参数 $\eta$ 相对 $\varepsilon_3$、$k$、$s$ 与各容许指数足够小，且隐含常数可依赖于这些数。在 (C2) 与 (C3) 中我们沿用 [7] 的记号：$\pi$ 为素数，$z$ 为自然数。

**（C1）** [7, Lemma 3.4]：若 $1\leqslant Q\leqslant P^{k/2}$ 且 $M\geqslant R$，又 $1\leqslant q\leqslant Q$，则
$$\int_{\mathfrak{N}_q(Q;P)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll(MR)^{s-1}I_q(M;\mathfrak{N})+QM^sP^{\varepsilon_3-k},$$
其中 $I_q(M;\mathfrak{N})$ 是 [7, (3.4)] 中的积分。

**（C2）** [7, (5.4)]：若 $1\leqslant Q\leqslant\frac12P^{k/2}R^{-k}$ 且 $M:=P(2Q)^{-2/k}R^{-1}$，于是 $M\geqslant R$，则
$$\sum_{q\leqslant Q}I_q(M;\mathfrak{N})\ll P^{\varepsilon_3}\sum_{\pi\leqslant R}\ \sum_{m\in\mathcal{B}'(M,\pi,R)}m^{-k}\sum_{z\in\mathcal{A}(P/m,R)}V_s(\pi,m,z),$$
其中 $\mathcal{B}'(M,\pi,R)$ 是那些 $v\in\mathcal{A}(M\pi,R)$ 的集合：$v>M$、被 $\pi$ 整除且没有小于 $\pi$ 的素因子；它在 [7, Lemma 3.3] 中记作 $\mathcal{B}(M,\pi,R)$，且 $\mathcal{B}'(M,\pi,R)\subseteq(M,MR]$。此外
$$V_s(\pi,m,z):=\int_{\mathfrak{N}(Q;P/m)}\left|f\left(\alpha z^k;\frac{P}{mz},\pi\right)\right|^s\,\mathrm{d}\alpha.$$

**（C3）** [7, (5.6)]：在 (C2) 的情形下，存在与 $Q$、$\pi$、$m$、$z$ 及 $\alpha$ 无关的数 $C_4$，使得
$$\left|f\left(\alpha z^k;\frac{P}{mz},\pi\right)\right|\leqslant C_4P^{\varepsilon_3}\left(\frac{P}{m}\right)^{1-\tau(k)}z^{-1/2}\qquad(\alpha\in\mathfrak{N}(Q;P/m)).$$

**（C4）** [7, Lemma 5.1]：设 $t'$ 为偶整数，$\Delta_{t'}$ 为容许指数；若 $a'\in\mathbb{Z}$ 与 $q'\in\mathbb{N}$ 互素且 $\Theta_1:=q'+P^k|q'\alpha-a'|$，则
$$f(\alpha)\ll q'^{\varepsilon_3}P^{1+\varepsilon_3}\left(P^{\Delta_{t'}}(\Theta_1^{-1}+P^{-k/2}+P^{-k}\Theta_1)\right)^{2/t'^2}+P^{1/2+\varepsilon_3}.$$
这些展示式 [7, (5.4)–(5.6)] 是 [7, Theorem 5.2] 证明中的步骤；它们不使用该定理关于指数 $\Delta_s^*$ 的假设，该假设只在之后才进入；而界 (5.6) 对 $\pi$、$m$、$z$ 与 $\alpha$ 一致成立，正如 (C3) 所述。

**引理 A.34（截断矩）.** 在 §9 的情形下，参数如 §A.4 所取，设 $\mathcal{G}$ 为 $(0,\infty)$ 到 $[0,\infty)$ 的非增函数，$0<u\leqslant1$，并置
$$\Phi(x,\lambda):=k\lambda\mathcal{G}\big(\max\{\lambda,\gamma u\}/x\big)\quad(\lambda>0),\qquad\Phi(x,0):=0.$$
假定命题 8.3 的断言对此函数 $\Phi$ 成立，且对 $\gamma\leqslant x\leqslant1$，函数 $\lambda\mapsto\Phi(x,\lambda)-2k\lambda$ 在 $[0,\frac13x]$ 上非减。设 $s>2k$ 与 $0<z_*\leqslant\frac15$ 为实数且 $\xi:=s-k\mathcal{G}(z_*)>0$。设 $P^\gamma\leqslant Y\leqslant P$、$a\in\mathcal{W}(Y)$，$V>0$，并置 $w:=\max\{1,VY^{z_*-1}\}$。则对大 $P$ 有
$$\int_{\mathbb{T}}|F_a(\alpha)|^s\mathbf{1}\big[|F_a(\alpha)|\leqslant V\big]\,\mathrm{d}\alpha\leqslant s\left(\frac1\xi+\frac1{s-2k}\right)w^{s-2k}Y^{s-k-\xi z_*}P^{4k\gamma+2\varepsilon}.$$

**证明.** 记该积分为 $I$，并写 $Y=P^y$，于是 $\gamma\leqslant y\leqslant1$。由于 $|F_a|\leqslant Y$，有
$$I=\int_0^\infty sU^{s-1}\,\mathrm{meas}\{\alpha:U\leqslant|F_a(\alpha)|\leqslant V\}\,\mathrm{d}U\leqslant\int_0^{\min\{V,Y\}}sU^{s-1}\,\mathrm{meas}\{\alpha:|F_a(\alpha)|\geqslant U\}\,\mathrm{d}U.$$
由 $V=YP^{-\lambda_V}$ 定义 $\lambda_V$，并令 $\lambda_0:=\max\{\lambda_V,0\}$。代入 $U=YP^{-\lambda}$，并利用假设，得到
$$\mathrm{meas}\{\alpha:|F_a(\alpha)|\geqslant YP^{-\lambda}\}\leqslant Y^{-k}D(Y,P^\lambda)\leqslant Y^{-k}P^{4k\gamma+2\varepsilon+\Phi(y,\lambda)}\qquad(\lambda\geqslant0).$$
于是
$$I\leqslant sLY^{s-k}P^{4k\gamma+2\varepsilon}\int_{\lambda_0}^\infty P^{\Phi(y,\lambda)-s\lambda}\,\mathrm{d}\lambda.$$
令 $\lambda_1:=z_*y$，于是 $\lambda_1\leqslant\frac15y$。若 $\lambda\geqslant\lambda_1$，则 $\max\{\lambda,\gamma u\}/y\geqslant z_*$；由于 $\mathcal{G}$ 非增，这给出 $\Phi(y,\lambda)\leqslant k\lambda\mathcal{G}(z_*)=(s-\xi)\lambda$。若 $0\leqslant\lambda\leqslant\lambda_1$，则由假设 $\Phi(y,\lambda)\leqslant\Phi(y,\lambda_1)-2k(\lambda_1-\lambda)$，因此 $\Phi(y,\lambda)-s\lambda\leqslant-\xi\lambda_1+(s-2k)(\lambda_1-\lambda)$。从而
$$\int_{\lambda_0}^\infty P^{\Phi(y,\lambda)-s\lambda}\,\mathrm{d}\lambda\leqslant\frac{P^{-\xi\lambda_1}}{L}\left(\frac1\xi+\frac{P^{(s-2k)\max\{\lambda_1-\lambda_0,0\}}}{s-2k}\right).$$
最后，$P^{-\xi\lambda_1}=Y^{-\xi z_*}$，且 $P^{\lambda_1-\lambda_0}\leqslant P^{\lambda_1-\lambda_V}=VY^{z_*-1}\leqslant w$。由于 $w\geqslant1$，引理成立。 □

关于整个 $\mathbb{T}$ 上 $s$ 阶矩的结论依赖于 $\mathcal{G}$ 在全部 $(0,1]$ 上的值（推论 8.5）。截断矩除因子 $w^{s-2k}$ 之外只依赖于它在 $[z_*,\infty)$ 上的值。

**命题 A.35.** 设 $\mathcal{G}$、$u$ 与 $\Phi$ 如引理 A.34，并假设该引理关于 $\Phi$ 的假设成立。设 $s>2k$ 与 $0<z_*<\tau^\circ$ 为实数且 $\xi:=s-k\mathcal{G}(z_*)>0$，并假定 $(4k+s)\gamma+2\varepsilon\leqslant\xi z_*/(8k)$。若 $\eta$ 充分小，则
$$\int_{\mathfrak{m}(Q)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll P^{s-k}Q^{-\xi z_*/k}\qquad(P^{1/2}\leqslant Q\leqslant P^{k/2}).$$

这是 [7, Theorem 5.3] 的类比，其中假设 $\Delta_s^*<0$ 被替换为对某个 $z_*<\tau^\circ$ 有 $k\mathcal{G}(z_*)<s$。证明仿照 [7, Theorems 5.2 and 5.3]。唯一的变化是：较短和式的矩在 [7, §5] 中借助其上确界的界与容许指数来估计，这里则用截断矩代替。

**证明.** 令
$$\varepsilon_3:=\frac12\min\left\{\frac{\xi z_*}{8k},\frac{\tau^\circ-z_*}{k+2}\right\},$$
并取 $\eta$ 充分小，使得 $\eta s\leqslant\xi z_*/(8k)$、$k\eta<\tau^\circ-z_*$，且 (C1)–(C4) 对此 $\varepsilon_3$ 成立。置 $\kappa:=\varepsilon_3+\eta s+(4k+s)\gamma+2\varepsilon$；则 $\kappa\leqslant3\xi z_*/(8k)$。由于 $0<\xi\leqslant s$ 且 $z_*<\tau^\circ<\frac1{40}$（如在 (C1) 之前所指出的），又 $s>2k\geqslant12$，我们有
$$\tfrac12s-\xi z_*\geqslant2\qquad\text{and}\qquad s-k-\xi z_*\geqslant2. \tag{A.58}$$
令 $Q_1:=\frac12P^{k/2}R^{-k}$，并设 $P^{1/2}\leqslant Q\leqslant P^{k/2}$。

**极端弧.** 设 $\alpha\in\mathbb{T}\setminus\mathfrak{M}(Q_1;P)$。由 Dirichlet 定理，存在互素整数 $a'$ 与 $q'$，满足 $1\leqslant q'\leqslant P^{k/2}$ 且 $|q'\alpha-a'|\leqslant P^{-k/2}$。数 $\Theta_1:=q'+P^k|q'\alpha-a'|$ 满足 $\Theta_1\leqslant2P^{k/2}$，且 $\Theta_1>Q_1$，因为否则 $\alpha$ 将落在 $\mathfrak{M}(Q_1;P)$ 中。于是 $\Theta_1^{-1}+P^{-k/2}+P^{-k}\Theta_1\leqslant5R^kP^{-k/2}$。设 $w_0\in\mathbb{N}$ 为使 $\tau(k)$ 的定义中最大值达到的数；它存在，因为 $\tau(k)\geqslant\tau^\circ>0$，而属于 $w$ 的项至多为 $k/(4w^2)$。取 $t'=2w_0$ 应用 (C4)，于是 $(k-2\Delta_{t'})/t'^2=\tau(k)\geqslant\tau^\circ$。由于 $t'\geqslant2$，有 $R^{2k/t'^2}\leqslant P^{k\eta/2}$，从而得到
$$f(\alpha)\ll P^{1-\tau^\circ+(k/2+1)\varepsilon_3+k\eta/2}+P^{1/2+\varepsilon_3}.$$
这里 $(k/2+1)\varepsilon_3+k\eta/2<\frac34(\tau^\circ-z_*)$，且 $z_*+\varepsilon_3<\frac12$。所以当 $P$ 大时 $|f(\alpha)|\leqslant P^{1-z_*}$，而取 $Y=P$、$V=P^{1-z_*}$ 与 $\mathcal{A}(P,R)$ 的示性函数（于是 $w=1$）应用引理 A.34，给出
$$\int_{\mathbb{T}\setminus\mathfrak{M}(Q_1;P)}|f(\alpha)|^s\,\mathrm{d}\alpha\leqslant\int_{\mathbb{T}}|f(\alpha)|^s\mathbf{1}\big[|f(\alpha)|\leqslant P^{1-z_*}\big]\,\mathrm{d}\alpha\notag$$
$$\ll P^{s-k-\xi z_*+4k\gamma+2\varepsilon}\leqslant P^{s-k+\kappa}Q^{-2\xi z_*/k}. \tag{A.59}$$
**中等高度的弧.** 设 $P^{1/2}\leqslant Q'\leqslant Q_1$，并令 $M:=P(2Q')^{-2/k}R^{-1}$，如 (C2) 中以 $Q'$ 代替 $Q$。设 $\pi\leqslant R$、$m\in\mathcal{B}'(M,\pi,R)$、$z\in\mathcal{A}(P/m,R)$，并置 $Y:=P/(mz)$、$V:=C_4P^{\varepsilon_3}(P/m)^{1-\tau(k)}z^{-1/2}$。由 (C3)，对 $\alpha\in\mathfrak{N}(Q';P/m)$ 有 $|f(\alpha z^k;Y,\pi)|\leqslant V$。令 $h(\beta):=|f(\beta;Y,\pi)|^s\mathbf{1}[|f(\beta;Y,\pi)|\leqslant V]$。由于 $h$ 非负且以 1 为周期，
$$V_s(\pi,m,z)\leqslant\int_0^1h(\alpha z^k)\,\mathrm{d}\alpha=\int_{\mathbb{T}}h(\beta)\,\mathrm{d}\beta.$$
这里 $f(\cdot;Y,\pi)=F_a$，其中 $a$ 是 $\mathcal{A}(Y,\pi)$ 的示性函数；因 $\pi\leqslant R$，$a\in\mathcal{W}(Y)$。先设 $Y\geqslant P^\gamma$。由于 $m\leqslant MR$，有 $P/m\geqslant(2Q')^{2/k}\geqslant P^{1/k}$；又 $\tau(k)\geqslant\tau^\circ>z_*$ 且 $\varepsilon_3<(\tau^\circ-z_*)/k$，可见对大 $P$ 有
$$VY^{z_*-1}=C_4P^{\varepsilon_3}\left(\frac Pm\right)^{z_*-\tau(k)}z^{1/2-z_*}\leqslant C_4P^{\varepsilon_3-(\tau^\circ-z_*)/k}z^{1/2}\leqslant z^{1/2}.$$
由 $w\leqslant z^{1/2}$ 应用引理 A.34，得到
$$\int_{\mathbb{T}}h(\beta)\,\mathrm{d}\beta\ll z^{(s-2k)/2}\left(\frac{P}{mz}\right)^{s-k-\xi z_*}P^{4k\gamma+2\varepsilon}=\left(\frac Pm\right)^{s-k-\xi z_*}z^{\xi z_*-s/2}P^{4k\gamma+2\varepsilon}.$$
若 $Y<P^\gamma$，则平凡地（当 $Y<1$ 时和式可为空）
$$\int_{\mathbb{T}}h(\beta)\,\mathrm{d}\beta\leqslant Y^s\leqslant Y^{s-k-\xi z_*}P^{\gamma(k+\xi z_*)}\leqslant\left(\frac Pm\right)^{s-k-\xi z_*}z^{-(s-k-\xi z_*)}P^{(k+s)\gamma}.$$
由 (A.58)，在两种情形下都有
$$V_s(\pi,m,z)\ll\left(\frac Pm\right)^{s-k-\xi z_*}z^{-2}P^{(4k+s)\gamma+2\varepsilon}.$$
把它代入 (C2)。关于 $z$ 的求和至多贡献 $\sum_zz^{-2}<2$；素数 $\pi\leqslant R$ 至多有 $R=P^\eta$ 个；且由 $\mathcal{B}'(M,\pi,R)\subseteq(M,MR]$ 与 $s-\xi z_*>2$，有
$$\sum_{M<m\leqslant MR}m^{-k}\left(\frac Pm\right)^{s-k-\xi z_*}\leqslant P^{s-k-\xi z_*}\sum_{m>M}m^{-(s-\xi z_*)}\ll P^{s-k}M^{1-s}\left(\frac PM\right)^{-\xi z_*}.$$
于是 $\sum_{q\leqslant Q'}I_q(M;\mathfrak{N})\ll P^{\varepsilon_3+\eta+(4k+s)\gamma+2\varepsilon}P^{s-k}M^{1-s}(P/M)^{-\xi z_*}$。现在把 (C1) 对 $q\leqslant Q'$ 求和。由于 $\mathfrak{N}(Q';P)\subseteq\bigcup_{q\leqslant Q'}\mathfrak{N}_q(Q';P)$ 且 $R^{s-1}=P^{\eta(s-1)}$，我们有
$$\int_{\mathfrak{N}(Q';P)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll P^{s-k+\kappa}\left(\frac PM\right)^{-\xi z_*}+Q'^2M^sP^{\varepsilon_3-k}.$$
这里 $P/M=(2Q')^{2/k}R\geqslant Q'^{2/k}$，且 $Q'^2M^s\leqslant P^sQ'^{2-2s/k}\leqslant P^sQ'^{-2\xi z_*/k}$，因为 $s-k\geqslant\xi z_*$。因此
$$\int_{\mathfrak{N}(Q';P)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll P^{s-k+\kappa}Q'^{-2\xi z_*/k}\qquad(P^{1/2}\leqslant Q'\leqslant Q_1). \tag{A.60}$$

**结论.** 若 $Q\geqslant Q_1$，则 $\mathfrak{m}(Q)\subseteq\mathbb{T}\setminus\mathfrak{M}(Q_1;P)$，(A.59) 适用。若 $Q<Q_1$，取 $J_0\geqslant0$ 为使 $2^{-J_0-1}Q_1\leqslant Q$ 的最小整数。则
$$\mathfrak{m}(Q)\subseteq\left(\mathbb{T}\setminus\mathfrak{M}(Q_1;P)\right)\cup\bigcup_{j=0}^{J_0}\mathfrak{N}(2^{-j}Q_1;P),$$
且由 $J_0$ 的选取，对 $0\leqslant j\leqslant J_0$ 有 $2^{-j}Q_1\geqslant2^{-J_0}Q_1>Q\geqslant P^{1/2}$。由 (A.59) 与 (A.60) 得
$$\int_{\mathfrak{m}(Q)}|f(\alpha)|^s\,\mathrm{d}\alpha\ll P^{s-k+\kappa}Q^{-2\xi z_*/k}\left(1+\sum_{i\geqslant0}2^{-2i\xi z_*/k}\right)\ll P^{s-k+\kappa}Q^{-2\xi z_*/k}.$$
最后，因 $Q\geqslant P^{1/2}$ 且 $2\kappa\leqslant\frac43\xi z_*/k$，有 $P^\kappa\leqslant Q^{2\kappa}\leqslant Q^{\xi z_*/k}$。 □

当 $z\mathcal{G}(z)$ 为凹函数时，结论即 Remark 11.5 中所述者；本命题的要点在于并不需要凹性。

**该定理.** 如前，记 $(\Psi^\circ,\tau^\circ)$ 为 §A.4 中的两对之一。

**定理 A.36.** 设 $k\geqslant6$。设 $n\geqslant1$ 为整数，$c_0<c_1<\cdots<c_n$ 为实数，且具有以下性质：
（R1）$0<c_0<\tau^\circ$ 且 $c_n<\frac12\zeta^\circ$；
（R2）$\inf\big\{v/(1-\theta_k(2v)/k):c_{j-1}\leqslant v<c_j\big\}>c_j$（$1\leqslant j\leqslant n$）；
（R3）$\Psi^\circ(c_{n-1})-\Psi^\circ(c_n)\geqslant\frac2k$。
置 $Y:=k\Psi^\circ(c_n)+2n$，并假定 $Y\geqslant4.19k$。
（i）有 $G(k)\leqslant\lfloor Y\rfloor+1$。
（ii）定理 2.5 的结论（其中 $\varrho^\dagger$ 按该处定义）对 $k$ 与每个实数 $s_1>Y$ 成立，定理 2.4 的结论对 $k$ 与每个整数 $\ell>\frac12Y$ 成立。参数按 $k$、$s_1$ 或 $\ell$、数 $c_0,\ldots,c_n$ 以及情形来选取。

定理 2.4 与 2.5 是对 $k\geqslant37$ 与一个容许数 $\Theta$ 陈述的；第 (ii) 部分对二者皆无要求。条件 (R2) 说明：每个始于 $[c_{j-1},c_j)$ 的步骤都终止于 $c_j$ 之外。这可以借助引理 A.28(v) 验证：若 $\tilde\theta$ 如该引理所述、定义在包含 $[2c_{j-1},2c_j]$ 的一个区间上，则只要 $c_j<c_{j-1}/(1-\tilde\theta(2c_{j-1})/k)$，对 $j$ 的 (R2) 便成立。于是点 $c_j$ 可递归地定义，且每一步都尽其起点处最佳链所允许地长。条件 (R3) 说明最后一步不增加 $Y$：它等价于 $k\Psi^\circ(c_n)+2n\leqslant k\Psi^\circ(c_{n-1})+2(n-1)$。

**证明. 参数.** 由 (R2) 存在数 $\epsilon\in(0,\frac1k]$ 使
$$\frac{v}{1-\theta_k(2v)/k}\geqslant\frac{c_j}{1-\epsilon}\qquad(c_{j-1}\leqslant v<c_j,\ 1\leqslant j\leqslant n). \tag{A.61}$$
由引理 A.29(i)，函数 $\Psi^\circ$ 连续且递减，故由 (R3) 存在唯一的数 $z_0$ 使
$$c_{n-1}\leqslant z_0<c_n\qquad\text{且}\qquad\Psi^\circ(z_0)=\Psi^\circ(c_n)+\frac2k.$$
令 $\Theta:=\theta_k(2c_0)$。则 $\frac23\leqslant\theta_k(2c_n)\leqslant\Theta\leqslant\frac12k$；这里第一个不等式成立，因为引理 A.27(iii) 给出 $\sigma_k(\frac23)\geqslant\frac14$，而 $2c_n<\zeta^\circ<\frac14$。又因 $\sigma_k$ 左连续，有 $\sigma_k(\Theta)\geqslant2c_0>0$。于是 §A.4 中关于参数的段落适用于此 $\Theta$：参数 $\delta_0,\varepsilon_2,\gamma,\varepsilon$ 满足 (A.52)，而 $\theta(\cdot)$ 如该处定义。我们假设 $\delta_0$ 与 $\varepsilon_2$ 小到
$$\delta_0+\varepsilon_2\leqslant\epsilon\qquad\text{且}\qquad z_0\leqslant(1-\delta_0)c_n. \tag{A.62}$$
由 (A.53) 便有 $\theta(z_0)\geqslant\theta_k(2c_n)\geqslant\frac23$。

**步骤.** 对 $0<v\leqslant\zeta^\circ$ 令 $S(v):=v/(1-\theta(v)/((1+\varepsilon_2)k))$，即引理 A.30(ii) 在 $v$ 处所允许的最短步骤的终点；并令
$$\underline{S}(z):=\inf\{S(v):z\leqslant v\leqslant\zeta^\circ\}\qquad(0<z\leqslant\zeta^\circ).$$
我们需要两个事实。第一，有
$$\frac{z}{1-1/(2k)}\leqslant\underline{S}(z)\leqslant S(z)\leqslant2z,\qquad\underline{S}(z)\leqslant\underline{S}(z')\leqslant\frac{z'}{z}\underline{S}(z)\qquad(0<z<z'\leqslant\zeta^\circ). \tag{A.63}$$
事实上，$1\leqslant\theta(v)\leqslant\frac12k$ 且 $1+\varepsilon_2\leqslant2$，这给出第一串不等式；而 $\underline{S}$ 按其定义为非减。若 $\underline{S}(z)<\underline{S}(z')$，则 $\underline{S}(z)$ 是 $S(v)$ 在 $z\leqslant v<z'$ 上的下确界；对这些 $v$ 有 $\theta(v)\geqslant\theta(z')$，因此 $S(v)\geqslant(z/z')S(z')\geqslant(z/z')\underline{S}(z')$。特别地，$\underline{S}$ 连续。第二，有
$$\underline{S}(z)\geqslant c_j\qquad\text{当 } c_{j-1}\leqslant z\leqslant\zeta^\circ \text{ 且 } 1\leqslant j\leqslant n. \tag{A.64}$$
为看清这一点，设 $z\leqslant v\leqslant\zeta^\circ$ 且 $v':=v/(1-\delta_0)$。则 $v'>c_{j-1}\geqslant c_0$，故 $\theta_k(2v')\leqslant\Theta$，且由 (A.53) 有 $\theta(v)=\theta_k(2v')$。对 $0\leqslant a\leqslant\frac12$ 有
$$\frac{1-a}{1-a/(1+\varepsilon_2)}=1-\frac{a\varepsilon_2}{1+\varepsilon_2-a}\geqslant1-\varepsilon_2;$$
取 $a=\theta(v)/k$，这说明
$$S(v)\geqslant(1-\delta_0)(1-\varepsilon_2)\frac{v'}{1-\theta_k(2v')/k}.$$
若 $v'<c_j$，则最后一个分式由 (A.61) 至少为 $c_j/(1-\epsilon)$；若 $v'\geqslant c_j$，则它至少为 $c_j/(1-\frac1k)\geqslant c_j/(1-\epsilon)$。由于由 (A.62) 有 $(1-\delta_0)(1-\varepsilon_2)\geqslant1-\epsilon$，便得到 $S(v)\geqslant c_j$，即 (A.64)。

**势函数.** 我们置
$$\mathcal{G}(z):=\Psi^\circ(z)\ (z\geqslant z_0),\qquad\mathcal{G}(z):=\max\left\{\Psi^\circ(z_0),\ \frac2k+\mathcal{G}\big(\underline{S}(z)\big)\right\}\ (0<z<z_0).$$
由 (A.63) 中第一个不等式，这依次在区间 $[z_0(1-\frac1{2k})^m,\infty)$（$m=1,2,\ldots$）上定义 $\mathcal{G}$，从而在 $(0,\infty)$ 上定义。令 $L:=\Psi^\circ(z_0)-2$。我们断言 $\mathcal{G}$ 连续且非增，且
$$0\leqslant\mathcal{G}(z)-\mathcal{G}(z')\leqslant L\log\frac{z'}{z}\qquad(0<z<z'\leqslant\zeta^\circ), \tag{A.65}$$
并且
$$\mathcal{G}(z)\leqslant\Psi^\circ(c_n)+\frac{2(n-j+1)}{k}\qquad(z\geqslant c_{j-1},\ 1\leqslant j\leqslant n+1). \tag{A.66}$$
在 $[z_0,\infty)$ 上函数 $\mathcal{G}$ 连续且递减。对几乎所有的 $v\in(z_0,\zeta^\circ)$，不等式 (A.55) 给出 $\mathcal{G}'(v)\leqslant\Psi^\circ(v)-2\leqslant L$，故当 $z\geqslant z_0$ 时 (A.65) 成立。现设 $z_1\leqslant z_0$，且 $\mathcal{G}$ 在 $[z_1,\infty)$ 上连续非增，并对 $z_1\leqslant z<z'\leqslant\zeta^\circ$ 满足 (A.65)；我们证明以 $z_1(1-\frac1{2k})$ 代替 $z_1$ 后同样成立。对 $z_1(1-\frac1{2k})\leqslant z<z_0$ 有 $z_1\leqslant\underline{S}(z)\leqslant2z<\zeta^\circ$。于是由 (A.63)，函数 $z\mapsto\mathcal{G}(\underline{S}(z))$ 在该范围上连续非增，且对其中 $z<z'$ 有
$$\mathcal{G}(\underline{S}(z))-\mathcal{G}(\underline{S}(z'))\leqslant L\log\frac{\underline{S}(z')}{\underline{S}(z)}\leqslant L\log\frac{z'}{z}.$$
加上 $\frac2k$ 并与常数取最大值后，这些性质保持不变。当 $z$ 从下方趋于 $z_0$ 时，$\mathcal{G}(z)$ 趋于 $\max\{\Psi^\circ(z_0),\frac2k+\Psi^\circ(\underline{S}(z_0))\}$；而它就是 $\Psi^\circ(z_0)=\mathcal{G}(z_0)$，因为由 (A.64) 有 $\underline{S}(z_0)\geqslant c_n$ 且 $\frac2k+\Psi^\circ(c_n)=\Psi^\circ(z_0)$。故 $\mathcal{G}$ 在 $z_0$ 处连续，断言对 $[z_1(1-\frac1{2k}),\infty)$ 成立；对 $z<z_0<z'$，把关于 $z,z_0$ 与 $z_0,z'$ 的两条 (A.65) 相加即可。由归纳，$\mathcal{G}$ 在 $(0,\infty)$ 上连续非增，且 (A.65) 成立。最后，(A.66) 对 $n+1-j$ 归纳证明。对 $j=n+1$ 它成立，因为 $c_n>z_0$。设 $j\leqslant n$ 且 $z\geqslant c_{j-1}$。若 $z\geqslant z_0$，则 $\mathcal{G}(z)\leqslant\Psi^\circ(z_0)=\Psi^\circ(c_n)+\frac2k$。若 $z<z_0$，则由 (A.64) 有 $\underline{S}(z)\geqslant c_j$，故由 $j+1$ 的情形 $\mathcal{G}(\underline{S}(z))\leqslant\Psi^\circ(c_n)+\frac{2(n-j)}{k}$，而 (A.66) 由 $\mathcal{G}(z)$ 的定义得出。对 $j=1$ 与 $z=c_0$ 我们得到
$$k\mathcal{G}(c_0)\leqslant k\Psi^\circ(c_n)+2n=Y. \tag{A.67}$$

**归纳.** 我们以 $u:=c_0$ 与数 $z_0$ 应用引理 A.30。有 $c_0\leqslant c_{n-1}\leqslant z_0<c_n<\frac12\zeta^\circ$ 且 $\theta(z_0)\geqslant\frac23$，而 (G1) 由 $\mathcal{G}$ 的定义成立。由已证之事，$\mathcal{G}$ 非增，且它局部 Lipschitz 连续（因为 (A.65) 以及它在 $[z_0,\infty)$ 上与 $\Psi^\circ$ 一致）。此外，由 (A.65) 且因在 $(0,z_0]$ 上 $\mathcal{G}\geqslant\Psi^\circ(z_0)$，对几乎所有 $z\in(0,z_0)$ 有
$$-z\mathcal{G}'(z)\leqslant L=\Psi^\circ(z_0)-2\leqslant\mathcal{G}(z)-2;$$
这就是 (G2)。对 (G3)，设 $0<z<z_0$ 且 $z'\geqslant\underline{S}(z)$。则 $z'\geqslant\underline{S}(z)$，且因 $\mathcal{G}$ 非增，$\mathcal{G}(z)$ 的定义给出
$$\mathcal{G}(z')\leqslant\mathcal{G}(\underline{S}(z))\leqslant\mathcal{G}(z)-\frac2k.$$
于是引理 A.30 适用。取 $\Phi(x,\lambda):=k\lambda\mathcal{G}(\max\{\lambda,\gamma c_0\}/x)$，则命题 8.3 的断言成立，且对 $\gamma\leqslant x\leqslant1$，函数 $\lambda\mapsto\Phi(x,\lambda)-2k\lambda$ 在 $[0,\zeta^\circ x]$ 上非减。

**圆法.** 设 $s>Y$ 为实数。由假设 $s>4.19k\geqslant4k+1$。取定 $z_*$ 使 $c_0<z_*<\tau^\circ$。由 (A.67) 有 $k\mathcal{G}(z_*)\leqslant k\mathcal{G}(c_0)\leqslant Y<s$。因此引理 A.34 与命题 A.35 关于 $\mathcal{G},s,z_*$ 的假设成立，其中 $u=c_0$、$\xi=s-k\mathcal{G}(z_*)\geqslant s-Y$。势函数依赖于 $\delta_0$ 与 $\varepsilon_2$，但不依赖于仍待选取的参数。我们选取满足 (A.52) 且 $(4k+s)\gamma+2\varepsilon\leqslant\xi z_*/(8k)$ 的 $\gamma,\varepsilon$，然后取 $\eta$ 小到除 §3 与引理 A.29、A.30 的要求之外，命题 A.35 适用、§9.1 的 (B3) 对 $u=s$ 与 $\varrho=1$ 成立、且 (V) 成立；这是可能的，因为 $(s-2\lfloor k/2\rfloor-4)/(2k)>(3k-3)/(2k)>1$。置 $\nu_0:=\min\{\xi z_*/k,1/(6k)\}$。对 $P^{1/2}\leqslant Q\leqslant P^{k/2}$，命题 A.35 给出
$$\int_{\mathfrak{m}(Q)}|f|^s\,\mathrm{d}\alpha\ll P^{s-k}Q^{-\xi z_*/k}\leqslant P^{s-k}Q^{-\nu_0}.$$
对 $1\leqslant Q<P^{1/2}$ 有 $\mathfrak{m}(Q)\subseteq\mathfrak{m}(P^{1/2})\cup\big(\mathfrak{M}(P^{1/2};P)\setminus\mathfrak{M}(Q;P)\big)$，而 (B3) 把第二个集合上的积分界为 $P^{s-k}Q^{-1}$；由于 $P^{-\nu_0/2}\leqslant Q^{-\nu_0}$ 且 $Q^{-1}\leqslant Q^{-\nu_0}$，我们得到对 $1\leqslant Q\leqslant P^{k/2}$ 的 (9.2)，其中 $\nu_0$ 如此。定理 2.3 证明中 §9.2 标题为“圆法”的那一部分只用到 (9.2)、(V)、不等式 $s\geqslant4k+1$ 与不等式 $\nu_0<1/(6k)$，它表明当 $s$ 为整数时 $G(k)\leqslant s$。这证明了 (i)。§§9.3 与 9.4 中定理 2.4 与 2.5 的证明对参数的选择与势函数的依赖，只通过 (9.2)（对 $s=2\ell$ 与 $s=s_1$）体现，而在定理 2.4 的情形还通过不等式 $2\ell>4.19k$（它成立是因为 $2\ell>Y\geqslant4.19k$）。定理 2.5 的证明中不等式 $s_1>4.19k$ 只用于说明 $\varrho^\dagger>1.5$，而这并不需要：该证明用到的是 $0<\varrho^\dagger\leqslant(s_1-k-5)/(2k)<(s_1-2\lfloor k/2\rfloor-4)/(2k)$，它因 $s_1>4k+1$ 而成立。这些证明不使用假设 $k\geqslant37$，且两种情形下相同。由于 $2\ell>Y$ 与 $s_1>Y$，刚才所证适用于 $s=2\ell$ 与 $s=s_1$。这给出 (ii)。 □

此证明中的数 $k\mathcal{G}(c_0)$ 不能通过另选势函数而降低，只要势函数要非增、要自某点 $z_0$ 起与 $\Psi^\circ$ 一致、且要在 $z_0$ 之下满足 (G3)：函数 $\mathcal{G}$ 是具有这些性质的最小者。与定理 A.31 相比有两项收益。该定理的势函数沿始于 $v$ 的步骤下降的量是用 $\theta(\cdot)$ 在整个步骤上的值形成的，而这些值小于 $\theta(v)$；对 $\tau_k$ 与 $z_k$ 之间的各步骤求和，这在 $\mathcal{Y}_k(\Theta_k)$ 中大致花费 $\log(\Theta_k/\theta_k(2z_k))$。其次，序列可以终止于 $\frac12\zeta^\circ$ 以下的任意点，而种子 $z_k$ 是预先给定的（对 $k=37$ 有 $z_{37}=\frac1{10}$，而下文所用的序列终止于 $c_n=0.1048\ldots$）。

#### A.7. 数值计算（Numerical values. The computation）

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

#### A.9. 定理的证明（Proofs of the theorems）

**定理 A.1 与 A.2 的证明.** 对 $6\leqslant k\leqslant5000$，由命题 A.37(i) 有 $G(k)\leqslant G^\flat(k)$。该命题的 (ii) 表明 $G^\flat(k)$ 小于 $C_0^\star k-0.46\sqrt k$，且当 $k\geqslant639$ 时小于 $C_0^\star k-\sqrt k$。设 $k\geqslant5000$。由命题 A.33 有
$$G(k)\leqslant C_0^\star k-0.9856\sqrt k+73\log k+12.$$
由于 $0.5256\sqrt k>73\log k+12$（此式对 $k=5000$ 成立，且 $0.5256\sqrt k-73\log k$ 随 $k$ 递增），故 $G(k)<C_0^\star k-0.46\sqrt k$。这证明了定理 A.1，以及对 $k\geqslant6$ 的定理 A.2；回忆 $C_0^\star<6.219628$。最后，对 $k\leqslant5$，界 (1.1) 给出 $G(k)\leqslant\lceil k(\log k+4.20032)\rceil\leqslant6k$，而 $6k<C_0^\star k$。 □

**定理 A.3 的证明.** （i）对 $6\leqslant k\leqslant5000$，这是命题 A.37(i) 与 (iii)。设 $k\geqslant5000$，令 $\Theta$ 如引理 A.32，并令 $\ell:=\lfloor\frac12\mathcal{Y}_k(\Theta)\rfloor+1$。由定理 A.31(ii) 与定理 2.4(i)，当 $k$ 不是 2 的幂时有 $G^+(k)\leqslant\ell$；而由命题 A.33，
$$\ell\leqslant\tfrac12\mathcal{Y}_k(\Theta)+1<\tfrac12C_0^\star k-0.4928\sqrt k+\tfrac76\log k+7<\tfrac12C_0^\star k-0.16\sqrt k;$$
最后一步成立，因为对 $k\geqslant5000$ 有 $0.3328\sqrt k>\frac76\log k+7$。
（ii）对 $7\leqslant k\leqslant20$ 这是命题 A.38，对 $21\leqslant k\leqslant36$ 这是命题 A.37(i)。 □

定理 A.3 之后提到的数 $197,394,\ldots,12700$ 是 §A.7 中数 $\ell^\flat(k)$ 在 $k=64,128,\ldots,4096$ 处的值，而那里提到的数 $20,44,96$ 分别是 $\ell^{\mathrm{VW}}(8)$、$\ell^{\mathrm{VW}}(16)$ 与 $\ell^\flat(32)$；由定理 A.36(ii) 与命题 A.38，它们在定理 2.4(ii) 中是容许的。对 $k=37,50,100,1000$，求得 $\ell^\flat(k)=112,154,308,3093$，于是 $G^+(37)\leqslant112$、$G^+(50)\leqslant154$、$G^+(100)\leqslant308$、$G^+(1000)\leqslant3093$；定理 1.3 之后记录的界是 $137,177,340,3195$。

**定理 A.4 的证明.** 设 $6\leqslant k\leqslant5000$。由命题 A.37(i)，定理 2.5 的结论对每个实数 $s_1>Y^\flat(k)$ 成立；而由该命题的 (ii)，$Y^\flat(k)$ 小于 $C_0^\star k-0.59\sqrt k$，且当 $k\geqslant471$ 时小于 $C_0^\star k-\sqrt k$。设 $k\geqslant5000$。由定理 A.31(ii)，定理 2.5 的结论对每个实数 $s_1>\mathcal{Y}_k(\Theta)$、$\frac49\leqslant\Theta\leqslant\Theta_k$ 成立。取 $\Theta$ 如引理 A.32；则由命题 A.33 与不等式 $0.4456\sqrt k>73\log k+11$（它对 $k=5000$ 成立，从而对 $k\geqslant5000$ 成立），有 $\mathcal{Y}_k(\Theta)<C_0^\star k-0.54\sqrt k$。定理 1.4 在 §10.3 末尾由定理 2.5 推出，而该推导无需改动即可适用。 □

同样地，可得到推论 2.6 的类似结论：定理 2.5 的结论对 $k\geqslant6$、$s_1=C_0^\star k-0.54\sqrt k$ 成立，对 $471\leqslant k\leqslant5000$、$s_1=C_0^\star k-\sqrt k$ 成立，对 $7\leqslant k\leqslant20$、每个 $s_1>Y^{\mathrm{VW}}(k)$ 成立，并对 $k\geqslant5000$、$s_1=C_0^\star k-0.9856\sqrt k+73\log k+11$ 成立。

**定理 A.5 的证明.** 由定理 A.31(iii)，只需给出该定理中的数 $\Theta,b,s_0$，使 $2s_0+(1+b)\cdot4.5139505k$ 小于所论指数的倒数。对 $37\leqslant k\leqslant5000$，这就是命题 A.39(i)。对 $k\geqslant5000$，我们使用命题 A.39(ii)（其中 $9.027901\,\Theta'b/2=2$），并注意对 $k\geqslant5000$ 有 $0.40\sqrt k>\frac73\log k+8.2$，因为此式对 $k=5000$ 成立且 $0.40\sqrt k-\frac73\log k$ 递增；于是
$$10.7336k-2.37\sqrt k+\tfrac73\log k+8.2<10.7336k-1.97\sqrt k<10.8k.$$
□

#### A.10. 注记（Remarks）

**注 A.40（$\sqrt k$ 阶项）. ** 在命题 A.33 中最大的步 $\Theta$ 略小于 $\sqrt k$。更大的步是有用的，而 §A.7 的链能达到它们：对 §A.8 的数 $\Theta^\natural(k)$ 与 $B^\natural(k)$，比值 $\Theta^\natural(k)/\sqrt k$ 在 $37\leqslant k\leqslant5000$ 时介于 $0.94$ 与 $1.25$ 之间，而对 $k=100,1000,5000$ 分别为 $1.06,1.19,1.24$。相应地，数 $(kB^\natural(k)-C_0^\star k)/\sqrt k$ 从 $k=37$ 处的 $-0.70$ 增到 $k=57$ 处的 $-0.25$，然后（除小于 $0.0015$ 的小幅回升外）递减到 $k=4999$ 处的 $-1.05$。对 $k<5000$，种子为 $\frac1{10}$，这大约花费 $(6.220804-C_0^\star)k=0.00118k$（比较引理 A.26 之后的注记）；在 $k=5000$ 处种子为 $\frac{41}{382}$，该数为 $-1.13$；而对 $k=10^4,10^5,10^6$，同样的计算给出 $-1.19,-1.30,-1.35$。由定理 A.31(i) 与对这些 $k$ 也成立的 (A.68)，数 $\lfloor kB^\natural(k)\rfloor$ 是 $G(k)$ 的上界；因此 $G(10^4)\leqslant62077$、$G(10^5)\leqslant621551$、$G(10^6)\leqslant6218281$。这三个界只是示例，我们的定理并不使用它们；它们说明定理 A.1 中的系数 $0.9856$ 不是该方法的极限。在命题 A.33 中，损失主要由 $\Theta$ 的选取造成，只有一小部分来自引理 A.32 的估计：在我们作过比较的点 $t>1/(D_\star(D_\star+1))$ 中，有 88% 的点上该引理的下界与 $\theta_k(t)$ 一致；而对 $k=5000$，命题 A.33 的第一个界为 $31055.33\ldots$，它比用求积法算得的同一 $\Theta$ 下的 $\mathcal{Y}_{5000}(\Theta)$ 值大 $1.48$，而 $\mathcal{Y}_{5000}(\Theta_{5000})\leqslant Y^\natural(5000)=31017.15\ldots$。对 $\theta>k$，推论 A.10 中的有效次数不再是紧邻 $U$ 的整数，$E_1$ 项取而代之；一个启发式计算表明，对 $k<\theta<\sqrt{2k}$，$\sigma_k(\theta)$ 约为 $(2-\theta^2/k)\sqrt\theta$。若果真如此，则 $\Theta_k\sim1.28\sqrt k$，而定理 A.31 的界为 $C_0^\star k-(c_\infty+o(1))\sqrt k$，其中
$$c_\infty=4-2\int_{2/9.027901}^{1}\sqrt{\frac{1+x}{x}}\,\mathrm{d}x=1.3819\ldots.$$
我们未曾试图证明这一点。

**注 A.41（改进的来源）. ** 与定理 2.3 相比，若干处已有改变：推论 A.10、引理 A.14、命题 A.15、推论 A.13、推论 A.18 与推论 A.24 的估计被加入节省函数；舍入损失的处理方式不同；步的范围不再受定义 2.2 限制；势函数计及步骤的精确长度；并且对 $k\leqslant5000$，使用了 §A.6 中带有不同剪枝的递推。推论 A.10、命题 A.15 以及推论 A.13、A.18、A.24（连同 $\frac{41}{382}$ 处的区制改变）共同决定了该常数。其余改变即使没有它们也会改进 §10 的界。假定定义 A.25 只用 §4 的估计形成，即用引理 4.3(ii) 中的数 $\varrho_j(U)-\frac12\vartheta$ 代替 (b)、用引理 4.4 代替 (c)；定理 A.31 对这一变体同样适用。对 $k=37,100,1000$，此时最大步约为 $4.03,8.09,28.00$，而用定向舍入、并以注 A.42 中的二分法计算 $\theta_k$ 所得的 Riemann 和给出界 $246,643,6358$，这是定理 A.31(i) 在此情形下所能提供的最好者；表 3 给出 $273,680,6389$，带当前节省函数的定理 A.31(i) 给出 $225,617,6190$（注 A.42），而递推给出 $224,615,6186$。去掉 (d) 中的数，递推给出 $224,618,6208$；去掉 (g) 中的数，给出 $224,615,6187$，即本附录先前版本的界；去掉 (f) 与 (g) 中的数，给出 $224,615,6196$；去掉 (e)、(f)、(g) 中的数，并把条件 $c_n<\frac{13}{120}$ 换成 $c_n<\frac1{10}$，给出 $224,616,6219$；而若只把 (b) 换成数 $\varrho_j(U)-\frac12\vartheta$，则给出 $228,615,6186$（全都在双精度下计算，$\theta_k$ 由二分法得到）。因此对这些 $k$，命题 A.15 贡献了改进中的 $0,3,22$，带区制改变的推论 A.13 贡献 $0,1,23$，推论 A.18 贡献 $0,0,9$，推论 A.24 贡献 $0,0,1$，引理 A.14 贡献 $4,0,0$：对较大的 $k$，指数对使后者变得多余。例如对 $k=37$，命题 10.5 中最大步为 $\Theta^\sharp=\frac{16}{37}$，这是由条件 $\Theta\leqslant\varpi(\Theta)k$ 所致，而项 $W_k(\Theta^\sharp)=1.997$ 占界的四分之一以上；如今 $\Theta^\natural(37)=6.48$，不再出现这样的项。于是对小 $k$，节省函数带来的改进与其余各项之和大致相当；而对大 $k$，节省函数是决定性的。

**注 A.42（两种势函数的比较）. ** 对 $37\leqslant k\leqslant5000$，§A.8 的数 $Y^\natural(k)$ 也可用于定理 A.31(i) 与 (ii)。取 $G^\natural(k):=\lfloor kB^\natural(k)\rfloor$ 与 $\ell^\natural(k):=\lfloor\frac12Y^\natural(k)\rfloor+1$，它们给出 $G(k)\leqslant G^\natural(k)$，且当 $k$ 不是 2 的幂时 $G^+(k)\leqslant\ell^\natural(k)$；例如对 $k=37,50,100,1000,5000$ 有 $G^\natural(k)=225,308,617,6190,31018$。递推在此范围内对每个 $k$ 都更好：有 $1.49<Y^\natural(k)-Y^\flat(k)<9.93$，差值在 $k=45$ 处最小、在 $k=4974$ 处最大；整数 $G^\natural(k)-G^\flat(k)$ 介于 $1$ 与 $10$ 之间，而 $\ell^\natural(k)-\ell^\flat(k)$ 介于 $0$ 与 $5$ 之间。对 $k<5000$，差值的一部分来自区制改变：定理 A.31 的势函数在 $\frac1{10}$ 处改变，而递推在 $\frac{13}{120}$ 以下某点改变。该差值不是 $\mathcal{Y}_k$ 数值求值的结果。事实上，由引理 A.28(i)，数 $\theta_k(t)$ 是使该引理中以 $\vartheta=\theta/k$ 形成的区间覆盖 $(1,\theta]$ 的最大 $\theta\leqslant\frac12k$；故 $\theta_k$ 可由定义 A.25 直接经二分法算出，无需使用链。如此可得，对 $k=37,100,1000,3109,5000,10^4,10^5,10^6$，$\Theta^\natural(k)=\Theta_k$（至舍入误差）。由于 $\theta_k$ 非增，二分法也通过下 Riemann 和给出 $\mathcal{Y}_k(\Theta_k)$ 的下界：在子区间 $[t',t'']$ 上，对每个使引理 A.28 的区间在层级 $t'$ 处不覆盖 $(1,\theta]$ 的 $\theta$，有 $\theta_k(t)\leqslant\theta_k(t')<\theta$。用定向舍入求值，这样的和表明 $\mathcal{Y}_k(\Theta_k)+1$ 分别超过 $225.84,617.79,6190.80,31017.89$（对 $k=37,100,1000,5000$）。因此对 $k=37,100,1000$ 有 $G^\natural(k)=\lfloor\mathcal{Y}_k(\Theta_k)\rfloor+1$，即 $G^\natural(k)$ 是定理 A.31(i) 对它们所能给出的最好界；对 $k=5000$，该下和比 $kB^\natural(k)=31018.15\ldots$ 低 $0.25$，故 $G^\natural(5000)$ 至多比该最好界大一。本注中的陈述都不在证明中使用。

**注 A.43（进一步的改进）. ** 古典情形下这类估计的一个更近的结果属于 Heath-Brown，见于 Demeter、Guth 与 Wang 关于小帽解耦的工作 [15] 的附录；当四阶导数的大小介于 $N^{-2}$ 与 $N^{-1}$ 之间时，它改进了 [25] 中关于长度 $N$ 的和的四阶导数估计。其证明利用所有短和的三次 Taylor 系数都落在一个短区间内。在 $D=3$ 的引理 A.9 中，相应的系数 $\alpha_3(n)$ 是分数 $b_1n^u/q_3$，然而无论 $n$ 如何被限制在一个区间内，这些分数都散布在整个 $\mathbb{T}$ 上，至少当 $q_3$ 大时（即当 $\vartheta$ 小时的）如此，我们尚未找到这一步的替代。另一方面，命题 A.15 的词长至多为 10。更长的词会进一步降低极限常数，但很慢：取长度至多 $7,10,11,12$ 的词（在同样的限制下），导致 $C_0^\star$ 的计算（包括区制改变点 $z_0$ 的选取）分别给出 $6.22058\ldots,6.21962\ldots,6.21957\ldots,6.21954\ldots$，且对最后两个长度，极限函数中出现 $61$ 与 $86$ 个词。命题 A.15 的证明适用于具有更大阶 $N_i$ 与更大界 $p_1$ 的这类词。我们没有继续追究，也没有追究损失 $\frac12\vartheta^\flat$ 能否进一步减小。

引理 A.17 的估计也可以加强。在其证明中，沿频率直线的和用引理 A.16 估计，即作一两次差分再补全；它们是指数对 $(\frac16,\frac32)$ 与 $(\frac1{14},\frac{11}{14})$。引理 A.23 所依赖的引理 A.21 同样使用一两次差分步骤（情形 $\iota=1$ 与 $\iota=2$）。若在两处都只用一步差分，常数将为 $6.2234\ldots$ 而非 $C_0^\star$。在 [14, §7] 中，和 $S$ 被限制在模 $m$ 的素因子的一个剩余类中，沿直线的和便可用任何已有的受限和界来估计，特别是用 $p$ 进指数对以及该论证自身的结果；其损失写成 $m^{O_D(1)}$ 的形式。若命题 A.15 的全部指数对都能用于引理 A.17 中的直线，则按一次双精度计算，不用推论 A.24 所得的常数约为 $6.2215$ 而非 $6.2224\ldots$。[14] 中宣布的值 $6.219680\ldots$（它略大于 $C_0^\star$）还依赖于：用差分步骤与 Poisson 求和变换推论 A.10 与 A.13 的估计 [14, §§5, 6]、更长的词，以及一个对配对计数的迭代。我们没有进行这些步骤。在我们的情形中，它们需要沿直线各和的指数对（其损失像命题 A.15 那样显式），以及引理 A.17 对单个剩余类的版本（其中对角项 $1/X$ 不被 $m$ 的幂相乘）；在引理 A.17 中，这一点是通过在引理 A.6 的类内计数配对来避免的，配对的两个成员允许落在不同的剩余类中。

**注 A.44（五次与六次幂）. ** 对 $k=5$ 与 $k=6$，该方法没有给出新结果。定理 A.36 的第一种情形要求 $k\geqslant6$，因为 [11, Theorem 2.2] 是对 $k\geqslant6$ 陈述的。对 $k=6$ 它给出 $Y^\flat(6)=31.2470\ldots$，从而 $G(6)\leqslant32$，这比 $G(6)\leqslant24$ [36] 弱，以及 $G^+(6)\leqslant16$；[7, Theorem 9.1] 的公式对 $k=6$ 给出 18，但六次幂的估计 $S_{12}(P,R)\ll P^{18+\varepsilon}$ [36, (1.1)]（即指数 $\Delta_{12}=0$）在此可用，我们未把 16 与它直接给出的结果作比较。在第二种情形中，人们会用 [37, Appendix] 对 $k=5$ 与 $k=6$ 的表格（分别是 $3\leqslant s\leqslant8$ 与 $3\leqslant s\leqslant12$ 的数 $\lambda_s$，而 $T_5=30.16$、$T_6=39.21$ 按 §A.4 形成）。对 $k=6$，最后一项给出 $\Delta_{12}=0$，故 (V1) 失效；对 $k=5$，由 [37] 的估计 $S_9(P,R)\ll P^{13+\varepsilon}$ 还可得 $\Delta_9=0$。用表列的数，§A.7 的递推找不到使 (R3) 成立的指标 $n$：$k\Psi_k^{\mathrm{VW}}$ 沿一个步骤的最大下降对 $k=5$ 为 $1.17$、对 $k=6$ 为 $1.73$，而 (R3) 要求 $2$。程序以与 [38] 那些表格相同的方式验证这些表格。

#### A.11. 数值验证（Numerical verification）

§10.4 的程序含有专为本附录服务的一部分（第 14 部分，约需八小时）。表 11 列出证明所依赖的计算；该部分其他内容都是保险措施，或复现某条注记中引用的数。

表 11. 本附录证明所依赖的计算。

| 计算 | 用于 | 算术 |
|---|---|---|
| $W$ 的词的各项数据，以及引理 A.26(ii) 证明中的比较 | 引理 A.26、命题 A.37、A.39 | 精确有理算术 |
| 表 7 中 $\theta_\star$ 的分片，以及 (A.51)、引理 A.32 与命题 A.33 中 $D$ 的有理函数之间的不等式；引理 A.32 在 $D'\leqslant15$ 的各分片端点处的条件 | (A.1)、引理 A.32、命题 A.33 | 精确有理算术 |
| $\Lambda^\star$ 与 $C_0^\star$ 的界 | 命题 A.37、A.39 | 定向舍入；以 30 位小数确认 |
| 定理 A.36 第一种情形中的序列，$6\leqslant k\leqslant5000$ | 命题 A.37 | 定向舍入；对数以 40 位小数确认 |
| 第二种情形中的同样内容，$7\leqslant k\leqslant20$，以及 (V1)–(V3) | 命题 A.38 | 链用定向舍入，其余用精确有理算术 |
| 命题 A.37(ii)、(iii) 的不等式 | 定理 A.1–A.4 | 精确有理算术 |
| $B^\natural(k)$ 与 $\Theta^\natural(k)$，$37\leqslant k\leqslant5000$ | 命题 A.39(i) | 定向舍入，并对库函数对数留出余量 |
| 命题 A.39(i) 的不等式 | 定理 A.5 | 精确有理算术 |

**定向舍入.** 用链进行的计算在双精度算术中进行。每个结果进入某个界的运算之后，都朝安全方向走到相邻浮点数；链的条件中的常数由精确分数舍入而来。在 IEEE 754 标准下、采用就近舍入时，四种基本运算的结果于是都是严格的界。一条链的值才是 $\theta_k$ 的下界，仅当 $J'$ 以及（若有）帐篷的选取在所论层级处容许，即 $J'\leqslant k-2$ 且 $2^{J'+1}t\leqslant1$，若帐篷在 $t$ 处有定义则 $D_2\leqslant k-1$，若链以区间 $Q_{D_2,\iota}$ 结尾则 $D_2\leqslant k-2$，若以区间 $N_{D_2+1,\iota}$ 结尾则 $D_2+1\leqslant k-2$，并且引理 A.28(iii) 中第三类链的词对 $k$ 容许；这些条件都在求值链的函数内部检验，一旦其中之一或另一同类假设失效，程序便停止。条件 $\vartheta\leqslant\vartheta_w$ 与 $1+c_w\vartheta\leqslant R_J(t)$ 属于引理 A.28(iv) 的条件 $\vartheta\leqslant a_1-a_2t$；数 $\kappa_w,\lambda_w,c_w,\vartheta_w$ 以精确分数按安全方向舍入后进入其中。链的值被截断在 $\frac12k$。点 $p_D$ 用安全侧的浮点数代替；点 $2^{-J-1}$ 本身是浮点数。

**常数.** 对 $\Lambda^\star$，(A.1) 中的级数求到 $D=10^6$，其余项用不等式 $2/D^2-13/(3D^3)\leqslant\Lambda_D^\dagger\leqslant2/D^2$ 界定；这些不等式成立，因为由 (A.50)，当 $p_{D+1}<t\leqslant p_D$ 时有 $D\leqslant\theta_\star(t)<D+\frac67$，故 $\Lambda_D^\dagger$ 介于 $\log(1+D^2)/(D+\frac76)$ 与 $\frac1D\log(1+D^2)$ 之间。在双精度算术中得到的 $\Lambda^\star$ 与 $C_0^\star$ 的区间，通过在 30 位小数算术中作第二次求和来确认，其中对数正确舍入，其他运算按安全方向舍入。命题 A.37(ii) 与 (iii) 的不等式涉及 $G^\flat(k)$、$Y^\flat(k)$ 或 $\ell^\flat(k)$、$C_0^\star$ 区间的端点以及 $k$；这些在精确有理算术中判定。

**递推.** 对定理 A.36，链的值向下舍入，而每个数 $c_j$ 是把引理 A.28(v) 的界向下舍入、再在末位向下多降一个单位得到的。至此只用到四种基本运算。在第一种情形中，对数在两处出现：(R3) 中向下舍入，$\Psi(c_n)$ 中向上舍入，库函数对数允许末位四单位的误差。随后对每个 $6\leqslant k\leqslant5000$，在 40 位小数算术中（对数正确舍入）把两者再验证一次，其间浮点数 $c_{n-1}$、$c_n$ 与 $Y^\flat(k)$ 被精确使用：(R3) 的左端超过 $\frac2k$ 至少 $10^{-11}$，而 $Y^\flat(k)$ 超过 $k\Psi(c_n)+2n$ 至多 $3\cdot10^{-11}$。第一个余量很小，是因为对大多数 $k$，最后一步终止在 $\frac{41}{382}$ 附近，而在那里一步几乎恰好把 $\Psi$ 降低 $\frac2k$（见引理 A.26 之后的注记）；十进制计算的误差低于 $10^{-36}$。因此命题 A.37 不依赖库函数对数的精度。在第二种情形中，函数 $\Psi_k^{\mathrm{VW}}$ 在浮点数 $c_j$ 处被精确地作为分数求值，而 (R3)、(V1)–(V3) 与数 $Y^{\mathrm{VW}}(k)$ 都是精确的。

**Vaughan 与 Wooley 的表格.** 对 $7\leqslant k\leqslant20$，[38, §§9–22] 的表格是程序的一部分。每张表在 $\lambda_s$ 旁边记录得到 $\lambda_s$ 的迭代参数 $\varphi_1$，两列由
$$\lambda_s=\lambda_{s-1}(1-\varphi_1)+1+(2s-2)\varphi_1$$
相联系（比较 [38, (4.10)]）。程序中含两列，并对带有参数 $\varphi_1$ 的全部 506 行验证这一关系（$k=8$ 的条目 $\lambda_{20}$ 来自过程 $D_s$，没有参数）；其成立精度在 $3\cdot10^{-7}$ 之内，而这正是各条目 7 至 8 位小数所允许的。因此，单个条目中超过第七位小数几个单位的抄写错误会被发现。此外，表中下方印出的数也被复现；它们涉及条目 $\lambda_{k-1}$。[37] 对 $k=5$ 与 $k=6$ 的表格（只进入注 A.44）以同样的方式检查。选项 --list-appendix 按程序所用之原样打印这些表，连同 §§A.7 与 A.8 的数；其输出随程序以文件 verify_list_appendix.log 提供。

**数 $B^\natural(k)$.** 在 §A.8 中，分点是位于数 $p_D$ 安全侧的浮点数，细分覆盖一个略大于 $[2\tau_k,2z_k]$ 的范围，而 $\Theta^\natural(k)$ 是某条链在紧接 $2\tau_k$ 之上的浮点数处取值的下界。弦对每个子区间含一个对数，此处库函数对数允许末位四单位的误差；对来自所出现范围的 60 000 个样本自变量，其精度在 0.6 单位以内。因此，在 IEEE 754 标准下，且在库函数对数对所出现的自变量精确到末位四单位以内的假设下，数 $B^\natural(k)$ 与 $\Theta^\natural(k)$ 满足 (A.68)。整数 $s_0^\natural(k)$ 与 $E^\natural(k)$ 的界由它们导出，所有舍入都朝安全方向；随后命题 A.39(i) 的不等式在精确有理算术中判定。表 10 的各条目、数 $G^\natural(k)$ 与 $\ell^\natural(k)$、注 A.42 中的下界、以及注 A.40 与 A.41 中用链或 Riemann 和得到的界，也适用同样的说明。“……的最大值为……”形式的陈述、§A.7 中引用的分数部分、以及命题 A.39 证明中关于 $k=698$ 的断言，都是双精度算术中作出的数值观察；证明只使用其中的不等式。

**保险措施.** 对递推：引理 A.28(iv) 证明中各系数之间的不等式对 $D\leqslant3000$ 的帐篷得到确认；对 $D\leqslant1600$，程序的常数与由引理 A.28 端点导出的精确分数相比较（包括区间 $Q_{D,\iota}$ 与 $N_{D,\iota}$ 的端点），条件 $l_D\leqslant R_J(t)$（$J\leqslant40$、$D\leqslant600$）中的常数亦然，并另外在随机有理点处与端点作比较。链与由定义 A.25 经二分法直接算出的 $\theta_k$ 在 240 个随机点 $(k,t)$（$6\leqslant k\leqslant5000$）处比较。(R2) 中的不等式对 126 个单步作了检验，其中 82 个跨过一个分点：在每个步的 201 个点处以及紧邻每个分点之外求 $v/(1-\theta_k(2v)/k)$ 的值，其中 $\theta_k$ 由定义 A.25 直接计算。递推在纯双精度下、以这样算出的 $\theta_k$ 且不用链，对 $k=6,7,13,21,37,100,577,1000,5000$ 重做，并对 $7\leqslant k\leqslant20$ 用 [38] 的表格重做：它给出相同的数 $n$，且对 $k\leqslant37$ 与第二种情形给出相同的 $k\Psi^\circ(c_n)+2n$（精确到 $10^{-8}$）；对 $k=100,577,1000,5000$，链给出的值至多大 $2\cdot10^{-3}$，因为在 $0.205$ 与 $0.215$ 之间的某些 $t$（序列最后几步所达到的层级）处，链略低于 $\theta_k(t)$。定理 A.36 证明中的势函数对 $k=6,21,37,100$ 在 40 000 个点的网格上、在极限情形 $\delta_0=\varepsilon_2=0$ 下计算：它非增，满足 (G3) 以及 $(0,\frac15]$ 上的界 $-z\mathcal{G}'(z)\leqslant\mathcal{G}(z)-2$，且 $k\mathcal{G}(c_0)$ 与 $Y^\flat(k)$ 一致到 $0.013$ 以内。对 §A.8：程序含有 40 位小数算术中的第二套实现，其中链的条件不是取自手算公式，而是由引理 A.28 的端点机械导出；对 $k=37,577,1201$，它在同一细分上与定向舍入计算一致到 $10^{-9}$ 以内，对 $k=614$ 与 $k=1253$，在加细的细分上一致到 $5\cdot10^{-9}$ 以内。对 $k\geqslant5000$：引理 A.32 以及命题 A.33 与 A.39(ii) 证明中的初等数值不等式可手工检验，程序也予以确认；此外这两个命题的最终界在 $k$ 介于 $5000$ 与 $10^{12}$ 之间的 55 019 个值处与其所估计的量作比较，那里左端超过 $C_0^\star k-c_\star\sqrt k+73\log k$ 与 $10.7336k-2.37\sqrt k+73\log k$ 分别至多 $8.61$ 与 $3.48$。

**证明并不需要的进一步检验.** 引理 A.7 与 A.8 用精确计数检验：在引理 A.9 证明中出现的那种类型的七个例子上，以及对引理 A.8（连同其证明中的中间不等式）在 200 个随机构形上（其中 $r_1=1$ 与 $r_1=r_2$ 的情形都出现，整数可以为负，$\delta_1$ 与 $\delta_2$ 有若干大小），计数与界之比的最大值为 $0.35$。引理 A.9 证明的最后一步对相关量的随机值以精确算术确认。引理 A.17 的证明在 $m$ 为素数 $p\leqslant23$ 的七个构形上检验：模 $A^2$ 的 Fourier 变换由定义计算，$\psi_c$ 的变换的支集、(A.24) 的断言、核心素数处的界 $|\widehat\Omega_p(\ell)|\leqslant p^{\gamma_p}$，以及沿频率直线的完全和中相互抵消，都得到确认。引理 A.27(i) 的界（去掉因子 $X^{\omega+\varepsilon}$）与 60 个显式和（$2.4<U<4$）比较；那里节省 $\varsigma^\star(U,\vartheta)$ 为正、至多 $0.115$，来自引理 A.14，而 $|S|$ 与 $X^{1-\varsigma^\star(U,\vartheta)}$ 之比的最大值为 $0.052$。这只是一致性检验；推论 A.10 只在 $m$ 为 $X$ 的小幂时给出实质节省，而那超出直接求和的范围。引理 A.26 与 $C_0^\star$ 的值也在网格上与定义 A.25 作比较；函数 (A.45) 与 (a),(b),(c),(e),(f),(g) 各直线及 133 个词的确切上包络作比较；引理 A.26 之后注记中所用的 $\theta_\star$ 的连续性与斜率被精确检验；由定义 A.25 直接算出的 $\theta_k$ 与数 $\Theta^\natural(k)$ 作比较，并在 4950 个点处与引理 A.32 作比较。最后，表 8–10 中的数、定理 A.2 与 A.3 之后的比较中的数、定理 A.31 证明之后的注记中的数，以及注 A.40–A.42 与 A.44 中的数都被复现；其中引用的 [7, Theorem 9.1] 的界用十进制算术确认。对 $6\leqslant k\leqslant5000$ 的数 $n,c_n,Y^\flat(k),G^\flat(k),\ell^\flat(k)$ 的完整列表、对 $7\leqslant k\leqslant20$ 的相应数，以及对 $37\leqslant k\leqslant5000$ 的数 $\Theta^\natural(k),kB^\natural(k),2s_0^\natural(k),E^\natural(k)$，都由选项 --list-appendix 打印。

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

### 附录 D　极限常数与进一步的估计（The limit constant and further estimates）

本附录收集关于附录 A 中的常数 $C_0^\star=6.219627\ldots$ 的一些观察：它是如何构成的，以及对 §4 中的和 $\mathcal{S}$ 的进一步估计（特别是进一步的 van der Corput 过程）能在多大程度上降低它。对大的 $k$，这类估计只通过 $C_0^\star$ 起作用。在命题 A.33 中，$\sqrt{k}$ 的系数 $c_\star=4-2\log\frac{9.027901}{2}$ 不涉及 $\theta^\star$，而其余各项是 $\log k$ 阶的。本附录的内容不在别处使用。§§D.1–D.3 的陈述由程序的第 16 部分检验（§D.6）；§D.4 中的数值依赖于未经证明的估计，以及一个不属于该程序的双精度计算。

#### D.1. 常数的组成部分（The parts of the constant）

由引理 A.26 后的注记，我们有
$$C_0^\star=2+\log\frac{341}{41}+2\int_0^{41/191}\frac{\mathrm{d}t}{t\,\theta^\star(t)},$$
而这个积分就是 $\Lambda^\star$。表 18 按 $t$ 的范围拆分 $C_0^\star$。对 $D\geqslant 4$，这些范围是若干带 $(p_{D+1},p_D]$ 的并，其中 $p_D=1/(D(D+1))$，而在 $D$ 的带上 $D\leqslant\theta^\star(t)<D+\frac76$。

**表 18.** $C_0^\star$ 的组成部分。对 $t$ 的一个范围，表中条目是该范围上 $1/(t\theta^\star(t))$ 的积分的两倍。

| 部分 | 由什么决定 | 值 |
|---|---|---|
| $2+\log\frac{341}{41}$ | 在 $z_0=\frac{41}{382}$ 处的区制改变 | 4.118310 |
| $\frac{17}{190}<t\leqslant\frac{41}{191}$ | 表 6 的词（命题 A.15） | 0.785898 |
| $\frac1{12}<t\leqslant\frac{17}{190}$ | 片段 $\phi^\sharp_{3,2}$ 与 $6-36t$ | 0.048947 |
| $\frac1{20}<t\leqslant\frac1{12}$ | $D=3$（表 7） | 0.305593 |
| $p_{15}<t\leqslant\frac1{20}$ | $4\leqslant D\leqslant 14$（表 7） | 0.697537 |
| $0<t\leqslant p_{15}$ | $D\geqslant 15$（见 (A.51)） | 0.263342 |
| 总计 | | 6.219627 |

第一个条目只通过点 $z_0$ 依赖于 $\theta^\star$，在该点处 $\theta^\star(2z_0)=2-2z_0$；除此之外它来自光滑 Weyl 和的指数 $\mathfrak{d}(t)$ 以及势函数（比较 §12 中的注记 (2)）。在其余的 $2\Lambda^\star=2.101317\ldots$ 中，超过一半来自 $t>\frac1{20}$，即来自模 $q=X^U$（$U<\theta^\star(\frac1{20})=\frac{65}{16}$），而 $0.785898$ 则仅来自词的那一范围。

#### D.2. 大 $D$ 的带（The bands of large D）

对 $D\geqslant 4$，带 $(p_{D+1},p_D]$ 对 $\Lambda^\star$ 的贡献是 $\Lambda_D^\dagger$。如引理 A.26 后的注记所述，仅帐篷函数（tent）时它会是 $\Lambda_D$，再加上素数乘子（定义 A.25 中的数 (e)）后是 $\Lambda_D^\star$，而再算上对计数中的抵消（数 (f)）后是 $\Lambda_D^\sharp$。把各封闭形式按 $1/D$ 的幂展开，给出
$$\Lambda_D=\frac{2}{D^2}-\frac{2}{D^3}+O\Big(\frac{1}{D^4}\Big),\qquad \Lambda_D^\star=\frac{2}{D^2}-\frac{5}{2D^3}+O\Big(\frac{1}{D^4}\Big),$$
$$\Lambda_D^\sharp=\frac{2}{D^2}-\frac{193}{72D^3}+O\Big(\frac{1}{D^4}\Big),\qquad \Lambda_D^\dagger=\frac{2}{D^2}-\frac{17}{6D^3}+O\Big(\frac{1}{D^4}\Big),\tag{D.1}$$
（$D\to\infty$）；若在整个带上取 $\theta^\star(t)=D$，贡献会是 $\frac1D\log(1+\frac2D)$，它与 $\Lambda_D$ 的展开相差 $O(D^{-4})$。首项 $2/D^2$ 来自 $\theta^\star(t)\sim D$，而任何一项改进都不改变它。素数乘子、对计数中的抵消、以及两者的结合，分别只把 $D^{-3}$ 的系数降低 $\frac12$、$\frac{13}{72}$ 与 $\frac{11}{72}$。表 19 给出了这些和。

**表 19.** 带 $D\geqslant 4$ 与 $D\geqslant 15$：各贡献之和的两倍，以及由定义 A.25 中的数 (e)、(f)、(g) 引起的变化。

| | $D\geqslant 4$ | $D\geqslant 15$ |
|---|---|---|
| $2\sum\Lambda_D$（仅帐篷函数） | 0.98774 | 0.26641 |
| $-2\sum(\Lambda_D-\Lambda_D^\star)$（素数乘子，(e)） | −0.01720 | −0.00190 |
| $-2\sum(\Lambda_D^\star-\Lambda_D^\sharp)$（抵消，(f)） | −0.00751 | −0.00073 |
| $-2\sum(\Lambda_D^\sharp-\Lambda_D^\dagger)$（两者结合，(g)） | −0.00215 | −0.00044 |
| $2\sum\Lambda_D^\dagger$（当前） | 0.96088 | 0.26334 |

由 §12 与附录 A 的引言，素数乘子连同在 $\frac{41}{382}$ 处的区制改变，把常数从 $6.2584\ldots$ 降到 $6.2336\ldots$；抵消把它降到 $6.2224\ldots$；两者的结合把它降到 $6.219627\ldots$。在这些 $0.0248$、$0.0112$ 与 $0.0028$ 的增益中，$D\geqslant 4$ 的带分别占 $0.0172$、$0.0075$ 与 $0.0022$，而 $D\geqslant 15$ 的带分别占 $0.0019$、$0.0007$ 与 $0.0004$。

对大 $D$ 的带的任何改进都以同样的方式受到限制。设某个估计把带 $D\geqslant D_0$（其中 $D_0\geqslant 4$）上的 $\theta^\star$ 一致提高 $\delta>0$。由于在 $D$ 的带上 $\theta^\star\geqslant D$，且 $z_0$ 不变，常数 $C_0^\star$ 至多会降低
$$2\sum_{D\geqslant D_0}\int_{p_{D+1}}^{p_D}\frac{\delta\,\mathrm{d}t}{t\,\theta^\star(t)\big(\theta^\star(t)+\delta\big)}\leqslant 2\delta\sum_{D\geqslant D_0}\frac{1}{D^2}\log\Big(1+\frac{2}{D}\Big),\tag{D.2}$$
这在 $D_0=4$ 时小于 $0.1365\delta$，在 $D_0=15$ 时小于 $0.0091\delta$。

#### D.3. 进一步的 van der Corput 过程（Further van der Corput processes）

(a) 在引理 A.16 中，沿频率线的和是用 $\iota=1$ 或 $\iota=2$ 次差分步随后作完全化来估计的，即用指数对 $A^\iota(\frac12,\frac12)=(\varkappa_\iota,1-(\iota+1)\varkappa_\iota)$，其中 $\varkappa_\iota=1/(2^{\iota+2}-2)$；而 $\varkappa_\iota$ 与 $\iota$ 正是这样进入 (A.29) 的。若取 $j\geqslant 3$ 次差分步，公式 (A.29) 将变成
$$\eta_{D,j}(U)=\varkappa_j\Big(\frac{2(j+1)U}{D+1}-j-2\Big),\qquad \varkappa_j=\frac{1}{2^{j+2}-2}.$$
这是 $U/(D+1)$ 的一个线性函数，当 $U/(D+1)$ 为 $\frac34$ 或 $1$ 时它小于 $\eta_D(U)=\max\{\eta_{D,1}(U),\eta_{D,2}(U)\}$，从而在用到 $\eta_D(U)$ 的整个范围 $D\leqslant U\leqslant D+\frac12$（其中 $D\geqslant 3$）上都小于它。因此进一步的差分步在推论 A.18 中不会给出任何东西；对推论 A.24 我们未作考察。

(b) 由注记 A.43，第二步值 $0.0038$：若两处都只用 $\iota=1$，常数会是 $6.2234\ldots$。长度为 $11$ 与 $12$ 的词（注记 A.43）会使 $C_0^\star$ 降低 $0.00005$ 与 $0.00008$。沿该线的命题 A.15 的全部指数对，会在不使用推论 A.24 的情形下把常数降低约 $0.0009$，从 $6.2224$ 降到 $6.2215$。[14] 的值 $6.219680\ldots$（它也依赖于由差分步与 Poisson 求和所得的进一步变换）与 $C_0^\star$ 大小相当。因此，过程 A 与 B 的进一步组合对 $C_0^\star$ 的改变至多约为 $10^{-3}$。

#### D.4. 超出过程 A 与 B 的估计（Estimates beyond the processes A and B）

表 20 列出了极限函数的一个模型在假定一些此处尚不可得的估计时所给出的数值。该模型以双精度计算 §D.1 中的积分，所处的情形是去掉定义 A.25 中的数 (g)，即上一版本的情形。它重现了该情形下的常数 $6.2224077\ldots$，以及仅取 $\iota=1$ 时的值 $6.2250995\ldots$。这些数值不属于程序的一部分；该模型随程序一并提供，即文件名以 table20 开头的那些文件，以及它所使用的程序的较早版本。推论 A.24 的增益（即 $0.0028$）不应简单地加到这些数值上，因为它涉及的是同一个对计数。就我们所知，表中超出过程 A 与 B 的估计没有一个有 $p$ 进形式：[28] 的 $p$ 进指数对来自这两个过程。

**表 20.** 常数的假设性数值，取在去掉定义 A.25 中数 (g) 的情形，此时常数为 $6.2224$（双精度；未证明）。

| 假设 | 常数 |
|---|---|
| *在引理 A.17 中沿频率线：* | |
| 另外加上三次差分步，即配对 $A^3(\frac12,\frac12)=(\frac{1}{30},\frac{13}{15})$ | 6.2224 |
| 带指数 $\frac1{13}$ 的四阶导数检验 [32]，即以配对 $(\frac1{13},\frac{10}{13})$ 代替 $(\frac1{14},\frac{11}{14})$ | 6.2216 |
| 同上，但指数为 $\frac1{12}$，即 [31] 的极限 | 6.2204 |
| [25] 型的各阶导数检验，第 $m$ 个的指数为 $1/(m(m-1))$，$3\leqslant m\leqslant 8$ | 6.2202 |
| 命题 A.15 的词的 $133$ 个配对 | 6.2215 |
| *对 $U<3$，作为过程 A 与 B 的进一步种子（括号中：也沿该线）：* | |
| 所有词（在 A 与 B 下闭包至深度 14） | 6.2223 |
| 配对 $(\frac1{13},\frac{10}{13})$ | 6.2184（6.2173） |
| Huxley [26] 的配对 $(\frac{32}{205},\frac{269}{410})$ | 6.1984（6.1968） |
| Bourgain [4] 的配对 $(\frac{13}{84},\frac{55}{84})$ | 6.1918（6.1900） |
| *前 $j$ 个首项系数接近的平移对，按鸽巢原理所允许的方式计数：* | |
| $j=2$，如引理 A.9（这也就是沿该线的指数对猜想 $(0,\frac12)$ 所给出的值） | 6.1956 |
| $j=3$ | 6.1745 |
| $j=4$ | 6.1687 |
| $j=6$ | 6.1653 |
| 所有 $D$ 个系数 | 6.1637 |

#### D.5. 大 $k$ 的小结（Summary for large k）

(i) 对大的 $k$，关于和 $\mathcal{S}$ 的估计只通过 $C_0^\star$ 进入各界的证明。命题 A.33 中的项 $-c_\star\sqrt{k}$ 在每个版本中都相同。$\log k$ 阶的项随推论 A.24 从 $\frac{16}{9}\log k$ 增长到 $\frac73\log k$，原因是引理 A.32 中新片段的因子 $\gamma^\star$ 更大；在 $k=5000$ 时该推论的增益为 $0.035$ 个百分点，而在极限情形为 $0.045$ 个百分点（见附录 A 的引言）。

(ii) 大 $D$ 的带不可能贡献很多。无论估计如何，$D\geqslant 15$ 的带在 $\theta^\star$ 每提高一个单位时对 $C_0^\star$ 的改变小于 $0.0091$（(D.2)）；而目前的各项改进在那里一共只得到 $0.0031$（表 19）。

(iii) 进一步的 van der Corput 过程至多给出约 $10^{-3}$（§D.3）。超出过程 A 与 B 的估计，如果能有 $p$ 进形式，最多可给出约 $0.03$；而按鸽巢原理所允许的那样小的平移对计数，会给出 $6.164$ 到 $6.196$ 之间的值（表 20）。

(iv) $C_0^\star$ 的最大部分是 $2+\log\frac{341}{41}=4.118\ldots$，它依赖于光滑 Weyl 和的指数；其次是来自 $t>\frac1{20}$ 的部分 $1.140$，即来自模 $X^U$（$U<\frac{65}{16}$）（表 18）。这些地方的改进将最为重要。

#### D.6. 程序（The program）

程序的第 16 部分（python3 verify_explicit_waring.py --appendix-d，只需几秒钟）以十进制算术计算表 18 的条目，所用输入是 $\theta^\star$ 的线性片段与第 14 部分的 $\Lambda^\star$ 区间。它用关于 $1/D$ 的幂级数的精确算术得到展开 (D.1)，并按第 14 部分的方式对余项作界，得到表 19 的条目。它还计算界 (D.2)，并作出 §D.3(a) 的比较。

## 文末声明：人工智能的使用（原文第 193–194 页）

**关于人工智能的使用。** 除 §1.0 由作者撰写之外，本论文的结果、证明、计算与文本，都是 Anthropic 开发的 AI 系统 Claude 在与作者的对话过程中产生的；作者提出了该问题，提出了 §12.1 中所报告的中间系数的检验，提议利用变量的乘法结构、以 [7, Lemma 7.1] 的 Weyl 指数获得 [7, Theorem 5.2] 类型的估计，要求改进剪枝以达到常数 $2+\log 9+2\Lambda$，提议用这些新的中值估计（它们强于先前已知的光滑 Weyl 和中值估计）来导出劣弧上更强的估计（对这一问题的研究导致了 §11，以及引理 8.1(iv)、推论 8.5 与定理 2.3 的当前形式），提议把整个论证写成针对整数 $mp_1\cdots p_J$ 的形式，其中素数取自单个二进区间 $(R,2R]$ 且 $m\leqslant R$，指出数量与 $\log P$ 成正比的各二进区间的并集（如 [6] 中那样）可以补回该集合密度中的对数损失（在本手稿第一版中），询问能否以损失一个因子 $P^{\varepsilon}$ 为代价把该集合换成光滑数 $\mathcal{A}(P,P^{\eta})$，并指出 [8] 的优弧估计消除了这一替换看来会带来的限制（这导致了本版本），指出 [11, Theorem 2.2] 给出所有实阶的光滑 Weyl 和中值，这导致了 (7.1) 与引理 7.1 的当前形式以及定理 2.3 中的 $+1$ 项，要求按照 [7] 回顾该问题的历史，提议把 $G^+(k)$ 的界（以 [7, §9] 为范本）及其对 $2$ 的幂的推论一并写出（定理 1.3 与 2.4），注意到 §5 的论证与 Halász 和 Montgomery 的方法相似，提议借助 [44] 将其应用于 $\alpha n^k$ 的小数部分（定理 1.5 与 2.7），要求把中值估计显式化、并把它记录为可供其他应用使用的工具（定理 1.4 与 2.5、推论 2.6），建议 van der Corput 方法的近期增强应当在 $j$ 与 $k$ 小时改进引理 4.3，并要求查阅文献以求减小 $C_0$（这导致了引理 A.9；附录 A 是应作者要求撰写的），要求一个经过审读且自足的阐述，要求附录 B 中的表格与容许指数图，并要求对照 Brüdern 与 Wooley 的论文核查 §11、以便那里已证明的结果是被引用而不是重新证明（这导致了 §11 的当前形式），要求把 Davidson 的预印本 [13] 用本论文的语言解释、并把其改进用于 $k\geqslant 5$ 的各附录，提供了 [36, 37, 38] 的许可指数表（这导致了引理 A.14、命题 A.15 与常数 $C_0^{\star}$、定理 A.36 到 $k\geqslant 6$ 的推广以及注记 A.44），要求在命题 A.15 中使用长度至多 $10$ 的词，要求检查 Davidson 的报告 [14] 以求进一步改进（这导致了引理 A.11 与 A.12、节省函数中的函数 $\omega_D$，以及在 $\frac{41}{382}$ 处的区制改变），提供了附录 C 的草稿、其中含有 $k=7$ 与 $k=13$ 的许可指数表及其验证以供纳入（在当前的附录 C 中，该草稿被改编为适合本版本，加入了定理 C.13，且 §C.7 与命题 C.17、C.18 的计算是程序的一部分），提供了该论文的一个修订版、其中引理 4.4 证明中的初始项 $n_0$ 在长度约为 $2X$ 的区间上变化（这导致了定义 2.1 与 2.2 以及 §4 的当前形式，以及 $C_0$ 的当前值），要求确定 [14] 中宣布的常数 $6.2197$ 是如何产生的、并在附录 A 中加以利用（这导致了引理 A.16 与 A.17 以及定义 A.25 中的数 (f)），询问这里能否应用 van der Corput 方法的进一步改进、并要求证明并纳入其中最有希望者（这导致了引理 A.19–A.23、推论 A.24、定义 A.25 中的数 (g)，以及 $C_0^{\star}$ 的当前值），询问对非常大的 $k$、情形是否会随 van der Corput 方法更复杂的变体而改善、并要求把这些观察总结在一个附录中（这导致了附录 D），要求也记录下 [7, Theorem 5.2] 的类似物（这导致了命题 9.3），要求对论文进行审读、然后根据审读报告修订（这导致了摘要的当前形式、引理 11.4(ii) 的完整证明、§10.4 末尾对计算的叙述，以及别处的更正与澄清），并提供了对 $k=13$ 的表格作验证的脚本（这导致了 §C.8 的证书与检查器，以及对表 16 的六个条目作了 $10^{-7}$ 的更正）。作者已核对了本手稿的数学论证，并对文本作了轻度编辑。若无 Claude Fable 5.2 与 Claude Opus 5.5 的慷慨协助，本手稿的完成将是不可能的。

## 参考文献（原文照录，未译）

[1] R. C. Baker, Diophantine inequalities, London Math. Soc. Monographs (N.S.) 1, Oxford University
     Press, Oxford, 1986.
 [2] R. C. Baker, Small fractional parts of polynomials, Funct. Approx. Comment. Math. 55 (2016),
     131–137.
 [3] J. Bourgain, On the Vinogradov mean value, Proc. Steklov Inst. Math. 296 (2017), 30–40.
 [4] J. Bourgain, Decoupling, exponential sums and the Riemann zeta function, J. Amer. Math. Soc. 30
     (2017), 205–224.
 [5] J. Bourgain, C. Demeter and L. Guth, Proof of the main conjecture in Vinogradov’s mean value
     theorem for degrees higher than three, Ann. of Math. (2) 184 (2016), 633–682.
 [6] J. Brüdern and T. D. Wooley, On Waring’s problem for cubes and smooth Weyl sums, Proc. London
     Math. Soc. (3) 82 (2001), 89–109.
 [7] J. Brüdern and T. D. Wooley, On Waring’s problem for larger powers, J. reine angew. Math. 805
     (2023), 115–142; arXiv:2211.10380v1.
 [8] J. Brüdern and T. D. Wooley, Estimates for smooth Weyl sums on major arcs, Int. Math. Res. Not.
     IMRN 2024, 14662–14688; arXiv:2405.18608v1.
 [9] J. Brüdern and T. D. Wooley, Partitio Numerorum: sums of squares and higher powers, Funct.
     Approx. Comment. Math. 71 (2024), 21–67.
[10] J. Brüdern and T. D. Wooley, On Waring’s problem: beyond Freı̆man’s theorem, J. London Math.
     Soc. (2) 109 (2024), no. 1, Paper No. e12820; arXiv:2302.12920v1.
[11] J. Brüdern and T. D. Wooley, Estimates for smooth Weyl sums on minor arcs, Bull. Lond. Math.
     Soc. 57 (2025), 657–668; arXiv:2408.06441v1.
[12] S. Chow and R. Dietmann, A linear bound in Waring’s problem, preprint; arXiv:2611.29821v1.
[13] M. Davidson, Linear bounds and restricted moments in Waring’s problem, preprint, 27 November
     2026, revised 29 November 2026.
[14] M. Davidson, An improved asymptotic coefficient for Waring’s problem, AI research report, Hexagon
     2612.00087v1, 2026.
[15] C. Demeter, L. Guth and H. Wang, Small cap decouplings, with an appendix by D. R. Heath-Brown,
     Geom. Funct. Anal. 30 (2020), 989–1062.
[16] P. X. Gallagher, Primes in progressions to prime-power modulus, Invent. Math. 16 (1972), 191–201.
[17] S. W. Graham and C. J. Ringrose, Lower bounds for least quadratic non-residues, in: Analytic
     number theory (Allerton Park, IL, 1989), Progr. Math. 85, Birkhäuser, Boston, 1990, pp. 269–309.
[18] G. Halász, Über die Mittelwerte multiplikativer zahlentheoretischer Funktionen, Acta Math. Acad.
     Sci. Hungar. 19 (1968), 365–403.
[19] G. H. Hardy and J. E. Littlewood, A new solution of Waring’s problem, Quart. J. Math. Oxford 48
     (1920), 272–293.
[20] G. H. Hardy and J. E. Littlewood, Some problems of “Partitio Numerorum”: IV. The singular series
     in Waring’s Problem and the value of the number G(k), Math. Z. 12 (1922), 161–188.
[21] G. H. Hardy and J. E. Littlewood, Some problems of “Partitio Numerorum” (VI): Further researches
     in Waring’s Problem, Math. Z. 23 (1925), 1–37.
[22] G. H. Hardy and E. M. Wright, An introduction to the theory of numbers, 6th ed., Oxford University
     Press, Oxford, 2008.
[23] D. R. Heath-Brown, Hybrid bounds for Dirichlet L-functions, Invent. Math. 47 (1978), 149–170.
[24] D. R. Heath-Brown, The fractional part of αnk , Mathematika 35 (1988), 28–37.
[25] D. R. Heath-Brown, A new kth derivative estimate for exponential sums via Vinogradov’s mean
     value, Tr. Mat. Inst. Steklova 296 (2017), 95–110; Proc. Steklov Inst. Math. 296 (2017), 88–103.
[26] M. N. Huxley, Exponential sums and the Riemann zeta function V, Proc. London Math. Soc. (3) 90
     (2005), 1–41.
[27] A. A. Karatsuba, The function G(n) in Waring’s problem, Izv. Akad. Nauk SSSR Ser. Mat. 49
     (1985), 935–947, 1119.
[28] D. Milićević, Sub-Weyl subconvexity for Dirichlet L-functions to prime power moduli, Compos. Math.
     152 (2016), 825–875.
[29] H. L. Montgomery, Mean and large values of Dirichlet polynomials, Invent. Math. 8 (1969), 334–345.
[30] H. L. Montgomery, Topics in multiplicative number theory, Lecture Notes in Math. 227, Springer-
     Verlag, Berlin–New York, 1971.
[31] O. Robert, On the fourth derivative test for exponential sums, Forum Math. 28 (2016), 403–404.
[32] O. Robert and P. Sargos, A fourth derivative test for exponential sums, Compositio Math. 130
     (2002), 275–292.
[33] R. C. Vaughan, On Waring’s problem for smaller exponents, Proc. London Math. Soc. (3) 52 (1986),
     445–463.
[34] R. C. Vaughan, A new iterative method in Waring’s problem, Acta Math. 162 (1989), 1–71.
[35] R. C. Vaughan, The Hardy–Littlewood method, 2nd ed., Cambridge Tracts in Math. 125, Cambridge
     University Press, Cambridge, 1997.
[36] R. C. Vaughan and T. D. Wooley, Further improvements in Waring’s problem, II: sixth powers, Duke
     Math. J. 76 (1994), 683–710.
[37] R. C. Vaughan and T. D. Wooley, Further improvements in Waring’s problem, Acta Math. 174
     (1995), 147–240.
[38] R. C. Vaughan and T. D. Wooley, Further improvements in Waring’s problem, IV: higher powers,
     Acta Arith. 94 (2000), 203–285.
[39] R. C. Vaughan and T. D. Wooley, Waring’s problem: a survey, in: Number theory for the millennium,
     III (Urbana, IL, 2000), A K Peters, Natick, MA, 2002, pp. 301–340.
[40] I. M. Vinogradov, On an upper bound for G(n), Izv. Akad. Nauk SSSR Ser. Mat. 23 (1959), 637–642.
[41] A. Weil, On some exponential sums, Proc. Nat. Acad. Sci. U.S.A. 34 (1948), 204–207.
[42] T. D. Wooley, On simultaneous additive equations and Waring’s problem, Ph.D. thesis, University
     of London, 1990.
[43] T. D. Wooley, Large improvements in Waring’s problem, Ann. of Math. (2) 135 (1992), 131–164.
[44] T. D. Wooley, The application of a new mean value theorem to the fractional parts of polynomials,
     Acta Arith. 65 (1993), 163–179.
[45] T. D. Wooley, New estimates for smooth Weyl sums, J. London Math. Soc. (2) 51 (1995), 1–13.
[46] T. D. Wooley, Breaking classical convexity in Waring’s problem: sums of cubes and quasi-diagonal
     behaviour, Invent. Math. 122 (1995), 421–451.
[47] T. D. Wooley, The asymptotic formula in Waring’s problem, Int. Math. Res. Not. IMRN 2012, no. 7,
     1485–1504.
196                                         T. D. WOOLEY
[48] T. D. Wooley, On Waring’s problem for intermediate powers, Acta Arith. 176 (2016), 241–247.
[49] T. D. Wooley, The cubic case of the main conjecture in Vinogradov’s mean value theorem, Adv.
     Math. 294 (2016), 532–561.
[50] T. D. Wooley, Nested efficient congruencing and relatives of Vinogradov’s mean value theorem, Proc.
     London Math. Soc. (3) 118 (2019), 942–1016.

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
4. 本文 §1.2 对 [12] 方法的转述涉及许多在本论文 §1.2 中未展开的技术细节（纤维大筛法、Halász–Montgomery 论证等），译文严格依原文句式，未作补证或改写；若与其他各篇（Chow–Dietmann、Davidson）的译法不一致（如“smooth numbers”“fibre”“admissible exponent”的译名），以本译注所列统一表为准。
5. 第一批（导读层）止于 §2.2 之前；§2.2 及以后（含 §3–§12、附录 A–D）的全文译文已补入本文件正文；参考文献保留英文原文。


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

### 2 标记根及其完全和（Marked roots and their complete sums）

记 $e(t)=\exp(2\pi i t)$，并给 $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ 赋予其概率测度。我们用 $P$ 表示一个根的大小，用 $X$ 表示去掉某些素因子之后它的大小。对 $R\ge 2$，令
$$\mathcal{A}(X,R)=\{1\le n\le X:\ p\mid n\ \Longrightarrow\ p\le R\},\qquad f_R(\alpha;X)=\sum_{n\in\mathcal{A}(X,R)}e(\alpha n^k).$$

在阶 $u$ 处具有容许超出量 $E_u$ 的界形如
$$\int |f_R(\alpha;X)|^u\,d\alpha\ll X^{u-k+E_u+\varepsilon}\qquad (R\le X^{\eta_0(\varepsilon,k,u)}).$$
在偶数阶处，由正交性，同样的界对根集的每个子集都成立。对任意固定的 $k$ 与最终精度，我们只使用有限多个界。

固定一个小的 $\gamma>0$。选取互不相同的、和为 $1-2\gamma$ 的小正指数 $a_i$（$1\le i\le R_0$）以及和为 $2\gamma-\xi$ 的指数 $b_j$（$1\le j\le J$），其中 $0<4\xi<\min b_j\le\max b_j<\min a_i$。所有这些指数都可以取得小于 $\gamma$ 的任意给定正倍数。为此，先选取许多彼此接近平均值的 $a_i$；再选取更多个平均值远低于 $\min a_i$ 的 $b_j$，最后把其中一个减去 $\xi$。选取 $\omega>0$，使得素数区间
$$I_v=(P^v,P^{(1+\omega)v}]\qquad(v=a_i\ \text{或}\ b_j)$$
两两不交，且 $\omega<\xi/4$。还要求 $\log(1+\omega)<1/2$。一个完整的标记乘积 $d$ 从每个区间中各取一个素数。根集由 $dy$（$1\le y\le P/d$）组成；它的所有系数都等于 1。【译注：原文为“All its coefficients are one”，所指不甚明确；从上下文看应指标记乘积 $d$ 的素因子指数全为 1（即 $d$ 无平方因子）。】确实，$P^{\xi/2}<P/d\le P^{2\xi}$，因此 $y$ 比每个标记素数都小。这些区间能在分解式中辨认出各个素数。为看清只有两个标记时的要点，写 $n=p_1p_2y$，其中 $p_i$ 位于不交的素数区间 $I_i$ 中，且 $y$ 小于任一区间中的每个素数。分解 $n$ 就能由所在区间恢复每个 $p_i$。当 $p_1$ 被固定并去掉时，剩下的根是 $p_2y$，而相位 $\alpha n^k$ 变成 $(p_1^k\alpha)(p_2y)^k$。于是 $p_1^k\alpha$ 的一个固定值在同一纤维上汇集了若干个原始频率。

把它的 Weyl 和记作 $F(\alpha)$。Mertens 定理（分别对每个固定区间应用）给出
$$c_P=\sum_d d^{-1}\longrightarrow(\log(1+\omega))^{R_0+J}>0,\qquad \sum_m m^{-1}\le 1 \tag{2}$$
对大的 $P$ 成立，其中 $m$ 取遍来自任意固定区间子集的乘积。第二个不等式包含空乘积。

在矩论证中只会去掉 $a_i$ 对应的标记。对剩余 $a_i$ 的一个集合 $I$ 以及在被去掉的指标处的一种固定素数选取，令 $X=P/(\text{被去掉的素数之积})$。状态 $F_I(\alpha;X)$ 在每个剩余的主区间处有一个素数，包含全部辅助素数，并具有相同的底部余因子界 $X/(\text{剩余标记之积})$。记 $x=\log_P X$，我们有
$$2\gamma-\omega\sum_{i\notin I}a_i\le x-\sum_{i\in I}a_i\le 2\gamma.$$
特别地，取 $\omega<\gamma$ 便有 $P^\gamma\le X\le P$。若 $\eta_*$ 是种子估计与弧估计的有限列表中最小的光滑性指数，则取 $(1+\omega)\max_i a_i$ 与 $2\xi$ 都小于 $\gamma\eta_*$。于是每个状态中的每个素因子至多为 $X^{\eta_*}$。在每个状态处，不受限制的余因子都比最小的标记素数还小。

对 $q\in\mathbb{N}$，令
$$S_k(q,a)=\sum_{r=1}^{q}e(ar^k/q),\qquad V(\beta)=\int_0^P e(\beta x^k)\,dx,\qquad v(b)=P^{-1}V(bP^{-k}).$$
于是 $v(b)=\int_0^1 e(bx^k)\,dx\ll_k(1+|b|)^{-1/k}$。把 $\mathcal{M}(Q)$ 记为诸弧 $q\le Q$、$(a,q)=1$、$|q\alpha-a|\le QP^{-k}$ 的并。我们也可以使用它们的矩形放大 $\mathcal{K}(Q)$，即 $|\alpha-a/q|\le QP^{-k}$。当 $Q=P^\delta$ 且 $\delta$ 充分小时，这些矩形弧两两不交。

**引理 2.1（Lemma 2.1）.** 对某个 $\delta>0$，估计
$$F(a/q+\beta)=c_P q^{-1}S_k(q,a)V(\beta)+O(P^{1-\xi/2+2\delta})$$
对 $q\le P^\delta$ 与 $|\beta|\le P^{-k+\delta}$ 成立。

*证明.* 取 $\delta$ 小于每个标记指数。于是所有 $d$ 都是模 $q$ 的单位。乘以 $d$ 置换剩余类，因此 $e(a(dy)^k/q)$ 在 $y\bmod q$ 上的平均值为 $S_k(q,a)/q$。它在任一初始区间中的误差至多为 $2q$。对 $1\le y\le P/d$ 作部分求和并作变量替换 $x=dy$，即可对该 $d$ 得到所展示的主项，其因子为 $1/d$，误差为 $O_k(q(1+P^k|\beta|))$。标记乘积的个数至多为 $P^{1-\xi/2}\sum_d 1/d$。$\square$


### 3 导子估计（Conductor estimates）

设 $m$ 无平方因子，至多有 $R_0$ 个素因子，全部 $\le X^\eta$，且趋于无穷。假设 $q\mid m^k$，$m\le X^{M/k}$，$1<U=\log_X q\le M<k$。本节中的和
$$\sum_{n\in I,\ (n,m)=1}e(an^k/q),\qquad (a,q)=1 \tag{3}$$
取自任意长度不超过 $X$ 的整数区间。令 $\theta=M/k$。我们需要一致估计
$$\ll X^{1-\sigma+\varepsilon+O_k(\eta)}.$$
每个贪心除子越过其目标至多一个素数，其大小为 $X^\eta$。由此产生的指数损失与 $R_0$ 无关。隐含的乘法常数可能依赖于标记的个数。

**引理 3.1（Lemma 3.1）.** 对 $2\le j\le k$，一个可用的节省量为
$$\max\{2^{1-j},1/(j(j-1))\}\min\{U/(j+1)-j\theta,\ 1-U/(j+1)-\theta,\ j-U-j\theta\}.$$

*证明.* 按模 $B$ 的剩余类分裂，其中在 $p\mid m$ 处令 $v_p(B)=\max(1,\lceil v_p(q)/(j+1)\rceil)$。在一个单位类上写 $n=c+Bt$。次数大于 $j$ 的所有系数都是整数。$t^j$ 的系数以
$$q_j=\prod_{p\mid q}p^{\max(0,\,v_p(q)-jv_p(B))}$$
为分母，因为 $p>k$ 且 $p\nmid c$。特别地，$X^{U/(j+1)-j\theta}\le q_j\le X^{U/(j+1)}$，可用的长度为 $Y\asymp X/B$。通常的精确有理 Weyl 不等式，无论是其经典形式还是其中值形式 [2, Theorem 5]，都给出正规化界
$$\ll X^\varepsilon(q_j^{-1}+Y^{-1}+q_jY^{-j})^\nu,$$
其中 $\nu$ 是两个所示指数中较大的那个。对更短的区间，非正规化界随 $Y$ 增大（$j\nu\le1$）。若所示的节省量为正，则对大的 $X$ 有 $B<X$，因为 $B\le q^{1/(j+1)}m$。这给出 $Y^{-1}\ll X^{-1+U/(j+1)+\theta}$ 与 $q_jY^{-j}\ll X^{U-j+j\theta}$。非正的节省量是平凡的。对 $B$ 个类求和即可。$\square$

**引理 3.2（Lemma 3.2）.** 对 $0\le j\le k-2$ 与 $2^j\sigma\le1/2$，在
$$j\theta+2^{j+1}\sigma\le U\le j+2-(2^{j+2}-2)\sigma$$
的整个范围内，节省量 $\sigma-O_k(\eta)-\varepsilon$ 都是可用的。当 $j>0$ 时假设 $\theta\le1-2^j\sigma$。

*证明.* 在导子素数处，允许多项式相位化为非零常数乘以 $n^v$ 模 $p$ 的形式，其中 $2\le v\le k$。在远离导子的 $m$ 的素数处，允许有限多个被排除的类。补全带来节省 $g_0(U)=\max(0,\min(U/2,1-U/2))$，至多相差 $X^\varepsilon$。确实，每个单位上的完整 Fourier 系数为 $O_k(p^{e/2})$。对 $e=1$ 用 Weil 界；对 $e\ge2$，模 $p$ 的驻定根落在至多 $v-1$ 个单位类中，且二阶导数可逆。素数幂的计算见下文。在远离 $q$ 的素数处用容斥去掉排除项。沿所得算术级数的替换使 $n$ 在每个导子素数处按可逆斜率仿射变化，并给出长度至多 $X$ 的区间。局部单位条件在同一次替换下被保持，因此在每个存活的驻定根处二阶导数仍是单位。由此得到的补全界为
$$O_{k,R_0}\bigl((X/\sqrt{q}+\sqrt{q})\log(2q)\bigr).$$
对 $\theta\le b\le\min(1,U)$，取 $B\mid q$ 且可被 $\operatorname{rad}(q)$ 整除，满足 $X^b\le B\le X^{b+\eta}$。从 $\operatorname{rad}(q)$ 出发，一次添加一个可用的素因子。对平移 $Bh$（$h\le H=\lfloor X/B\rfloor$）取平均，在平方后的正规化和中给出对角代价 $O(B/X)$（若 $B>X$，则所断言的节省至多花费 $O(\eta)$）。在一个存活素数处，相位差除以 $Bh$ 后模 $p$ 化为导数，即一个次数为 $v-1$ 的单单项式。导子为 $q_0/(h,q_0)$，其中 $q_0=q/B$。在被丢弃的素数处，被排除的剩余类可能加倍，对固定步数而言无害。一个 1-Lipschitz 的节省剖面在一次相关中至多损失因子 $(h,q_0)X^{O(\eta)}$。除子恒等式
$$\sum_{h\le H}(h,q_0)=\sum_{d\mid q_0}\varphi(d)\lfloor H/d\rfloor$$
把其平均 gcd 因子界为 $\tau(q_0)\le(k+1)^{R_0}$。于是一步的作用为
$$g_{i+1}(u)=\tfrac12\sup_{\theta\le b\le\min(1,u)}\min(1-b,\ g_i(u-b)),$$
对空区间取值为零。为看出这些剖面是 1-Lipschitz 的，减小 $u$，把 $b$ 截到新的上端点，并利用边界处的 $g_i(0)=0$。要在 $j$ 步后节省 $\sigma$，可以选取相继的平移落在 $[\theta,1-2^i\sigma]$（$1\le i\le j$）中，并取最终导子落在 $[2^{j+1}\sigma,2-2^{j+1}\sigma]$ 中。这些区间之和恰为所述的区间。末端相位的次数至少为二。$\square$

#### 3.1 素数幂处的 Fourier 变换（Fourier transformation at prime powers）

我们给出算术 A-过程与 B-过程中的根式依赖。Milićević [25] 的 $p$ 进指数对处理素数幂模。这里掩码的周期可以超过导子。所有断言在任意附加的实线性扭曲下都是一致的。

**命题 3.3（Proposition 3.3）.** 从 $(\kappa,\lambda,D)=(1/2,1/2,1/2)$ 出发，应用下列变换的有限字
$$A(\kappa,\lambda,D)=\left(\frac{\kappa}{2+2\kappa},\ \frac{\kappa+\lambda+1}{2+2\kappa},\ \max\{1/2,(D+1)/2\}\right),$$
$$B(\kappa,\lambda,D)=(\lambda-1/2,\ \kappa+1/2,\ D).$$
从 $v=k$ 开始反向读这个字，在 $A$ 处把 $v$ 换成 $v-1$，在 $B$ 处把 $v$ 换成 $v/(v-1)$。假设每个遇到的值（包括末端值）都避开 $0,1$。则 (3) 具有节省量
$$1-\lambda-\kappa(U-1)-(1+D)\theta-\varepsilon. \tag{4}$$
特别地，在任意字长下都有 $D\le1$。

*证明.* 首先把 $n$ 限制到一个模 $m$ 的剩余类。局部地，模 $p^e\parallel q$ 的相位为 $e(\Phi_p(n)/p^e)$，其中 CRT 的单位因子已并入 $\Phi_p$。在该类的一个代表 $c$ 处，要求在 $c+p\mathbb{Z}_p$ 上的一个整幂级数，其关于 $t=n-c$ 的 Taylor 系数模 $p$ 直到 $N$ 阶与
$$A_0(1+B_0t)^v+C_0+D_0t,\qquad A_0B_0\in\mathbb{Z}_p^\times$$
一致。取 $N$ 为 3 加上剩余字的长度。对固定的 $k$，那些使某个分母、阶乘或所需系数不是单位的有限多个素数可以排除。初始时 $v=k$，并取 $B_0=1/c$。改变一个剩余类的代表不改变其任何有限模 $p$ 的射流。若 $e=1$，原来的类模导子只含一个剩余，因此该值的任何相容提升都是可用的。

归纳地，允许每个 $X\ge1$、每个长度至多 $X$ 的区间、每个实线性扭曲，以及在掩码的每个素数处任选一个类。在导子素数处，所选的类只需要所展示的局部射流。特别地，一个 Fourier 对偶类可以有任意的中心。对于这样的和，我们将证明：当 $q\ge X$ 时，
$$|T|\ll(2mqX)^\varepsilon m^DX^{\lambda-\kappa}q^\kappa. \tag{5}$$
周期因子具有周期 $Q=\operatorname{lcm}(q,m)\le mq$。用相位 $\Phi(x)+bx$ 写出其非正规化的局部 Fourier 系数。对 $e\ge2$，除非 $b\equiv-\Phi'(c)\pmod p$，它为零。在剩余的圆盘中，由 Hensel 引理与 $\Phi''(c)\in\mathbb{Z}_p^\times$，存在唯一的驻定点 $x_b\in c+p\mathbb{Z}_p$。按 $p^{\lceil e/2\rceil}$ 的倍数作平移把 $x$ 分裂，迫使 $x\equiv x_b\pmod{p^{\lfloor e/2\rfloor}}$。当 $e$ 为偶数时，每个存活点都具有驻相。当 $e$ 为奇数时，剩余的剩余和是一个二次 Gauss 和，其单位系数为 $\Phi''(x_b)/2\bmod p$。于是该系数为 $p^{e/2}\zeta_e((\Phi(x_b)+bx_b)/p^e)$，其中 $|\zeta|=1$ 且在对偶圆盘上为常数。当 $e=1$，或在 $q$ 中不出现的 $m$ 的素数处，单个类的 Fourier 系数是 $b$ 的一个线性特征乘以一个模为 1 的常数。因此 Fourier 反演与几何和估计对原来的和给出 $O((X/\sqrt{Q}+\sqrt{Q})\log(2Q))$，且在其线性扭曲下一致。这证明了初始的一对，并且在 $q=X^u\le X$ 处给出节省 $u/2$，前置因子为 $m^{1/2}$。

对 A，把输入对与补全在如下剖面上结合：$0\le u\le1$ 时 $g(u)=u/2$，$u\ge1$ 时 $g(u)=\max(0,\ 1-u/2,\ 1-\lambda-\kappa(u-1))$。它是 1-Lipschitz 的。当 $U\ge1+\lambda$ 时，取 $b=(\lambda+\kappa(U-1))/(1+\kappa)$，使得 $U-b\ge1$ 且 $1-b=1-\lambda-\kappa(U-b-1)$。我们只需要 $b\le1$。在每个 $p\mid m$ 处，使用取值为 $\max(1,\lceil bv_p(q)/U\rceil)$ 的平移模 $B_0$。$B_0$ 与 $(q,B_0)$ 都落在 $X^b$ 与 $mX^b$ 之间。若 $B_0>X$，则 $X^{(1-b)/2}<m^{1/2}$，由平凡界即可覆盖所断言的节省。否则像之前那样取平移 $B_0h$。正规化的局部差除以平移后化为输入射流的导数，Taylor 系数少一个，故其指数为 $v-1$。一个单位倍数解释了导子中与 $p$ 互素的部分。把剩余的对数导子替换为 $U-b$ 所产生的误差至多花费 $m(h,q/(q,B_0))$。其 gcd 部分具有有界的平均值。正规化的对角代价为 $O(mX^{b-1})$，相关性代价为 $O(m^{D+1}X^{-g(U-b)+\varepsilon})$。取平方根即证明 A 的公式。对 $1\le U\le1+\lambda$，补全在其直线上占优，因为二者在上端点处一致，而补全直线的负斜率更陡。

对 B，令 $q'=\prod_{p^e\parallel q,\ e\ge2}p^e$。来自其他素数的全部线性特征合并为对偶频率的一个许可实扭曲。剩余的 Fourier 系数模为 $\sqrt{q'}$，并且落在模 $\operatorname{rad}(q')$ 的一个类上。它们的非线性相位具有所需的形式。确实，在驻定圆盘上，$b=-\Phi'(x)$ 的反函数是 $b-b_0$ 的整幂级数，因为其线性系数是单位。模 $p$，其射流在保留的阶内与
$$-A_0vB_0(1+B_0t)^{v-1}-D_0$$
的形式逆一致。代入 $\Phi(x_b)+bx_b$，或求导后再积分到该有限阶，给出 $(1+B_1(b-b_0))^{v/(v-1)}$ 的单位倍数加上一个仿射函数，其中 $B_1$ 是单位。这些有限射流中的所有阶乘都可逆。单位的重新缩放与 CRT 坐标的选取保持该断言。

在由原始实扭曲所选出的频率附近，$Q/X$ 个频率的区间在去掉一个端点相位后具有 Fourier 权重与全变差 $O(X/Q)$。在每个距离与长度 $L\ge Q/X$（至多到 $Q$）的二进区间上，把几何级数中的两个端点指数分离出来。剩余的权重（包括因子 $1/Q$）具有上确界与全变差 $O(1/L)$。当 $q'\ge L$ 时，对每个部分区间应用输入对，代价为 $\ll m^DL^{\lambda-\kappa}Q^\kappa(2mQX)^\varepsilon$。若 $q'<L$，则在周期 $q'$ 处用补全。由于 $Q/q'\mid m$ 且 $Q\ge L$，这花费 $O(m^{1/2}L^{1/2}\log(2Q))$，仍落在同一个界内。于是，对偶贡献在对数与 $X^\varepsilon$ 的意义下被 $m^D\sqrt{q'}\,Q^\kappa L^{\lambda-\kappa-1}$ 界住。最大的界出现在 $L=Q/X$ 处。由于 $\sqrt{q'}Q^{\lambda-1}\le q^{\lambda-1/2}$，这证明了 B 的公式。把 $\varepsilon$ 分给有限多次操作即证明 (5)。最后对至多 $m$ 个单位类求和。$\square$


#### 3.2 Taylor 系数与导子节省（Taylor coefficients and conductor savings）

我们在导子计算中使用格记号，以便其到理想格的推广是显式的。这里 $\Lambda=\Lambda^\vee=\mathcal{O}=\mathbb{Z}$，$n=1$，而体积为 $X$ 的盒子就是长度为 $X$ 的区间。理想范数是指数，元素的范数是其绝对值。加法特征为 $e$。在这个设定中，模的每个主生成元都取为正的。我们用 $\mathcal{N}$ 表示元素或理想的绝对范数。设 $\mathbf{m}$ 是标记的无平方因子理想，令 $m=\mathcal{N}\mathbf{m}$，并把导子写作 $\mathbf{q}=(q)\mid\mathbf{m}^k$，其中 $Q=\mathcal{N}\mathbf{q}$，$U=\log_X Q$。标记模的除子的生成元取为平衡的。在固定 $k$ 时标记的个数有界。因此这些模的除子计数在固定 $k$ 时都有界，包括经过任意固定多次操作之后。可以略去整除对偶格某个固定分母的素数。对偶格变量模 $\mathbf{a}$ 的同余指的是模 $\mathbf{a}\Lambda^\vee$ 的约化。在每个标记素数处局部地，这就是 $\mathbb{Z}_p$ 中的通常同余。

我们在 $\mathbf{m}$ 的每个素数处允许在一个剩余圆盘上求和，权重是平移盒（体积为 $X$）上的光滑权重，此外还有一个实线性特征，并在每个活跃素数处有一个本原有限特征。局部分子 $\Phi_{\mathfrak{p}}$ 由这些圆盘上的整 Taylor 级数给出。对固定项数，它们的 Taylor 系数归结为
$$C_0+C_1t+A_0(1+B_0t)^v,\qquad A_0B_0\ \text{为单位}. \tag{6}$$
全文所用的幂 $v$ 将是 $k$ 的非恒定有理分式线性函数。要排除使某个所需二项式系数消失或无定义的有限多个例外次数。在剩余的次数处，我们略去整除相关有理分子与分母的有限多个素数。标记素数区间最终会避开这个集合。对于原来的 $k$ 次幂，可以从 $v=k$ 开始。

若相应的和满足
$$\ll(2mQX)^\varepsilon m^CX^{1-g(U)} \tag{7}$$
其中对每个有限估计列表有固定的 $C$，则称剖面 $g(U)$ 在这些圆盘上可用。在模至多 $X^{M/k}$ 的一个块中，来自根式的指数损失（包括对初始圆盘的求和）对紧致范围上的固定列表为 $O(M/k)$。(7) 中的隐含常数可以依赖于域、次数以及操作列表。幂 $C$ 不依赖于域，也不依赖于 $k$。

**打包与平移后的中值.** 若 $\mathfrak{a}$ 整除一个标记模，则体积为 $V$ 的盒子含有 $O(1+V/\mathcal{N}\mathfrak{a})$ 个模 $\mathfrak{a}$ 的给定类的元素。在以零为中心的盒子中，格 $\mathfrak{a}\Lambda$ 或 $\mathfrak{a}\Lambda^\vee$ 的非零元素个数为 $O(V/\mathcal{N}\mathfrak{a})$。确实，任何这样的非零元素的范数都被 $\mathcal{N}\mathfrak{a}$ 的一个固定正常数倍从下方界住。打包给出第一个断言，再给出第二个。同样的论证适用于在商分式格中计算小剩余。

固定 $D\ge3$，记
$$v_{\mathfrak{p}}(a)=\max\{1,\lceil v_{\mathfrak{p}}(q)/(D+1)\rceil\}\quad(\mathfrak{p}\mid\mathbf{m}),\qquad A=\mathcal{N}(a),\qquad J=a^{D+1}/q.$$
于是 $J$ 是整的，$\mathcal{N}(J)\le m^{D+1}$，并且
$$X^\xi\le A\le X^\xi m,\qquad \xi=U/(D+1).$$
本原特征的局部单位因子可以并入分子。若没有辅助乘子，则取 $b=1,B=1$。否则使用 $[B,2B)$ 中互不相同、且与标记不交的素数的平衡生成元 $b$。这里 $B=X^\beta$，$\beta>0$ 固定；素数定理给出 $\gg B/\log(2B)$ 个这样的素数。其中固定的正比例就足够了。我们只用到这个计数以及剩余类中的打包。

把平移 $x\mapsto x+aby$ 在 $y$ 的一个体积为 $Y=X/(AB)$ 的光滑盒上取平均，对所指大小的所有 $b$ 使用同一个体积。Taylor 相位的次数模对偶格至多为 $D$。其最后两个系数为
$$b^Df(x)/a,\qquad b^{D-1}g(x)/a^2,\qquad f=Jf_0,\qquad g=Jg_0,\qquad g_0'=Df_0, \tag{8}$$
其中 $f_0=\Phi^{[D]}$、$g_0=\Phi^{[D-1]}$ 是带除法的导数，并在特征中的每个素数处解释。实线性扭曲只影响第一个系数。用 $\mathcal{P}$ 计数共同放大的根盒与相同输入圆盘中的中心对 $(x,b)$、$(x',b')$，使得 (8) 中两个系数在环面上相差坐标半径为 $O(Y^{-D/n})$ 与 $O(Y^{-(D-1)/n})$ 的向量。则
$$\frac{|S|}{X}\ll X^\varepsilon\left(\frac{\mathcal{P}}{B^2X^2}\right)^{1/[D(D+1)]}. \tag{9}$$

以下是加权估计的细节。在一个固定的放大盒上把平移后的权重展开为关于 $y/Y^{1/n}$ 的 Fourier 级数。由缩放导数的界以及 $ab$ 的平衡，其系数在 $(x,b)$ 中一致地衰减。每个 Fourier 模式都通过一个共同的线性扭曲改变第一个系数。对该模式，把系数环面分割成在系数 $i$ 处边长与 $Y^{-i/n}$ 相当的单元。若 $w=D(D+1)/2$，则每个单元的体积为 $\asymp Y^{-w}$。通过在单元上迭代单变量积分，Hölder 不等式把到 $2w$ 阶的上确界用该阶缩放混合导数的积分之和的单元平均值界住。导数在对 $y$ 的求和中插入有界权重。因此，临界加权中值定理 [1, 42] 把这些单元上确界的和（到 $2w$ 阶）界为 $O(Y^{2w+\varepsilon})$。若 $h_C$ 是单元 $C$ 的占据数，则 $\sum h_C^2$ 至多为 $\mathcal{P}$。对占据数用 Cauchy 不等式，再在 $O(BX)$ 个中心上用 Hölder，除以平移个数后即得 (9)。来自允许素数个数与 Fourier 系数求和的对数都归入 $X^\varepsilon$ 因子。

**双系数估计.** 取 $b=1$，对 $i=D-1,D$ 令 $\mathfrak{r}_i=\mathfrak{q}/(\mathfrak{q},(a)^i)$，并令 $R_1=\mathcal{N}\mathfrak{r}_D$，$R_2=\mathcal{N}\mathfrak{r}_{D-1}$。每个分子在相关素数处都是 $\Phi^{[i]}$ 的单位倍数。由 (6)，两个分子映射在输入圆盘上都有单位一阶导数，而倒数第二个还有单位二阶导数。因此二者都保持该圆盘上差的赋值。对于精确的顶部坐标重合，我们有 $h=x'-x\in\mathfrak{r}_D$。对 $h\ne0$，按 $\mathfrak{c}=((h),\mathfrak{r}_{D-1})$ 分组。若 $\mathfrak{c}=\mathfrak{r}_{D-1}$，计数为 $O(X^2/R_2)$。否则，除以 $\mathfrak{c}$ 的一个生成元后，倒数第二个分子的差及其导数在 $\mathfrak{r}_{D-1}/\mathfrak{c}$ 的每个素数处都是单位。于是，一个给定的输出在每个这样的素数处至多确定一个输入类。倒数第二个坐标的体积容差 $\delta$ 留下 $O(\delta R_2/\mathcal{N}\mathfrak{c})$ 个非零值，因而留下这么多个类。每个类含有 $O(1+X\mathcal{N}\mathfrak{c}/R_2)$ 个输入，而非零 $h$ 有 $O(X/\mathcal{N}\mathfrak{c})$ 种可能。于是顶部精确相等的非对角计数为
$$\mathcal{N}_1(\delta)\ll X^2/R_2+\delta(XR_2/R_1^2+X^2/R_1). \tag{10}$$
自始至终，有界的除子与剩余类因子都包含在隐含常数中。

对容差体积为 $\delta_1$ 的非零顶部剩余，有 $O(\delta_1R_1)$ 个可能的剩余。对固定的 $x$ 与这样的剩余，所有候选 $x'$ 都属于模 $\mathfrak{r}_D$ 的同一个类。两个不同的候选具有精确相等的顶部坐标，且倒数第二个坐标之差在容差 $O(\delta_2)$ 内，其中 $\delta_2$ 是原来的倒数第二个容差。反之，给定一个候选与顶部剩余，有 $O(1+X/R_1)$ 个可能的中心 $x$。把 $h\le1+h(h-1)$ 用于非空的候选集，给出
$$\mathcal{P}\ll X+\mathcal{N}_1(\delta_2)+\delta_1R_1X+\delta_1(R_1+X)\mathcal{N}_1(O(\delta_2)).$$
这些就是 Wooley 双系数估计中的计数 [43, Lemmas A.8–A.9]。把 $\delta_1=Y^{-D}$、$\delta_2=Y^{1-D}$ 代入 (9)，即得它的有限版本。具体地，对 $\theta\ge\log_X m$ 与 $\xi+\theta<1$，正规化的配对计数为 $O(X^{-\min(1,E_1,E_2,E_3,E_4)+\varepsilon})$，其中
$$E_1=2\xi-(D-1)\theta,\qquad E_2=D-1-(D-2)\xi-(2D-1)\theta,$$
$$E_3=(2D-2)(1-\xi)-(3D-1)\theta,\qquad E_4=D+1-U-D\theta. \tag{11}$$
对这个替换使用 $R_1\ge X^{\xi-D\theta}$、$R_2\ge X^{2\xi-(D-1)\theta}$、$R_2/R_1^2\le X^{D\theta}$ 以及 $Y\ge X^{1-\xi-\theta}$。项 $\delta_1R_1/X$ 有节省 $E_4$。$\mathcal{N}_1/X^2$ 的三项分别有节省 $E_1$、$E_2+1-\xi$ 与 $E_2$，而乘以 $X\delta_1$ 后的三个对应项分别有节省 $E_2$、$E_3+1-\xi$ 与 $E_3$。对 $D\ge3$，这些估计给出的极限节省为
$$T_D(U)=\frac{\max(0,\min(1,2U/(D+1),D+1-U))}{D(D+1)}. \tag{12}$$
当 $\xi+\theta\ge1$ 时，这个正的部分至多为 $\theta/D$，因此带根式损失的平凡估计对极限使用已经足够。

对于对原始单项式的有限应用，可以避免圆盘划分带来的 $m$ 的损失。在每个素数处把非零剩余划分，使得 $x^{k-D}$ 与 $x^{k-D+1}$ 在每个部分上都是单射，至多用 $k^2$ 个部分。在平移估计中使用这个联合划分。在一个部分内部，两个差的赋值都与 $x'-x$ 的赋值一致，即使输入具有不同的剩余。若 $h$ 在前面的计数中在某个素数处是单位，则由 $x^{k-D+1}$ 的单射性，带除法的差的分子是单位，而由 $x^{k-D}$ 的单射性，其导数是单位。局部多项式次数有界，因此对一个给定值至多有 $k$ 个初始剩余，且每个 Hensel 提升唯一。这就对单项式证明了 (11)，常数依赖于 $k$ 与标记个数，且没有进一步的根式损失。这里 $3\le D<k$，且标记的剩余特征超过 $k$。

**对 Taylor 步长的素数倍取平均.** 本段中的估计适用于固定的圆盘，也适用于变换后的相位。要求 $D$ 次系数精确相等。设 $h$ 是 $((J),(a))$ 的一个生成元，写 $r_0=a/h$，$R=\mathcal{N}(r_0)$，并取 $\delta\ll m^{O_D(1)}Y^{1-D}$。由 (8)，顶部等式给出
$$b^Dg_0'(x)\equiv b'^Dg_0'(x')\pmod{r_0}.$$
把倒数第二个坐标乘以 $(h)^2/((h)^2,(J))$ 的一个生成元，即得模 $r_0^2$ 的本原分子的容差 $\delta$。在 $r_0$ 的每个素数处给乘子着色，使得 $D$ 次幂映射在每种颜色上都是单射。保留最大的联合颜色只花费一个有界的因子。现在顶部等式在 $r_0$ 的每个素数处迫使 $b\equiv b'\pmod p$。

假设 $b,b'$ 不同。令 $d$ 是 $((b-b'),(r_0))$ 的一个生成元，$s=r_0/d$，并令 $H=(bx'-b'x)/d$。我们给出局部计算，它既证明 $H$ 的整性，又给出偏差估计。对 $p^\alpha\parallel(r_0)$，写 $t=b'/b$，$\vartheta=t-1$，$G=g_0$，$g_1=G'$。在圆盘上反演 $g_1$ 给出解析函数 $w(x)$，使得 $g_1(w(x))=t^{-D}g_1(x)$。于是 $x'\equiv w(x)\pmod{p^\alpha}$。函数
$$\psi(x)=(w(x)-tx)/\vartheta$$
通过对 $x$ 与 $\vartheta$ 的解析反演具有整 Taylor 系数。模 $p$，其射流为 $-x^{-D}g_1(x)/g_1'(x)$，而其导数是单位 $-v/(v-D)$。若 $j_0=v_p(\vartheta)<\alpha$，则关系 $x'-tx\equiv\vartheta\psi(x)\pmod{p^\alpha}$ 局部地蕴含 $d\mid bx'-b'x$，并把 $x$ 固定为 $x\equiv x_*=\psi^{-1}(z)\pmod{p^{\alpha-j_0}}$，其中 $z=dH/(b\vartheta)$。若 $v_p(\vartheta)\ge\alpha$，则 $bx'-b'x$ 与倒数第二个分子之差都能被 $p^\alpha$ 整除。在第一种情形下置
$$F(x,z)=t^{D-1}G(tx+\vartheta z)-G(x),\qquad W(z)=F(x_*,z)/\vartheta.$$
函数 $F/\vartheta$ 是整解析的，且 $F_x(x_*,z)=0$。因此 $F(x,z)\equiv\vartheta W(z)\pmod{p^{2\alpha-j_0}}$。于是，除以 $d$ 后的倒数第二个分子模 $p^{2(\alpha-j_0)}$ 等于一个单位乘以 $W$ 在一个单位乘以 $H$ 处的取值。若 $x_*'=tx_*+\vartheta z$，则导数为
$$W'(z)=t^{D-1}g_1(x_*'),\qquad W''(z)=t^{D-1}g_1'(x_*')\bigl(t/\psi'(x_*)+\vartheta\bigr).$$
它们都是单位。该值也是单位，因为
$$W(\psi(x))\equiv(D-1)G-Dg_1^2/g_1'=-vG/(v-D)\pmod p.$$

我们需要下面的计数。在 $s$ 的每个素数处的一个圆盘上，设模 $s^2$ 的一个相位具有单位值以及单位一阶、二阶导数。对位于体积为 $V\ge1$ 的平移盒中的 $H$，落在零附近、体积为 $\Delta$ 的环面盒中的命中次数为
$$O(\Delta V+\mathcal{N}(s)). \tag{13}$$
若 $\Delta\mathcal{N}(s)^2$ 低于一个固定正常数，则由非零范数界可知没有命中。当 $V\ge\mathcal{N}(s)^2$ 时，圆盘上的单射性与打包给出该计数。对 $V<\mathcal{N}(s)^2$，把两个盒指示函数光滑化。在输出展开中，$j\in\Lambda$ 处的系数为 $O_N(\Delta(1+\Delta^{1/n}|j|)^{-N})$，其中 $|j|$ 是一个固定的阿基米德范数。对偶格上的输入补全具有总绝对和有界的正规化 Fourier 系数。零输出频率贡献 $O(\Delta V)$。非零输出频率给出一个完全和（带任意线性扭曲），其大小至多是一个常数乘以 $\mathcal{N}(s)\mathcal{N}(((j),(s)^2))^{1/2}$。为看出这一点，把非线性系数除以其局部导子 gcd。当剩余的模非平凡时，线性扭曲必须允许同一次除法，而单位二阶导数通过驻相法给出圆盘上的平方根界。圆盘上指数为一以及零剩余导子的素数处，该界平凡地成立。对任意 $\mathfrak{c}\mid(s)^2$，由盒中的非零范数计数，所示 Fourier 权重在非零 $j\in\mathfrak{c}$ 上的求和为 $O(1/\mathcal{N}\mathfrak{c})$。对除子求和 gcd 界即证明 (13)。

在配对问题中取 $V\ll BX/\mathcal{N}(d)$ 与 $\Delta\ll\mathcal{N}(d)\delta$。局部反演对每个 $H$ 固定 $x$ 模 $s$。方程 $bx'-b'x=dH$ 也固定 $x$ 模 $b$，因为乘子理想是不同的素数。因此每个 $H$ 有 $O(1+X/(B\mathcal{N}(s)))$ 种可能的 $x$。对具有固定指数间隙的 $BR<X$，除以 $X^2$ 后的计数至多是一个常数乘以
$$(BX)^{-1}+\mathcal{N}(d)\delta/R.$$
对固定的 $b,d$，候选 $b'$ 落在模 $d$ 的一个类中。由于 $b-b'\ne0$ 且其范数为 $O(B)$，有 $\mathcal{N}(d)\ll B$。它们的比例为 $O(X^\varepsilon/\mathcal{N}(d))$。若 $\xi>\beta$，则对充分小的 $\log_X m$ 有 $R\gg B$，故 $s$ 在这个论证中非平凡。对 $b=b'$，(10)（其中 $R_1=R$、$R_2=R^2$）在去掉舍入因子后给出
$$\ll m^{O_D(1)}\bigl(X+X^2/R^2+\delta(X+X^2/R)\bigr).$$
乘子相等的对所占比例为 $O(X^\varepsilon/B)$。由此，精确顶部的部分的归一化计数为
$$\frac{\mathcal{P}_0}{B^2X^2}\ll X^\varepsilon m^{O_D(1)}(BX)^{-1} \tag{14}$$
当 $2\xi\ge1$、$\xi>\beta$、$\xi+\beta<1$ 且
$$\xi+(D-1)(1-\xi-\beta)>1+\beta$$
时成立。确实，最后一个条件支付了项 $\delta/R$。若 $D-1\le U<D$，附加条件 $\beta<(D-U)/D$ 由非零范数界与 $AY^{-D}\ll m^{D+1}X^{U-D+D\beta}$ 使每个顶部对都精确。我们得到剖面
$$M_D(U)=\frac{1+\min((D-U)/D,(D-2)(1-\xi)/D)}{D(D+1)}\qquad(D-1\le U\le D). \tag{15}$$
端点通过在 $U=D$ 处使用 (12)，以及使用带任意小松弛的逐点界作逼近来理解。这把 [12, §6] 的素数乘子计算推广到此处所用的格。

**两个算术变换.** 在圆盘上补全，使 $g(U)=U/2$ 对 $0\le U\le1$ 可用，并使 $1-U/2$ 对 $U\ge1$ 可用，至多相差根式损失。提交给下面两个算术变换的剖面在 $U\ge1$ 上连续且不增，并满足 $g(1)=1/2$。在每个仿射片段 $aU+b$ 上有
$$-\tfrac12\le a\le0,\qquad 0\le a+b\le\tfrac12. \tag{16}$$
于是函数 $xg(y/x)$ 关于 $x$ 不减，并且在 $x,y\ge0$ 上是 1-Lipschitz 的，在 $x=0$ 处取值为零。这可由 $ay+bx$ 逐段得到，并且在 $y<x$ 时对补全剖面也成立。

对 A 过程，一个可用的点 $(u,g(u))$ 给出
$$(u+1-g(u),\ g(u)/2). \tag{17}$$
写 $c=1-g(u)$，$U=u+c$。选取平移模，其局部指数为 $\max(1,\lceil cv_p(q)/U\rceil)$，范数介于 $X^c$ 与 $mX^c$ 之间。若平移盒的体积小于一，则 $m^{1/2}$ 覆盖所断言的节省。否则平方后的正规化和中的对角项花费 $mX^{c-1}$。对于由 $h$ 标记的非对角平移，剩余的导子与 $X^u$ 相差一个至多为 $m\mathcal{N}(((h),q_0))$ 的因子，其中 $q_0$ 是去掉固定模之后的导子。这个 gcd 范数的平均值有界：按其除子展开，并对每个除子使用非零打包计数。除后的局部相位化为输入射流的导数，其幂为 $v-1$。因此，在一个 1-Lipschitz 剖面内部改变导子所造成的损失在取平方根之前被吸收。这个对 (17) 的证明在该过程单独使用时，也允许 $0\le u<1$ 以及任意非负的 1-Lipschitz 输入。

对 B 过程，令 $q_1$ 是 $q$、$m$ 的最小公倍数，并令 $q_2$ 保留指数至少为二的导子素数。在这些素数处，单圆盘变换支撑在一个对偶圆盘上。它的模为 $p^{e/2}$，驻相是 Legendre 相位，其幂为 $v/(v-1)$，这是经过斜率为单位的仿射变换之后。二次 Gauss 因子在该圆盘上为常数。指数为一或处于非活跃掩码的素数只对对偶和贡献一个线性特征。Poisson 求和在体积 $Y=\mathcal{N}q_1/X$ 处给出一个光滑的平移对偶权重，其因子为 $X(\mathcal{N}q_2)^{1/2}/\mathcal{N}q_1$。用体积为 $Y$ 的平移盒覆盖该权重；它们的缩放导数界是可求和的。清去固定的对偶格分母并取其有限陪集，只改变线性调制。齐次 Lipschitz 界与 $\mathcal{N}q_1/\mathcal{N}q_2\le m$ 允许以根式代价把两个范数都换成 $Q$。对 $U>1$，这给出节省
$$1-U/2+(U-1)g\bigl(U/(U-1)\bigr). \tag{18}$$
在每个仿射片段上，(17) 与 (18) 中的新斜率分别是 $a/[2(1-a)]$ 与 $a+b-1/2$。这两个变换（随后与补全取最大值）都保持计算中所用的 (16) 的条件。对于这些操作的任意嵌套，(6) 的有限多个 Taylor 系数就足够了。


#### 3.3 带两个乘子的补全（Completion with two multipliers）

我们沿用 §3.2 的记号，并对 (8) 中 $b,b'$ 的两个最高系数作比较。情形 $b=b'=1$ 将给出 [12, §7] 的补全估计。允许素数乘子变动会在整数导子附近带来额外的节省。置
$$H=A/Y^D,\qquad T=Y^{D-1},\qquad L=A^2/X,\qquad HT=BL. \tag{19}$$
假设 $AB<X$，并具有固定的指数间隙。小的根式损失总能装进这个间隙。我们在体积为 $O(H)$ 的中心化盒中用 $r\in\Lambda^\vee$ 表示顶部差，并要求
$$b^Df(x)-b'^Df(x')\equiv r\pmod a. \tag{20}$$

环面上正规化 Fejér 核的乘积控制倒数第二个容差。其频率 $j\in\Lambda$ 落在体积为 $O(T)$ 的盒中，系数为 $O(T^{-1})$。我们对两个根盒使用光滑非负的优函数。情形 $r=0$ 已在 (10) 或 (14) 中计数。当 $r\ne0$ 时，频率 $j=0$ 对每一对乘子贡献计数
$$\ll m^{O_D(1)}HX(X/A)/T \tag{21}$$
因为对固定的 $x,r$，同余式在圆盘上把 $x'$ 固定为模 $a/((a),(J))$ 的类。这个界中的因子 $1+X/A$ 是 $O(X/A)$。

**对两个根变量作补全.** 取 $r,j\ne0$，并把 $K_r(j)$ 记为 (20) 下的光滑配对和，其相位为 $j(b^{D-1}g(x)-b'^{D-1}g(x'))/a^2$。在两个变量上对模 $a^2$ 作 Poisson 求和，给出体积尺度为 $L$ 的对偶频率 $u,u'\in\Lambda^\vee$，其权重大小为 $O(X/A^2)$，并在该体积之外快速衰减。在完全变换中，把 $x$ 拆成 $x_0+ay$，对 $x'$ 同样处理。对 $y$ 的求和迫使
$$u+Djb^{D-1}f(x_0)\equiv0,\qquad u'-Djb'^{D-1}f(x'_0)\equiv0\pmod a.$$
于是 $bu+b'u'+Djr\in a\Lambda^\vee$。在体积为 $O(LX^\varepsilon)$ 的有效对偶盒上，由 (19)，这个表达式的范数为 $O(BLX^\varepsilon)=o(A)$。非零元素的范数下界蕴含精确等式
$$bu+b'u'=-Djr. \tag{22}$$
取足够多阶的权重导数，可使这些盒之外的贡献任意小。

令 $\mathfrak{d}=((jJ),(a))$，并置
$$\Gamma=\mathcal{N}(((j),(a)))\mathcal{N}(((r),(a))),\qquad \gamma=\log_X\Gamma.$$
涉及 $r\in\Lambda^\vee$ 的 gcd 指的是 $r$ 在标记素数处的赋值。频率必须属于 $\mathfrak{d}\Lambda^\vee$。对每个 $u$，第一个驻定条件给出至多 $\mathcal{N}\mathfrak{d}$ 个模 $a$ 的 $x_0$，随后顶部同余给出 $O(\mathcal{N}(J))$ 个 $x'_0$。因此绝对完全系数为 $O(A^2\mathcal{N}\mathfrak{d}\mathcal{N}(J))$。若 $b\ne b'$，这两个素理想互素，而 (22) 与 $\mathfrak{d}$ 的整除性把 $u$ 放入 $b'\mathfrak{d}\Lambda^\vee$ 的一个平移中。在这个情形下取 $B_*=B$。对相等的乘子取 $B_*=1$。则频率计数为 $O(1+LX^\varepsilon/(B_*\mathcal{N}\mathfrak{d}))$。若相等的乘子是素数 $b$，(22) 还迫使 $b\mid jr$，因为 $b$ 避开 $\Lambda^\vee$ 的分母，且不整除 $D$，也不整除任何标记。

按 $j,r$ 与 $a$ 的 gcd 理想分组。由中心化的非零打包界，每组中有 $O(HT/\Gamma)$ 对 $(j,r)$。相等的素数乘子只允许 $O(HT/(B\Gamma))$ 对，这要分开 $b\mid jr$ 的两种可能性。由于 $\mathcal{N}\mathfrak{d}\le\mathcal{N}(J)\Gamma$，频率计数中的 $1$ 与 gcd 分组计数结合，在乘以两个 Poisson 权重与 Fejér 系数之后，至多花费
$$m^{O_D(1)}X^\varepsilon\frac{XH}{B_*}\frac{B_*}{L}.$$
在相等素数的情形下还有额外的除子因子 $B^{-1}$。另一项至多为 $m^{O_D(1)}X^\varepsilon XH/(B_*\Gamma)$，对相等的素数同样带这个除子因子。即使 $H$ 为常数大小，这个估计也保留了 $1$。只要 $\log_X(L/B_*)>\eta$ 且留有固定松弛，它就能处理每个 $\gamma\ge\eta$ 的组。

**分离素数幂.** 对 $\gamma<\eta$ 的组，把 $a=a_ca_b$ 拆成为互素因子的平衡生成元。当 $\alpha>v_p(jJ)$ 且 $\alpha>v_p(r)$ 时，把 $p^\alpha\parallel a$ 归入 $a_c$。使用 $A_c=\mathcal{N}(a_c)$、$A_b=\mathcal{N}(a_b)$，并相应地分解 $\mathfrak{d}=\mathfrak{d}_c\mathfrak{d}_b$。在 $a_b$ 的素数处保留耦合的完全核。限制到直线上之后，它模 $a_b^2$ 是周期的，支撑在 $\mathfrak{d}_b\Lambda^\vee$ 中，并且由同样的提升计数，其振幅为 $O(A_b^2\mathcal{N}\mathfrak{d}_b\mathcal{N}(J))$。因此这个核在其上为常数的类至多有 $A_b^2/\mathcal{N}\mathfrak{d}_b$ 个。在每个类上，直线参数在一个平移盒中变化，其体积尺度为
$$\mathcal{N}_*=L/(B_*\mathcal{N}\mathfrak{d}_cA_b^2). \tag{23}$$
确实，用 $u$ 表示的级数步长，对不同的乘子生成 $\mathfrak{d}_c(a_b)^2$ 倍的 $(b')$，否则生成 $\mathfrak{d}_c(a_b)^2$。在除以 $\mathfrak{d}_c$ 之后，它在核心素数上是单位。两个光滑 Fourier 权重的乘积在这个级数上具有可求和的缩放导数。去掉权重的中心后，剩下自由直线变量的一个允许线性调制。

在 $a_c$ 的一个素数处写 $\delta_0=v_p(jJ)$。顶部同余要求 $v_p(r)\ge v_p(J)$。在除以 $J$ 之后，它已由模 $p^{\alpha-\delta_0}$ 的驻定条件蕴含。通过有限特征的正交性，插入模 $p^{\alpha-v_p(J)}$ 的剩余同余。这平均了单变量完全变换的乘积，两个因子中带有相同的附加特征但符号相反。额外的分子是 $p^{\alpha+v_p(J)}b^Df_0$ 的倍数以及相应的 $b'$ 表达式。这些插入不改变驻定同余。在提出 $jJb^{D-1}$ 与 $jJb'^{D-1}$ 之后，模 $p^{2\alpha-\delta_0}$ 处的两个局部相位的分子为 $g_0+\tau bf_0$ 与 $g_0+\tau b'f_0$，其中 $\tau\in p\mathbb{Z}_p$ 是共同的。它们的二阶导数都是单位。每个变换的大小为 $p^{\alpha+\delta_0/2}$；其 Gauss 因子在驻定圆盘上为常数。

用 $P_b(v_0)$ 表示 $g_0+\tau bf_0$ 的 Legendre 相位，其驻定参数为 $v_0$。用两个提取出的系数把 $u$ 与 $-u'$ 正规化，则 (22) 成为 $v_0'=t^{-D}(v_0+\rho)$，其中 $t=b'/b$，$\rho=Dr/(Jb^D)$。因此差相位为
$$P_b(v_0)-t^{D-1}P_{b'}\bigl(t^{-D}(v_0+\rho)\bigr). \tag{24}$$
本原特征中的符号不改变估计。两个 Legendre 函数的自变量都位于同一个约化驻定圆盘上。两个 Legendre 函数的射流模 $p$ 一致，其二项式幂为 $\mu=(v-D+1)/(v-D)$，至多相差一个仿射函数。

若 $t=1$，则 (24) 中的差可被 $p^{v_p(\rho)}$ 整除，且除以它之后的射流具有幂 $\mu-1=1/(v-D)$。这里 $v_p(\rho)\ge1$，因为原来的根在同一个圆盘内。在一般情形下，$t\equiv1\pmod p$ 也迫使 $\rho\equiv0\pmod p$。除以 $p^\lambda$，其中 $\lambda=\min(v_p(t-1),v_p(\rho))$。驻定相位对 $\tau b$ 的依赖是解析的，因此它随 $b'$ 的变化可被 $p(t-1)$ 整除。除以 $p^\lambda$ 后模 $p$，其余非仿射项由把
$$-(D-1)(t-1)P_b+D(t-1)v_0P_{b'}-\rho P_{b'}$$
展开到 $t-1$、$\rho$ 的一阶再作除法得到。它们是两个相邻二项式幂 $\mu$、$\mu-1$ 的组合。较高次幂的系数是 $(D-1-D\mu)(t-1)/p^\lambda$ 的单位倍数，而 $D-1-D\mu=-v/(v-D)$。若这个系数为零，则由 $\lambda$ 的选取，较低次幂的系数是单位。对导数阶 $i\ge2$，两个下降阶乘之比为 $(\mu-i)/\mu$，它在每个相继阶处都改变。因此在阶 2 到 5 的每个相邻对中，至少有一个导数是单位。若 $t\not\equiv1\pmod p$，取 $\lambda=0$。在公共约化圆盘上，第 $i$ 阶与第 $(i+1)$ 阶导数的相对乘子为 $t^{D-1-Di}$ 与 $t^{D-1-D(i+1)}$。除非 $t\equiv1\pmod p$，它们不可能同时等于一。这证明了同样的相邻导数条件。所有这些计算只涉及 (6) 中有限多个保留的 Taylor 系数。

在核心素数处的有效完全振幅为 $A_c^2\mathcal{N}\mathfrak{d}_c$。沿级数的新相位的模范数为
$$Q_c=\prod_{p^\alpha\parallel a_c}p^{2\alpha-\delta_0-\lambda}.$$
由于这里 $\lambda\le v_p(r)-v_p(J)$ 且 $\mathcal{N}\mathfrak{d}_cA_b^2\le\mathcal{N}(J)^3\Gamma^2$，我们记 $a_0=2\xi-1$、$l=\log_X\mathcal{N}_*$、$w=\log_X(Q_c/\mathcal{N}_*)$，便有
$$a_0-\log_XB_*-2\gamma-O_D(\log_Xm)\le l\le a_0+O_D(\log_Xm), \tag{25}$$
$$1+\log_XB_*-\gamma\le w\le1+\log_XB_*.$$
对第二个不等式使用 $Q_c/\mathcal{N}_*=B_*X\prod p^{-\lambda}$。两个 Poisson 权重、核心与耦合振幅、耦合类的个数以及 $\mathcal{N}_*$ 的乘积为
$$(X/A^2)^2A_c^2\mathcal{N}\mathfrak{d}_cA_b^2\mathcal{N}\mathfrak{d}_b(A_b^2/\mathcal{N}\mathfrak{d}_b)\mathcal{N}_*=X/B_*,$$
至多相差一个根式因子。因此，若直线相位在体积 $\mathcal{N}_*$ 处节省 $g(1+w/l)$，则连同 gcd 分组计数的节省为 $\gamma+lg(1+w/l)$。这既解释了耦合核的周期，也解释了 Fourier 和中精确直线。

**单个乘子.** 取 $b=b'=1$ 与 $D\le U\le D+1/2$。设 $s$ 是满足 (16) 且 $s(2)<1/2$ 的任一可用圆盘剖面。现在直线的二项式幂为 $1/(v-D)$，故 (7) 适用。取
$$\eta=\min\{a_0s(1+1/a_0),\ (D-2)(1-\xi)\}.$$
对 $\gamma<\eta$，$l$ 的下界保持为正，因为 $\eta\le a_0s(2)<a_0/2$。由 (16)，函数 $ls(1+1/l)$ 的斜率在 $[0,1/2]$ 中，而 $s$ 的斜率绝对值至多为 $1/2$。利用 (25)，该组的节省至少为 $a_0s(1+1/a_0)-O_D(\log_Xm)$。对 $\eta$ 的第二个限制支付 (21)。精确顶部由 (10) 至多损失 $X$。由此在 (9) 中得到的节省为
$$P_D[s](U)=\frac{\min(1,\ D+1-U+\eta)}{D(D+1)}. \tag{26}$$
这也覆盖了 $s(1+1/a_0)=0$ 的情形。这个操作中的局部映射（如在 A 过程与 B 过程中那样）是输入幂的非恒定分式线性函数。这使得 (26) 可用于三个操作的有限复合。

**直线上的三次驻相.** 对 (24) 中经局部除法后的相位，二阶或三阶导数之一是单位。在模 $p$ 下三阶导数为单位、二阶导数为零的圆盘上，由 Hensel 引理存在唯一的中心 $c$ 使 $F''(c)=0$。模 $p^e$ 的完全和的中心区域 $v_p(x-c)\ge\lceil e/3\rceil$ 贡献 $O(p^{2e/3})$。在剩余的圆环上写 $r_1=v_p(x-c)<e/3$。对可被 $p^j$ 整除的平移取平均，其中 $j=\lceil(e-r_1)/2\rceil>r_1$。它们保持该圆环，并把相位模 $p^e$ 线性化：二次项至少有 $2j+r_1$ 的赋值，更高次项至少为 $3j$。因此，非零贡献要求对线性扭曲 $h$ 有 $F'(x)+h\equiv0\bmod p^{e-j}$。写 $x=c+p^{r_1}y$，则差 $F'(x)-F'(c)$ 是 $p^{2r_1}$ 乘以 $y^2$ 模 $p$ 的一个单位倍数，且当 $y$ 是单位时其导数是单位。对一个给定值至多有两个剩余类可以提升，故该圆环上的正规化测度为 $O(p^{-\max(r_1,e-j-r_1)})=O(p^{1-e/3})$。单位二阶导数给出平方根界。我们断定，把模 $p$ 也计入后，该完全和为 $O_k(p^{2e/3+1})$，且对任意线性扭曲成立。对标记素数相乘并应用 Poisson 求和，得到节省 $g_0(V)=\max(0,\min(V/3,1-2V/3))$，至多相差一个根式因子。

在一次 A 差分之后，相关的导数对是原来的 3、4 阶对；两次差分之后是 4、5 阶对。因此同样的补全估计在每个阶段都可用。由 (17)，第一次变换有一个上升分支 $(V-1)/4$ 到 $5/3$，随后一个下降分支 $(5-2V)/10$ 到 $5/2$。再次应用 (17) 给出在 $[2,7/2]$ 上的帐篷函数的两支 $\min((V-2)/6,(7-2V)/24)$。对 $V\ge5/3$，我们可以使用剖面
$$\max\{0,\ (5-2V)/10,\ \min((V-2)/6,(7-2V)/24)\}. \tag{27}$$
这些中间剖面只应用 A 过程。其证明中的 Lipschitz 估计适用于跨过其折点的情形。

**整数导子附近的素数乘子.** 设 $\beta,\eta>0$ 且 $\eta>D\beta$，并取
$$U_-=D-D\beta,\qquad U_+=D+\eta-(D-1)\beta,\qquad \xi_\pm=U_\pm/(D+1),\qquad a_\pm=2\xi_\pm-1.$$
在 $[U_-,U_+]$ 上施加如下严格检验：
$$2\xi_->1,\quad \xi_->\beta,\quad \xi_++\beta<1,\quad (D-2)(1-\xi_+)-D\beta>\eta,$$
$$a_--\beta-2\eta>0,\quad (1-\eta)/a_+>2/3,$$
$$\eta<\max\left\{\frac{3a_--2-5\beta}{10},\ \min\left(\frac{1-a_+}{6},\ \frac{5a_--2-7\beta}{24}\right)\right\}. \tag{28}$$
第一行给出精确的 Fourier 等式，在顶部剩余为零时允许 (14)，否则处理 (21)。它还给出精确顶部计数中素数乘子比较的条件。第二行确保正的直线体积，并对小的 gcd 组保证 $1+w/l\ge5/3$。为验证最后一行的节省，把 (25) 代入 (27) 并乘以 $l$。三个表达式为 $(3l-2w)/10$、$(w-l)/6$ 与 $(5l-2w)/24$。对递增的那些用 $l$ 的下界，对递减的那个用上界。加上 $\gamma$ 之后每个下界关于 $\gamma$ 不增，故它们与帐篷函数取最小值后的最大值由 (28) 的最后一行从下方界住。根式损失与阿基米德损失在每个固定的 $D,\beta,\eta$ 处都能装进严格间隙。

由此，$r\ne0$ 的贡献具有正规化计数 $O(X^{-1+(U-D)+(D-1)\beta-\eta+\varepsilon}m^{O_D(1)})$。对不相等的乘子，这用到 (23) 中的因子 $X/B$ 以及除子计数。对相等的素数，因子 $X$ 由 $b\mid jr$ 补偿。两种情形下计数都对所选乘子求和并用其数目的平方正规化。大 gcd 的 $1$ 项可忽略，因为 $a_--\beta>2\eta$。由 (14) 得到的零顶部计数的正规化大小为 $O(X^{-1-\beta+\varepsilon}m^{O_D(1)})$。把这些合起来，得到可用的剖面
$$H_D(U)=\frac{\min(1+\beta,\ 1-(U-D)-(D-1)\beta+\eta)}{D(D+1)}\qquad(U_-\le U\le U_+). \tag{29}$$
当 $\beta<(D-2)(1-\xi_-)/D$ 时，其左端点与 (15) 一致；下文所用的参数满足这一点。其右端点为 $1/[D(D+1)]$。这个估计适用于 (6) 的一般圆盘，因此也可以在有限多次算术变换之前使用。


### 4 纤维估计与矩递推（Fibre estimates and the moment recursion）

固定 $k$ 与标记区间。若 $1<M<k$，且 §3 的估计在光滑盒上于整个 $1\le U\le M$ 范围内给出严格超过 $2z$ 的节省（包括在给定模处的根式损失），则称 $(M,z)$ 通过导子检验。对尖锐区间的估计通过部分求和也适用于这样的权重。把单个素因子相对于 $X$ 的最大指数缩小，使高于 $2z$ 的固定正余量保持。所有检验都在整个实区间上进行。

**引理 4.1（Lemma 4.1）.** 设 $(M,z)$ 通过导子检验，并设 $m\le X^{M/k}$ 是互不相同的原始标记之积。对 $H(\alpha)=\sum_{n\le X,\,(n,m)=1}a_ne(\alpha n^k)$（其中 $\sum|a_n|^2\le X$），对每个 $\beta\in\mathbb{T}$ 一致地有
$$\sum_{m^k\alpha=\beta,\ |H(\alpha)|\ge X^{1-z}/2}|H(\alpha)|^2\ll_{k,R_0}X^2.$$

*证明.* 这 $m^k$ 个提升为 $(b+j)/m^k$，其中 $b$ 代表 $\beta$。把 $b$ 吸收进 $a_n$。选取非负光滑权重 $w(n/X)$，它在 $1\le n\le X$ 上至少为 1。在单位支撑上使用 Gram 行，其元素为 $w(n/X)^{1/2}e(jn^k/m^k)$。系数 $a_n/w(n/X)^{1/2}$（用零延拓）的平方范数至多为 $X$。Gram 元素是相应的加权和，其分母 $q\mid m^k$ 已约化。对 $d\mid m^k$、$d\le X$，保留分母整除 $d$ 的元素。这个矩阵是块对角的，每个块按模 $d$ 的剩余类标号。有限 Fourier 正交性把其算子范数界为
$$d\max_c\sum_{(n,m)=1,\ n^k\equiv c\bmod d}w(n/X)\ll k^{R_0}X.$$
在每个素数幂处，由 Hensel 引理，一个单位剩余至多有 $k$ 个根。Möbius 反演把条件 $q\mid d$ 变成精确的分母条件。因此 $q\le X$ 的合并部分具有范数 $O_{k,R_0}(X)$。每个剩余元素对某个固定的 $\sigma'>2z$ 为 $O(X^{1-\sigma'})$。在 $J$ 个大小至少为 $Y$ 的提升上，对相位对齐的单位复系数应用对偶性与 Cauchy 不等式，给出
$$J^2Y^2\ll X^2J+X^{2-\sigma'}J^2.$$
在 $Y=X^{1-z}/2$ 处最后一项被吸收，给出 $J\ll X^{2z}$。把 Gram 矩阵压缩到这些 $J$ 个提升上。小分母部分仍具有范数 $O_{k,R_0}(X)$。大分母部分的行绝对和是 $O(JX^{1-\sigma'})=o(X)$，且为 Hermite 的，故其范数为 $o(X)$。求值映射的平方范数就是其 Gram 矩阵的范数。把它作用于 $(a_n)$ 即证明该断言。$\square$

若每个状态都满足
$$\int_{\mathbb{T}}|F_I(\alpha;X)|^u\,d\alpha\ll P^\varepsilon X^{u-k+E_u},$$
则称 $E_u$ 可用。对每个固定的 $k$，先指定整条有限链、正的导子余量以及最终精度。将选取一族窗口，使其在该链的每个阶与每个状态都可用。光滑偶矩是可用的，而 Hölder 插值给出任意两个可用阶之间的直线。

**命题 4.2（Proposition 4.2）.** 设 $r\ge k+2$，$h<r$，并假设 $E_{r-2}$ 与 $E_h$ 可用。若 $(M,z)$ 通过检验且 $0<L<M$，则可以取
$$E_r=\max\{0,\ (1-L/k)E_{r-2},\ E_h-(r-h)z\}. \tag{30}$$

*证明.* 对剩余原始标记的个数作内层归纳。对 $x=\log_PX$，它们的指数和至少为 $x-2\gamma$。当 $x>2\gamma/(1-M/k)$ 时，可以选取一个子集 $T$，使其乘积 $m$ 全都满足 $X^{L/k}\le m\le X^{M/k}$。累加它们的小指数直到越过下端点，然后计入它们的宽度。正间隙 $M-L$ 与 $x\ge\gamma$ 使两个误差都可以取得比间隙小。在其余状态处，平凡估计与所需估计至多相差 $P^{O_k(\gamma/(1-M/k))}$。有限多次检验允许在任意要求的误差预算内固定 $\gamma$。

局部地写 $F=F_I$，并令 $G_m(\alpha)=F_{I\setminus T}(\alpha;X/m)$。则 $F(\alpha)=\sum_mG_m(m^k\alpha)$。在 $|F|<X^{1-z}$ 上，$h$ 阶的界给出 (30) 的最后一个分支。通过保留 $F$ 中与 $m$ 互素的根来定义 $H_m$。在剩余的、对每个 $m$ 都有 $|H_m|\ge|F|/2$ 的集合上，用总和至多为一的权重 $1/m$ 作加权 Jensen 不等式，给出
$$|F|^r\le4\sum_m m^{r-3}|G_m(m^k\alpha)|^{r-2}|H_m(\alpha)|^2.$$
对固定的 $m$，以 $\beta=m^k\alpha$ 积分，并把引理 4.1 用于除以 $m^k$ 后的条件求和。结果为
$$\ll P^\varepsilon X^2\sum_m m^{r-3-k}(X/m)^{r-2-k+E_{r-2}}\ll P^\varepsilon X^{r-k+(1-L/k)E_{r-2}}.$$
在例外集上，某个 $H_m$ 的大小低于 $|F|/2$。对 $m$ 的素因子作容斥可知，对某个非空的除子乘积 $d\mid m$ 有 $|F|\le2^{R_0+1}|F_{I\setminus T'}(d^k\alpha;X/d)|$。确实，隶属关系 $d\mid n$ 恰好挑出对应指标 $T'$ 处的那些素数。对每个指标子集把该界对不同的 $d$ 求和一次。由同一阶 $r$ 处的内层归纳与 Haar 不变性，其代价至多是所需界的常数倍乘以 $\sum_{d\ge1}d^{-(r-k+E_r)}<\infty$。同阶归纳在较短的状态处使用其唯一允许的 $P^\varepsilon$ 因子。其乘法常数可以随固定的标记个数增长。分配一个小于所需最终容差的正的共同损失，选取 $\gamma$ 使末端的平凡界在每个阶都落入该损失，然后选取各个指数与宽度以满足所有缩短间隙、光滑种子条件和导子余量。只要所述假设成立，该论证对实的 $r,h$ 就有效。$\square$


### 5 线性系数（The linear coefficient）

对 $k\ge4$ 与偶数 $r$，Wooley 的光滑中值 [38, Lemma 2.1] 给出 $E_r/k\le D$，其中 $D\exp(D)=\exp(1-r/k)$。固定 $0<z_0<1/2$，写 $D=z_0/(1-z_0)$、$v_0=1-D-\log D$，并从 $r_0=2\lceil kv_0/2\rceil$ 开始。则 $E_{r_0}/k\le D$。这是 1995 年的中值估计。1992 年的论文 [37] 引入了用来获得此类估计的有效差分法。

对一个被检验三元组 $(L_i,M_i,z_i)$ 的有限菜单，置 $V_*(d)=\max_i\min(z_i,L_id/2)$。在 (30) 中取 $h=r-2$，则正规化超出量按下式推进：
$$d_{j+1}\le\max(0,\ d_j-2V_*(d_j)/k),\qquad d_0=D. \tag{31}$$
这里用到的所有菜单阶都超过 $k+2$。对 $0<d_*<D$，第一个满足 $d_j\le d_*$ 的偶数阶至多为
$$r_0+2+k\int_{d_*}^D\frac{dt}{V_*(t)}. \tag{32}$$
确实，由 $V_*$ 的单调性，每个结束于严格高于 $d_*$ 处的步都把从 $d_*$ 到当前超出量的积分减少至少 $2/k$。终止性也由 $V_*(d_*)>0$ 得到。

设 $z_i$ 递减、$L_i$ 递增，$L_0>2(1-z_0)$，且 $2z_n/L_n<d_*$。从 $D$ 到 $2z_0/L_0$ 使用高度 $z_0$。然后用 $L_it/2$ 到 $2z_{i+1}/L_i$，并用高度 $z_{i+1}$ 降到 $2z_{i+1}/L_{i+1}$。积分给出
$$\int_{d_*}^D\frac{dt}{V_*(t)}\le\frac{D}{z_0}-\frac{2}{L_n}+\sum_{i<n}\frac{2}{L_i}\log\frac{z_i}{z_{i+1}}. \tag{33}$$
对有限带 $K\le k\le J$，取
$$c=\min(7/20,\ 21/(10\lfloor\sqrt{K}\rfloor)),\qquad d_*=\frac{c}{J(\log J+8.1)},\qquad a=2\lceil ck/2\rceil.$$

在停止阶 $r$ 处，超出量满足 $E_r<a\rho$，其中 $\rho^{-1}=k(\log k+8.02113)$。因此 $S=r+a$ 为偶数。于是 $S/k$ 至多为
$$2+\log\frac{1-z_0}{z_0}+\sum_{i<n}\frac{2}{L_i}\log\frac{z_i}{z_{i+1}}-\frac{2}{L_n}+c+\frac{6}{K}. \tag{34}$$
这三个舍入分别来自 $r_0$、最后一步与 $a$。如有必要，可以用 $|F|\le P$ 把 $r$ 增大到 $4k+4$。在有限带中 $(4k+4+a+1)/k\le4+7/20+7/21<6.873$。在下面的无限带中，同样的调整更小。

**引理 5.1（Lemma 5.1）.** 对每个 $k\ge21$，可以如上选取 $r,a$，使 $E_r<a\rho$、$r\ge4k+4$，并且
$$\frac{S+1}{k}\le\frac{360936198047037988953301793}{52515099422500000000000000}<6.873.$$
同样的计算给出 $(S+1)/k$ 的预备极限界 $6.8720586795654902$。

*证明.* 写 $b=99999/100000$，并使用 $L_i=bM_i$。对 $\nu_j=\max(2^{1-j},1/[j(j-1)])$ 与 $v_j=\sigma/\nu_j$，引理 3.1 覆盖闭区间
$$[(j+1)(v_j+j\theta),\ \min\{(j+1)(1-\theta-v_j),\ j-j\theta-v_j\}].$$
并上引理 3.2 的区间以及 $[1,M_i]$ 中被一条有效直线 (4) 覆盖的部分，使用公共界 $1+D\le2$。把下端点上取整、上端点下取整。从 1 出发，只沿重叠的区间扩展已覆盖的区间。在某个要求的 $\sigma>2z_i$ 处到达 $M_i$ 就证明了整个连续统。为检验模型指数，从坏值 $0,1$ 开始，并在 $u\mapsto u+1$ 与 $u\mapsto u/(u-1)$（在有定义时）下把这个集合闭合十四步。有理枚举中不含任何整数 $k\ge21$。

有限带的 $K=21$、$J=\lfloor8K/5\rfloor$，然后 $K'=J+1$；最后一个带达到 $180000^2$。在每个带中使用 $\theta=M_i/K$、次数 $j\le K$，并在差分胞中 $j\le K-2$。每一行 $(m,n)$ 表示 $M_i=m/10^4$、$z_i=n/10^{18}$。第一个高度在 $10^{-5}$ 网格上选取，并受 $bM_0>2(1-z_0)$ 约束。此后各高度的分子为 $\lfloor1000n/1001\rfloor$。每一行在 $\sigma=(2n+\lfloor n/10^6\rfloor+1)/10^{18}$ 处检验。停止不等式 $2z_n/L_n<d_*$ 以及每一项价格贡献都用下文所述的整数算术检验。A 节给出完整的生成与检验规则。共有 45 个带：当允许 Fourier 变换时有 663596 行，仅用引理 3.1 与 3.2 时有 660997 行。它们对 $(S+1)/k$ 的有限上界分别为 $6.8721375884895671$ 与 $6.9169616724866026$。对 $S/k$ 向上取整的前三个界为 $6.519790$、$6.567972$ 与 $6.632187$。

有些有限带达到的导子超过最后一个被单独检验的次数区间。下面的连续检验（在无限尾部也使用）补足其余部分。在 $F_0\le U\le M$ 上取 $j=\lceil hU\rceil$，$h>1$，并写 $b_1=h+1/F_0$。则 $j(j-1)\le hb_1M^2$。引理 3.1 中的三个条目分别至少为
$$(h+2/F_0)^{-1}-b_1M\theta,\qquad 1-1/h-\theta,\qquad (h-1)F_0-b_1M\theta.$$
只要它们的最小值超过 $\sigma hb_1M^2$ 且 $j\le k$ 就足够了。对有限带的界取 $F_0=120$，并检验斜率 $h=i/100$，其中 $i=103,106,\ldots,175$【译注：原文此处按正常字号排印为 103, 106, …, 175；3、6、75 疑为 10 的上标（即 $i=10^3,10^6,\ldots,10^{75}$），但 PDF 中并非上标，故照录，不作改动。】，只在有理比较之后接受候选。在这个范围内 $(h-1)F_0\ge3.6$，故第三个条目至少等于第一个。小导子部分在同一次检验中按实际的根式界 $\theta$ 要求。

对 $k\ge K=180000^2$，从 $z_0=107/1000$ 开始。置 $F_0=300$、$H=\sqrt{k}/8$、$\tau=1/14$。在有限网格上以及在每次延拓的 $1\le U\le F_0$ 上，使用公共根式界 $1/(8\sqrt{K})$。直到导子 $F_0$，生成所有由至多十四次 A、B 操作得到的对。对任何固定的字，模型指数的分子与分母都是 $k$ 的整线性函数，行列式为 $\pm1$。它们的系数大小（包括其差）至多为 $2^{15}$，因此对 $k\ge K$ 不会出现任何被禁止的值。使用 $1+D\le2$。从 $z_0$ 出发，以 $1000/1001$ 的比例降低高度，并在 $10^{32}$ 的尺度上向下取整。对每个高度，从配对直线与次数约化中取一个经过验证的连通区间，其导子尺度为 $10^6$。Gram 阈值中严格的因子 $2.00001$ 为指数误差留出余地。

把最后一行以不变的 $L=bF_0$ 接到 $z=\tau/F_0^2$ 上，然后对 $F_0\le M\le H$ 使用 $z=\tau/M^2$、$L=bM$。上面的检验在 $h=3/2$ 处适用，因为当 $\theta=M/k$ 时 $M\theta=M^2/k\le1/64$。在 $\sigma=2.00001z$ 处，其右端 $\sigma hb_1M^2$ 小于 $0.323$，而左边的三个条目处处超过 $0.333$。在小导子处，最后一行用较大的公共根式界提供节省。对 (32) 的连续部分，可以在 $M=(2\tau/(bt))^{1/3}$ 处最大化 $\min(\tau/M^2,bMt/2)$，直到封顶。对每个固定的 $k$，只需 (31) 中遇到的有限多个选择。在 $H$ 处截断之前，从 0 到 $2\tau/(bF_0^3)$ 的积分是 $6/(bF_0)$，它与 (33) 中最后的 $-2/(bF_0)$ 合并。取 $a=2\lceil8\sqrt{k}\rceil$ 与 $d_*=16/(k\sqrt{k}(\log k+8.1))$。截断至多增加
$$\frac{16}{b\sqrt{k}}\log\left(\frac{64\tau}{b}(\log k+8.1)\right),$$
因为当 $d_H=2\tau/(bH^3)$ 时 $d_H/d_*=(64\tau/b)(\log k+8.1)$。这一修正以及 $16/\sqrt{k}+7/k$ 对 $k\ge K$ 都递减。这证明了整个无限区间的覆盖。

所有比较都使用整数。在计算价格时，对 $1\le x<5/4$，可以用 $u-u^2/2+u^3/3$（$u=x-1$）从上方控制 $\log x$。否则先去掉 2 的幂，并用
$$2\sum_{j=0}^{15}\frac{y^{2j+1}}{2j+1}+\frac{2y^{33}}{33(1-y^2)},\qquad y=\frac{x-1}{x+1},$$
作为上界；对每个被去掉的幂也在 $x=2$ 处使用后一个级数。每个价格增量都在 $10^{16}$ 尺度上向上取整。Fourier 延拓中的 11776 个高度使用一张含 987 个非零斜率对的表。在 $\theta=1/1440000$ 处，计入截断与舍入后，$(S+1)/k$ 的所得上界为 $6.8726266163217382$。在 $\theta=0$ 处，极限价格至多为 $6.8720586737985560$。为过渡到正根式，对有限多个前缀行各取严格介于 $2z_i$ 与 $2.00001z_i$ 之间的 $\sigma_i$。每个活跃不等式上的严格松弛与连续性，对充分小的 $\theta>0$ 给出同样的区间覆盖。确实，每个先前已覆盖的点仍落在其覆盖胞中，因为在该闭区间上有一致的余量。对增长的连续部分如上取 $\theta=M/k$。封顶与舍入修正趋于零。这些界证明了所述的两个有理上界。去掉所有 Fourier 直线并把延拓从 $z_0=0.09996$ 开始，则在有限与无限范围合起来上给出 $S/k\le6.9174134771786132$。$\square$


#### 5.1 对导子节省的积分（Integrating the conductor savings）

设 $s(U)$ 是 $U\ge1$ 上的正、连续且不增的剖面，由 §3.2 与 §3.3 的估计构成。在 $M=U$ 的一步中，缩短可以逼近 $L=U$ 与 $2z=s(U)$。对每个固定的紧区间，先在这两个替换中选取严格余量。根式代价 $O(M/k)$ 与指数损失于是对大的 $k$ 落在余量之内。用 $d$ 表示除以 $k$ 后的超出量，则每单位正规化阶的减少量逼近 $\min(Ud,s(U))/2$。在 $d=s(U)/U$ 处两项相等，而 $s$ 的单调性证明这个 $U$ 的选择使最小值最大。

令 $u_0+s(u_0)=2$，$t_0=s(u_0)$，$d_0=t_0/u_0$。对下面的剖面，$u_0$ 是唯一的，因为 $s$ 的斜率至少为 $-1/2$。以偶数阶 $r_0$ 开始迭代，其中 $r_0/k=1-d_0-\log d_0+O(1/k)$，使用 §5 开头的光滑种子。在 $[u_0,R]$ 上变量 $s(U)/U$ 严格递减。使用一个有限的模网格，取 $L$ 与 $2z$ 严格低于剖面值，并把递减的超出量与逆减少量的积分作比较。每个结束于停止水平之上的步都使该积分减少至少 $2/k$。有限网格可以在这一紧正区间上任意逼近该积分。由 $d(s(U)/U)=s'(U)\,dU/U-s(U)\,dU/U^2$，其极限值为
$$\int_{s(R)/R}^{d_0}\frac{2\,dd}{s(U(d))}=\frac{2}{u_0}-\frac{2}{R}+2\int_{u_0}^R\frac{-s'(U)}{Us(U)}\,dU.$$
种子与 $2/u_0$ 合并给出 $2+\log(u_0/t_0)$。

对延拓部分，取 $R$ 为有限计算部分之外至少 300 的一个固定整数，于是 $s(R)=1/[R(R+1)]$。使用引理 3.1 的增长导子次数约化检验，取 $z=1/(14M^2)$、$L=0.99999M$ 且 $R\le M\le H=\sqrt{k}/8$。确实，在 $R\le U\le M$ 时 $j=\lceil3U/2\rceil$ 在三项次数约化不等式中是容许的，因为 $M^2/k\le1/64$。例如除以 $j(j-1)$ 之前的三个括号至少为
$$(3/2+2/R)^{-1}-(3/2+1/R)/64,\qquad 1/3-H/k,\qquad R/2-(3/2+1/R)/64.$$
对大的 $k$，每个都超过 $2(3/2)(3/2+1/R)/14$。在 $U\le R$ 处，有限剖面估计仍以根式界 $H/k$ 适用，而它趋于零。桥接代价在正规化阶中为 $O(1/R)$，而增长范围中的速度从下方被一个常数倍的 $d^{2/3}$ 界住。因此它从桥接到封顶的积分代价为 $O(1/R)$。随后在 $H$ 处的固定模步以及最终吸收，在正规化阶中花费 $o(1)$。取 $a=2\lceil8\sqrt{k}\rceil$，并停止在 $d_*=8/[k^{3/2}(\log k+8.02113)]$ 之下。则 $kd_*<a\rho$，其中 $\rho^{-1}=k(\log k+8.02113)$。封顶在正规化阶中花费 $O((\log\log k)/\sqrt{k})$。阶为 $S=r+a$ 的偶矩由 §6 的论证吸收。先让 $k$ 趋于无穷，再让 $R$ 趋于无穷。于是极限正规化精确矩阶的上界（如果愿意，可包含一个额外的根）为
$$C(s)=2+\log(u_0/t_0)+2\int_{u_0}^{\infty}\frac{-s'(U)}{Us(U)}\,dU. \tag{35}$$
种子阶高于缩短所需的最小值，而此计算中的最终阶在 $k$ 大时高于 $4k+4$。

**有限剖面及其尾部.** 基础剖面是 Wooley 的双系数剖面 [43, (A.5)]，直到 Taylor 次数 16，包括其次数为 16、在 17 处降到零的下降直线。它由 (12)、补全与前三个 A 变换得到。并上 $D\le16$ 的 (15) 与 $3\le D\le16$ 的 (29)。对于 (29) 的这次初始使用，把它的下降直线从 $U=D$ 开始，并在 $U_+$ 处与 Wooley 直线相接。在该区间上弦位于 (29) 之下。对包络取运行最小值，保证在每个更小的导子处都有所述的节省。作三轮操作：把当前剖面在 A、B 下闭合到深度十六，以这个闭包作为 $3\le D\le15$ 时 (26) 中 $P_D[s]$ 的输入，并把输出并到该轮之前的剖面中。然后闭合到深度二十八。并上 Wooley 直到 $D=32768$ 的估计。再把最后这个包络作为 $D<32768$ 时 $P_D[s]$ 的输入使用一次，并上这些输出、直到 32768 的 (15)，以及 $3\le D\le512$ 的 (29) 的完整形式。再取一次运行最小值。所有作为输入使用的曲线都满足 (16) 且 $s(2)<1/2$。没有对 (26) 的循环使用。

(29) 的参数见电子数据【译注：原文所称 electronic data（电子数据）并未包含在本 PDF 中。】。例如前两个 $(\beta,\eta)$ 是 $(577/100000,1733/100000)$ 与 $(9/1000,3603/100000)$。全部 510 对都以正的有理余量满足 (28)，也满足 (29) 之后的左拼接条件。被检验不等式中最小余量为 $1/100000$。在最终拼接处 $U=32768$，纵坐标为 $1/(32768\cdot32769)$。在随后的每个区间 $[D,D+1]$ 上，使用
$$\frac{D+1-U}{D(D+1)},\qquad \frac{2(D+1)-U}{(D+1)^2(D+2)}$$
中较大的那个。这两条直线是下一个 Taylor 次数下的 (12) 与 (15)。它们对 (35) 中积分的贡献（包括因子 2）为
$$\frac{1}{D+1}\log\frac{(D^2+D+2)(D+1)(D+2)}{D^4}. \tag{36}$$
它们在 $U=(D+1)(D^2+D+2)/(D^2+2D+2)$ 处相交。

证书通过求有理仿射片段的交集来取最大值。在 $[x,y]$ 上的一条下降直线 $s(U)=aU+b$ 的贡献为
$$\frac{-2a}{b}\log\frac{s(x)y}{s(y)x}.$$
它在计算对数之前先提取 2 的幂。对 $1\le z\le2$，置 $w=(z-1)/(z+1)$。$\log z$ 的正项级数为 $2\sum_{j\ge0}w^{2j+1}/(2j+1)$，而首项被略去后除以 $1-w^2$ 给出余项的上界。每个加权项都在 $10^{-28}$ 尺度上向外取整。(36) 的各项求和到 $D=49999$。对从 $N=50000$ 开始的被略去的和，与 Wooley 的
$$L_D=\frac{2}{D+1}\log\left(1+\frac{2(D+1)}{D^2}\right)$$
作比较。$\log(1+2x+2x^2)$ 的导数给出 $0\le4/[D(D+1)]-L_D\le8/[3D^3(D+1)]$。$L_D$ 与 (36) 之差为
$$\frac{1}{D+1}\log\left(1+\frac{D^2}{(D^2+D+2)(D+1)(D+2)}\right).$$
对 $D\ge16$，它介于 $D^{-3}-9D^{-4}$ 与 $D^{-3}$ 之间：用 $1/D$ 分解分母，并使用 $x-x^2/2\le\log(1+x)\le x$。望远镜求和与积分比较给出尾部界
$$\frac{4}{N}-\frac{8}{9(N-1)^3}-\frac{1}{2(N-1)^2}\le\sum_{D\ge N}(36)\text{ 中的项}\le\frac{4}{N}-\frac{1}{2N^2}+\frac{3}{(N-1)^3}.$$
所得种子为 $u_0=141/79$、$t_0=17/79$。在 161498 个精确有限胞中，有 110585 个的下降贡献高于种子。$C(s)$ 的所得包围区间为
$$[6.2195722132177257706364086906,\ 6.2195722132177648838542803201]. \tag{37}$$
这就用双系数剖面给出了系数 $6.219572214$。[35] 的对齐剖面与 §5.2 中的精确 Fourier 直线给出 $G(k)$ 的更小极限界 $C_{\mathrm{new}}$。

**引理 5.2（Lemma 5.2）.** 对所有充分大的 $k$，引理 5.1 中的阶 $r,a$ 可以选得使 $E_r<a\rho$、$r\ge4k+4$，并且
$$S+1\le C_\infty k-\sqrt{k}.$$

*证明.* 由 (37) 选取紧截断与严格余量，使极限阶比 $C_\infty$ 低一个固定正量。取 $k$ 充分大，以满足有限多个局部非退化条件以及封顶与舍入容差。固定价格间隙吸收 $\sqrt{k}+1$。计算出的种子高于 $k+2$。下界要求 $r\ge4k+4$ 是无害的，因为证书允许的阶对大的 $k$ 大于 $6k$，而可以用平凡的 supremum 把 $r$ 增大到 $4k+4$。$\square$

#### 5.2 极限剖面中的精确支撑线（The exact supporting line in the limiting profile）

借助 [35] 的解析估计，极限经典系数满足
$$\limsup_{k\to\infty}G(k)/k\le6.216216301169.$$
旧的证书价格介于 $6.2162163018144242$ 与 $6.2162163019127078$ 之间，因此这个改变是对底层剖面的严格改进。

在 Davidson 的精细价格计算中，四次环形 Fourier 胞之后接一次 A 过程，具有精确等式
$$H(V)\ge g-f(V-2),\qquad g=16/93,\qquad f=61/372,\qquad 248/125\le V\le124/59.$$
确实，固定四次 Taylor 直线是 $3V/250$。它的环形 B 变换的斜率与截距为 $(-61/125,1)$，而其 A 变换为 $1/2-61V/372$。所引的端点属于预印本的 $\texttt{core\_cells(2, True, critical\_degree=4)}$ 所返回的、包含 2 的那个单胞。先前的尾部使用 $g_0=43/250$、$f_0=7/40$。保留证书的其余部分。置 $x=U-D$、$a=2(D+x)/(D+1)-1$，以及
$$B_D(x;g,f)=\frac{(g+f)a-f-x}{D+g+2f}.$$
对 $D\ge385$，在如前的同一区间 $-1\le x$ 上并上混合节省 $(1+B_D)/(D(D+1))$，同时 $B_D\ge0$。原尾部的一切参数检验继续成立。确实 $g<863/5000$ 且 $f>3/20$，故单乘子支撑线仍支配混合线。当 $B_D\ge0$ 时，$x\le g$ 且 $B_D\le(1+g)/384$。还有 $a\ge381/385$。因此
$$2\le1+\frac{1+B_D}{a-B_D}\le\frac{41}{20},\qquad a-B_D>2g,\qquad 1-g>4/5,\qquad 2g<1-6/385.$$
例如，$x+DB_D=(g+f)a-f-(g+2f)B_D$ 由这些同样的界介于零与 $g$ 之间。这些不等式以与原证明相同的严格余量验证了混合、零频率与长度约束。在 $D-1$ 处进入新次数时，附加的直线低于前一阶段的高原，因为 $(1+g)/D<2/(D-1)$；在第一次拼接 $U=384$ 处，旧证书纵坐标也超过这条直线。在其另一端，它重新接上旧的单乘子封顶，或被带新参数的单乘子直线覆盖。更明确地说，在 $B_D$ 的零点处，关系 $x=(g+f)a-f$ 与更强的单乘子支撑蕴含单乘子直线仍在其高原上。因此与旧剖面取最大值得到连续、不增的改进。种子穿越与增长导子桥接仍然可用。

这里给出正规化价格中节省的一个显式下界。对 $D\ge386$，旧剖面在 $I_D=[D-41/50,D+17/100]$ 上恰好就是它的旧混合线。为检验左端点，在前一阶段其下降的单乘子直线在 $U=(D-1)+9/50$ 处已低于下一阶段的混合线。为检验右端点，使用 $B_D(17/100;g_0,f_0)>0$。每一条都是有理函数之间的不等式；清分母后得到 $D-386$ 的多项式，其系数非负且常数项为正。在 $I_D$ 上，$B_D(x;g,f)\ge B_D(x;g_0,f_0)$，这可由两端点处检验。二者都是 $x$ 的仿射递减函数。对原价格表达式作分部积分可知，这些区间上的增益可从下方由积分 $2\log(s_{\mathrm{new}}/s_{\mathrm{old}})/U^2$ 界住。在给定区间上使用 $\log((1+b)/(1+c))\ge(b-c)/(1+b)$，把最大的 $b$ 值放在分母中、最大的 $U$ 放在 $U^2$ 中，并用中点法则对仿射分子积分，这在此处是精确的。所得第 $D$ 个增量的下界为
$$R_D=\frac{99000(40D^2+37286D+5499)}{(100D+17)^2(500D+261)(9300D^2+23176D+2501)}.$$
直接作整数加法、把每个被加项向下取整，给出
$$10^{-27}\sum_{D=386}^{200000}\lfloor10^{27}R_D\rfloor=0.000000000743887279515002276.$$
从原证书上端点减去它，得到 $6.2162163011688204378108368917$。这个计算只计入这些尾部区间。它还把旧的有限前缀在 $U=384.5$ 处抬高，那里仅高度的改变就使纵坐标增加超过 $7.43\times10^{-13}$。

#### 5.3 由双系数估计得到的有效阶（Effective orders from the two-coefficient estimate）

有限的双系数估计 (11) 允许在很宽的次数范围内有效地选择矩。它不需要对 (29) 的任何定量根式估计。我们给出参数与误差容差，因为 (37) 中的极限本身并不能为改进的渐近系数提供任何有效截断。

对 $k\ge k_0$，使用封顶 $H=h\sqrt{k}$ 与拼接 $R$。对 $R\le U\le H$，在 $D=\lceil U\rceil$ 处应用 (11)，取 $\theta=H/k$。那里前三个分子被从下方界为
$$2-\frac{4}{D+1}-(3D-1)H/k.$$
作为 $D$ 的函数，它在 $[R,H+1]$ 上是凹的。两个端点的下界为 $2-4/(R+1)-(3R-1)H/k$ 与 $2-4/(H+2)-3h^2-2H/k$。第四个分子至少为 $1-h^2-H/k$。在 $h$ 固定时，每个端点界随 $k$ 增大。在下面所有参数选择中，它们与 1 的最小值都严格大于 $c(R+1)(R+2)/R^2$。由于 $D(D+1)\le U^2(R+1)(R+2)/R^2$，这在整个增长导子范围内给出节省 $c/U^2$，且有余量。有限检验还保证在高度 $c/R^2$ 与根式指数 $H/k$ 下覆盖 $1\le U\le R$。

**$k\ge10^{12}$ 的显式界.** 取 $R=300$，$h=1/8$，$c=97/100$，$\lambda=999999/1000000$。直到 $R$ 为止，取次数约化、迭代差分与双系数估计，以及来自引理 3.1、3.2 与命题 3.3 的深度二十五的算术指数对，所构成的包络。这些字在局部二项式幂上的矩阵元素至多为 $2^{25}$，因此对这些字的分子、分母与差检验对 $k\ge10^{12}$ 非退化。有限相对根式损失在支撑片段上小于 $903\theta$。在深度二十五处，$R$ 处的种子与纵坐标分别为 $7393/4141$ 与 $1/90300$。我们取 $L=\lambda U$，并保留每个节省的分数 $\lambda$。前缀使用 $\theta=R/k$，而对尾部步内部的低导子，检验为 $(1-903H/k)/90300>c/R^2$。两者在 $k=10^{12}$ 处成立，并在其后改进。对次数约化与差分直线，每单位 $\theta$ 的绝对根式损失分别被 $j/\min(2^{j-1},j(j-1))$ 与 $l/2^{l+1}$ 界住。对双系数直线，由 (11)，界为 $(3D-1)/(D(D+1))$。对算术对，界为 2，包括原来的圆盘划分。这些就是用来得到 903 的片段检验。

带尾部 $c/U^2$ 且无封顶的连续统，其价格至多为 $6.257246548339470084175047$，其中包括 $R$ 处的桥接。为计算它，对运行最小值的有限仿射片段使用 (35)，并加上
$$\frac{2}{R}\log\left(s(R)R^2/c\right)+\frac{4}{R}.$$
这解释了降到 $c/R^2$ 的部分以及随后无界的尾部。把块指数与节省都按 $\lambda$ 缩放，可把理想价格界为同一个数除以 $\lambda$。在 $H$ 处正规化超出量为 $d_H=c/H^3$。停止在 $d_*=\lceil16\sqrt{k}\rceil/(2k^3)$。则 $d_H/d_*\le62.08k$。使用 §6 的普通补偿，取 $a=2\lceil8\sqrt{k}\rceil$，因为在这个范围内 $\rho>1/[k(k-1)]$，并把理想尾部保留在上界中，于是包括一个额外根的归一化阶小于
$$\frac{6.257246548339470084175047}{\lambda}+\frac{16}{\lambda\sqrt{k}}\log(62.08k)+\frac{16}{k\sqrt{k}}+\frac{16}{k}.$$
最后一项覆盖偶种子、最后一步、最终阶的舍入以及离散化容差。该表达式对 $k\ge10^{12}$ 递减。在该端点处的向外有理对数界给出 $6.257776957237$ 作为上界。因此在这个范围内偶阶可以选得使 $S+1<6.258k$。参数与算术检验记录在附录 A 中。特别地，由 §6 中的吸收与表示论证，对 $k\ge10^{12}$ 有 $G(k)<6.258k$。

### 6 表示与例外集（Representation and exceptional sets）

取 $k\ge 21$，并从引理 5.1 与 5.2，或从 §5.3 的有效阶构造中取 $a,r,S$。固定一个小于间隙 $a\rho-E_r$ 的正误差。记 $f=f_{P^\eta}(\alpha;P)$ 为一个包含 $F$ 中全部根的光滑和。参数 $\eta$ 先取得足够小，使下面两个结果成立，然后再把标记指数取得更小。Brüdern 与 Wooley [6, 定理 1.1] 给出 $\sup_{\mathbb{T}\setminus\mathfrak{M}(P)}|f|\ll P^{1-\rho}$。他们的优弧定理 [4, 定理 1.3] 给出：对某个 $\nu>0$ 与 $1\le Q\le P$，
$$\int_{\mathfrak{M}(P)\setminus\mathfrak{M}(Q)}|f|^S\,d\alpha\ll P^{S-k}Q^{-\nu}. \tag{38}$$
事实上，因为 $t_0>6$ 且 $S>2t_0+4$，在该定理中可取 $t_0=\lfloor k/2\rfloor$ 与 $\omega=\omega'=1$。加上 $\mathfrak{M}(1)$ 就把整个宽优弧积分界定为 $O(P^{S-k})$。

令 $I=\int_{\mathbb{T}}|F|^S\,d\alpha$。正交性以及系数逐项的包含关系 $0\le \mathbf{1}_{\operatorname{supp}(F)}\le \mathbf{1}_{A(P,P^\eta)}$ 给出
$$I\le\int_{\mathbb{T}}|f|^a|F|^r\,d\alpha. \tag{39}$$
确实，把 $I$ 中 $S/2$ 个正因子与 $S/2$ 个负因子展开，并在每侧把 $a/2$ 个因子替换为 $f$。混合计数只会增加。标记的重数不产生因子。在劣弧上，右端为 $O(P^{S-k-\epsilon_0})$，其中 $\epsilon_0>0$。在优弧上，Hölder 不等式把它界定为 $O(P^{(S-k)a/S}I^{1-a/S})$。于是我们得出
$$I\ll_k P^{S-k},\qquad \int_{\mathbb{T}\setminus\mathfrak{M}(Q)}|f|^a|F|^r\,d\alpha\ll P^{S-k}(P^{-\epsilon_0}+Q^{-\nu a/S}). \tag{40}$$
第二个不等式由 (38) 与第一个不等式推出。这里，标记区间是在分配了正间隙 $a\rho-E_r$ 之后固定下来的。随着 $P$ 增大，精确估计适用于同一个支撑集。

对固定的 $Q_0$，当 $P\to\infty$ 时，在 $K(Q_0)$ 上有
$$f(a'/q+\beta)=\rho_D(1/\eta)q^{-1}S_k(q,a')V(\beta)+o(P),$$
其中 $\rho_D$ 是 Dickman 函数。这是 [3, §6, (6.15) 之前] 的固定分母展开。该常数是正的。$F$ 带有系数 $c_P$ 的同一展开由引理 2.1 得到。因此，$f^aF^r$ 在这个核心上的 Fourier 系数的主项由下式的截断给出
$$S_u(n)=\sum_{q\ge1}\sum_{\substack{b\bmod q\\ (b,q)=1}}(S_k(q,b)/q)^u e(-bn/q), \tag{41}$$
$$J_u(y)=\int_{\mathbb{R}}v(t)^u e(-yt)\,dt=\frac{\Gamma(1+1/k)^u}{\Gamma(u/k)}y^{u/k-1}\qquad(0<y\le1). \tag{42}$$
在 (41) 中，内层和遍历既约剩余类。实的恒等式由 $k^{-1}x^{1/k-1}\mathbf{1}_{(0,1)}(x)$ 的卷积得出。标准的完全和界 $|S_k(q,b)|/q\ll_{k,\epsilon}q^{-1/k+\epsilon}$（见 [29, 第 4 章]）在 $u>2k$ 时给出一致绝对收敛。对于在每个 $p$ 处都有 $\mathbb{Z}_p$ 中本原解的整数，Euler 乘积 $S_u(n)$ 在 $n$ 上一致有正下界。确实，大素数因子一致地接近 1，且误差可和，因为对素数幂的绝对和一致收敛。在剩余有限多个素数处，一个单位变量的导数的赋值为 $v_p(k)$。由 Hensel 引理，模 $p^{2v_p(k)+1}$ 的、具有这种解的同余类以有正下界的密度提升。这也通过特征正交性确定了 Euler 因子。经典的局部 Waring 定理在 $u\ge4k$（$k\ge3$）时处处给出本原解，而当 $k$ 不是 2 的幂时 $u\ge2k$ 已经足够 [31, §8]。取 $u=S$，$P^k/2\le n\le P^k$。实密度在 $[1/2,1]$ 上有正下界，且 (2) 给出 $c_P\gg1$。选取 $Q_0$ 使得两个绝对尾项与剪枝误差都小于由此得到的、一致的主项下界，然后令 $P$ 增大。该 Fourier 系数是正的。这证明了定理 1.1 的大次数部分。

对于密度断言，令 $t=S/2$，并使用 $f^{a/2}F^{r/2}$ 的 Fourier 系数。由 Bessel 不等式与 (40)，其在 $K(P^\delta)$ 之外的 Fourier 系数的平方和为 $O(P^{2t-k-\epsilon_1})$，其中 $\epsilon_1>0$。在这个增长的核心内部，对所指二进区间中的每个本原局部可解 $n$，积分 $\gg P^{t-k}$。以下是把幂节省保留在例外集中所需的细节。在固定的矩形核心上，两个和都有上面的展开。在该核心与 $K(P^\delta)$ 之间，用平凡估计界定 $f$。对 $F$ 使用引理 2.1，并全程保留其实际系数 $c_P$。选取 $\delta<\xi/10$，同时使其处于该引理的范围内。涉及其误差的项贡献 $O(P^{t-k-\epsilon_2})$，因为总弧长为 $O(P^{-k+3\delta})$，且一个因子中的相对误差为 $O(P^{-\xi/2+2\delta})$。其主逼近的绝对尾项由
$$\sum_{q\ge1}q^{1-r/(2k)+\epsilon}\int_{\mathbb{R}}(1+|b|)^{-r/(2k)}\,db$$
的尾项界定，后者收敛，因为 $r/2\ge2k+2$。首先取固定核心相对于正局部下界足够大。在 Bessel 不等式中，每个例外花费 $\gg P^{2t-2k}$，从而在二进区间上给出 $O(P^{k-\epsilon_1})$ 个例外。通过添加标记因子来增大 $t$ 会保持该结果，因为它们在劣弧上的额外幂各自被 $P$ 界定，而实因子与局部因子在新的阶处取值。对二进区间求和便给出所断言的幂节省。

对于 $k=2^j\ge8$，奇 $k$ 次幂填满 $1+4k\mathbb{Z}_2$。例如，这可通过对 $1+4\mathbb{Z}_2$ 应用 2 进对数，并利用 $\mathbb{Z}_2^\times=\{\pm1\}(1+4\mathbb{Z}_2)$ 得出。偶 $k$ 次幂是 $2^k$ 的倍数。因此当 $t<4k$ 时，本原二进解恰好存在于剩余类 $1,\dots,t\bmod 4k$ 上；当 $t\ge4k$ 时所有剩余类都出现。在奇素数 $p$ 处，可以固定一个单位变量为 1。对其余的幂（其剩余类连同零在内共有 $1+(p-1)/(k,p-1)$ 个）应用 Cauchy–Davenport，只要 $t-1\ge k$ 就给出所有剩余类。随后 Hensel 引理适用。若每个根都是偶数，可把 $n$ 除以 $2^k$ 并重新开始。于是，所表示的整数在幂节省的例外之外，由互不相交的集合 $2^{kj}m$ 组成，其中 $m\bmod 4k\in\{1,\dots,t\}$（此处 $j$ 为反复剥离 $2^k$ 的次数）。对其几何密度与误差求和便证明了 (1)。同余类 $4k\bmod 8k$ 使每个更小的 $t$ 都无法取得密度 1。其成员至少需要 $4k$ 个奇求和项，因为 $8k\mid 2^k$。在四次时，熟知的值是 $G_1(4)=15$ [31]。

### 7 中间次幂（Intermediate powers）

对于四次幂，通往 Davenport 的 $G(4)=16$ [11] 有两条路线。第一条：令 $f_0(\alpha)=\sum_{x\le P}e(\alpha x^4)$，令 $g_\lambda$ 为在 $P^\lambda<x<2P^\lambda$ 上的相应和，并令
$$g=g_1g_{48/55}g_{36/55}g_{27/55},\qquad A=166/55.$$
Davenport 与 Erdős [9, 定理 1 与 §4] 给出 $\int_{\mathbb{T}}|g|^2\ll P^{A+\epsilon}$。他们的比值是 $3/4$，而他们的条件 $4\lambda-3\le\lambda(3/4)^2$ 在 $\lambda=48/55$ 时取等号。在通常的宽劣弧上，四次 Weyl 不等式给出 $|f_0|\ll P^{7/8+\epsilon}$，这由带 $P<q\ll P^3$ 的 Dirichlet 逼近得到。由此对 $f_0^8g^2$ 的系数的贡献为 $O(P^{7+A+\epsilon})=O(P^{551/55+\epsilon})$。预期的阶为 $P^{8+2A-4}=P^{552/55}$。在矩形 $K(Q)$ 之外的宽优弧上，其中 $Q=\log\log P$，使用 $|g|\ll P^A$ 以及该环带上的通常第八矩剪枝 $\int|f_0|^8\ll P^4Q^{-\delta_8}$ [41, (4.1)]。

在矩形上，周期求和把每个因子替换为 $q^{-1}S_4(q,a)$ 乘以其在所指区间上的积分，误差为 $O(q(1+P^4|\beta|))$。由于每个区间的长度至少为 $P^{27/55}$，积分后的合成误差为 $o(P^{8+2A-4})$。所得的奇异级数是 16 阶的 (41)。当 $t=P^4\beta$ 固定时，六个较短的连续因子各自除以其长度后趋于 1。八个普通因子对归一化乘积给出可积控制函数 $O((1+|t|)^{-2})$。取 $P=(n/8)^{1/4}$。在目标为 8 的极限实切片上，两个满尺寸的块变量都可以取 $6/5$，而八个普通变量取相等的正四次幂 $(8-2(6/5)^4)/8<1$。这是一个梯度非零的内点，因此极限实密度为正。

第二个证明在 $k=4$ 处使用翻译后的中值估计 [41, 引理 3.1]，并配合精确的 Vinogradov 中值 $J_{10,4}(P)\ll P^{10+\epsilon}$ [1, 42]。它给出 $\int_{\mathfrak{m}}|f_0|^{20}\ll P^{15+\epsilon}$。Hua 在整个圆周上的第八矩为 $\ll P^{5+\epsilon}$。因此以份额 $2/3,1/3$ 使用 Hölder 给出 $\int_{\mathfrak{m}}|f_0|^{16}\ll P^{35/3+\epsilon}=o(P^{12})$。取非负的 $w_0\in C_c^\infty((a_0,b_0))$，在 $1/2$ 处为正，且 $0<a_0<1/2<b_0<1$，并用 $w_0(x/P)$ 给每个根加权。对每个长度 $X\in[a_0P,b_0P]$ 的前缀，其截断为 $\log\log X$ 的矩形核心在 $P$ 大时位于公共核心 $K((\log\log P)^2)$ 之内。前面的劣弧界与在剩余宽环带上的通常第十六矩剪枝给出该公共核心之外一致的 $o(P^{12})$。部分求和与 Minkowski 积分不等式把该估计转移到加权第十六矩上。

在公共核心上令 $t=P^4\beta$。对模 $q$ 的剩余类作 Poisson 求和，把加权和写为
$$\frac{P}{q}\sum_{h\in\mathbb{Z}}\int_{\mathbb{R}}S_4(q,a;h)w_0(u)e(tu^4-hPu/q)\,du,\qquad S_4(q,a;h)=\sum_{r\bmod q}e((ar^4+hr)/q).$$
对 $h\ne0$，反复分部积分在求和后给出 $P$ 的任意幂次衰减，因为 $q$ 与 $|t|$ 都是多对数级的。零项给出同一个四次奇异级数。取 $P=n^{1/4}$，则十六个坐标都等于 $1/2$ 的点位于目标为 1 的实切片上，并给出正密度。

对两种证明，算术因子都一致为正。在 $2$ 处，选取 $\{1,\dots,16\}$ 中与 $n\bmod16$ 同余的奇坐标个数。奇的四次幂模 32 可以是 1 或 17，因此一个奇坐标就使和模 32 正确。它的导数的赋值为 2，Hensel 提升适用。在奇素数 $p$ 处，固定一个坐标为 1。对剩余十五个含零在内的四次幂集合应用 Cauchy–Davenport 覆盖 $\mathbb{F}_p$。这给出一个非奇异解。一致下界随后如 (41) 那样得到。反过来，若 $31\cdot16^j$（$j\ge1$）可由至多十五个四次幂表示，则模 16 约化表明所有根都必须是偶数。反复除以 16 就会表示出 $31$，而 $31$ 需要十五个奇根，且按大小每个都是 1。这证明了 $G(4)=16$。

为作比较，一个简短的论证可重新得到 Wooley 关于七次幂的界 31 [41]。取六个普通根与二十五个光滑根。Hölder 不等式使用份额 $3/28$ 与 $25/28$，分别来自 56 阶的普通劣弧矩与 28 阶的光滑矩。所得的劣弧指数为 $24-60703/11200000+\epsilon$，当 $\epsilon$ 足够小时严格低于主项指数。在宽的优弧环带上使用 34 阶的精确光滑矩 [41, 表 2 与 (4.2)]。其余补的普通阶为 $6\cdot34/(34-25)=68/3>9$，因此普通剪枝适用。在固定核心上，普通展开与光滑展开的系数为正，而 31 阶处的实因子与局部因子如 §6 中那样一致为正。

早先的方案 [13] 对八次幂使用八个普通根与三十个光滑根，对九次幂使用十一个普通根与三十五个光滑根。仅用已发表的光滑超出量 [30, §§10–11]，这些配置中插值所得的劣弧界分别超出相应的主指数 $238909/22500000$ 与 $771901/150000000$。对这些配置还需要进一步的抽样估计。下面的证明使用七个普通根，并分别使用三十一个或三十七个标记根。

我们给出 $8\le k\le20$ 时每一项数值推导的输入以及两个最终不等式。令 $f_0(\alpha)=\sum_{x\le P}e(\alpha x^k)$ 与 $w=k(k+1)$。在通常的劣弧上有
$$\int_{\mathfrak{m}}|f_0|^w\,d\alpha\ll P^{w-k-1+\epsilon}. \tag{43}$$
对 $k\le16$ 使用 [41, 引理 3.1]。在所有次数下，该估计都通过把中值定理按 $w/2$ 代入 [39, 定理 2.1（附勘误）] 得到。具体地说，劣弧界把 $J_{w/2,k}(P)$ 乘以 $P^{k(k-1)/2-1+\epsilon}$。主猜想给出 $J_{w/2,k}(P)\ll P^{w/2+\epsilon}$。可以像 [28, 41] 那样取 $q\le P$ 且 $|q\alpha-b|\le P^{1-k}/(2k)$ 的宽普通弧。它们的补集位于 (43) 所需的劣弧中。对于剪枝，我们使用
$$\int_{\mathfrak{M}_{\mathrm{ord}}(P)\setminus K(Q)}|f_0|^v\,d\alpha\ll P^{v-k}Q^{-\delta_v},\qquad 2\le Q\le P,$$
对下文出现的指数 $v>k+2$，依据 [28, 引理 5.1] 与 [41, (4.1)]。一个矩形核心包含较小的剪枝弧。插值给出实阶。

对于初始偶矩，Hua 的第四矩界给出 $E_4=k-2$。在阶 $2v=6,8,\dots$ 处，[30, §§10–22] 的次数表中的条目 $\lambda_v$ 给出 $E_{2v}=\lambda_v+k-2v$，因为表的指标只计一侧的项。阶为 $C$ 的偶光滑限制矩在表 2 所列的阶处具有无对数界 $O(P^{C-k})$。对 $k\le16$，这来自 [41, 表 2 与 (4.2)]。对 $17\le k\le20$，使用相应的偶阶 $u=96,104,112,120$。按 $k$ 递增的顺序，它们已发表的超出量给出严格余量
$$C-u-(w-C)E_u=0.1538736,\quad0.5415554,\quad0.7399674,\quad0.7531616.$$
确实，令 $U_C=\int|f_R|^C\,d\alpha$。系数逐项控制把其中 $C-u$ 个因子替换为 $f_0$。在劣弧上，对 $|f_0|^w$、$|f_R|^u$、$|f_R|^C$ 的积分使用 Hölder 份额 $(C-u)/w$、$(w-C)/w$、$u/w$。由 (43)，结果为 $O(P^{(C-k)(1-u/w)-\epsilon_3}U_C^{u/w})$。在优弧上，普通第 $C$ 矩为 $O(P^{C-k})$，而 Hölder 再次吸收 $U_C$ 的严格小于 1 的幂。于是 $U_C\ll P^{C-k}$，并且由正交性，$F$ 在阶 $C$ 处也有同样的界。

**表 2：普通计数与标记计数以及已证明的劣弧节省。**

| $k$ | $a$ | $b$ | $C$ | $aC/(C-b)$ | $10^6\sigma_k$ 的下界 | 更新次数 |
|---|---|---|---|---|---|---|
| 8 | 7 | 31 | 42 | 294/11 | 25459 | 41 |
| 9 | 7 | 37 | 50 | 350/13 | 8818 | 49 |
| 10 | 7 | 44 | 60 | 105/4 | 13975 | 68 |
| 11 | 7 | 50 | 68 | 238/9 | 3830 | 77 |
| 12 | 7 | 57 | 76 | 28 | 7973 | 95 |
| 13 | 7 | 63 | 84 | 28 | 1211 | 102 |
| 14 | 7 | 70 | 92 | 322/11 | 3872 | 122 |
| 15 | 6 | 77 | 100 | 600/23 | 121 | 1316 |
| 16 | 7 | 83 | 110 | 770/27 | 1189 | 147 |
| 17 | 7 | 90 | 118 | 59/2 | 3044 | 482 |
| 18 | 8 | 96 | 128 | 32 | 3905 | 529 |
| 19 | 7 | 103 | 138 | 138/5 | 730 | 564 |
| 20 | 7 | 110 | 148 | 518/19 | 1470 | 618 |

在所指的两个阶之间对 $r-2$ 处的先前超出量作插值。对每一行取 $L=M-10^{-6}$，用引理 3.2 在 $\sigma=2z+1/(2\cdot10^{10})$ 处覆盖 $[1,M]$，并用所指的较早阶 $h$ 计算 (30)。把结果在 $10^{-12}$ 网格上向上舍入。例如，第一个八次行取 $r=97/4$、$h=24$、$M=196/100$ 与 $z=866666665/10^{10}$。对 $r-2=89/4$ 在 $E_{22}=0.8664781$ 与 $E_{24}=0.6561197$ 之间插值，得到更新 $E_{97/4}=5075624267/8000000000$。4210 个有理更新、它们的插值指标以及种子表在 A 节给出。在最终阶 $r=bw/(w-a)$ 处，检验为
$$\sigma_k=\frac{a}{w}-\left(1-\frac{a}{w}\right)E_r>0.$$
对劣弧上的 $|f_0|^a|F|^b$ 应用 Hölder 给出 $O(P^{a+b-k-\sigma_k+\epsilon})$。在宽的优弧环带上以份额 $b/C$、$1-b/C$ 应用 Hölder，并使用 $aC/(C-b)>k+2$ 处的普通矩。于是，在多项式核心之外，积分具有幂节省。在该核心上，$f_0$ 与 $F$ 都有引理 2.1 的完全和逼近，前者系数为 1。在数值余量最小的 $k=15$ 处，证书给出 $E_r\le19137491201/750000000000$ 与 $10^6\sigma_k>121$。由于 $s=a+b\ge4k$，正的主项证明了这些配置下的所述界。表 1 中 $k=9,10$ 的两个更强的全目标条目来自 [35]。七次幂断言在 §8 中证明。对 $1\le k\le6$，界 $1,4,7,16,17,24$ 补全了定理 1.1 的全次数断言 [31, 41]。对于几乎所有表示，取 $t=\lceil a/2\rceil+\lceil b/2\rceil$。在把核平方之后，额外的因子至多花费它们各自的规模 $P$。Bessel 如上给出幂节省。在多项式核心上，引理 2.1 与普通完全和逼近具有幂节省的积分误差，只要 $\delta<\xi/10$。它们的绝对尾项收敛，因为 $t>2k$。它们的系数、实积分与局部因子在容许的二进区间上有正下界。这就完成了定理 1.2。
### 8 三十个七次幂（Thirty seventh powers）

Wooley 在 [41] 中证明了 $G(7)\le31$。我们使用 Vaughan 与 Wooley [30, §9] 的偶矩，得到完整矩界 $\mu(83/4)\le14.2715994993$。两次缩短随后给出一个涉及 1 个普通变量与 29 个标记变量的劣弧估计。

置 $e(t)=\exp(2\pi it)$ 与 $A(X,R)=\{n\le X:p\mid n\Rightarrow p\le R\}$。对每个满足 $|\chi|\le1$ 的完全积性 $\chi$，置
$$f_\chi(\alpha;X,R)=\sum_{n\in A(X,R)}\chi(n)e(\alpha n^7).$$
一致许可指数是指：对所有这些乘性扭转以及所有 $R\le X^{\eta(\epsilon)}$，都有 $\int_0^1|f_\chi|^s\ll_\epsilon X^{\mu(s)+\epsilon}$。普通光滑和的全圆偶矩通过展开与正性给出这同一族数的相同初始界。Hölder 插值也是一致的。

#### 8.1 带乘性扭转的实第一步（The real first step with multiplicative twists）

我们说明如何使用 [36, 引理 2.2、2.3 与 3.3] 的实第一步。在 $|f_\chi|^2|f_\chi|^{s-2}$ 中组成第一个配对。一个公因子 $d$ 贡献标量 $|\chi(d)|^2$。在大公因数情形中，如 (2.12)–(2.13) 那样作 Möbius 反演，得到尺度为 $P/c$（$c>D$）的两个和。Hölder 不等式与一致的 $s$ 次指数把贡献界定为
$$P^{\mu(s)+\epsilon}\sum_{c>D}c^{-2\mu(s)/s}.$$
当 $\mu(s)>s/2$ 时，选取 $D=P^\delta$ 便给出严格的节省。当 $P/c$ 低于 $P^\xi$ 时，平凡界花费 $P^{O_s(\xi)}$；先取 $\delta$，再取 $\xi$，最后取光滑参数。这也论证了在所有更短尺度上使用许可指数是合理的。第二个根至多为 $M$ 的那部分花费 $P^M\int|f_\chi|^{s-2}$。

在剩余情形中，(2.17)–(2.19) 中的标准光滑分解 $w=uv$ 给出标量 $\chi(u)$ 与公共的缩短序列 $\chi(v)$。对两个变量都有的额外因子 $e$ 作 Möbius 提取，给出标量 $|\chi(e)|^2$。所有这些标量都被 1 界定。在引理 2.2 中的 $u$-互素和，在插入 $\sum_{a\mid(n,u)}\mu(a)$ 之后满足同样的界，因为 $n=an'$ 会提取出 $\chi(a)$。因此 Hölder 给出 (2.23)–(2.26) 的三个因子，且估计是一致的。缩短和的可变上端点是对每个固定的 $d,e,\pi$，单个序列的初始部分和的最大值。引理 3.2 中的极大不等式对 Fourier 系数是一致的。在 $u^7$ 的一个纤维上，对互素和的模平方取平均，得到单位七次幂类上非负平方范数之和。每个类至多有 $O_\epsilon(u^\epsilon)$ 个单位原像。类内的 Cauchy 不等式给出 (3.13)–(3.15) 的对角核与非对角核 $K_\chi$，后者的权为 $\chi(x)\chi(y)$。

这里，即使在混合积分内部，也可以去掉对变动端点的依赖。若 $Q$ 是最大端点，令 $D_Q(\beta)=\min(\lfloor Q\rfloor+1,(2\|\beta\|)^{-1})$，则区间的 Fourier 反演把最大部分和界定为 $\int_0^1D_Q(\beta)|f_{\chi,\beta}(\alpha)|\,d\beta$，其中 $f_{\chi,\beta}=\sum_{n\in A(Q,R')}\chi(n)e(\alpha n^7+\beta n)$，$R'$ 是该步的光滑截断。Jensen 不等式随后配合展开与正交性给出
$$\int_0^1|K_\chi|^2\tilde f_\chi^{\,2w}\ll_w(\log(2Q))^{2w}\int_0^1|K_1(\alpha)|^2|f_1(\alpha;Q,R')|^{2w}\,d\alpha.$$
确实，对每个固定的 $\beta$，展开后的积分中每个被加项的绝对值至多为 1，而其频率方程就是通常的无权方程。这是整个圆周上的正计数，可以对其应用随后的无权差分或优弧/劣弧估计。

下面是下文所用全部行的递推。实第一步差分参数为 $t=1$。记 $u$ 为其矩阶，$J$ 为其深度，$b_1$ 为其初始偶混合阶。置
$$S_i=\sum_{m=1}^{i}\phi_m,\qquad q_i=1-S_i,\qquad h_i=i-6S_i,\qquad b_i=b_1-2(i-1)\qquad(1\le i<J).$$
于是 $P^{q_i}$ 是缩短光滑和的尺度，而 $P^{h_i}$ 是第 $i$ 层所有平移范围与乘子范围之积的指数化大小。置 $p=b_{J-1}$。第一步之后的偶混合均值以非负无权解计数为上界，这由正交性得出。对这个均值，使用 Vaughan 与 Wooley 的经典有效差分不等式（*Further improvements in Waring's problem, IV*, 引理 2.2），并采用 [30, 引理 2.2 的证明, (2.9)] 中的平方混合因子。在最后一层，辅助和的第二矩与第四矩的指数为 $K_1=1+h_J$ 与 $K_2=2+3h_J$。每一行的参数都满足 [30, 定理 3.4] 的情形 (Ib)，这将在下文验证。

对所述的 $c$，置 $a=2(1-c)-1/2$，$b=1/2-(1-c)$。恒等式 $a+b+c=1$ 与 $2a+4b=1$（权非负）经 Hölder 不等式给出上指数
$$T=aK_1+bK_2+cq_J\mu(p/c).$$
对于 $D_i(w)=1+h_{i-1}+\phi_i+q_i\mu(w)$，从 $Y_J=\max\{T,D_J(p)\}$ 出发。从 $i=J-1$ 倒退到 $i=2$，置
$$Y_i=\max\left\{D_i(b_{i-1}),\ \frac{q_i\mu(2b_{i-1}-b_i)+h_i+(b_i-1)\phi_{i+1}+Y_{i+1}}{2}\right\}.$$
这里 $D_i$ 是对角项，第二个分支由对其余项的 Cauchy 不等式得出。所得在阶 $u$ 处的输出界是以下三者的最大值：
$$1+\phi_1+\mu(u-2),\qquad1+q_1\mu(u-2)+(u-2)\phi_1,\qquad(u-3)\phi_1+\frac{1}{2}\{h_1+(b_1-1)\phi_2+Y_2+q_1\mu(2(u-2)-b_1)\}$$
特别地，第一个例外分支被显式保留。在这些公式中，所有实值输入都通过对先前已建立指数之间的 Hölder 插值来界定。具有相同轮次编号的行可以独立计算。

**实第一步中的除数。** 我们验证 Wooley 的 *Breaking classical convexity in Waring's problem* 中 (3.2)–(3.5) 的非对角项，取 $s=u$ 与 $t=1$。其权（包括 $M_1$ 的外层幂）为
$$M_1^{u-3}\sum_{d\le D}\sum_{\pi\le R}\sum_{e\le P/M_1}d^{2-u/2}e^{u/2-1}T_1(d,\pi,e).$$
单独的对角项由他的 (3.14)–(3.15) 覆盖。记 $M_1=P^{\phi_1}$、$D=P^\gamma$、$R\le P^\eta$、$Y=P/(de)$，以及 $A_1=M_1/d$。他的非对角和 $K$ 的每个被加项都有 $m\in(A_1,A_1R]$，$m$ 光滑，且 $1\le y<x\le Y$，$m^7\mid x-y$。因此除非 $Y>A_1^7$，$K$ 为零。缩短光滑和的长度为 $Y/A_1$。

在固定的 $d,\pi,e$ 处，用光滑矩阶 $v=2(u-2)-b_1$ 与 $b_1$ 应用 Cauchy 不等式。前者在长度 $Y/A_1$ 处由 Wooley 的引理 3.2 界定，对这里考虑的扭转也成立。对于后者，积分涉及 $|K|^2$ 与一个缩短光滑和的偶次幂 $b_1$。上截断处的最大值可以按对数代价通过 Fourier 补全去掉。这个偶混合均值中的正交性允许对解计数中所有系数的绝对值取值。置 $z=x+y$ 与 $h=(x-y)/m^7$。则
$$2^7m^{-7}(x^7-y^7)=\Psi_1(z;h;m),\qquad z\le2Y,\quad1\le h\le Y/A_1^7.$$
把方程乘以 $2^7$ 会把它的每个光滑变量加倍。它们仍是光滑的。丢掉由此产生的支撑限制以及互素性与奇偶性条件，就得到基 $X=2Y$、第一模数 $A_1$、缩短长度 $X/A_1$ 的标准偶混合计数。确实 $A_1<m\le A_1R$，正是 Vaughan–Wooley IV 中 (2.1) 的模数范围。他们对引理 2.2 的证明，特别是步骤 (2.9)，把这个平方混合均值用所指的对角项与下一层项界定。选取随后的每个模数 $A_i=X^{\phi_i}$，$2\le i\le J$。

先取 $d=1$，并记 $\beta=\log_P(P/e)$。在相差常数的意义下，以 $P$ 为底的模数指数变为 $\psi_1=\phi_1$、$\psi_i=\beta\phi_i$（$i\ge2$），其中 $\beta_0=7\phi_1\le\beta\le1$。在前面的递推中使用
$$S_j=\sum_{i\le j}\psi_i,\qquad q_j=\beta-S_j,\qquad h_j=j\beta-6S_j,$$
$$K_1=\beta+h_J,\qquad K_2=2\beta+3h_J,\qquad D_j(w)=\beta+h_{j-1}+\psi_j+q_j\mu(w),$$
并在所有混合分支中用 $\psi_i$ 代替 $\phi_i$。记所得的后向递推为 $Y_2(\beta)$。一个完整的二进 $e$-区间（包括其成员个数与它们的权）至多花费 $P^{\sup C(\beta)+\epsilon}$，其中的上确界取在该区间上，而
$$C(\beta)=(1-\beta)u/2+(u-3)\phi_1+\frac{1}{2}\{h_1+(b_1-1)\psi_2+Y_2(\beta)+q_1\mu(v)\}$$
在取最大值之前的每一项都是 $\beta$ 的仿射函数，或是一个仿射函数与一个更早的最大值的非负和。因此 $C$ 是凸的。验证器检查 Vaughan–Wooley 假设，并在两个端点处计算该界。对每个具正权的辅助矩，$1\le\ell\le2$ 且 $1\le J\le6-\ell$。它视情况在几何 $(\alpha)$、$(\beta)$ 或 $3S_J\le\beta$ 中检验 (Ib)，并且或者 $J\le1+\lfloor(7-J-\ell+1)/2\rfloor$，或者
$$S_i+7(\psi_{i-1}+\psi_i)\le2\beta\qquad(3\le i\le J).$$
这些是 $\beta$ 的仿射不等式。如果指定了递增的辅助超出量，则平凡许可指数 $2r$ 给出递增的差 $r$，其值不进入 (Ib)。

最后置 $\rho=\log_Pd$。在实际参数中 $\log_PX=\beta-\rho+O(1/\log P)$，$\log_PA_1=\phi_1-\rho$。非空性给出确切条件 $\beta>7\phi_1-6\rho$。因此上述所有范围的对数与其在 $\max(\beta,\beta_0)$ 处的值相差 $O(\gamma+1/\log P)$。界 $A_1\le X^{1/7}$ 直接由非空性得出，包括在这个端点处。对充分小的 $\gamma$，严格次序与 (iii) 中的余量都保持。一致性可以这样看出：在宽度为 $\delta$ 的固定网格上把 $\log_XA_1$ 向下舍入，保留所有随后的指数 $\phi_i$。把 $R$ 换成 $RX^\delta$ 覆盖原来的模数区间。平移范围与光滑变量范围都增大，所以同一个偶计数是上界。有限网格在指数上花费 $O(\delta)$，而对每个继承的光滑均值，$\eta,\delta$ 都可以取得足够小。对 $d,\pi$ 的求和至多花费 $P^{\gamma+\eta}$，因为 $2-u/2<0$，且只出现 $O(\log P)$ 个二进 $e$-区间。这就证明了该行估计，其指数中含有 $O_u(\gamma)+\epsilon$。Wooley 的压缩 (4.4)–(4.8)（先固定 $\gamma$，再使其任意小）给出所断言的许可输出。

#### 8.2 来自 Vaughan–Wooley 偶矩的证书（A certificate from the Vaughan–Wooley even moments）

分数阶输入取自 R. C. Vaughan 与 T. D. Wooley, *Further improvements in Waring's problem, IV: higher powers*, Acta Arith. 94 (2000), 203–285, §9 中印出的偶指数。从 $\mu(0)=0$、$\mu(2)=1$、$\mu(4)=2$ 以及他们七次幂表中 $3\le s\le16$ 的 $\mu(2s)=\lambda_s$ 出发。例如 $\lambda_{10}=13.6055676$，$\lambda_{12}=17.2932208$。正交性把这些初始界转移到完全积性扭转的光滑和上。

用与上文相同的归一化与递推，十个相继的轮次分别使用
$$27,\ 39,\ 39,\ 38,\ 39,\ 39,\ 34,\ 24,\ 10,\ 1$$
个有理参数行。每一行的第一差分参数都是 $t=1$。深度为 2、3 或 4，两个辅助矩的阶为 2 与 4。每一轮都使用上一轮末尾的凸包。验证器在除数尺度区间的两端检验 Vaughan 与 Wooley 的定理 3.4(Ib)，并在取任何新的凸包之前插入两个所得非对角指数中较大的那个。所有阶段输出都在 $10^{-10}$ 网格上向上舍入。

最终界为
$$\mu(83/4)\le\frac{142715994993}{10000000000}=14.2715994993,\qquad \mu(83/4)-(83/4-7)\le0.5215994993.$$
连同同一 Vaughan–Wooley 表中的完整第二十四阶矩，这在下文的高度计算中已经足够。这十轮使用 290 个见证。它们的完整数据在 vw2000_rows.json 中。附属文件 seventh/verify_vw2000.py 重放这些计算。

#### 8.3 一族固定的标记根（A fixed family of marked roots）

固定初始根尺度 $P$ 与充分小的 $\eta>0$。选取 $J$ 个互不相交的素数窗口，其指数在 $(\eta/2,\eta)$ 内，使得对窗口中任取的 $p_j$ 都有
$$P^{1-\eta/3}<\prod_{j=1}^{J}p_j<P^{1-\eta/4}.$$
例如，取充分大的 $J$ 使 $(1-7\eta/24)/J\in(\eta/2,\eta)$，在该数附近选取互不相同、和为 $1-7\eta/24$ 的中心，并取小的固定正宽度。设 $w$ 是 $(0,\infty)$ 上具有紧支集的光滑函数；对代表和取 $w\ge0$ 且在某个区间上为正。把窗口素数限制为 $p\equiv3\pmod4$，并对每个整除 [35] 中有理导子检验的某个驻定指数或剩余奇次数的奇素数 $\ell$，限制 $p\equiv2\pmod\ell$。中国剩余定理与算术级数中的素数定理在每个固定窗口中给出正倒数质量。使用每个正根 $x$，其系数为 $w(x/P)$，且在每个窗口中恰有一个素因子（计重数）。剩余整数 $x/(p_1\cdots p_J)$ 是 $O(P^{\eta/3})$，故不含任何窗口素数。它的活动区间长度与 $P/\prod p_j\gg P^{\eta/4}$ 相当。对这些不受限的余因子与固定窗口中的倒素数和求和，可知该和的质量为 $\asymp P$。对每个固定的优弧模数，所有窗口素数最终都是单位。于是通常的余因子 Poisson 估计给出与标记构造中相同的完全和核；余因子上的光滑权恰好是 $w(z/(P/\prod p_j))$。在标准的、一致的多对数优弧范围内，余因子长度仍超过 $P$ 的一个固定幂。

若某些被标记的素数已固定并移除，令 $m$ 为它们的乘积，$Y=P/m$，$I$ 为剩余窗口的集合。$n$ 处的子系数等于 $w(n/Y)$ 乘以如下指示函数：在每个 $j\in I$ 中恰出现一次，且在已移除窗口中零次出现。$n$ 的所有素因子至多 $P^\eta$。额外的互素掩码 $p\nmid n$ 可以通过在这些素数处把扭转取零来实现。指示函数的提取是精确的。若 $z\in\mathbb{T}_I$，且 $\chi_z(p)=z_j$ 在窗口 $j\in I$ 的许可素数处成立，在这些窗口的不许可素数处、在禁用素数与已移除窗口处为零，在其余素数处为一，则
$$\int_{\mathbb{T}_I}\left(\prod_{j\in I}z_j\right)\chi_z(n)\,dz=\mathbf{1}_{\{\text{对 }n\text{ 的全部计数与互素限制}\}}.$$
互不相交性与唯一分解对每个 $n$ 验证了这一恒等式。因此 Minkowski 把一致的 $s$ 次矩（$s\ge1$）转移到这个子上，而投影不带来任何代价。部分求和去掉 $w(n/Y)$，代价被其全变差与上确界所界定。对 $Y\ge P^\gamma$ 使用 $P^\eta\le Y^{\eta/\gamma}$，其中 $\eta$ 在 $\gamma$ 之后选择，并顾及每一项所需的矩容差。在更小的状态使用通常的初始尺度平凡损失。把剩余窗口依次分组，可以达到每个指定的块长度，相对对数单位的超出为 $O(\eta/\gamma)$。与最后一个余因子之间可能的间隙也是 $O(\eta/\gamma)$。严格的导子余量与块截断的有限选择容许这些误差。在坏纤维容斥中固定任意进一步的部分标签集，留下的子对象形式完全相同。这就对这一个正表示权的选择，证明了有理圆周上所需的遗传性，包括在非整数终端阶处。


#### 8.4 三十个七次幂的振幅覆盖（An amplitude cover for thirty seventh powers）

令 $P$ 表示根尺度。在本小节中，$F$ 始终是带有上述非负标记系数的和，而 $f$ 是带有支配这些系数的光滑权的普通和。在宽的普通劣弧 $\mathfrak{m}^*$ 上使用
$$\int_{\mathfrak{m}^*}|f|^{56}\ll_\epsilon P^{48+\epsilon}.$$
对振幅 $y$（$0\le y\le1$），记 $E_y$ 为二进带 $|F|\asymp P^{1-y}$。带定义中的固定因子无关紧要。

**固定振幅处的逐次纤维估计。** 考虑序列 $(M_i,z_i)_{1\le i\le d}$，置 $L_i=M_i-10^{-6}$，并假设 [35] 的有理标记模数导子判据在每一阶段以严格大于 $2z_i$ 的节省成立。对一致的终端矩界 $U_h(Y)\ll Y^{h-7+D}P^\epsilon$（$h\ge7$），定义
$$C=\prod_{i=1}^{d}(1-L_i/7),\qquad y_{\max}=\min_{1\le i\le d}z_i\prod_{j<i}(1-M_j/7).$$
空乘积为一，空序列允许 $y_{\max}=1$。则对 $0\le y\le y_{\max}$，标记纤维论证给出
$$|E_y|\ll P^{-7+B(y)+\epsilon},\qquad B(y)=(h+2d)y+CD. \tag{*}$$
这里以及下文中，$\epsilon$ 包含原尺度上的一个容差，它可以在固定窗口之前取得任意小。

对于 (*) 中的截断细节，在 $|F_Y|\ge Y/W$ 上对 $r=h+2d$ 阶矩积分。在精确分解 $F_Y=\sum_mF_m(m^7\alpha)$ 中，有 $\sum_m1/m=O(1)$ 以及 $Y^{L_1/7}\le m\le Y^{M_1/7}$。

大小小于 $c(Y/m)/W$ 的子女之和，在取定充分小的固定 $c$ 时至多为 $Y/(2W)$。因此加权 Hölder 把好点上的父矩界定为常数乘以
$$\sum_m m^{r-3}\int_{\text{good}}|F_Y|^2|F_m(m^7\alpha)|^{r-2}\mathbf{1}_{|F_m(m^7\alpha)|\ge c(Y/m)/W}\,d\alpha.$$
在每个相关的 $m^7$-纤维上，$|F_Y|^2$ 的二进和为 $O(Y^2P^\epsilon)$。变量替换对每个原像给出 $m^{-7}$。子女的截断矩可在相对高度至多 $y/(1-M_1/7)+O(1/\log P)$ 处使用。对其余步骤作归纳，给出 $O(P^\epsilon Y^{r-7}(Y/m)^{D}\prod_{i>1}(1-L_i/7))$ 乘以 $m^{-1}$，正如所需。在坏点上，通常的标记容斥选取一个非空的部分乘积 $a$，其子大小为 $\gg Y/W$。在尺度 $Y/a$ 处，其相对高度至多为 $(\log W-\log a)/\log(Y/a)+O(1/\log P)\le\log W/\log Y+O(1/\log P)$。关于剩余标记个数作同阶归纳即可，因为其求和至多花费常数倍的 $\sum_a a^{7-r}$，而后者在所有用到的阶处收敛。底尺度损失与原尺度上的标记缩短论证一样在原尺度上支付。一致正的导子余量容许这些截断中的所有固定因子。

**插值到一个物理分裂。** 对 $1$ 与 $30$ 之间的整数 $t$，在 $E_y\cap\mathfrak{m}^*$ 上使用 Hölder 不等式、普通第 56 矩以及 (*)，得到
$$\int_{E_y\cap\mathfrak{m}^*}|f|^t|F|^{30-t}\ll P^{23-g_t(y)+\epsilon},\qquad g_t(y)=\frac{t}{56}+(30-t)y-\left(1-\frac{t}{56}\right)B(y).$$
证书的十七个闭区间覆盖 $[0,1]$。在 $y$ 到 $1923177/50000000=0.03846354$ 之前使用 $t=15$，在其余十六个区间上使用 $t=1$。前十六个区间使用终端 $h=83/4$ 与向上舍入的 $\mu(h)=14.2715995$。最后一个区间从 $y=0.0516095839$ 开始，使用完整的偶矩 $\mu(24)=17.2932208$。20 个导子对通过 [35] 的双补全估计的 62 条有理链接满足严格检验 $\sigma=2z+10^{-10}$。增益在每个指派的区间上是仿射的。在其端点处代入得到
$$\min_{\text{rows}}\min_y g_t(y)/t=\frac{5929862850588488729}{21046480000000000000000000}>2.8\cdot10^{-7}.$$
文件 seventh/old_seed_global.json 提供全部端点与导子见证。对 $|F|\le1$，混合 $(1,29)$ 积分平凡地为 $O(P)$。

为过渡到一个固定表示，置 $U=\int|F|^{30}$。全圆正交性与正的普通包络给出 $U\le\int|f||F|^{29}$（在计数的解中把一个标记槽替换掉）。在普通优弧上，普通第 30 矩为 $O(P^{23})$，所以 Hölder 把贡献界定为 $O(P^{23/30}U^{29/30})$。在指数为 $t$ 的劣弧单元上，Hölder 给出界
$$\left(\int_{E_y\cap\mathfrak{m}^*}|f|^t|F|^{30-t}\right)^{1/t}U^{1-1/t}.$$
除以 $P^{23}$ 之后，这些估计（带有严格增益且只有 $O(\log P)$ 个二进单元）通过吸收法蕴含 $U\ll P^{23}$。把这个界代回上面最后一个显示式，就对单一物理乘积 $fF^{29}$ 在 $\mathfrak{m}^*$ 上得到严格的幂节省。环带剪枝使用普通矩阶 $30>14$ 与精确标记阶 30。因此标记优弧下界对 1 个普通根与 29 个标记根适用。

#### 8.5 优弧上的正性（Positivity on the major arcs）

令 $P=N^{1/7}$。选取根权使其在 $30^{-1/7}$ 附近为正，其普通包络光滑、非负、支集远离零且至少同样大。于是乘积 $fF^{29}$ 的实奇异积分是正的，这可由在一个坐标上作变量替换、在三十个量全相等的点附近看出。对固定模数 $q$，$P$ 大时所有标记素数都超过 $q$。对每个标记根的不受限余因子作 Poisson 求和，给出 $a/q$ 处的普通完全和，以及对每个素因子组合同一个 archimedes 权。它的归一化乘以这些乘积的倒数之和，该和有正的上界与下界。在每个固定的优弧核心上，归一化后误差趋于零，因为所有余因子范围都有正幂长度。对于宽弧的外部，[35] 中的普通剪枝估计与 $\int|F|^{30}\ll P^{23}$ 给出，对某个 $\tau>0$，
$$\int_{\mathfrak{M}^*\setminus\mathfrak{M}(U)}|fF^{29}|\,d\alpha\ll U^{-\tau/30}P^{23}.$$
这里核心由 $q(1+P^7|\alpha-a/q|)\le U$ 组成。先取 $U$ 大且固定，再令 $P$ 趋于无穷。

为完整起见，每个目标都有本原局部解。对 $p\ne7$，$\mathbb{F}_p$ 中含零的七次幂集合至少有 $1+(p-1)/7$ 个元素。Cauchy–Davenport 用七个求和项覆盖整个域。再预先指定一个等于 1 的单位根，然后用 Hensel 引理提升它。对 $p=7$，模 49 的每个类都有一个绝对值至多 24 的有符号整数代表，因此是至多 24 个 $1^7$ 或 $(-1)^7$ 之和。零类使用一对相消项。单位坐标可以变化 $7^jt$（$j\ge1$），使下一个七次幂数位改变 $7^{j+1}t$ 乘一个单位。这在所有更高层给出解，并具有一致正的局部密度。额外的坐标可以在初始同余式中取零。在大素数处，30 个求和项的通常完全和估计给出局部因子中偏离 1 的绝对可和误差，且关于 $N$ 一致；见 [35] 的局部到整体论证。于是奇异级数一致有正下界。主项为 $\gg P^{23}$，被剪枝的环带可以做得小于该量的一半，而劣弧节省 $P$ 的一个固定幂。对每个充分大的 $N$，$fF^{29}$ 在 $N$ 处的 Fourier 系数为正。其支撑由三十个正七次幂之和组成。

### 9 双线性和与殆素数根（Bilinear sums and almost-prime roots）

§2 中的自由余因子允许在两个因子中各带一个任意有界权。这提供了一个直到对数宽度弧都有效的逐点估计，当根集的密度为 $1/\log P$ 阶时有用。

> **引理 9.1.** 设 $D,Y\le P$，$|a_d|,|b_y|\le1$，并在 $[D,2D]$、$[Y,2Y]$ 中的区间上置
> $$T(\alpha)=\sum_{d,y}a_db_ye(\alpha d^ky^k).$$
> 若 $|\alpha-b/q|\le q^{-2}$，$(b,q)=1$，且 $q\le P^k$，则对某些 $C_k,c_k>0$，
> $$|T(\alpha)|\ll_k DY(\log(2P))^{C_k}\left(D^{-1}+Y^{-1}+q^{-1}+q/(DY)^k\right)^{c_k}.$$
> 在约束 $dy\le P$ 下，同样的估计（多一个对数因子与 $O(P^{-2})$）成立。

**证明。** 在 $d$ 上用 Cauchy 不等式消去 $a_d$。展开平方后，在 $(y_1,y_2)$ 上再用一次 Cauchy 不等式消去乘积 $b_{y_1}b_{y_2}$。归一化和的四次幂被常数乘以如下盒平均所界定：
$$e\big(\alpha(d_1^k-d_2^k)(y_1^k-y_2^k)\big).$$
在重参数化之前，这个平均是实且非负的。置 $h=d_1-d_2$、$j=y_1-y_2$，并对内部的求和取绝对值。对 $d$ 再作 $k-1$ 次 Weyl 差分，对 $y$ 作 $k-2$ 次 Weyl 差分。每一步把前面的平均平方，并在已经固定的平移上使用 Cauchy 不等式，随后使用在所选的变量中展开平方所得的恒等式。每个平移后区间的交集仍是一个区间。原来的平移 $h$ 及其 $k-1$ 个后继的大小为 $O(D)$，$j$ 及其 $k-2$ 个后继的大小为 $O(Y)$。零平移的相对代价为 $O_k(D^{-1}+Y^{-1})$。差分之后，$d$-多项式是常数，$y$-多项式是线性的，其系数为 $(k!)^2\alpha$ 乘以这 $2k-1$ 个平移之积。这可从每一步取首项之差看出。记 $M=D^kY^{k-1}$。把平移后的和除以其长度，并对 $y$ 中剩余的等差数列求和，得到
$$(|T|/(DY))^{2^{2k-1}}\ll_k D^{-1}+Y^{-1}+\frac{1}{M}\sum_{n\ll M}\tau_{2k-1}(n)\min\left(1,\frac{1}{Y\|(k!)^2\alpha n\|}\right).$$
除子函数计数具有所指乘积的全部有序绝对平移。$\tau_j(n)^2$ 到 $x$ 的和为 $O_j\big(x(\log(2x))^{j^2-1}\big)$。例如，把两份规定的余量清单实现为一个 $j\times j$ 的非负元素矩阵（其元素和为 $e$），可得 $\tau_j(p^e)^2\le\tau_{j^2}(p^e)$，而初等除子均值已经足够。Cauchy 不等式以平方根与一个固定对数的代价去掉除子权。对剩余的均值使用
$$\sum_{n\le Z}\min(Y,\|\alpha n\|^{-1})\ll(Z/q+1)(Y+q\log(2q)).$$
这可由把连续的、长度不超过 $q/2$ 的块分离得出，并且通过放大 $Z$ 也适用于子序列 $(k!)^2n$。由于 $M\ge D$ 且 $MY=(DY)^k$，这证明了第一个断言。对于截断，使用 $(\lfloor P\rfloor+1/2)/(dy)$ 上的截断 Perron 公式，实部为 $1/\log(2P)$，高度为 $P^8$。在计入分子之后，其分离因子的模有界，而积分花费 $O(\log P)$。$dy$ 到半整数的距离至少为 $1/2$，因此即使在限制到二进对之前，总截断误差也是 $O(P^{-2})$。

于是，对每个预先给定的 $A>0$，存在 $B=B(A,k)>0$，使得在 $d$ 上以及在 $y$ 上各带一个被 1 界定的任意权的标记和满足
$$\sup_{\alpha\notin\mathfrak{M}((\log P)^B)}|F_{a,b}(\alpha)|\ll_A P(\log P)^{-A}. \tag{44}$$
为检查各范围，作二进划分。对 $DY<P(\log P)^{-A-4}$ 的盒子，用平凡界与盒子个数 $O((\log P)^2)$ 可知其总和可忽略。在其余盒子中，由 $d$ 的支撑以及 $d\le P^{1-\xi/2}$，$D$ 与 $Y$ 都超过 $P$ 的一个固定幂。Dirichlet 逼近给出 $(\log P)^B<q\le P^k/(\log P)^B$，且 $|q\alpha-b|\le(\log P)^B/P^k$（整数舍入只改变一个绝对因子）。应用引理 9.1，取 $B$ 相对于 $A,k,C_k,1/c_k$ 足够大。以幂次为截断的同样推理给出
$$\sup_{\alpha\notin\mathfrak{M}(P^\delta)}|F_{a,b}(\alpha)|\ll P^{1-\epsilon_4} \tag{45}$$
对每个充分小的固定 $\delta>0$，只需丢弃 $DY<P^{1-\delta/(2k)}$ 的盒子。

**定理 1.3 的证明。** 令 $F_p$ 为把 $y$ 限制在素数 $y\ge P^{\xi/4}$ 上的标记和。所有标记因子都是素数，位于互不相交的区间且超过 $y$。因此这些根是无平方因子的，且 $\ell=R_0+J+1$。窗口指数与 $2\xi$ 可以取得低于任何预先给定的正界。每个素数都超过 $P$ 的一个正幂，在调整常数后给出相对 $n\asymp P^k$ 的所述界。

正交性给出 $\int|F_p|^S\le\int|F|^S\ll P^{S-k}$。在 $s=S+1$ 时，(44) 把 $\mathfrak{M}((\log P)^B)$ 之外的积分界定为 $O(P^{s-k}(\log P)^{-A})$，其中 $A$ 任意大。我们可以把这些弧扩大为 $K((\log P)^B)$。在这个核心上，所有标记乘积模 $q$ 都是单位。定义
$$U(q,b)=\varphi(q)^{-1}\sum_{x\bmod q}^{*}e(bx^k/q),\qquad C_P=\sum_{d}\frac{1}{d\log(P/d)},$$
$$W(\beta)=\sum_{d}\int_{P^{\xi/4}}^{P/d}\frac{e(\beta(dy)^k)}{\log y}\,dy.$$
对固定的窗口集合 $W$，由 $P^{\xi/2}\le P/d\le P^{2\xi}$ 与 (2) 得
$$\frac{c_P}{2^\xi\log P}\le C_P\le\frac{2c_P}{\xi\log P},\qquad C_P\asymp_{k,W}(\log P)^{-1}.$$
特别地，下常数依赖于宽度。这些素数和估计中的常数也可以依赖于 $W$。Siegel–Walfisz 定理 [26, 推论 11.19] 在这个核心上对自由余因子中的每个算术级数一致适用：$P^{\xi/4}\le y$，$q\le(\log P)^B$。对剩余类求和，在 $y$ 上用部分求和，并利用 (2)。对任意 $A'>0$ 得到
$$F_p(b/q+\beta)=U(q,b)W(\beta)+O_{A',B}\big(P(\log P)^{-A'}\big).$$
来自剩余类求和的对数幂、变差 $1+P^k|\beta|$ 以及总弧长 $O(P^{-k}(\log P)^{3B})$ 都可以被 $A'$ 的选择所覆盖。乘以 $d$ 置换单位剩余类，因此不需要 $d$ 在算术级数中的分布信息。

关于 $P$ 一致地有 $|W(vP^{-k})|\ll PC_P(1+|v|)^{-1/k}$。确实，$y$ 的任一初始子区间上的原始振荡积分是 $O((P/d)(1+|v|)^{-1/k})$，而对递减函数 $1/\log y$ 作部分求和花费 $O_\xi(1/\log P)$。在紧的 $v$-区间上有 $W(vP^{-k})/(PC_P)=v_0(v)+o(1)$，其中 $v_0(v)=\int_0^1e(vx^k)\,dx$。为看出这一点，置 $x=dy/P$，先取固定的 $x\ge\epsilon$。在那里对数等于 $\log(P/d)+O_\epsilon(1)$，关于 $d$ 一致。剩余的区间花费 $O_\xi(\epsilon)$。因此归一化实因子在 $n/P^k\in[1/2,1]$ 上一致收敛到 (42)。

归一化单位奇异级数使用 (41) 中的 $U(q,b)$。对 $p\nmid k$，当 $p^e\|q$ 且 $e\ge2$ 时，其系数由把单位变量平移 $p^{e-1}$ 而消失。在 $e=1$ 时，由 Weil 的结果，单位和对非零频率贡献 $O_k(p^{-1/2})$。对 $p\mid k$，令 $v=v_p(k)$，平移 $p^{e-v-1}$ 的倍数对 $e\ge2v+2$ 给出同样的消失。于是可乘性给出在此用到的每一阶都绝对收敛的级数。其局部因子为
$$\lim_{b\to\infty}\frac{p^b}{\varphi(p^b)^s}\#\{(x_1,\dots,x_s)\in((\mathbb{Z}/p^b\mathbb{Z})^\times)^s:x_i^k\equiv n\pmod{p^b}\}.$$
对大素数 $p$ 它等于 $1+O_k(p^{1-s/2})$。在剩余有限多个素数处，通过固定模 $p^{2v_p(k)+1}$ 的根类，已有的单位解以一致正的密度提升。因此单位可解性条件是一个有限的同余条件。例如，它包括 $n\equiv s$ 模某个合适的固定整数这类同余类：在例外素数处取全 1，而在大素数处正的局部因子提供解。因此对所述的这些类，优弧为 $\gg P^{s-k}C_P^s$。取 $A>s$ 时它支配补集上的积分。对 $t=S/2+1$，Bessel 不等式与 (44) 把劣弧平方积分界定为 $O_A(P^{2t-k}(\log P)^{-A})$（对任意 $A$），而同一个核心计算在局部可容许的目标处给出 $\gg P^{t-k}C_P^t$。除以这个下界的平方，除 $P$ 的幂之外还要花费 $O_W((\log P)^{2t})$。于是取 $A>A_0+2t$ 即可得到所需的、为 $(\log P)^{-A_0}$ 的例外集节省。

对于跨位置互异的素因子，先固定公共阶 $S$ 与标记个数，再选择各个窗口。取有限多个充分小的余因子指数 $\xi_i$，使其区间 $[\xi_i/4,2\xi_i]$ 互不相交且低于每个标记指数。对每个位置，在其各自的规定和超平面上扰动其主指数与辅助指数，避开有限多个指数之间的相等关系。构造中的严格不等式在充分小的扰动下保持。最后选择公共的相对窗口宽度，使其低于每一个最终的分隔。于是不同根的素因子互不相交。在积分论证中，在逐点估计之后对 $S$ 个剩余因子应用 Hölder，并在每个位置使用同一个体精确矩。对 Bessel 情形，对加倍后的因子作同样的论证。所有归一化实因子都有相同的极限。这证明了互素断言及其几乎所有版本。

**单位限制的移除。** 我们证明定理 1.3 的最后一个断言。置 $P_0=\{p:p\le4k+5\}$ 并记 $J_0=\#P_0$。对每个 $p\in P_0$，在 $n$ 处选取一个普通的本原局部解 $(z_{1,p},\dots,z_{s,p})$，由普通局部界 [31, §8]，当 $s\ge4k$ 时它存在。当且仅当 $z_{i,p}$ 是非单位时，把 $p$ 指派给乘子 $d_i$。对变量 $i$ 使用一组固定的、大于 $4k+5$ 的 $J_0$ 个素数，把每个 $d_i$ 补成 $J_0$ 个素数的无平方因子乘积。这些列表两两不交。只有有限多个乘子向量会出现。

现在方程 $\sum_id_i^ku_i^k=n$ 在每个素数处都有单位解，并且至少有一个 $d_i$ 是单位。在小素数 $p$ 处，置 $v=v_p(k)$。由于 $k\ge2v+1$，满足 $p\mid d_i$ 的项自动模 $p^{2v+1}$ 与 $z_{i,p}^k$ 匹配。在其余项中从 $u_i=z_{i,p}/d_i$ 出发。其中一个变量中的导数赋值为 $v$，故 Hensel 引理给出单位解。在较大的 $p$ 处，至多一个 $d_i$ 被 $p$ 整除，且 $p\nmid k$。剩余的单位幂的剩余类集合大小至少为 $(p-1)/k$。它们的 $s-1$ 重和由 Cauchy–Davenport 给出整个剩余域。若所有乘子都是单位，先固定一项。解通过单位导数提升。

在前面的论证中使用乘积 $\prod_iF_p(d_i^k\alpha)$。在对数截断 $Q$ 的弧之外，当 $P$ 大时每个 $d_i^k\alpha$ 都在截断 $Q^{1/2}$ 的弧之外，这只需把标量分母乘回去。对其中一个因子应用 (44)，对其余 $S$ 个因子应用 Hölder：非零整数倍的伸缩保持 Haar 测度。在对数核心上，第 $i$ 个完全单位和具有分子 $bd_i^k$。archimedes 积分是 $(\prod d_i)^{-1}J_s(n/P^k)$，因为 $n/P^k\le1$ 且 $d_i\ge1$。在整除乘子的素数处，至少一个单位系数像以前一样使高导子项消失。所有其他素因子在单位伸缩下不变。局部下界在这有限多个乘子集合上是一致的。根 $d_ix_i$ 是无平方因子的，因为 $x_i$ 只有增长的素因子，而每个 $d_i$ 固定。因此每个根恰有 $\ell^*=\ell+J_0$ 个素因子。移动的素数仍可在 $s$ 个位置之间分开。当两个对应局部坐标都必须是非单位时，两个根可以共享 $P_0$ 中的一个固定素数。即使对 $k=22$，这一区分也是必要的。两两互素将允许至多一个偶根，并会迫使 $n\equiv s$ 或 $s-1\pmod4$。这证明了带有其所述素因子限制的全目标断言。

### 10 联立对角方程（Simultaneous diagonal equations）

设 $h\ge1$，设 $C$ 是一个固定的 $h\times n$ 整矩阵，其列为 $c_j$，并令 $N_F(b;P)$ 计数方程 $\sum_j c_jx_j^k=b$ 的解，其中每个 $x_j$ 都是标记根。Rome 与 Yamagishi [27, 定理 1.4、1.5 与注 1.6] 在不相交基条件下给出了无限制根与光滑根的渐近公式。他们的光滑阈值至多为 $\lceil k(\log k+4.20032)\rceil+1$ 个基。对当前的支撑集，可以得到如下的线性阈值与幂节省余项。

> **定理 10.1.** 设 $k\ge21$，$S$ 如引理 5.1。假设 $C$ 包含一个基 $B_0$，使得删去 $B_0$ 的任意一列后，仍剩下 $S$ 个两两不相交的 $\mathbb{Q}^h$ 的基。则对某个 $\epsilon>0$，关于 $b\in\mathbb{Z}^h$ 一致地，
> $$N_F(b;P)=c_{nP}P^{n-hk}S_C(b)J_C(b/P^k)+O_{C,k}(P^{n-hk-\epsilon}).$$
> 这包括 $h(S+1)$ 列分成 $S+1$ 个基的情形，以及删去任意一列后剩下 $S$ 个基时 $hS+1$ 列的情形。

**证明。** 使用最大范数下分母 $q\le Q=P^\delta$、宽度 $QP^{-k}$ 的公共矩形弧。在这些弧之外，至少有一个线性形式 $c_j\cdot\alpha$（$j\in B_0$）位于相应的标量弧（截断 $Q^{1/(3h)}$）之外。确实，由 Cramer 法则，同时的标量逼近给出的公分母整除它们分母之积乘以 $|\det B_0|$。误差为 $O_C(Q^{1/(3h)}P^{-k})$。把公共分数化为本原形式。对例外的形式使用 (45)，并对其余因子作平凡界定。在 $S$ 个留下的不相交基上分块应用 Hölder。每个块的积分是 $\prod_{j\in B}\int|F(c_j\cdot\alpha)|^S\,d\alpha=I^h$，因为整的非奇异矩阵在前推下保持归一化 Haar 测度。于是补集贡献 $O(P^{n-hk-\epsilon})$。

在公共弧内部，对每个线性形式使用引理 2.1，必要时约化其分数。有限的完全和平均在未约化模数处给出同一因子。总弧体积为 $O_C(Q^{2h+1}P^{-hk})$。减小 $\delta$ 以吸收所有逼近误差。这里局部因子 $S_C$ 对模 $q$ 的本原向量 $a$ 求和，求和项为 $\prod_jq^{-1}S_k(q,c_j\cdot a)$ 乘特征 $e(-a\cdot b/q)$。实因子在 $\mathbb{R}^h$ 上积分 $\prod_jv(c_j\cdot t)e(-t\cdot b/P^k)$。

对于绝对尾项，丢弃 $S$ 个不相交基之外的那些因子。对本原向量使用 Hölder。在一个基内，记 $q_i$ 为其 $h$ 个坐标的约化分母。由伴随恒等式，它们的最小公倍数至少为 $q/|\det B|$。模 $q$ 的映射的核大小可由 $B$ 界定（使用其 Smith 标准形）。在给定的 $q_i\mid q$ 处，可能的像的个数至多为 $\prod_iq_i$。把全部 $h$ 个因子提升到 $S$ 次幂，使用完全和估计并对 $q_i$ 的选择求和，花费 $O_{C,\epsilon}(q^{1-S/k+\epsilon})$。所得的尾项在 $Q$ 中有幂节省。对实的尾项应用同样的 Hölder 不等式，并在每个基中作变量替换。只要 $|t|_\infty>Q$，就至少有一个变换后的坐标的模为 $\gg_CQ$，且 $|v(x)|^S\ll(1+|x|)^{-S/k}$。这再次给出幂节省。这些估计论证了截断因子的补全，并证明了该公式。当实纤维有一个非奇异内点，且处处有非奇异局部点时，由实与 $p$ 进隐函数定理，两个因子都是正的。


### 11 逐点估计与小分数部分（Pointwise estimates and small fractional parts）

存在稠密的光滑根集合，使得逐点 Weyl 估计中的节省具有 $1/k$ 阶。这里所用的集合有一组外层素因子，其乘积恰低于整个尺度的平方根。

> **命题 11.1.** 固定 $k\ge21$、$0<\lambda<1/2$ 与 $\eta>0$。设 $S$ 为引理 5.1 中的阶。对每个充分大的 $P$，存在集合 $B_P\subset A(P,P^\eta)$，满足 $|B_P|\gg P$，使得同时对 $1\le Q\le P$ 有
> $$\sup_{\alpha\notin\mathfrak{M}(Q)}\left|\sum_{x\in B_P}e(\alpha x^k)\right|\ll_\epsilon P^{1+\epsilon}(Q^{-1}+P^{-\lambda})^{1/S}.$$
> 特别地，该和在 $\mathfrak{M}(P)$ 之外为 $O(P^{1-1/(13.75k)})$。

**证明。** 选择 $\lambda<\lambda'<1/2$。取 §2 中形式的互不相交素数窗口，其上端点都低于 $P^{\eta}$，使它们的标记的每个乘积 $v$ 满足 $P^\lambda<v<P^{\lambda'}$。固定这些窗口的正指数。把乘积划分成二进区间 $M\le v<2M$。在一个区间内，置 $U=P/(2M)$，并令 $h$ 为 (40) 中尺度 $U$ 处的标记 Weyl 和，其所有素因子都低于最小的外层素数。把这个内层集合中的根 $vu$ 包括进来。外层窗口唯一地还原 $v$。由 (2)，根的个数为 $\gg P\sum_vv^{-1}\gg P$。有 $O(\log P)$ 个区间。

把频率圆周划分成长度与 $U^{-k}$ 相当的单元。对频率 $\alpha v^k$、$\alpha w^k$ 落在同一单元的两个 $v,w$，取 $d=v^k-w^k$，存在整数 $c$ 使 $|d|\ll M^k$ 且 $|\alpha d-c|\ll U^{-k}$。这些范围内任意两对的行列式是 $O((M/U)^k)=o(1)$，故所有对在一条有理直线上。若没有非零对，每个单元至多含一个样本。否则该直线的方程为 $c=ad/q$，$(a,q)=1$，$q\ll M^k$。置 $\beta=\alpha-a/q$。

把区间中的外层乘积按 $d_0$ 分组，$d_0$ 是它们中整除 $q$ 的素数之积。由于外层素数超过 $P$ 的固定幂且 $q\ll M^k$，只有 $O(1)$ 组。在一组中写 $v=d_0v'$。有 $O(M/d_0)$ 种可能。在一个单元内，幂 $(v')^k$ 模 $q'=q/(q,d_0^k)$ 相同，且 $v'$ 是模 $q'$ 的单位。由模素数幂的单位群结构，每个单位有 $O_{k,\epsilon}((2q')^{\epsilon})$ 个可能的 $k$ 次根。此外 $|\beta(v^k-w^k)|\ll U^{-k}$。在 $[M,2M]$ 上的中值定理把商 $v'$ 放在长度为 $O(M/(d_0(1+P^k|\beta|)))$ 的区间内。由于 $q'\ge q/d_0^k$，且 $\mathfrak{M}(Q)$ 之外有 $q(1+P^k|\beta|)>Q$，每个单元的样本数为
$$B\ll P^\epsilon(1+Md_0^{k-1}/Q).$$
在没有非零对的情形取 $B=1$，$d_0=1$。

对 $O(U^k)$ 次多项式 $h^{S/2}$ 的大筛法在群中给出 $\sum_v|h(\alpha v^k)|^S\ll BU^k\int|h|^S\ll BU^S$。确实，通过取隔一个的单元并在必要时在圆周的截断处分割，样本分成 $O(B)$ 个间隔为 $\gg U^{-k}$ 的集合。Hölder 与 $S\ge k$ 现在给出
$$\sum_{v\ \text{in the group}}|h(\alpha v^k)|^S\ll(M/d_0)^{S-1}BU^S\ll P^{S+\epsilon}(M^{-1}+Q^{-1}).$$
对各组与各区间求和便证明了该估计。用 $\max(\lambda,4999/10000)$ 代替 $\lambda$ 实施该构造，并利用 $S<6.873k$，在最后的断言中给 $\epsilon$ 留下正的余量。

> **定理 11.2.** 对每个 $k\ge21$ 与所有充分大的 $P$，关于 $\alpha\in\mathbb{R}$ 一致地，
> $$\min_{1\le n\le P}\|\alpha n^k\|\le P^{-1/(12.31k)}.$$
> 对所有充分大的 $k$，这一构造用 11.25 代替 12.31。这里 $\|x\|$ 是到最近整数的距离。

Brüdern 与 Wooley [6, 定理 1.2] 对 $k\ge6$ 证明了分母为 $k(\log k+8.02113)$ 的估计。我们的估计对特别选取的内层根集使用精确矩。Wooley 的独立局部化对 $k\ge135$ 给出分母为 $10.7961k$ 的更强界 [43, 定理 A.5]。

**证明。** 使用命题 11.1 的构造，但现在取 $1/2<\lambda_-<\log_Pv<\lambda_+<0.58$。在 $\mathfrak{M}(P^{0.58})$ 的补集上考虑矩形 $|d|\le CM^k$、$|\alpha d-c|\le CU^{-k}$。取 $C$ 足够大，以适应两个样本之差以及下文 Poisson 和的完整支撑（包括 $2w$ 次矩的系数）。它与 $P$ 无关。若它的对秩至多为 1，则命题中的计算在给定的二进区间上给出节省 $\lambda_-/S$。

假设它们的秩为 2。格
$$\{(M^{-k}d,\ U^k(\alpha d-c)):d,c\in\mathbb{Z}\}$$
的行列式为 $(U/M)^k$，且有两个有界的独立向量。它们张成一个有界覆盖半径的子格。因此固定盒子中全格的点周围互不相交的基本 Voronoi 胞腔包含在有界放大之内。于是所选盒子中的对数个数为 $O_{C,k}((M/U)^k)$。

对整数 $t,w\ge1$，令 $b_y$ 为 $h^t$ 的系数。由 [38, 引理 2.1] 的偶光滑矩，它们满足 $\sum b_y\ll U^t$ 与 $\sum b_y^2\ll U^{2t-k+E_{2t}+\epsilon}$。外层标记也可以相对于 $M$ 取得足够小，以便得到 $2w$ 处的相应界。选择 $|a_v|\le1$ 使 $h(\alpha v^k)^t$ 的相位对齐，并置 $V_y=\sum_va_ve(\alpha yv^k)$。两次应用 Hölder 给出
$$\sum_v\left|h(\alpha v^k)\right|^{2tw}\le(2M)^{2w(t-1)}\Big(\sum b_y\Big)^{2w-2}\Big(\sum b_y^2\Big)\sum_{y\le tU^k}|V_y|^{2w}.$$
在第二次应用中，被加项的三个因子是 $b_y^{1-1/w}$、$b_y^{1/w}$ 与 $|V_y|$。用 $y/U^k$ 的一个非负 Schwartz 函数来支配最后一个区间，其 Fourier 支撑紧致，该函数由适当伸缩的光滑 bump 的 Fourier 变换的模平方得到。在 $|V_y|^{2w}$ 的展开中，幂和差 $d$ 处的每个系数为 $O(M^{2w-k+E_{2w}+\epsilon})$，这由对 $w$ 重表示函数的一个平移作 Cauchy 不等式得到。在 $y$ 上的 Poisson 求和对 $O((M/U)^k)$ 个格对中的每一个花费 $O(U^k)$。因此
$$\sum_vh(\alpha v^k)\ll\big(P^{1+\epsilon}M^{E_{2w}}U^{-k+E_{2t}}\big)^{1/(2tw)}.$$
写 $x=t/k$，$y=w/k$，$D_x=E_{2t}/k$，$D_y=E_{2w}/k$。在 $M=P^\ell$ 处，带有 $O(1/\log P)$ 的端点余量，我们因此节省了 $1/k$ 乘以以下两数中较小者：
$$\frac{\ell}{6.873},\qquad\frac{(1-\ell)(1-D_x)-\ell D_y}{2xy}.$$
取 $t=w=k$ 与 $0.5588\le\ell\le0.5590$。光滑界给出 $D_1<0.2785$。这些条目分别由 $2794/34365$ 与 $13/160$ 从下方界定，二者都严格大于 $1/12.31$。对大类结论，使用引理 5.2 的内层阶 $S<C_\infty k$。取 $t=\lceil157k/200\rceil$、$w=\lceil279k/200\rceil$，以及 $0.55326\le\ell\le0.55332$。光滑界给出 $D_x<0.38487$、$D_y<0.14450$。在极限 $x,y$ 处，秩一与秩二的下界分别为
$$\frac{0.55326}{C_\infty}>0.0889546,\qquad\frac{(1-0.55332)(1-0.38487)-0.55332(0.14450)}{2(157/200)(279/200)}>0.08894.$$
两者都超过 $1/11.25$。把 $t,w$ 向上取整使 $2xy$ 增大 $1+O(1/k)$ 倍，且只会减小缺陷。对每个缺陷比较，把所述界代入 $D\exp(D)=\exp(1-2x)$。和 $\sum_{j=0}^{13}(D+2x-1)^j/j!$ 在所述界与其标称的 $x=1,157/200,279/200$ 处都超过 $1/D$。把外层窗口严格选在所指范围内部。所有比较都有正余量，可吸收对数、二进端点变化与许可矩损失。

令 $\rho$ 为所断言的指数，并取 $\nu>0$ 足够小，使稠密集 $B_P$ 的劣弧界为 $O(P^{1-\rho-\nu})$。若不存在 $n\le P$ 使 $\|\alpha n^k\|\le P^{-\rho}$，则区间 $[0,P^{-\rho}]$ 不含该集合的任何小数部分。Erdős–Turán 不等式 [23, 第 2 章, 定理 2.5]（取 $H=\lceil P^{\rho+\nu}\rceil$）于是给出某个 $1\le h\le H$ 使 $|\sum_{n\in B_P}e(h\alpha n^k)|\gg P^{1-\rho}/\log P$。由此 $h\alpha\in\mathfrak{M}(P^{0.58})$。于是 $q\le P^{0.58}$，且对某个 $a\in\mathbb{Z}$ 有 $|qh\alpha-a|\le P^{0.58-k}$。取 $n=qh$。减小 $\nu$ 后，有 $n\le P$ 且
$$\|\alpha n^k\|\le(qh)^{k-1}P^{0.58-k}<P^{-\rho},$$
矛盾。

### 12 混合幂与指数的算术级数（Mixed powers and arithmetic progressions of exponents）

对固定的元组 $2\le k_1\le\cdots\le k_s$，置 $H=\sum_{i=1}^{s}1/k_i$。分开的尺度 $n^{1/k_i}$ 处的精确矩给出仅依赖于这个倒数和的一个界。

> **定理 12.1.** 若 $H\ge6.873$，则每个充分大的 $n$ 有 $\gg n^{H-1}$ 个表示
> $$n=x_1^{k_1}+\cdots+x_s^{k_s},\qquad x_i\in\mathbb{N}.$$
> 若 $H\ge3.4365$，则在 $O(N^{1-\delta})$ 个整数 $n\le N$ 之外，同样的下界成立，其中这些整数在每个素数处都有本原局部解，$\delta>0$。当 $s\ge4k_1$ 时，后一断言对无限制的 $n$ 成立。常数可以依赖于该元组。对充分大的 $k_1$，两个倒数和阈值分别为 $C_\infty$ 与 $C_\infty/2$。当 $k_1\ge10^{12}$ 时可以使用 6.258 与 3.129。

**证明。** 对每个 $k\ge2$，我们使用一个偶阶 $B_k<6.873k$，使得标记和具有矩 $\ll P^{B_k-k+\epsilon}$。对 $k\ge21$ 使用 (40)，对 $8\le k\le20$ 取表 1 中的 $B_k=2t$。确实，把这个偶矩中的 $2\lceil a/2\rceil$ 个因子在两侧等量地替换为普通和，可把它界定为 $|f_0|^a|F|^b$ 的积分乘以 $P^{2t-a-b}$。该界由 §7 得出。对 $2\le k\le5$，由 Hua 引理 [29, 引理 2.5] 取 $B_k=2k$。对 $k=6,7$ 取 $B_k=38,48$。在 32 阶处 Hua 给出普通和的超出量 $k-5$，而 (43) 在劣弧上于 $k(k+1)$ 阶处给出超出量 $-1$。对这些超出量作线性插值，对 $k=6$ 在 38 阶处给出 $-1/5$，对 $k=7$ 在 48 阶处给出 0。在宽的优弧上使用 §7 的普通矩界；标记偶矩由正交性得出。对 8 到 20 次，§7 中的严格劣弧节省使那里的窗口选择在最终损失减小时保持不变。对任何一个次数元组，有限多个光滑参数与核心参数必须同时成立。II 型估计 (45) 适用于这些次数中每一个的标记和。

取 $N/2\le n\le N$，$P_i=N^{1/k_i}$，并令 $g_i=F_i/P_i$ 表示 $k_i$ 次的归一化标记和。选取公共矩形核心 $q\le N^\tau$、$|\alpha-a/q|\le N^{-1+\tau}$，其中 $\tau>0$ 充分小。在这个核心之外，由 (45) 有 $|g_i|\ll N^{-\delta_i}$，且 $\int|g_i|^{B_{k_i}}\ll N^{-1+\epsilon}$。对 $u=1$ 或 $2$，假设 $J=\sum_iu/B_{k_i}>1$。以指数 $JB_{k_i}/u$ 对因子 $|g_i|^{u/J}$ 应用 Hölder，给出
$$\int_{\text{off core}}\prod_i|g_i|^u\,d\alpha\ll N^{-1+\epsilon-\sum_i\delta_iu(1-1/J)}.$$
取 $\epsilon$ 小于固定的节省。对 $H$ 的假定界保证在 $u=1$ 与 $u=2$ 时分别有 $J>1$。对两个改进的阈值，取引理 5.2 中的 $B_{k_i}=S(k_i)$，或取 §5.3 的有效构造。矩阶中的严格间隙在这些端点处也验证 $J>1$。

在公共核心上，引理 2.1 把每个 $g_i$ 替换为 $c_{P_i}q^{-1}S_{k_i}(q,a)v_{k_i}(N\beta)$，其中 $v$ 的下标表示其次数。积分后的归一化误差随 $\tau$ 递减而为 $O(N^{-1-\delta})$：核心的测度为 $O(N^{-1+3\tau})$，且每个因子都有幂节省误差。级数尾项由 $\sum_{q>Q}q^{1-H+\epsilon}$ 界定，积分尾项由 $\int_Q^\infty(1+b)^{-H}\,db$ 界定。两者都容许幂节省。由卷积，在 $y=n/N$ 处所得的奇异积分等于 $y^{H-1}\prod_i\Gamma(1+1/k_i)/\Gamma(H)$。混合奇异级数由与 (41) 相同的 Hensel 论证在本原类上有正下界；对这个固定元组取 $v_p(k_i)$ 的最大值即可。对 $H>2$ 且 $s\ge4k_1$，由 [5, 引理 7.2] 它对每个整数一致有正下界。在每个全目标阈值处，后一个求和项条件自动成立，因为 $s\ge Hk_1$ 且阈值超过 4。核心之外的 $L^1$ 估计证明了第一个断言。对核心之外的 $L^2$ 估计应用 Bessel，在二进区间上留下 $O(N^{1-\delta})$ 个例外，从而给出第二个断言。

令 $R(k,d)$ 为使次数 $k,k+d,\dots,k+(s-1)d$ 表示所有充分大整数的最小 $s$。Brüdern 与 Wooley 得到 $R(k,1)\le100(k+1)^2$ 与 $R(k,k)\le(6k+6)^{2k}$，并讨论了连续指数的预期线性阶 [5, 定理 1.3 及推论 1.4、1.5]。

> **推论 12.2.** 对所有 $k\ge2$ 与 $d\ge1$，
> $$R(k,d)\le\frac{k}{d}\left(\exp(6.873d)-1\right).$$
> 特别地 $R(k,1)\asymp k$。以定理 1.1 中的 $C_\infty$，
> $$\limsup_{k\to\infty}\frac{R(k,1)}{k}\le e^{C_\infty}-1<501.489,\qquad\limsup_{k\to\infty}\frac{\log R(k,k)}{k}\le C_\infty.$$

**证明。** 与积分比较，倒数和至少为 $d^{-1}\log(1+ds/k)$。对充分大的最小次数，可以在级数界中用 $C_\infty$ 代替 6.873，并对幂节省例外集之外的、本原局部可解的目标使用 $C_\infty/2$。对连续级数，后一结论对大 $k$ 适用于无限制目标，因为 $e^{C_\infty/2}-1>4$。其首位上系数为 $e^{C_\infty/2}-1<21.417$。对每个有限元组分别应用表示定理。它对 $n$ 的阈值可以依赖于该元组。对于下界，$H<1$ 的元组至多表示 $N$ 以内的 $N^H$ 个整数。特别地，由带 $O(1/k)$ 误差的反向积分比较，$\liminf_{k\to\infty}R(k,1)/k\ge e-1$。

### 13 三个正立方数与六变量三次曲面（Three positive cubes and the six-variable cubic）

记 $f(\mathbf{x})=x_1^3+x_2^3+x_3^3$，并令 $R(A)$ 计数 $[1,A]$ 中可被 $f$ 以严格正整变量表示的整数。Maynard [24] 综述了从 Davenport 到 Vaughan 与 Wooley 的光滑 Weyl 和估计的进展。Wooley 得到 $R(A)\gg A^{0.91709477}$ [40]。以下将用到三项数值。上密度与下密度分别是 $R(A)/A$ 的上极限与下极限。

| 量 | 值 | 依据 |
|---|---|---|
| 上密度 | $<0.11683$ | 同余计数，(46) |
| 预测密度 | $0.0999425\ldots$ | Deshouillers、Hennecart 与 Landreau [14] |
| 下密度 | $>0.09521$ | 完整加权 Hooley–Manin 渐近式，(47) |

初等上密度界为
$$\lambda=\Gamma(4/3)^3/6=0.1186788\ldots,$$
即严格有序腔室 $D=\{0<x_1<x_2<x_3,\ f(\mathbf{x})<1\}$ 的体积。有两个坐标相等的三元组贡献 $O(A^{2/3})$ 个目标。

同余改进给出无条件界
$$\limsup_{A\to\infty}R(A)/A<0.11683. \tag{46}$$

事实上，令 $n_m(r)$ 计数模 $m$ 且立方和为 $r\bmod m$ 的三元组。有序腔室在该类中含有 $(\lambda n_m(r)/m^3)A+o_m(A)$ 个三元组，而可用目标有 $A/m+O(1)$ 个。在每一类中取两者中较小的界，得到
$$\limsup R(A)/A\le \frac1m\sum_{r\bmod m}\min\left(1,\frac{\lambda n_m(r)}{m^2}\right).$$
为便于复现，取 $m=729\cdot512\cdot343\cdot13\cdot19\cdot31\cdot37\cdot43$。对每个展示的因子 $b$，用循环卷积计算剩余计数向量 $(\#\{x\bmod b:x^3=j\})_{j\bmod b}$。数出其各分量的频率以得到 $n_b(r)$ 的分布。由中国剩余定理，从每个分布中取一个分量相乘（重数相乘），得到 $n_m(r)$ 的分布。以 $11869/100000$ 代替 $\lambda$，所展示的上界为有理数
$$\frac{728028583078263256286286854758069}{6231646102240614790247825894400000}<0.11683.$$
下文证明末尾的 gamma 估计验证了此处的向上舍入。

考虑 $F(\mathbf{x},\mathbf{y})=f(\mathbf{x})-f(\mathbf{y})$。在 $\mathbb{Q}$ 上，变换 $\mathbf{y}\mapsto-\mathbf{y}$ 将其射影零点集 $V$ 等同于 Fermat 三次四重体。Hooley 与 Heath-Brown [19, 21, 17] 在关于光滑超平面截面 $V_{\mathbf{c}}=V\cap\{\mathbf{c}\cdot\mathbf{X}=0\}$ 的 Hasse–Weil 假设下，对半径 $P$ 的盒中整数零点个数得到上界 $O_\varepsilon(P^{3+\varepsilon})$。Cauchy 不等式于是给出 $R(A)\gg_\varepsilon A^{1-\varepsilon}$。Wang [34, Theorem 1.7] 在三个显式猜想下得到 $O(P^3)$，从而得到正的下密度。他的假设 HW2 涉及光滑 $V_{\mathbf{c}}$ 的归一化中间上同调 $L$-函数及其张量、对称与外在平方，环境 $L(s,V)$ 与 $\zeta(s)$ 的自守性与 GRH。他的 R2 估计跨越超平面截面的倒 $L$-函数的两点均值。他的 SF 控制对偶形式 $F^\vee(\mathbf{c})$ 的大素数平方因子。特别地，当 $P_0\le Z^{3/2}$ 时，它要求以下 $\mathbf{c}\in[-Z,Z]^6\cap\mathbb{Z}^6$ 的个数在 $P_0$ 中有幂节省：这些 $\mathbf{c}$ 使某个 $P_0\le p<2P_0$ 满足 $p^2\mid F^\vee(\mathbf{c})$。对正密度定理而言，[34, Conjecture 6.4 and Remark 6.5] 中无对数、光滑化的均方上界 R2′ 已足以代替渐近的 R2。它要求以下系数的光滑和具有均方根抵消：
$$\Phi_{\mathbf{c},1}(s)=\frac{1}{\zeta(2s)L(s+\frac12,V)L(s,V_{\mathbf{c}})}$$
的长度可达 $Z^3$。我们将这些系数与 $1/L(s,V_{\mathbf{c}})$ 的系数 $\mu_{\mathbf{c}}(n)$ 区分开来。这允许用 $L$-函数族的矩上界来逼近，而不必确定完整的两点主项。在类 $a\not\equiv\pm4\pmod 9$ 中单独的密度一预测允许带符号的立方。

对 $F$ 所猜测的加权渐近式有两个主项：通常的 Hardy–Littlewood 主项，以及 $F=0$ 上有理三维向量空间的贡献，误差为 $o_w(P^3)$ [34, (1.2)–(1.3)]。把此预测限制到单个有序腔室，便得到接近猜测密度的数值下界。

> **命题 13.1（Proposition 13.1）.** 假定刚刚陈述的关于 $F=f(\mathbf{x})-f(\mathbf{y})$ 的加权 Hooley–Manin 渐近式。对其奇异级数 $\mathfrak{S}=\prod_p\sigma_p$，有
> $$\liminf_{A\to\infty}\frac{R(A)}{A}\ge \lambda-\frac12\mathfrak{S}\lambda^2>0.095.$$

**证明.** 取 $0\le w\le1$ 光滑且支集紧含于 $D$。三元组 $\mathbf{a}$ 得到权 $w(\mathbf{a}/P)$，其中 $P=A^{1/3}$。对每个目标，其权之和减去互异三元组无序对的成对乘积之和，至多等于可表示性的指示函数。这就是两项 Bonferroni 不等式，施于概率由这些权给出的独立事件。

只有恒等平面 $\mathbf{x}=\mathbf{y}$ 与 $D\times D$ 相交。事实上，有理平面来自配对 [33, Proposition 3.6]。正性要求每一对连接相对的两侧，严格有序性则确定了排列。因此减去相同三元组便去掉了整个平面项，即使权不是常数。若 $g_w(t)\,\mathrm{d}t$ 是 $w(\mathbf{x})\,\mathrm{d}\mathbf{x}$ 经 $f$ 的前推，则乘积权的奇异积分为 $g_w(t)^2\,\mathrm{d}t$。所述渐近式与一阶矩的格点估计给出
$$\liminf R(A)/A\ge \int_D w-\frac12\mathfrak{S}\int_0^1 g_w(t)^2\,\mathrm{d}t.$$
齐性给出：当 $0\le t\le1$ 时 $\operatorname{vol}\{\mathbf{x}\in D:f(\mathbf{x})<t\}=\lambda t$。因此递增到 $\mathbf{1}_D$ 的光滑截断在 $(0,1)$ 中几乎处处满足 $g_w(t)\uparrow\lambda$。所述下界由单调收敛得到。

对数值不等式，记 $M_p=\#\{F=0\pmod p\}$。当 $p\ne3$ 时，模 $p$ 的非零解是光滑的，而被 $p$ 整除的向量对密度贡献 $p^{-3}\sigma_p$。因此
$$\sigma_p=\frac{M_p-1}{p^5(1-p^{-3})}.$$
在 $p=3$ 处，本原向量至少有一个单位坐标。在任何单位类 $r+3\mathbb{Z}_3$ 上，立方映射一致地映到 $r^3+9\mathbb{Z}_3$，因为 $((r+3u)^3-r^3)/9$ 的导数是一个单位，且在模 3 下是置换。模 9 的立方以相等的质量取值 $0,1,-1$。$(1+z+z^{-1})^6$ 的常数项为 141，其中包括全零剩余向量。于是 $\sigma_3=9(141-1)3^{-6}/(1-3^{-3})=70/39$。

为清晰起见，以下有限计算只用整数。对每个 $p\le2000$、$p\ne3$，构造向量 $b_j=\#\{u\bmod p:u^3=j\}$ 及其循环卷积 $t=b*b*b$。则 $M_p=\sum_j t_j^2$。把这些展示的有理因子相乘得到
$$3.34949<\prod_{p\le2000}\sigma_p<3.34950.$$
对 $p\equiv2\pmod3$，立方在模 $p$ 下是双射，故 $M_p=p^5$。对 $p\equiv1\pmod3$，令 $S(a)=\sum_{x\bmod p}\exp(2\pi iax^3/p)$。对 $a\ne0$，两个三次 Gauss 和给出 $|S(a)|\le2\sqrt p$，而正交性给出 $\sum_{a\ne0}|S(a)|^2=2p(p-1)$。于是 $M_p=p^5+p^{-1}\sum_{a\ne0}|S(a)|^6\le p^5+32p^3$。贡献最后一项的素数为 $1\pmod6$。取 $M=2000$，与积分比较给出
$$\sum_{p>M}\log\sigma_p\le 32\left(M^{-2}+(6M)^{-1}\right)+M^{-2}.$$
于是 $\mathfrak{S}<3.36$。取 $m=10^4$ 与 $U=\frac{m}{6}\prod_{j=1}^{m-1}\left(\frac{3j}{3j+1}\right)^3$，gamma 函数的对数凸性给出 $U(m/(m+1/3))^2\le\lambda\le U$，故 $0.11867<\lambda<0.11869$。函数 $x-1.68x^2$ 在此区间上递增，且其在 $0.11867$ 处的值超过 $0.095$。 □

此计算只需要在正腔室内光滑截断乘积上的渐近式。即使只是那里互异对的单侧估计，只要具有相同的主常数，也已足够。

#### 13.1 同余强制的贡献（The contribution forced by congruences）

同余既改进条件下界，也改进无条件上界。令 $g$ 为 $[0,\infty)$ 上的连续分段线性函数，它在 $0,1,2$ 处取值 $0$，在整数 $j\ge3$ 处取值 $\binom{j-1}{2}$。它是凸的。按 (46) 的记号令 $D_m(a)=n_m(a)/m^2$，并给模 $m$ 的各个剩余类相等的权。在命题 13.1 的假设下，
$$\liminf_{A\to\infty}\frac{R(A)}{A}\ge\lambda-\frac12\mathfrak{S}\lambda^2+\frac1m\sum_{a\bmod m}g(\lambda D_m(a))>0.09521 \tag{47}$$
其中模数取 (46) 中所用者。不需要对猜测渐近式作算术级数加强。

事实上，对非负整数 $j$ 有 $\mathbf{1}_{j>0}=j-\binom{j}{2}+g(j)$。取命题中的光滑截断 $w$，以权为概率独立地保留每个三元组。把该恒等式应用于某个目标处被保留的三元组个数，再对 $g$ 使用 Jensen 不等式。被保留三元组存在的概率至多等于可表示性的指示函数。在固定的类 $a\bmod m$ 中，第二次应用 Jensen 给出每个目标至少 $g\left(D_m(a)\int_D w\right)+o_{m,w}(1)$ 的贡献，来自最后一项。事实上，在有限多个剩余盒中计数三元组，给出其一阶矩 $\left(\int_D w\right)n_m(a)A/m^3+o_{m,w}(A)$。成对项仍由整个腔室上的原猜测估计。如前面那样让截断递增到其示性函数。在有限计算中，对 $j=\lfloor u\rfloor\ge2$ 有 $g(u)=(j-1)(u-(j+2)/2)$。用于上界估计的同一批循环卷积给出
$$\frac1m\sum_{a\bmod m}g(0.11867D_m(a))=\frac{313405679203461203128382573611121}{1512212787477055855766805750374400000}>0.00020724.$$
用 $\mathfrak{S}<3.36$ 便得到 (47)。

这些同余改进有一个公共极限。给 $\widehat{\mathbb{Z}}$ 以 Haar 概率并取 $m_j=j!$。非负变量 $D_{m_j}$ 构成一个鞅：在任一固定类之上的各剩余类上取平均，会以适当的体积因子恢复其三元组计数。它们的二阶矩为
$$\mathbb{E}D_m^2=m^{-5}\#\{(\mathbf{x},\mathbf{y})\bmod m:f(\mathbf{x})=f(\mathbf{y})\}.$$
沿 $j!$ 它们递增到 $\mathfrak{S}$。对每个素数，局部均方通过条件期望从 1 增到局部因子，中国剩余定理给出乘积；收敛乘积及其尾部界已在上文证明。于是 $D_{m_j}\to D_\infty$ 几乎必然且在 $L^2$ 中成立，且 $\mathbb{E}D_\infty=1$、$\mathbb{E}D_\infty^2=\mathfrak{S}$。上界估计递减到 $\mathbb{E}\min(1,\lambda D_\infty)$，而盈余项递增到 $\mathbb{E}g(\lambda D_\infty)$。对后者的收敛使用界 $|g(u)-g(v)|\le(1+u+v)|u-v|$ 与 Cauchy 不等式。每个有限模数都整除某个 $j!$，故这些极限给出了从两个展示的同余不等式可获得的所有改进。

#### 13.2 具有许多本原表示的目标（Targets with many primitive representations）

Hooley [21, Theorem 3] 对三个立方数的非平凡等和得到阶为 $P^3$ 的下界。同余条件化也给出对各个根及其重数的控制。

> **命题 13.2（Proposition 13.2）.** 固定 $j\ge2$ 与三个非空有界开区间 $I_1<I_2<I_3\subset(0,\infty)$。对所有充分大的 $P$，至少 $cP^3$ 个三元组 $\mathbf{x}_i\in PI_i$ 属于 $f$ 的纤维，而这些纤维在同样的这些区间内含有至少 $j$ 个三元组，每个三元组由两两互素的无平方因子整数组成。这里及下文只计数这些三元组，$c>0$ 可依赖于这些区间及 $j$。因此该腔室含有 $\gg P^3$ 个不在 $f(\mathbf{x})=f(\mathbf{y})$ 的诸平面上的本原有理点，且具有六个互异的根。

**证明.** 对素数 $p\equiv1\pmod3$，归一化计数满足
$$p^{-2}\#\{\mathbf{x}\bmod p:f(\mathbf{x})=1\pmod p\}=1+6/p+O(p^{-3/2}).$$
事实上，以三次 Gauss 和 $g$ 与三次特征 $\chi$，$S(a)=g\bar\chi(a)+\bar g\chi(a)$ 对 $a\ne0$ 满足 $S(a)^3=g^3+\bar g^3+3pS(a)$。由于 1 有三个非零立方根，正交性给出该公式。在加上局部无平方因子与两两互素的条件后，归一化计数仍为 $1+6/p+O(p^{-3/2})$。两个零坐标在第一层上至多花费 $O(1)$ 个剩余向量。指定一个零坐标的只有 $O(p)$ 个，而该坐标的升链中模 $p^2$ 消失的仅占 $1/p$。

取这样一些素数的有限集，乘积为 $m$，并要求 $f(\mathbf{x})=1\pmod m$。在其他每个素数 $q$ 处，两个根限制的密度为 $(1-1/q)^3(1+3/q)=1+O(q^{-2})$。无穷乘积为正。初等筛法给出根盒中所有这些密度之积。事实上，在未被选中的素数 $q>L$ 处失败要求 $q^2\mid x_i$，或 $q\mid x_i,x_k$（$i\ne k$）。相应格点界 $O(P^3/q^2)$ 的求和给出对大的 $P$ 一致成立的 $o_{L\to\infty}(P^3)$；大于允许的根或其平方根的素数不可能出现在相应的和中。先用中国剩余定理施加有界条件，再令 $L$ 趋于无穷。

所有得到的目标落在一个长为 $O_I(P^3)$ 的区间内，在所选算术级数中至多有 $C_IP^3/m+O(1)$ 个可用目标。三元组个数与此量之比可以任意大：所选素数处的增益之积发散，因为 $\sum_{p\equiv1\ (3)}1/p=\infty$。固定 $m$ 使该比值超过 $2j$。于是删去所有大小小于 $j$ 的纤维后仍留下 $\gg P^3$ 个三元组。把每个三元组与其纤维中的一个互异三元组配对，便得到 $\gg P^3$ 个本原点。这些区间排除了除相等之外的所有有理配对平面，而互异三元组避开了相等。若两个不同三元组共享一个根，删去该根便留下两个正立方数的非平凡等和。Heath-Brown 的界 [16] 给出 $O_\varepsilon(P^{4/3+\varepsilon})$ 个这样的有序四元组，包括其公倍数（由求和计入）。因此只有 $O_\varepsilon(P^{7/3+\varepsilon})$ 对共享一个根。本原性与正性固定了射影尺度。 □

具有 $j$ 个此类表示的互异目标个数无条件地为 $\gg P^{3-0.24871567}$。在此断言及下面两个条件界中，所有根都还可以取成 $P^\eta$-光滑的，对任意预先给定的 $\eta>0$。

为施加光滑性，必要时取更小的正 $\eta$，以使用 [40, Theorem 1.2]。存在一个正密度的光滑数子集，它在每个固定剩余类中、也在每个指定区间中都具有自然的相对频率。为完整起见，取有限多个互不相交的素数区间 $(P^{a_i},P^{(1+\omega)a_i})$，满足 $(1+\omega)a_i<\eta$、$\sum a_i=1-\xi$、$0<\xi<\min a_i$，以及 $(1+\omega)\sum a_i<1-\xi/2$。先取它们个数很大，再取 $\xi$ 与宽度很小。令 $d$ 为每个区间取一个素数之积，并使用整数 $dy\in PI$，其中 $y$ 不受限制。余因子为 $O_I(P^\xi)$，小于每个被标记的素数，故每个整数只被计数一次。对任意固定模数 $q$，这些标记都是单位，且每个根类对每个 $d$ 有 $|I|P/(dq)+O(1)$ 个代表。Mertens 定理给出 $\sum_d1/d\to c_\eta>0$，而误差总和为 $O(P^{1-\xi/2})$。因此前述一阶矩筛法与辅助算术级数的选择适用于这个光滑子集；只是其固定的正密度有所改变。

现在对存活的三元组使用 Cauchy 不等式，用到 [40, Theorem 1.2] 的混合六阶矩 $O(P^{3+0.24871567})$。由正交性，当三个根都光滑时这界定了碰撞数，因为该定理允许每边有一个根不受限制。所得目标界通过把固定区间缩放至 $f\le A$，可推出到 $A$ 为止有 $\gg A^{0.91709477}$ 个互异目标。在 Hooley–Heath-Brown 与 Wang 假设下的普通六阶矩分别给出 $\gg_\varepsilon P^{3-\varepsilon}$ 与 $\gg P^3$ 个互异目标。在每种情形下都可以删去 $O_\varepsilon(P^{7/3+\varepsilon})$ 个目标——它们在这些区间内有两个互异三元组共享一个根。特别地，正密度假设对每个固定重数 $j$ 都给出正的下密度，且所有 $3j$ 个光滑根互异。

> **推论 13.3（Corollary 13.3）.** 存在 $c>0$，使得到 $A$ 为止有 $\gg A^{0.91709477}$ 个互异目标，每个都在指定区间内具有至少
> $$\exp\{c\sqrt{\log A}/\log\log A\}$$
> 个表示，其根是无平方因子的光滑整数，在每个三元组内部两两互素，且在所有这些表示之间互异。

**证明.** 令 $C:x^3+y^3+z^3=0$ 为 $\mathbb{P}^2$ 中的曲线。这条椭圆曲线具有由 $\mathbb{Q}(\sqrt{-3})$ 给出的复乘，这一点可由其固定一个点的三阶自同构看出。在好的素数 $p$ 处令 $a_p=p+1-\#C(\mathbb{F}_p)$。CM 等分布定理 [15, Corollary 3.8] 在 $[y/2,y]$ 中提供 $\gg y/\log y$ 个素数满足 $a_p\le-\sqrt p$；可在 CM 域上应用该定理，并舍弃剩余次数大于 1 的素理想。仿射零纤维有 $p^2-(p-1)a_p$ 个向量。要求所有坐标都是单位要删去 $O(p)$ 个向量，因为三条坐标线与该射影曲线的交点至多九个。于是每个这样的素数贡献至少 $1+1/(2\sqrt p)$ 的归一化因子。

取 $y=c_0\log P$，其中 $c_0>0$ 足够小，并令 $m$ 为所选素数之积。记 $G$ 为这些归一化因子之积。则 $m\le\exp(O(y))$ 且 $G\gg\exp(c_1\sqrt y/\log y)$。施加模 $m$ 目标为 0 且三个根都是单位的条件。上述光滑构造给出 $\gg P^3G/m$ 个满足全局无平方因子与互素条件的三元组。我们要在这个增长的模数下细致说明一致性。构造中的余因子区间长度为 $\gg P^{\xi/2}$；因此对模 $q\le P^{\xi/4}$，每个剩余类都一致地含有 $\gg P/(dq)$ 个选择。先筛到某个大的固定 $L$，同时施加 $m$，取 $c_0$ 足够小。对 $L<p\le P^{1/8}$ 且 $p\nmid m$ 的部分，在模 $mp^2$ 下计数不受限制的根。固定盒中的每个根类含 $O(P/(mp^2))$ 个整数，因为 $mp^2=o(P)$。中国剩余定理把被排除的质量界为 $O((P^3G/m)\sum_{p>L}p^{-2})$。其余素数由不受限制的打包花费 $O(P^{3-1/8})$。先取 $L$ 大，再取 $c_0$ 小；下界随之得到。 □

共有 $O(P^3/m)$ 个目标值。删去大小小于某个足够小的固定 $G$ 倍数的纤维后，仍保留 $\gg P^3G/m$ 个三元组。Cauchy 不等式与光滑矩现在给出 $\gg P^{3-0.24871567}/m^2$ 个这样的目标。由于 $3-0.24871567>3(0.91709477)$，$c_0$ 可以在这个严格余量内吸收因子 $m^2$。如上删去 $O_\varepsilon(P^{7/3+\varepsilon})$ 个共享根的目标。取 $P$ 为 $A^{1/3}$ 的足够小的固定倍数（使这些区间适用），结论便成立。

这一同余增益的大小在指数上具有匹配的阶。对每个模数 $m$ 与每个目标，本原根三元组模 $m$ 的归一化密度至多
$$\exp\left(O\left(\frac{\sqrt{\log(3m)}}{\log\log(9m)}\right)\right).$$
事实上，对素数 $p>3$，本原纤维光滑地提升。上面的射影曲线界给出零纤维的 $1+O(p^{-1/2})$。对非零目标，三次 Gauss 估计给出 $1+O(1/p)$，也可从光滑三次曲面减去无穷远曲线。素数 3 通过固定一个单位变量并在每个单位类上提升其立方，在任意深度上贡献一个有界因子。最后，对直到 $\log(3m)$ 的素数与大素数因子分别求 $\sum p^{-1/2}$，使用素数定理及其乘积界。

若允许各个三元组内部有公素因子，则同样数目的互异目标至少具有
$$\exp\{c\log A/\log\log A\} \tag{48}$$
个表示，且所有根仍互异、无平方因子且 $P^\eta$-光滑。证明中改为取每个充分大的素数 $p\in[y/2,y]$ 并规定模 $p^3$ 目标为 0。三个坐标全为单位的解通过从平面三次曲线的光滑提升，给出归一化质量 $1+O(p^{-1/2})$。三个坐标赋值全为 1 的不相交解恰好给出 $(1-1/p)^3$：每个这样的三元组其和都被 $p^3$ 整除。于是每个素数对大 $p$ 至少贡献 $3/2$。乘积模数仍为 $\exp(O(y))$，而增益为 $\exp(\gg y/\log y)$。同一筛法可在每个未被选中的素数处保持两两互素。共享根的界已经包括非本原四元组。

对不受限制的根，这个尺度在指数上也与单同余增益的阶匹配。在深度 $j\ge3$ 处，当目标被 $p^3$ 整除时，一个全可整除的三元组贡献缩放目标在深度 $j-3$ 处的归一化密度。本原提升在远离 3 处每次递归至多贡献 $1+O(p^{-1/2})$，在 3 处贡献有界量。因此归一化计数至多为一个有界因子乘以 $\tau(m)\prod_{p\mid m}(1+O(p^{-1/2}))$。由 $\tau$ 的初等最大阶界得到 $\exp(O(\log(3m)/\log\log(9m)))$。

#### 13.3 平方除子筛的一个范围（A range of the square-divisor sieve）

令 $F(\mathbf{h})=h_1^3+\cdots+h_6^3$，并令 $D=F^\vee$ 为对偶超曲面的本原方程。对 $1\le L\le Z^{3/2}$ 定义
$$B(Z,L)=\#\{\mathbf{c}\in[-Z,Z]^6\cap\mathbb{Z}^6:\ p^2\mid D(\mathbf{c})\ \text{对某个素数}\ L\le p<2L\}.$$
Wang 的猜想 SF 要求在整个范围内 $B(Z,L)\ll Z^6L^{-\delta}$，其中 $\delta>0$ 固定 [34, Conjecture 1.6]。对含素数 $p$ 的固定二进区间，由 $D$ 的齐性，$p^2\mathbb{Z}^6$ 中的向量全被计入。因此 SF 中的节省体现在 $L$ 上。下面的界用原来的三次曲面控制其除子。

> **命题 13.4（Proposition 13.4）.** 对每个 $0<\eta<3/2$，存在 $\delta(\eta)>0$ 使得
> $$B(Z,L)\ll_\eta Z^6L^{-\delta(\eta)}\qquad(1\le L\le Z^{3/2-\eta}).$$
> 更精确地，对 $Z^{9/10}\le L\le Z^{3/2}$ 有
> $$B(Z,L)\ll_\varepsilon Z^\varepsilon(Z^{9/2}L+Z^{11/2}).$$

**对预备范围 $L\le Z^{4/3-\eta}$ 的证明.** 可略去有限多个素数，调整隐含常数。称剩余 $\mathbf{c}\bmod p$ 为好的，若 $D(\mathbf{c})=0$、其所有坐标非零，且 $\nabla D(\mathbf{c})\ne0$ 模 $p$。其余的零点落在一个固定的、余维至少二的集合上，因为 $D$ 绝对不可约，且没有任何坐标或固定非零导数 $\partial_1D$ 能被 $D$ 整除。对 $p\le2Z$，这样的集合有 $O(p^4)$ 个剩余向量，贡献 $O(Z^6/p^2)$ 个整数向量。对 $L\ge Z/2$，坏集之并贡献 $O(Z^5\log(2Z))$。为看清这一点，用固定的幺模矩阵在 $\mathbb{Z}$ 上作坐标变换，使 $D$ 作为最后一个变量的多项式具有非零的常首项系数。由齐性，选取 $D$ 非零的一个本原末方向便可做到。取 $D$ 与 $(\prod c_i)\partial_1D$ 在该变量中的结式。消去此非零结式的 $O(Z^4)$ 个基点花费 $O(Z^5)$。在其他情形，素数必整除其多项式有界的非零值。可能的素数有 $O(\log(2Z))$ 个，每个素数对应 $O(1+Z/p)$ 个末坐标。

在好的剩余处有一个偏导数可逆。固定其余五个坐标后，所得的单根由 Hensel 引理给出 $O(1)$ 个模 $p^2$ 的类。特别地
$$B(Z,L)\ll Z^6/L+Z^5L\qquad(1\le L\le Z).$$

这对 $L\le Z^{9/10}$ 已足够。其余范围用 Poisson 求和处理。记 $e_m(t)=\exp(2\pi it/m)$，并写
$$T_p(\mathbf{h})=\sum_{\substack{\mathbf{c}\bmod p^2:\ D(\mathbf{c})=0\bmod p^2\\ \mathbf{c}\bmod p\ \text{为好的}}}e_{p^2}(\mathbf{h}\cdot\mathbf{c}).$$
此变换由对称性为实值。若 $p\nmid\mathbf{h}$，对一个固定好剩余 $\bar{\mathbf{c}}$ 的各升链求和，其结果除 $\bar{\mathbf{h}}$ 在 $\bar{\mathbf{c}}$ 处垂直于对偶簇外皆为零。在后一情形，它等于 $p^5$ 乘以任一个升链处的特征。[34, proof of Proposition 9.11] 的 Gauss 映射论证在两个簇的光滑接触轨迹上把它们等同起来。法线恢复 $F=0$ 上唯一的接触点 $[\bar{\mathbf{h}}]$，且 $[\bar{\mathbf{c}}]=[\nabla F(\bar{\mathbf{h}})]$。作为初等验证，在远离坐标超平面处添入 $c_i$ 的平方根。$D$ 在那里分解为诸和 $\sum_i\pm c_i^{3/2}$，其符号模式在同时变号下等同 [34, Sect. 1]。光滑性意味着恰好一个因子为零。它的梯度与相应的带符号平方根向量成比例。法线与接触恒等式随之成立。反之，对 $F(\mathbf{h})=0\bmod p$，剩余 $\nabla F(\bar{\mathbf{h}})$ 除可能在六维仿射空间中的一个维数至多四的固定集 $E$ 上之外都是好的。可取 $F=0$ 中某个坐标或 $h_i^3$ 的某个非空真子和为零的那部分。例外集的方程与 $p$ 无关，且 $\#E(\mathbb{F}_p)\ll p^4$。

把非零接触点提升为 $\tilde{\mathbf{h}}\equiv\mathbf{h}\pmod p$，且 $F(\tilde{\mathbf{h}})=0\pmod{p^2}$。则 $\mathbf{c}_0=\nabla F(\tilde{\mathbf{h}})$ 提升出一个接触超平面，满足 $D(\mathbf{c}_0)=0\pmod{p^2}$，因为多项式 $D(\nabla F)$ 在除去有限多个素数外可被 $F$ 整除。Euler 恒等式与 Taylor 展开给出 $\mathbf{h}\cdot\mathbf{c}_0\equiv F(\mathbf{h})\pmod{p^2}$。该超平面模 $p$ 的 $p-1$ 个非零纯量倍数因此提供 Ramanujan 因子 $p^5(p\mathbf{1}_{p^2\mid F(\mathbf{h})}-1)$。若 $p\nmid F(\mathbf{h})$，则没有接触贡献；若该接触超平面被排除，贡献为零。于是对 $p\nmid\mathbf{h}$ 有单侧界
$$T_p(\mathbf{h})\le p^4\sum_{a\bmod p^2}^*e_{p^2}(aF(\mathbf{h}))+p^5\mathbf{1}_{\bar{\mathbf{h}}\in E}. \tag{49}$$

特别地，排除一个奇异超平面在这一不等式中只需花费一个负 Ramanujan 项的大小。

对 $\mathbf{h}=p\mathbf{k}$、$p\nmid\mathbf{k}$，改为对 $D=0$ 的每个好射影点的纯量倍数求和。除落在 $\mathbf{k}\cdot\mathbf{c}=0$ 上的点外，所有点都给出因子 $-1$，而落在其上的点给出 $p-1$。总共有 $O(p^4)$ 个点，在任一这样的超平面上有 $O(p^3)$ 个，故 $|T_p(p\mathbf{k})|\ll p^9$。对 $p^2\mid\mathbf{h}$，平凡界为 $O(p^{10})$。在任一类非本原频率处，(49) 右端的 Ramanujan 项非负。

用常数倍的高斯 $\exp(-\pi|\mathbf{c}|^2/Z^2)$ 优控原来的盒。模 $p^2$ 的 Poisson 求和给出因子 $Z^6/p^{12}$ 与对偶高斯 $\exp(-\pi|\mathbf{h}|^2/H^2)$，其中 $H=p^2/Z$。其非负性使单侧估计 (49) 可用。带权的剩余计数把例外频率界为 $O(p^4(1+H/p)^6)$，把 $p$ 可整除者界为 $O((1+H/p)^6)$，把 $p^2$ 可整除者界为 $O(1)$。归一化后，来自这些集合的所有误差为
$$\ll (Z^6/p^{12})\{p^9(1+H/p)^6+p^{10}\}\ll Z^6/p^2+p^3.$$

现在不受限制的 Ramanujan 项分解为六个一维和。记 $U(a)=\sum_n\exp(-\pi n^2/H^2)e_{p^2}(an^3)$。其贡献的绝对值为至多 $(Z^6/p^8)\sum_a^*|U(a)|^6$。这里 $p\asymp L$、$Z^{9/10}\le L\le Z^{4/3}$ 且 $H\gg1$。经典的立方 Weyl 不等式，取精确有理逼近 $a/p^2$，给出
$$\max_a^*|U(a)|^4\ll_\varepsilon Z^\varepsilon(H^4/p^2+H^3+p^2H).$$

部分求和与在 $H\log(2Z)$ 处截断验证了高斯形式。此外，由正交性，
$$p^{-2}\sum_{a\bmod p^2}|U(a)|^2\ll_\varepsilon Z^\varepsilon H,$$
因为每个单位 $n$ 模 $p^2$ 至多有三个立方等价类，而所有非单位合计贡献 $O((1+H\log(2Z)/p)^2)$。代入 $H=p^2/Z$ 可知 Ramanujan 贡献为 $O_\varepsilon(Z^\varepsilon(Z^2p^2+Z^4))$。对素数求和并计入坏剩余，便把大 $L$ 范围界为
$$B(Z,L)\ll_\varepsilon Z^\varepsilon(Z^6/L+Z^5+L^4+Z^2L^3+Z^4L).$$
若 $Z^{9/10}\le L\le Z^{4/3-\eta}$ 且 $\varepsilon$ 相对 $\eta$ 足够小，则每一项都节省 $Z$ 的一个固定幂。这证明了预备范围以及切片估计。

在 $L=Z^{3/2}$ 处，此方法中的项 $Z^2L^3$ 为 $Z^{13/2}$，而例外频率误差 $L^4$ 为 $Z^6$。我们在命题 13.6 之后用四阶矩论证完成命题 13.4 的无条件证明。

在 Hooley 与 Heath-Brown 的 Hasse–Weil 假设下还有一条独立途径。设 $F$ 在半径为 $Y$ 的带号盒中的整数零点个数 $N_F(Y)$ 满足 $N_F(Y)\ll_\varepsilon Y^{3+\varepsilon}$，如 [34, Theorem 1.4]。则对每个固定的 $\eta>0$，同样的筛法节省可保持到 $L\le Z^{3/2-\eta}$。

为验证这一点，保留前述证明中非负的 Fourier 优控，并在应用均值之前对 $p$ 求和单位频率贡献。令 $H=L^2/Z$ 与 $U_s(\alpha)=\sum_{|n|\le s}e^{2\pi i\alpha n^3}$。尺度 $p^2/Z$ 处的高斯和是 $U_s$ 以概率密度 $2\pi s(Z/p^2)^2\exp(-\pi s^2(Z/p^2)^2)$（$s>0$）取的平均。对 $L\le p<2L$，这些密度被尺度 $4H$ 处的密度的一个常数倍所界。由凸性，只需对 $U_s(\alpha)^3$ 在既约分数 $a/p^2$ 处应用加性大筛法。这些分数模一相隔 $\gg L^{-4}$，而该多项式的频率落在 $[-3s^3,3s^3]$ 中。其系数序列的平方范数为 $N_F(s)$，这通过对最后三个变量变号可见。把所得大筛法界对共同的高斯测度积分，给出
$$\sum_{L\le p<2L}\sum_{a\bmod p^2}^*|U(a)|^6\ll_\varepsilon(L^4+H^3)H^{3+\varepsilon}\qquad(H\ge1).$$

这里左端的 $U(a)$ 仍取原来的、依赖于 $p$ 的尺度。对 $L\le Z^{3/2}$ 有 $H^3\le L^4$。乘以 $Z^6/L^8$ 后，在所考虑范围内剩下 $O_\varepsilon(Z^{3+\varepsilon}L^2)$。其余误差为 $O_\varepsilon(Z^\varepsilon(Z^6/L+Z^5+L^4))$。这些估计一直节省到 $Z^{3/2-\eta}$ 的幂。常数随 $\eta$ 减小而变差，端点 $L\asymp Z^{3/2}$ 仍需一个估计。

#### 13.4 在筛的上端计数接触分支（Counting contact branches at the upper end of the sieve）

另一种权重从前述 Fourier 分析中去掉了例外的本原频率。特别地，SF 的顶部范围化为一个六阶矩，且没有额外的 $L^4$ 阶误差。

> **命题 13.5（Proposition 13.5）.** 对 $Z^{9/10}\le L\le Z^{3/2}$，置
> $$U_{p,Z}^\times(a)=\sum_{\substack{n\in\mathbb{Z}\\p\nmid n}}\exp(-\pi Z^2n^2/p^4)e_{p^2}(an^3).$$
> 则
> $$B(Z,L)\ll_\varepsilon Z^\varepsilon(Z^6/L+Z^5+L^{7/2}+ZL^3)+\frac{Z^6}{L^8}\sum_{L\le p<2L}\sum_{a\bmod p^2}^*|U_{p,Z}^\times(a)|^6.$$
> 四个误差项在所述范围内都节省 $Z$ 的一个固定幂。因此，若所示的二重和有一致至任意固定 $Z^{3/2-\eta}$ 到 $Z^{3/2}$ 的界 $\ll L^{8-\delta}$，便会给出 SF 在该部分上的幂节省。对 $B(Z,L)$ 的同一上界在把 $U_{p,Z}^\times$ 换成对所有整数 $n$ 的、不受限制的和 $U_{p,Z}$ 时也成立。

**证明.** 用前面预备论证中的余维二估计，从原来的 $\mathbf{c}$-盒中去掉奇异与坐标为零的剩余。对每个剩下的素数，用模 $p^2$ 的单位 $a,x_1,\ldots,x_5$ 的解的个数优控模 $p^2$ 的好解指示函数：
$$x_1^3+\cdots+x_5^3+1=0,\qquad\mathbf{c}=a(x_1^2,\ldots,x_5^2,1).$$
【译注：原文此处 PDF 排版作“qquadc”无空格，显然为“\qquad \mathbf{c}”的笔误，译文按 $\mathbf{c}=a(\ldots)$ 处理。】 事实上 $a=c_6$，且在模 $p$ 的每个光滑点处，唯一接触方向在剩余域上有理。把其末坐标归一化为 1。具有这些固定剩余的 $c_i/c_6$ 的平方根唯一地提升。$D$ 局部分解为对应的立方的带符号和，这说明它们所选的带符号和模 $p^2$ 为零，因为其他因子都是单位。于是该参数化恰好计数每个原先保留下来的解。它也以非负权重计数某些奇异剩余之上的不同接触分支。

记 $T_p'(\mathbf{h})$ 为此新权重的 Fourier 变换。对 $p\nmid\mathbf{h}$，对一个固定的 $(a,\mathbf{x})$ 剩余的各升链求和，要求 $\sum_{i\le5}h_ix_i^2+h_6=0$ 以及 $h_ix_i=bx_i^2$（$1\le i\le5$，某个模 $p$ 的纯量 $b$）。这些条件可由先变动 $a$、再取 $\sum x_i^3+1=0$ 的切向量得到。由于 $x_i$ 是单位，第一个条件给出 $h_6=b$，其余五个给出 $h_i=bx_i$。因此每个 $h_i$ 都必须是单位。$\mathbf{x}$ 的剩余在存在时唯一，且恰在 $F(\mathbf{h})=0\bmod p$ 时存在。对每个非零纯量剩余，参数有 $p^5$ 个升链。如同在 (49) 中那样，提升接触向量并用 Euler 恒等式可看出：其纯量相位模 $p^2$ 消失恰在 $p^2\mid F(\mathbf{h})$ 之时。于是对纯量剩余求和给出本原频率的精确恒等式
$$T_p'(\mathbf{h})=\mathbf{1}_{p\nmid\prod h_i}\,p^4\sum_{a\bmod p^2}^*e_{p^2}(aF(\mathbf{h})).$$

于是六个高斯的 Fourier 和分解开来，并带有 $p\nmid n$ 的限制。其绝对值的贡献至多为 $(Z^6/p^8)\sum_a^*|U_{p,Z}^\times(a)|^6$。对不受限制的情形，使用 $|U_{p,Z}^\times(a)-U_{p,Z}(a)|\ll1+H/p$，其中 $H=p^2/Z$。每个素数处的附加六阶矩为 $O(p^2(1+H/p)^6)$。乘以 $Z^6/p^8$ 后为 $O(1+Z^6/p^6)$，在求和后被所示的误差吸收。

对 $\mathbf{h}=p\mathbf{k}$、$p\nmid\mathbf{k}$，对纯量求和给出
$$T_p'(p\mathbf{k})=p^5(pN_{\mathbf{k}}-N),$$
其中 $N$ 是三次四重体 $F=0$、所有坐标非零的射影点在 $\mathbb{F}_p$ 上的个数，而 $N_{\mathbf{k}}$ 还要求 $\sum k_ix_i^2=0$。Lang–Weil 估计给出 $N=p^4+O(p^{7/2})$。若
$$\prod_{\emptyset\ne J\subset\{1,\ldots,6\}}\sum_{j\in J}k_j^3\ne0\pmod p,$$
则三次曲面与二次曲面横截相交，因为在奇异交点处它们的梯度会迫使非零的 $x_i$ 成为 $k_i$ 的公共纯量倍，而三次方程恰好给出这样一个消失的子和。该完全交是光滑的、在此维数上几何连通，因而几何不可约。其齐次理想不含线性方程，故去掉坐标墙只花费 $O(p^2)$ 个点。一致有界次数的 Lang–Weil 估计给出 $N_{\mathbf{k}}=p^3+O(p^{5/2})$，从而 $|T_p'(p\mathbf{k})|\ll p^{17/2}$。对任何非零的 $\mathbf{k}\bmod p$，二次曲面不能包含该三次曲面，而维数界给出 $|T_p'(p\mathbf{k})|\ll p^9$。最后 $|T_p'(\mathbf{0})|\ll p^{10}$。

$\mathbf{k}$ 上的高斯尺度为 $H/p=p/Z$，小于 $p$。定义例外 $\mathbf{k}$ 的固定非零多项式在有效盒中有 $O((1+H/p)^5(\log(2Z))^{O(1)})$ 个零点，这由在互异剩余网格上的初等多项式零点界得到。超过 $(1+H/p)\log(2Z)$ 的尾部可忽略。零模与所有 $p^2$ 可整除的频率在带权变换和中花费 $O(p^{10})$。经 Poisson 归一化后，一个素数处的非本原贡献为
$$\ll_\varepsilon\frac{Z^{6+\varepsilon}}{p^{12}}\{p^{10}+p^{17/2}(1+H/p)^6+p^9(1+H/p)^5\}\ll_\varepsilon Z^\varepsilon(Z^6/p^2+p^{5/2}+Zp^2).$$
求和，连同本原频率恒等式与初始结式估计，证明了该命题。 □

#### 13.5 平方模数下的一个加性问题（An additive question at square modulus）

平方除子问题中剩下的那个短和在素数范围的上端有一个有用的等价描述。令 $p>3$、$H=p^2/Z$，并置
$$U(a)=\sum_{p\nmid n}\exp(-\pi n^2/H^2)e_{p^2}(an^3).$$
从 $(\mathbb{Z}/p^2\mathbb{Z})^\times$ 的两个平方类中各取一个 $r$。对每个与 $p$ 互素的整数 $v$ 及每个满足 $3ry^2\equiv-v\pmod{p^2}$ 的 $y\bmod p^2$，给数对 $(v,y)$ 以权 $g(v)=\exp(-\pi v^2/Z^2)$。对 $q=p,p^2$，令 $E_j(Z;q,r)$ 为满足
$$y_1^3+\cdots+y_j^3\equiv y_{j+1}^3+\cdots+y_{2j}^3\pmod q$$
的有序元组上 $2j$ 个权之积的和。当 $Z$ 已明确时我们也写 $E_j(q,r)$。于是对 $j=2,3$，
$$\frac{Z^{2j}}{p^{2j+2}}\sum_{a\bmod p^2}^*|U(a)|^{2j}=\frac12\sum_r\left(E_j(p^2,r)-p^{-1}E_j(p,r)\right). \tag{50}$$

事实上，写 $a=rt^2$ 并模 $p^2$ 补全高斯。在频率 $v$ 处，对原变量在其剩余类的 $p$ 个升链上求和，除 $3ax^2+v=0\pmod p$ 外皆为零。对单位 $x$，这迫使 $p\nmid v$。于是该类模 $p^2$ 有唯一的驻定升链。取 $y=tx$，该完全和变为
$$p\sum_{3ry^2\equiv-v\ (p^2)}e_{p^2}(-2rt^{-1}y^3).$$
Poisson 求和乘以 $H/p^2$ 并提供权 $g(v)$。每个 $a$ 作为 $rt^2$ 出现两次，而 $-2rt^{-1}$ 随 $t$ 恰好遍历一次单位频率。由正交性，对全部频率求和为 $p^2E_j(p^2,r)$，而对 $p$ 的倍数求和为 $pE_j(p,r)$。由于 $H/p=p/Z$，这便证明了 (50)。

在 $L\asymp Z^{3/2}$ 附近，对大 $Z$ 有 $Z<p$。此时每个剩余 $y^3\bmod p$ 的总权为 $O(1)$，因为它至多指定三个 $y\bmod p$ 的剩余，每个又固定 $v\bmod p$，而这样的 $v$ 只有唯一的该根升链。一个模 $p$ 的类中的高斯质量为 $O(1+Z/p)$。总质量为 $O(Z)$，故固定前 $2j-1$ 个数对便给出 $E_j(p,r)\ll Z^{2j-1}$。特别地，$\sum_{L\le p<2L}\sum_r p^{-1}E_3(p,r)\ll Z^5$。于是 $\sum_{L\le p<2L}\sum_r E_3(p^2,r)$ 中低于 $Z^6$ 的幂节省，等价于命题 13.5 在该尺度下单位六阶矩中低于 $L^8$ 的幂节省。在那里 SF 只需其中任一界成立即可。所需的节省（在对数因子范围内）平均到每个素数为低于 $Z^{9/2}$。这一表述保留了原有的相切关系：满足三次关系的元组通过取六个平方给出一个法超平面。所寻求的增益在于这样的平方类落在短区间中的频率。文献 [22] 中研究的模根加性能量在素模数下提供了一个比较。这里根变量上的立方与第二个 $p$ 进数位都进入同余式。

Wang [34, Proposition 9.11] 证明了：四元 Fermat 对偶的平方除子猜想蕴含所有至少四个变量的对角三次曲面的相应猜想。这里四阶矩也识别了尺度以及模 $p$ 约化时损失掉的那部分贡献。对带权剩余 $y^3\bmod p^2$，Young 卷积不等式与质量界 $O(Z)$ 推出
$$E_3(p^2,r)\ll Z^2E_2(p^2,r).$$
因此若对某个 $\eta>0$ 有 $\sum_{p\asymp L,r}E_2(p^2,r)\ll Z^{4-\eta}$，便足以处理 $L\asymp Z^{3/2}$。两个平方类中至少有一个质量为 $\gg Z$，因为每个与 $p$ 互素的 $v$ 都在其中一个类中出现。对 $p$ 个剩余类应用 Cauchy 不等式给出
$$\sum_{L\le p<2L}\sum_r E_j(p,r)\gg_j Z^{2j}/\log L\qquad(j=2,3).$$
于是，即使只保留第一个 $p$ 进数位的最佳估计，也无法通过这一检验给出所需的幂节省。

对 $Z<p$，$E_2(p^2,r)$ 中支撑在可被 $p$ 整除的数对和上的部分为 $O(Z^2)$。事实上，对固定的 $y_1$，条件 $y_1^3+y_2^3=0\bmod p$ 至多允许三个 $y_2$ 剩余。每个固定 $v_2\bmod p$。由于 $Z<p$，其升链 $v_2$ 的总高斯权有界，而对每个这样的 $v_2$，提升该剩余 $y_2$ 是唯一的。相关数对的总质量为 $O(Z)$，其平方界定了能量的这一部分。对端点素数求和后界为 $O(LZ^2)$。对一般的 $Z$，同样的论证给出每个素数 $O(Z^2(1+Z/p)^2)$。

对单位的数对和 $t$，置 $b=-3r$ 与 $\lambda=b^{-3}$ 模 $p^2$。$t$ 处的质量恰等于与 $p$ 互素的整数对 $(v_1,v_2)$ 在下列同余式上按权的个数：
$$(t^2-\lambda(v_1^3+v_2^3))^2=4\lambda^2v_1^3v_2^3\pmod{p^2}. \tag{51}$$
事实上，令 $X_i=y_i^3$，则 $X_i^2=\lambda v_i^3$。反之，置 $X_1=(t^2+\lambda v_1^3-\lambda v_2^3)/(2t)$、$X_2=t-X_1$，该同余式给出所需的两个平方。再由 $y_i=bX_i/v_i$ 恢复唯一的数对，满足 $by_i^2=v_i$ 与 $y_i^3=X_i$。因此剩下的四阶矩关乎曲线 (51) 上短区间计数随 $t$ 在精度 $p^2$ 下遍历单位时的分布。

为作说明，取锐截断 $|v|\le\lfloor p^{2/3}\rfloor$ 与 $r=1$。这些计数可通过提升一个平方根的第一位、并在 $\mathbb{Z}/p^2$ 上对整数重数作卷积来复现。

| $p$ | $\lfloor p^{2/3}\rfloor$ | 根对 | $E_2(p^2,1)$ | $E_3(p^2,1)$ |
|---|---|---|---|---|
| 499 | 62 | 124 | 47148 | 43547740 |
| 743 | 82 | 164 | 81708 | 100896080 |
| 1009 | 100 | 220 | 147036 | 269787280 |

该计算覆盖了单个素数以及一致区间权重。用这一途径证明 SF 需要一个在素数范围上端一致成立的均值估计。

> **命题 13.6（Proposition 13.6）.** 在 $L\asymp Z^{3/2}$ 处，$\sum_{p\asymp L}\sum_r E_2(p^2,r)$ 中使四个非零整数 $v_i$ 在 $\mathbb{Q}^\times/\mathbb{Q}^{\times2}$ 中线性相关的那些项贡献 $O_\varepsilon(Z^{7/2+\varepsilon})$。四变量对偶形式在 $\mathbb{Z}$ 上为零的那部分满足同样的估计。因此四阶矩判据中只剩独立的平方类。

**证明.** 在 $W=Z\log(2Z)$ 处截断高斯，误差为 $O_A(Z^{-A})$，对任意固定的 $A$。被略去的质量可通过不计同余式而对四个权重求和来界定，因为对固定的 $p,r$，每个单位 $v_i$ 至多有两个根。定义十二次整系数多项式
$$D_4(\mathbf{v})=\prod_{\epsilon_2,\epsilon_3,\epsilon_4=\pm1}\left(\sqrt{v_1^3}+\epsilon_2\sqrt{v_2^3}+\epsilon_3\sqrt{v_3^3}+\epsilon_4\sqrt{v_4^3}\right).$$
独立的变号使该乘积不变。因此它是 $v_i$ 的多项式，且与分支无关。每个能量元组都满足 $p^2\mid D_4(\mathbf{v})$：代入 $v_i=-3ry_i^2$ 并利用齐性与三次关系即可。

若 $D_4(\mathbf{v})\ne0$，则整除其值的二进范围素数只有 $O(1)$ 个，因为 $|D_4(\mathbf{v})|\ll W^{12}$。每个这样的素数允许所有分支的 $O(1)$ 种选择。线性相关给出 $j$ 个坐标的一个非空子集，其乘积为有理平方。其绝对值为整数平方 $m^2\le W^j$。对固定的 $m$，由除数界有 $O_\varepsilon(W^\varepsilon)$ 种分解为 $j$ 个带符号整数的有序分解。该子集的总贡献为 $O_\varepsilon(W^{4-j/2+\varepsilon})$。

若 $D_4(\mathbf{v})=0$，写 $v_i=d_in_i^2$，其中 $d_i$ 为带符号的无平方因子整数、$n_i\ge1$。来自不同有理平方类的平方根线性无关，这可对其在 $\mathbb{Q}$ 上的多二次扩域施加特征投影看出。因此 $v_i^{3/2}$ 的消失带符号和分裂为若干 $d_i$ 相同的块，每块大小至少二。两个大小为二的块迫使每块内两个 $n_i$ 相等，并允许 $O(W^2)$ 个向量。单个块要求 $\sum_i\epsilon_in_i^3=0$。对 $1\le n_i\le T$，每个符号模式有 $O_\varepsilon(T^{2+\varepsilon})$ 个解。当两种符号都出现时，可把一对同号项放在一边并固定其余两个变量；正整数 $m$ 表为 $a^3+b^3$ 的方式有 $O_\varepsilon(m^\varepsilon)$ 种，因为 $a+b$ 整除 $m$，其值又确定了关于 $a,b$ 的二次方程。全同号的模式不贡献。对公共的带符号无平方因子 $d$ 求和 $T=(W/|d|)^{1/2}$ 给出 $O_\varepsilon(W^{1+\varepsilon})$。于是整数零那部分有 $O(W^2)$ 个向量，每个在素数、分支上贡献 $O(L)$。两部分都满足所述界。 □

**命题 13.4 证明的完成.** 令 $Z^{9/10}\le L\le Z^{3/2}$。我们使用全部单位分子。在前述高斯截断之后有 $O(W^4)$ 个四元组。每个满足 $D_4(\mathbf{v})\ne0$ 的四元组对 $O(1)$ 个素数 $p\asymp L$ 有贡献，因为 $0<|D_4(\mathbf{v})|\ll W^{12}$ 且 $p^2$ 整除它。$O(W^2)$ 个整数零点中的每一个可对 $O(L)$ 个素数有贡献。对每个素数有两个平方类，且每个四元组只有有界多个根选择。于是取 $j=2$，由 (50) 并利用 $L\le Z^2$ 得到
$$\sum_{L\le p<2L}\sum_{a\bmod p^2}^*|U_{p,Z}^\times(a)|^4\ll_\varepsilon (L/Z)^4L^2(Z^{4+\varepsilon}+LZ^{2+\varepsilon})\ll_\varepsilon L^6Z^\varepsilon.$$
上面所用的经典 Weyl 不等式在此范围中对每个单位 $a$ 都成立。去掉 $p$ 的倍数花费 $O(1+H/p)$。取 $H=p^2/Z$，这给出
$$\max_a^*\frac{|U_{p,Z}^\times(a)|^4}{p^4}\ll_\varepsilon Z^\varepsilon\left(\frac{p^2}{Z^4}+\frac{p^2}{Z^3}+\frac1Z+p^{-4}+Z^{-4}\right).$$
对此界取平方根并应用四阶矩，得到
$$\sum_{L\le p<2L}\sum_{a\bmod p^2}^*|U_{p,Z}^\times(a)|^6\ll_\varepsilon Z^\varepsilon L^8(L/Z^{3/2}+Z^{-1/2}).$$
在命题 13.5 中，其余各项在整个范围内为 $O_\varepsilon(Z^{11/2+\varepsilon})$。这证明了所述的 $Z^\varepsilon(Z^{9/2}L+Z^{11/2})$ 界。对较小的 $L$，切片估计为 $O(Z^6L^{-1/9})$。对固定的 $\eta>0$ 与 $L\le Z^{3/2-\eta}$，在上部范围取 $\varepsilon<\min(\eta,1/2)/2$ 便得到所需的 $L$ 的幂。

在 $L\asymp Z^{3/2}$ 处，这一无条件估计允许一个 $Z^{6+\varepsilon}$ 阶的项。那里的幂节省，或者一个随 $\eta$ 趋于零而一致成立的单一指数，仍未解决。

#### 13.6 平方除子筛中邻近的可因子分解分母（Nearby factorable denominators in the square-divisor sieve）

在筛的上端，一个既约分母 $p^2$ 落在立方和的经典 Weyl 范围内。第二个有理逼近的分母可以有三个互素因子，从而可用 Heath-Brown 的估计 [18, Theorem 2]。下述结果刻画出这一途径仍可能遇到 Weyl 指数的那些频率。

置 $Q=p^2$、$u=10^{-6}$ 与 $M=\lfloor Q^{1/1000}\rfloor$。令 $\mathcal{D}(Q)$ 由这样的整数 $q=q_1q_2q_3$ 组成：
$$Q^{2/7}<q_1\le2Q^{2/7},\qquad Q^{5/21}<q_2\le2Q^{5/21},\qquad Q^{10/21-u}<q_3\le2Q^{10/21-u},$$
其中 $q_1,q_2$ 为素数，$q_3$ 无平方因子，且各因子两两互素。称单位 $a\bmod Q$ 为例外分子，若区间 $[1,M]$ 完全错过了所有 $q\in\mathcal{D}(Q)$ 对应的剩余 $aq\bmod Q$。

> **命题 13.7（Proposition 13.7）.** 对所有充分大的 $p$，例外分子有 $O(Q^{1-10^{-5}})$ 个。若 $p\le2Z^{3/2}$ 且 $a$ 非例外，则 13.5 节中的单位高斯立方和 $U(a)$ 满足 $|U(a)|\ll p^{1-u/4}$，且对 $H=Q/Z\ge1$ 一致成立。于是对 $Z^{7/5}\le L\le Z^{3/2}$ 有
> $$\sum_{L\le p<2L}\ \sum_{\substack{a\bmod p^2\ \text{单位}\\a\ \text{非例外}}}|U(a)|^6\ll_\varepsilon L^{8-u/2+\varepsilon}.$$

**证明.** 给每个分母以权 $w(q)$，等于它按所示类型分解的方式数。当 $Q$ 充分大时所有这些分母都小于 $Q$。记 $A=\sum w(q)=Q^{1-u+o(1)}$。素数定理与初等无平方因子密度估计给出下界，因为从第三个区间中剔除 $q_1$ 或 $q_2$ 的倍数，每个素数对花费 $O(q_3/q_2+q_3/q_1+1)$，这里的 $q_3$ 指其尺度。又由除数界有 $\sum w(q)^2\ll_\varepsilon AQ^\varepsilon$。把 $w$ 视为模 $Q$ 的单位群 $G$ 上的函数。对 $G$ 的每个非主特征 $\chi$，
$$|\widehat{w}(\chi)|\ll AQ^{-1/30}. \tag{52}$$
对本原特征，使用长度为 $B$ 的区间上的 $r=2$ Burgess 估计 $\ll_\varepsilon B^{1/2}Q^{3/16+\varepsilon}$ [7]。非本原非主特征来自模 $p$ 的特征，同样的估计以较小的模数适用。把无平方因子示性函数写为 $\sum_{d^2\mid n}\mu(d)$。取 $Y=Q^{10/21-u}$，$d\le Q^{1/25}$ 的项贡献 $\ll_\varepsilon Y^{1/2}Q^{3/16+\varepsilon}$，而 $d>Q^{1/25}$ 花费 $O(YQ^{-1/25}+\sqrt Y)$。被剔除的两个素数中任一个的倍数都由前面的初等界覆盖。对两个素数坐标求和便证明了 (52)。

令 $J$ 为 $G$ 中 $[1,M]$ 的示性函数，并置 $R(a)=\sum_qw(q)J(aq)$。它在 $G$ 上的均值为 $\mu=AM/|G|$。Parseval 给出
$$\frac1{|G|}\sum_{a\in G}\frac{|R(a)-\mu|^2}{\mu^2}=\frac1{A^2M^2}\sum_{\chi\ne1}|\widehat{w}(\chi)|^2|\widehat{J}(\chi)|^2.$$
满足 $|\widehat{J}(\chi)|\le M^{99/100}$ 的特征贡献 $O_\varepsilon(Q^{u+\varepsilon}M^{-1/50})$。剩下 $O_\varepsilon(Q^{0.022+\varepsilon})$ 个特征。事实上，999 个不超过 $M$ 的整数之积都小于 $Q$，故由正交性与除数界有 $\sum_\chi|\widehat{J}(\chi)|^{1998}\ll_\varepsilon Q^{1+\varepsilon}M^{999}$。由 Markov 不等式得到所述计数。它们的归一化贡献由 (52) 为 $O_\varepsilon(Q^{0.022-2/30+\varepsilon})$。取 $\varepsilon>0$ 足够小即证得第一个断言。

对非例外的 $a$，写 $aq-bQ=h$，$1\le h\le M$。约化 $b/q$ 去掉 $g=(b,q)\mid h$。两个素数 $q_1,q_2$ 都超过 $M$，故约化后的分母有相同的两个素因子与第三个因子 $q_3/g$，后者仍无平方因子。记 $q'=q/g$，并写 $q_3'=q_3/g$。先考虑长度 $Q^{2/3-u/3}\le t\le CQ^{2/3}\log Q$（$C$ 固定）处的锐和 $S(a/Q,t)=\sum_{n\le t}e_Q(an^3)$。此时 $t\le q'\le t^{3/2}$ 且 $t\le\min(q_1q_3',q_2q_3')$。Heath-Brown 定理给出
$$|S(a/Q,t)|\ll_\varepsilon\left(1+\frac{t^3h}{Qq}\right)Q^\varepsilon\left(t^{1/2}q_1^{1/2}+t^{1/4}(q'q_2)^{1/4}+t^{1/4}(q')^{1/4}(q_3')^{1/8}\right).$$
括号中的三项都 $\ll_\varepsilon Q^{10/21+\varepsilon}$，逼近因子 $\ll_\varepsilon Q^{1/1000+u+\varepsilon}$，故整个表达式为 $O(Q^{0.48})$。对较小的 $t$，精确分数 $a/Q$ 的普通立方 Weyl 不等式给出
$$|S(a/Q,t)|\ll_\varepsilon Q^\varepsilon\left(tQ^{-1/4}+t^{3/4}+t^{1/4}Q^{1/4}\right)\ll Q^{1/2-u/8}.$$
这里 $H\le2^{2/3}Q^{2/3}$，故部分求和把这些界用于高斯。去掉 $p$ 的倍数花费 $O(1+H/p)$。这便证明了所述的界。 □

命题 13.4 证明完成处的全单位四阶矩为 $O_\varepsilon(L^6Z^\varepsilon)$。把它乘以这些分子上逐点界的平方，便证明了那个六阶矩估计。

因此命题 13.5 中未解决的那部分贡献可限制到这样的分子上：对每个 $1\le h\le M$，剩余 $ha^{-1}$ 都避开所指出的三因子集合。对该例外集的大小估计关乎计数测度。余下的筛法问题关乎其四次方权重。

#### 13.7 倒数系数均值的素数项（The prime terms of the reciprocal-coefficient mean）

记 $V$ 为 Fermat 三次四重体、$D=F^\vee$，并令 $\mu_{\mathbf{c}}(n)$ 为 $1/L(s,V_{\mathbf{c}})$ 的系数，其中中间上同调已归一化为权零。Wang 光滑均方中的素数项满足如下无条件界。

> **命题 13.8（Proposition 13.8）.** 对 $2\le M\le Z$ 与任意系数 $|b_p|\le1$，
> $$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\sum_{M\le p<2M}b_p\mu_{\mathbf{c}}(p)\right|^2\ll Z^6M.$$

对 [34, Conjectures 6.4, 6.7] 中 $\Phi_{\mathbf{c},1}$ 的素数系数，同样的估计成立。

**证明.** 略去 $V$ 的有限多个坏约化素数。在 $\mathbb{F}_p^6$ 上置
$$f_p(\mathbf{c})=p^{-3/2}\sum_{\mathbf{x}\in V(\mathbb{F}_p)}(\mathbf{1}_{\mathbf{c}\cdot\mathbf{x}=0}-1/p).$$
对 $p\nmid D(\mathbf{c})$，光滑三维簇的迹公式给出 $\mu_{\mathbf{c}}(p)=f_p(\mathbf{c})+O(p^{-1/2})$：射影空间部分的贡献为 $\#\mathbb{P}^3(\mathbb{F}_p)$，且 $\#V(\mathbb{F}_p)=\#\mathbb{P}^4(\mathbb{F}_p)+O(p^2)$。$\Phi_{\mathbf{c},1}$ 的归一化素数系数与 $\mu_{\mathbf{c}}(p)$ 也相差 $O(p^{-1/2})$。这些误差对每个 $\mathbf{c}$ 之和为 $O(\sqrt M)$。

先以 $f_p$ 在整个盒上界定均方。置 $W_0(\mathbf{x})=e^{6\pi}e^{-\pi\|\mathbf{x}\|_2^2}$，它在 $[-1,1]^6$ 上至少为 1。把整个非负量 $|\sum_pb_pf_p(\mathbf{c})|^2$ 乘以 $W_0(\mathbf{c}/Z)$，对 $\mathbf{c}\in\mathbb{Z}^6$ 求和，再展开，使用精确的 Fourier 恒等式
$$f_p(\mathbf{c})=p^{-5/2}\sum_{\substack{\mathbf{h}\bmod p,\ \mathbf{h}\ne0\\F(\mathbf{h})=0}}e_p(\mathbf{c}\cdot\mathbf{h}).$$
共有 $O(p^5)$ 个频率，故 Parseval 给出 $\sum_{\mathbf{c}\bmod p}|f_p(\mathbf{c})|^2\ll p^6$。模 $p$ 的任一剩余类上的高斯质量为 $O((1+Z/p)^6)$；由于 $p\le2Z$，每个带权对角元给出 $O(Z^6)$。对不同的 $p,q$，Fourier 项由整数向量 $\mathbf{t}\equiv q\mathbf{h}-p\mathbf{k}\pmod{pq}$ 参数化。这样的向量至多指定一对频率，且必须满足 $pq\mid F(\mathbf{t})$。零向量不可能出现。由 Poisson 求和，非对角贡献的绝对值为至多
$$\ll Z^6M^{-5}\sum_{p\ne q}\sum_{\substack{\mathbf{t}\ne0\\pq\mid F(\mathbf{t})}}\exp(-c\|\mathbf{t}\|^2/T^2),\qquad T=M^2/Z.$$
对 $F(\mathbf{t})\ne0$ 与 $\|\mathbf{t}\|\le2^jT$，由于 $T\le M$，整除 $F(\mathbf{t})$ 的有序素数对至多有 $O((1+j)^2)$ 个。所得和连同前面的因子为 $O(Z^6M^{-5}T^6)$，其中在 $T<1$ 时也用高斯衰减。这是 $O(M^7)$。在 $F(\mathbf{t})=0$ 处，Hua 八阶矩与四阶矩给出，只要该球半径至少为一，其中非零整数向量至多有 $O_\varepsilon((2^jT)^{7/2+\varepsilon})$ 个。对 $T\ge1$ 总贡献为 $O_\varepsilon(Z^6M^{-3}T^{7/2+\varepsilon})$，而对 $T<1$ 可取 $T$ 的任意高次幂。于是这些项也贡献 $O(Z^6M)$。

剩下的要在截面的坏素数处作比较。对 $\mathbf{c}\not\equiv0\pmod p$，每个超平面截面至多有孤立奇点，因为 Gauss 映射 $[x_i]\mapsto[x_i^2]$ 的纤维有限。奇异完全交的点计数界 [20] 在那里给出 $f_p(\mathbf{c})\ll\sqrt p$。在 $\mathbf{c}\equiv0\pmod p$ 处有 $f_p(0)\ll p^{5/2}$。实际的归一化局部系数在所有情形下都由 [34, (3.2)–(3.3)] 所界。因此坏素数处的修正被
$$C(\sqrt M\,\mathbf{1}_{p\mid D(\mathbf{c})}+M^{5/2}\mathbf{1}_{p\mid\mathbf{c}})$$
所界。若 $2M\le\sqrt Z$，对 $p$ 以及对不同素数的 $pq$ 作完全剩余计数，给出 $\#\{\mathbf{c}:p\mid D(\mathbf{c})\}\ll Z^6/p$ 与双素数界 $\ll Z^6/(pq)$。这里 $D$ 模 $p$ 有 $O(p^5)$ 个零点。对坐标可除性指示函数，在同样的界中使用 $p^6$ 与 $(pq)^6$。展开平方后，它们的总和为 $O(Z^6M)$。在互补范围内，每个满足 $0<|D(\mathbf{c})|\ll Z^{\deg D}$ 的 $\mathbf{c}$ 在 $[M,2M)$ 中只有 $O(1)$ 个素因子。Cauchy 不等式于是把修正归结为同样的单素数计数，而后者对 $p\le2Z$ 仍成立。 □

Wang 猜测的 $\Phi_{\mathbf{c},1}$ 光滑均值可到 $N=Z^3$，且包含合数指标。在非对角计算中，无限制的几何迹在原点处等于 $f_p(0)\asymp p^{5/2}$。带正的素数权重时，这一单个被排除的向量已对扩展均值贡献 $M^7/(\log M)^2$ 阶的量。超出盒尺度的估计必须在取 Fourier 绝对值之前去掉这种集中。

#### 13.8 倒数均值中的粗糙模数（Rough moduli in the reciprocal mean）

素数均值可推广到所有具有大素因子的模数，包括素数幂。写 $P^-(1)=\infty$，并令 $P^-(n)$ 为 $n>1$ 的最小素因子。令 $a_{\mathbf{c}}(n)$ 表示 $\mu_{\mathbf{c}}(n)$ 或 [34, (1.6)] 中 $\Phi_{\mathbf{c},1}$ 的系数。

> **定理 13.9（Theorem 13.9）.** 对每个固定的 $0<\eta<1$、$2\le M\le Z$ 与 $|b_n|\le1$，
> $$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\sum_{\substack{M\le n<2M\\P^-(n)\ge Z^\eta}}b_na_{\mathbf{c}}(n)\right|^2\ll_\eta Z^6M.$$

**证明.** 可取 $Z$ 相对 $\eta$ 充分大，使这些粗糙素数对 $V$ 都是好约化。对无平方因子 $n$ 置 $f_n=\prod_{p\mid n}f_p$，其中 $f_p$ 如命题 13.8 的证明中所定义。先考虑整数仿射算术级数 $\mathbf{c}=\mathbf{a}+d\mathbf{z}$。对 $\mathbf{a},d$、$1\le B\le X\le2Z$ 与 $|u_n|\le1$ 一致地，我们断言
$$\sum_{\|\mathbf{z}\|_\infty\le X}\left|\sum_{\substack{B\le n<2B,\ n\ \text{无平方因子}\\(n,d)=1,\ P^-(n)\ge Z^\eta}}u_nf_n(\mathbf{a}+d\mathbf{z})\right|^2\ll_\eta X^6B. \tag{53}$$
该断言允许边与 $X$ 相当的盒，以及下端点介于 $1/2$ 与 $1$ 之间的区间。对每个 $p$，$|f_p|^2$ 的均值为 $p^{-5}\#\{\mathbf{h}\ne0:F(\mathbf{h})=0\}=1+O(p^{-2})$（由光滑射影计数可得）。它界定了 $|f_p|^2$ 的所有归一化 Fourier 系数的绝对值。于是这些界在任意素数集上的乘积有界。在展开之前用 $W_0(\mathbf{z}/X)$ 优控 (53) 中完整的非负平方。由于 $(n,d)=1$，该算术级数置换模 $n$ 的类，完全平方和为 $O(n^6)$。每个类上的高斯质量为 $O((1+X/n)^6)$。因 $n\le2X$，完成后的对角为 $O(X^6B)$。平移盒的中心不改变以上任一个界。

对不同 $n,m$，写 $g=(n,m)$、$n=gu$、$m=gv$、$Q=B/g$，故 $u,v\asymp Q$。在 $g$ 的素因子处取前面关于 $|f_p|^2$ 的 Fourier 系数的界。在 $uv$ 的每个素因子处，归一化 Fourier 系数在 $F$ 的非零零点上为 $p^{-5/2}$，在其余处为零。算术级数中的平移引入绝对值为 1 的相位，其伸缩以纯量置换这些频率。对带权项应用 Poisson 求和，把非对角协方差的绝对总和界为
$$X^6\sum_gQ^{-5}\sum_{u,v}\sum_{\substack{\mathbf{t}\in\mathbb{Z}^6\setminus\{0\}\\uv\mid F(\mathbf{t})}}\exp(-c\|\mathbf{t}\|^2/T^2),\qquad T=B^2/(gX).$$
事实上周期为 $guv$，且每个 $\mathbf{t}$ 唯一确定所有局部频率。至少有一个素数只属于 $n,m$ 中的一个，故 $\mathbf{t}=0$ 不贡献。这里 $u,v$ 互素，所示的所有除子都是 $Z^\eta$-粗糙的。当 $0<|F(\mathbf{t})|\ll(2^jT)^3$ 时，合格的有序对 $(u,v)$ 至多 $\exp(O_\eta(1+j))$ 个：把整除 $F(\mathbf{t})$ 的每个粗糙素数分配给 $u$、$v$ 或两者皆不。高斯因子吸收此界。非零值的贡献至多为
$$\ll_\eta X^6\sum_gQ^{-5}T^6\ll_\eta B^7\sum_{\substack{g\le2B\\P^-(g)\ge Z^\eta}}1/g\ll_\eta B^7.$$
对最后这个和，Euler 乘积由 Mertens 定理在 $[Z^\eta,4Z]$ 上界定。当 $T<1$ 时，同一格点高斯界由远离原点的指数衰减同样有效。

当 $F(\mathbf{t})=0$ 时，六阶矩把高斯计数界为 $O(T^{7/2+1/4})$（$T\ge1$），而在 $T<1$ 时可由 $T$ 的任意高次幂界定。对每个 $g$ 有 $O(Q^2)$ 对 $u,v$。由于 $T\le Q$ 且 $Q\ge1/2$，贡献为 $\ll X^6\sum_{g\le2B}(B/g)^{3/4}\ll X^6B$。这证明了 (53)。

在截面的好素数处，迹公式给出 $a_{\mathbf{c}}(p)=f_p(\mathbf{c})+h_p$，其中 $h_p$ 与 $\mathbf{c}$ 无关，且 $h_p=O(p^{-1/2})$。对两种系数选择都成立，因为它们在 $p$ 处的差与 $\mathbf{c}$ 无关。[34, (3.2)–(3.3)] 中的局部权界与上面所用的奇异点计数界给出
$$a_{\mathbf{c}}(p)=f_p(\mathbf{c})+h_p+e_p(\mathbf{c}),\qquad|e_p(\mathbf{c})|\ll\sqrt p\,\mathbf{1}_{p\mid D(\mathbf{c})}+p^{5/2}\mathbf{1}_{p\mid\mathbf{c}}.$$
置 $e_1=1$，并对无平方因子 $s$ 置 $e_s=\prod_{p\mid s}e_p$。在 $D(\mathbf{c})\ne0$ 处满足 $e_s(\mathbf{c})\ne0$ 的粗糙无平方因子 $s$ 只有 $O_\eta(1)$ 个，因为 $|D(\mathbf{c})|\ll Z^{\deg D}$。先用 $f_p+e_p$ 展开无平方因子乘积。在这个有界的 $s$ 集合上用 Cauchy 不等式，把所求的平方均值归结为
$$\ll_\eta\sum_s\sum_{D(\mathbf{c})\ne0}|e_s(\mathbf{c})|^2\left|\sum_{r\asymp M/s}u_{sr}f_r(\mathbf{c})\right|^2,$$
其中 $r$ 无平方因子、粗糙且与 $s$ 互素，$s$ 无平方因子且粗糙。在每个模 $s$ 的剩余类上，用前面指示函数优控的平方之积来界定 $|e_s|^2$。由中国剩余定理，它们在各类上的和至多为 $C^{\omega(s)}s^6$：对素数 $p$，判别式有 $O(p^5)$ 个零点，而全零类的权为 $O(p^5)$。于是对每个类以 $X\asymp Z/s$ 应用 (53)，每个 $s$ 花费 $\ll_\eta Z^6(M/s)C^{\omega(s)}$。这些粗糙的 $s\le2M$ 上 $C^{\omega(s)}/s$ 之和只依赖于 $\eta$ 而有界。阶为一的端点尺度由 (53) 中的单项界覆盖。

现在可以恢复常数 $h_p$：对它们的无平方因子乘积 $h_t$ 作展开。由同一有界 Euler 乘积，Minkowski 不等式在均值的平方根中花费因子 $\sum_t|h_t|/\sqrt t\ll_\eta1$。这建立了无平方因子模数的结论，且对系数可加任意进一步的支撑限制。最后把每个 $n=br$ 唯一地分解，其中 $b$ 平方满、$r$ 无平方因子且 $(b,r)=1$。对粗糙的 $n\le2Z$，由一致局部权界与 Euler 因子的有界次数有 $|a_{\mathbf{c}}(b)|\ll_\eta1$。最后应用一次 Minkowski 不等式花费
$$\sum_{\substack{b\le2M\ \text{平方满}\\P^-(b)\ge Z^\eta}}b^{-1/2}\le\prod_{Z^\eta\le p\le2M}\left(1+\frac{p-1}{1-p^{-1/2}}\right)\ll_\eta1.$$
这完成了证明。 □

> **定理 13.10（Theorem 13.10）.** 存在绝对常数 $C$，使得对 $2\le M\le Z$ 与 $|b_n|\le1$，完整无限制的短均值满足
> $$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\sum_{M\le n<2M}b_na_{\mathbf{c}}(n)\right|^2\ll Z^6M(\log(2Z))^C.$$

**证明.** 我们给出替代前述证明中“粗糙性”的两个估计。首先，对每个固定的 $A$ 存在 $C_A$，使
$$\sum_{\substack{\|\mathbf{t}\|_\infty\le T\\F(\mathbf{t})\ne0}}\tau(|F(\mathbf{t})|)^A\ll_A T^6(\log(2T))^{C_A}\qquad(T\ge1). \tag{54}$$
对 $1\le k\le6T^3$ 有 $\tau(k)^A\ll_A\sum_{d\mid k,\ d\le T}\tau(d)^{B_A}$，其中常数 $B_A$。事实上，超过 $T$ 的素因子在 $T\ge2$ 时贡献有界因子。把其余素因子连同重数依次分成乘积至多 $T$ 的极大块。两个相邻块的乘积超过 $T$，故块的个数有界。$\tau$ 的次可乘性便证明了该断言。$F$ 模 $d$ 的零点个数为 $O(d^5)$。在 $p>3$ 处非零零点光滑地提升，在第一层有 $p^5+O(p^3)$ 个本原解。若所有坐标都被 $p$ 整除，提出 $p$ 会把层数降三。在零点数与 $p^{5j}$ 的比值中，这一项对 $j\ge3$ 有乘子 $p^{-3}$，从而在每一层给出局部界 $1+O(p^{-2})$。在 $p=3$ 处，固定模三的一个单位坐标。它在 $x=r+3z$ 上的立方为 $r^3+9(r^2z+3rz^2+3z^3)$，其中括号内的表达式在每一层都是置换。这便一致地界定了本原局部比值；同样的伸缩也界定完整比值。在 $p=2$ 处，每个模二的非零解都有一个单位偏导数。其光滑提升连同零剩余的同一深度三递推，在所有深度给出有界比值（前两层是有限的）。把模 $d\le T$ 的盒补全，并按其 Euler 乘积对 $\tau(d)^{B_A}/d$ 求和，便证明了 (54)。

在 (53) 中，$F(\mathbf{t})\ne0$ 时可能的数对 $u,v$ 的个数由 $\tau(|F(\mathbf{t})|)^2$ 界定。用 (54) 与 $\sum_{g\le2B}1/g\ll\log(2B)$，便得到同样的估计，只是右端多一个 $\log(2Z)$ 的固定幂，且不再要求素因子的下界。$F(\mathbf{t})=0$ 处的论证已经对所有 $g$ 求和。

其次，前述证明的局部误差满足
$$\sum_{a\bmod p}\ \sup_{\substack{\mathbf{c}\equiv a\ (p)\\D(\mathbf{c})\ne0}}|e_p(\mathbf{c})|^2\ll p^5. \tag{55}$$
在 $\mathbb{A}^6$ 中一个余维至少二的闭子集之外，对偶簇的一个点给出只有一个通常二重点、没有其他奇点的截面。为看清这一点，去掉对偶簇的奇异轨迹及其与坐标超平面的交。Gauss 对偶在那里给出唯一的接触点。若其坐标全非零，则 $F$ 的对角 Hessian 非退化，且在其切超平面上的根空间正是接触直线，从而证明了通常性。这些陈述在所有充分大的特征下成立。由唯一性，接触点在 $\mathbb{F}_p$ 上有理。从该点作投影，把截面写成 $x_0Q_2(\mathbf{x})+Q_3(\mathbf{x})=0$，其中 $Q_2$ 是 $\mathbb{P}^3$ 中的光滑二次曲面。曲线 $C=(Q_2=Q_3=0)$ 是光滑的：其两个梯度之间的一个线性依赖会给出原截面的第二个奇点。作为完全交它几何连通，因而几何不可约，且亏格为四。对投影直线上的点计数恰好给出
$$1+\#\mathbb{P}^3(\mathbb{F}_p)-\#Q_2(\mathbb{F}_p)+p\#C(\mathbb{F}_p)=\#\mathbb{P}^3(\mathbb{F}_p)+O(p^{3/2}).$$
因此 $e_p=O(1)$ 在通常单节点轨迹上成立，而该轨迹有 $O(p^5)$ 个点。在对偶的其余 $O(p^4)$ 个非零剩余向量上有 $e_p=O(\sqrt p)$，由孤立奇点处的界得到。原点到平方的贡献为 $O(p^5)$。这证明了 (55)。

对一个固定的非奇异截面，对前述证明中的除子和应用带权 Cauchy，权取 $1/s$：$\sum_{s\mid D(\mathbf{c})}1/s\ll\log(2Z)$。互补的权 $s$ 由 (55) 偿付：模 $s$ 的各剩余类上的平方优控之和现在至多为 $C^{\omega(s)}s^5$ 而非 $C^{\omega(s)}s^6$。剩下的和 $\sum_{s\le2M}C^{\omega(s)}/s$ 贡献对数的一个幂。恢复确定性素数项与平方满部分会经由同样的 Euler 乘积再花费固定的对数幂，因为 $a_{\mathbf{c}}$ 的所有素数幂系数都一致有界：倒数局部因子是次数固定、倒数根有界的多项式。有限多个被排除的素数也可以用有界代价分离出来。这证明了该定理。 □

#### 13.9 盒尺度以下的一个无对数均值（A log-free mean below the box scale）

Wang 的 $\Phi_{\mathbf{c},1}$ 中的两个修正控制来自素数平方与素数处均值的贡献。记其系数为 $A_{\mathbf{c}}(n)$。

> **定理 13.11（Theorem 13.11）.** 固定 $0<\sigma<1$。对任意 $|b_n|\le1$ 与 $2\le M\le Z\exp(-(\log(2Z))^\sigma)$ 有
> $$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\sum_{M\le n<2M}b_nA_{\mathbf{c}}(n)\right|^2\ll_\sigma Z^6M.$$

**证明.** 对所有充分大的素数置 $G_{p,0}=1$、$G_{p,1}=f_p$；对 $e\ge2$，令 $G_{p,e}$ 在好约化剩余类上等于 $A_{\mathbf{c}}(p^e)$，在其余处为零。这些函数只依赖于 $\mathbf{c}\bmod p$。存在固定的 $R$，使 $G_{p,e}$ 与 $A_{\mathbf{c}}(p^e)$ 在 $e>R$ 时为零；$e\ge2$ 的那些一致有界。写 $G_n=\prod_{p^e\|n}G_{p,e}$。对剩余向量取期望，有
$$\mathbb{E}G_{p,1}=0,\qquad\mathbb{E}|G_{p,1}|^2=1+O(p^{-2}),\qquad\mathbb{E}G_{p,2}=O(p^{-1}). \tag{56}$$
只有最后一个断言需要额外输入。[34] 的 (6.5)–(6.10) 是无条件有限域估计。无限制倒数在 $p^2$ 处的均值为 $1+O(p^{-1})$，通过零延拓限制到好约化时也是如此。因子 $1/\zeta(2s)$ 减去好约化概率 $1+O(p^{-1})$。$1/L(s,V)$ 的平移贡献 $O(p^{-1})$，因为其素数系数为 $O(p^{-1/2})$，而无限制倒数的受限素数均值为 $O(p^{-1/2})$。

我们断言：$G_n$ 在算术级数 $\mathbf{c}=\mathbf{a}+d\mathbf{z}$（$\|\mathbf{z}\|_\infty\le X$）上满足一个无对数几何均值，其中 $n\asymp B$ 与 $d$ 互素、$B\ge1/2$，只要 $1\le X\ll Z$ 且 $X/B\gg\exp(\frac13(\log(2Z))^\sigma)$。其界为 $O_\sigma(X^6B)$，对算术级数与有界系数一致。展开前，先用在整个格点上插入 $W_0(\mathbf{z}/X)$ 的办法优控整个平方多项式。平移给出单位相位，与 $d$ 互素的伸缩置换剩余。我们估计所得带权 Fourier 贡献的绝对值。

对零 Fourier 模，置 $m_p(e,f)=|\mathbb{E}G_{p,e}\overline{G_{p,f}}|$。令 $h_p(e,f)=m_p(e,f)$，但 $h_p(1,1)=\max(0,m_p(1,1)-1)$。则
$$m_p(e,f)\le\sum_{j=0}^{\min(e,f)}h_p(e-j,f-j),\qquad\prod_p\sum_{e,f\ge0}\frac{h_p(e,f)}{p^{(e+f)/2}}<\infty.$$
事实上 (56) 处理了 $e+f\le2$，而更高项有界且总次数至少为三。以 $h(u,v)=\prod_ph_p(v_p(u),v_p(v))$，$n,m\asymp B$ 上完全绝对均值的二重和至多为
$$\sum_{u,v}h(u,v)\#\{j:ju,jv\asymp B\}\ll B\sum_{u,v}\frac{h(u,v)}{\sqrt{uv}}\ll B.$$
经高斯 Poisson 求和后这给出 $O(X^6B)$。

对非零 Fourier 模，令 $U$ 为 $nm$ 中总重数为一的素数之积，$V$ 为整除它的其余素数之积。则 $UV^2\le4B^2$，周期为 $UV$，且在 $\mathbf{t}$ 所指定的频率处归一化 Fourier 系数的模至多为 $U^{-5/2}C^{\omega(V)}$。事实上由 $f_p$ 的 Fourier 公式，$U$ 的素数要求 $U\mid F(\mathbf{t})$；$V$ 的每个素数由 Cauchy 不等式与有界二阶矩界定。算术级数中的平移与单位伸缩保持这些事实。对固定的 $V$，其指数对的选法至多 $C^{\omega(V)}$ 种。取 $U\asymp U_0$ 按二进方式，$U_0\ll B^2/V^2$，并置 $T=U_0V/X$。当 $F(\mathbf{t})\ne0$ 时，$U$ 的选择及其在 $n,m$ 之间的分配方式数 $\ll\tau(|F(\mathbf{t})|)^2$。由 (54)，所得和为
$$\ll X^6(\log(2Z))^C\sum_{V\le2B}C^{\omega(V)}\sum_{U_0}U_0^{-5/2}T^6\ll B^7(\log(2Z))^{C'}.$$
高斯衰减处理所有二进伸缩，$T<1$ 时亦然。在 $F(\mathbf{t})=0$、$\mathbf{t}\ne0$ 处，对 $T\ge1$ 用立方六阶矩 $O(T^{7/2+1/4})$，对 $T<1$ 用高斯衰减。$U\asymp U_0$ 的分配方式的无限制计数为 $O(U_0\log(2U_0))$。写 $\alpha=1/4$，所得界为
$$\ll X^6(\log(2Z))^C X^{-7/2-\alpha}B^{4+2\alpha}\sum_{V\le2B}C^{\omega(V)}V^{-1/2-\alpha}\ll X^6B(B/X)^{7/2+\alpha}(\log(2Z))^{C'}.$$
$B$ 与 $X$ 之间的间隙在两个估计中吸收了所有对数，从而证明了该几何均值。

在好约化素数处，精确差 $A_{\mathbf{c}}(p)-f_p(\mathbf{c})$ 为 $p^{-5/2}$：固定的四重体项被平移后的倒数抵消，且 $\#\mathbb{P}^4/p-\#\mathbb{P}^3=1/p$。对每个 $e\ge1$ 写
$$A_{\mathbf{c}}(p^e)=G_{p,e}+\mathbf{1}_{e=1}p^{-5/2}+E_{p,e}(\mathbf{c}).$$
最后一项支撑在 $p\mid D(\mathbf{c})$ 上。其平方在升链上的上确界的剩余均值为 $O(1/p)$，$e=1$ 时由 (55)，$e\ge2$ 时由有界性。对每个 $e$，$\mathbb{E}(\mathbf{1}_{p\mid D}|G_{p,e}|^2)$ 也有同样的界，由 (55) 证明中的三个分层得到。确定性常数可以放到一边：对它们的素数之积 $t$ 展开，并在最终估计中使用 Minkowski 不等式，至多花费 $\sum_tt^{-3}<\infty$。

把余下的多项式按使用 $E_{p,e}$ 的那部分 $d$ 展开。其互补因子 $r$ 与 $d$ 互素。置 $\theta=1-\sigma/4$ 与 $Y=\exp(\frac12(\log(2Z))^\sigma)$。在 $D(\mathbf{c})\ne0$ 上，按 $d$ 的带权 Cauchy 不等式花费
$$\sum_{d\mid|D(\mathbf{c})|^R}d^{-\theta}\ll_\sigma1+\sum_{d'\le Y}(d')^{-\theta}\mathbf{1}_{\operatorname{rad}(d')\mid D(\mathbf{c})}.$$
事实上 $Y$ 以上的尾部至多为 $Y^{-\sigma/4}\prod_{p\mid D}(1-p^{-1+\sigma/2})^{-1}$。由于 $|D|\ll Z^{\deg D}$，在 $p=\log(2Z)$ 处拆分可把该乘积的对数界为 $O_\sigma((\log(2Z))^{\sigma/2})$。平方上互补的 Cauchy 权为 $d^\theta$。

对最后这个和中的每个 $d'$，从 $r$ 中分离出支撑在 $d'$ 的素数上的因子 $k$。其指数至多为 $R$，故对 $k$ 作 Cauchy 至多花费 $(R+1)^{\omega(d')}$。在模 $l=\operatorname{rad}([d,d'])$ 的每个类中，余下的 $G$-多项式具有互素指标与长度 $B\asymp M/(dk)$。其盒尺度为 $X\asymp Z/l$，且对大 $Z$ 有 $l\le2MY<Z$，因此 $X/B\gg Z/(MY)$ 如所需。没有可能指标的剩余可以略去。由 $E_d$、$G_k$ 与所指判别式可除性给出的平方局部优控，在这些类中的联合均值至多为 $C^{\omega(l)}/l$：在 $d$ 的每个素数处用误差界，在 $d'$ 的每个其他素数处用受限 $G$ 界。在所得估计中去掉 $1/k$，便留下总和至多
$$\ll_\sigma Z^6M\sum_{d,d'\ge1}\frac{C^{\omega(d)+\omega(d')}}{d^{1-\theta}(d')^\theta\operatorname{rad}([d,d'])}.$$
该 Euler 乘积收敛：$p$ 处最低的非恒定项为 $O(p^{-2+\theta}+p^{-1-\theta}+p^{-2})$。被略去的固定素数及其幂贡献有界因子。定理随之成立。 □

对 [34, Conjecture 6.4] 的 Mellin 表述，令 $f$ 在闭带 $0\le\Re s\le2$ 上整且速降，并置
$$H_f^2=\sup_{0\le u\le2}\int_{\mathbb{R}}(1+|t|)^2|f(u+it)|^2\,\mathrm{d}t.$$
对 $1<\sigma_0<2$ 与 $1\le N\le Z^{5/6-\varepsilon}$ 我们得到
$$\sum_{\substack{\|\mathbf{c}\|_\infty\le Z\\D(\mathbf{c})\ne0}}\left|\frac1{2\pi i}\int_{(\sigma_0)}\Phi_{\mathbf{c},1}(s)f(s)N^s\,\mathrm{d}s\right|^2\ll_\varepsilon Z^6NH_f^2.$$
常数对 $f,N,Z,\sigma_0$ 一致。每个倒数 Euler 多项式次数有界、归一化根有界（如 [34, (1.6), (3.2)–(3.3)]），故绝对 Dirichlet 级数在初始直线上收敛。在那里展开，并把单个核 $W_f(x)=(2\pi i)^{-1}\int_{(\sigma_0)}f(s)x^{-s}\,\mathrm{d}s$ 的围道移到直线 0 与 2。带上的速降去掉水平积分。Cauchy 不等式给出 $|W_f(n/N)|\ll H_f\min(1,(N/n)^2)$。在 $Z\exp(-(\log(2Z))^{1/2})$ 以下按二进方式对定理 13.11 求和，在均值的平方根中得到 $O(Z^3N)$，其中范数因子被压掉。在该尺度以上，$B$ 处的二进块其平方根均值为
$$\ll_\delta\min(Z^{1/2}B^{3+\delta},Z^3B^{1+\delta}).$$
对第一个界，把族盒放大到 $Y=B^{1+\delta/4}$。系数只依赖于射影超平面。在每条高度 $h\le Z$ 的本原整数射线上，两个重数之比为 $\lfloor Z/h\rfloor/\lfloor Y/h\rfloor\ll Z/Y$，故定理 13.11 在平方均值中获得这个因子。另一个界由 $A_{\mathbf{c}}(n)$ 上的一致除数估计得到。在 $B=Z^{5/4}$ 之前用第一个界、其后用第二个界，花费 $O_\delta(N^2Z^{7/4+2\delta})$。取 $\delta$ 相对 $\varepsilon$ 足够小，便证明了所述范围。

在超平面截面 $L$-函数的自守性与 GRH 下，这最后一个“所有检验函数”的结论对 $N\le Z^{1-\varepsilon}$ 成立。为界定尾部，插入固定的光滑二进分解 $\psi(n/B)$。把逆 Mellin 权写在直线 $\Re s=2$ 上，而把二进截断写在第二条积分线 $z$ 上。把后者移到 $\Re(s+z)=1/2+\delta$。[34, Proposition 3.2] 中倒数的标准右半平面界，连同在那里绝对收敛的固定平移因子，给出每个截面 $O_\delta(Z^{O(\delta)}RB^{1/2+\delta}(N/B)^2)$ 的界，再乘以 $H_f$。事实上 $\psi$ 的 Mellin 变换速降，且 $\int|f(2+it)|(1+|t|)^\delta\,\mathrm{d}t$ 由该范数控制。对直到 $Z^{1-\varepsilon/2}$ 的二进块使用无条件估计；超过此点后 $B/N\ge Z^{\varepsilon/2}$ 吸收损失。

#### 13.10 盒尺度以外的素数系数（Prime coefficients beyond the box scale）

在估计 Fourier 协方差之前，可以去掉仿射原点处的大几何迹。一个三线性指数和随后把素数范围扩展穿过盒尺度。

> **定理 13.12（Theorem 13.12）.** 对每个 $\varepsilon>0$，命题 13.8 的结论在整个 $2\le M\le Z^{7/6}(\log(2Z))^{5/6-\varepsilon}$ 上成立。若带号计数
> $$N_F(H)=\#\{\mathbf{t}\in[-H,H]^6\cap\mathbb{Z}^6:F(\mathbf{t})=0\}\ll_\delta H^{3+\delta}\qquad(H\ge1)$$
> 对每个 $\delta>0$ 成立，则该结论在整个 $2\le M\le Z^{3/2-\varepsilon}$ 上成立。后一假设可由 [34, Theorem 1.4] 关于此族的 Hasse–Weil 假设推出。

**证明.** 由于较短的范围已知，可取 $Z\le M$。选取单位盒的非负 Schwartz 优控函数 $W$，使其 Fourier 变换光滑且具有紧支集。例如取一个光滑鼓包的逆 Fourier 变换的模的平方，再作伸缩与缩放以优控该盒。展开前，用 $W(\mathbf{c}/Z)$ 在挖去原点的格点 $\mathbf{c}\ne0$ 上优控整个非负几何平方。如下计数表明对角项为 $O(Z^6M)$。在 $p\nmid D(\mathbf{c})$ 处用有界光滑迹。对每个 $0<|D(\mathbf{c})|\ll(2^jZ)^{\deg D}$，只有 $O(1+j)$ 个素数 $p\asymp M$ 整除 $D(\mathbf{c})$，其非零剩余向量给出 $|f_p|\ll\sqrt p$。满足 $D=0$ 且 $\|\mathbf{c}\|\le B$ 的向量有 $O(B^3(\log(2B))^3)$ 个：把它们的非零坐标按带符号有理平方类分组。在诸根式 $c_i^{3/2}$ 的消失带符号和中，由特征独立性每组大小至少为二。大小为 $j\ge2$ 的组通过对无平方因子部分求和给出 $O(B^{j/2}\log(2B))$ 种选择。于是这些向量的非零剩余花费 $O(Z^3(\log(2Z))^3M^2)$。最后，$\mathbf{c}\equiv0\pmod p$、$\mathbf{c}\ne0$ 的贡献由 Schwartz 衰减为 $O_A(M^6(Z/M)^A)$，对任意 $A>6$。这些估计也说明了：在所需非奇异向量上，可把几何和换成实际的倒数——每个向量的确定性偏差为 $O(\sqrt M)$，而坏素数在非零剩余处的偏差其平方和每向量为 $O(M)$。在原来的盒中，被 $p\ge M\ge Z$ 整除的非零向量要求 $p=M=Z$，此时每个坐标都落在 $\{-p,0,p\}$ 中。这 $O(1)$ 个向量总共花费 $O(M^5)$。在更大的 Schwartz 带权对角中，零剩余的总贡献由前述尾部界覆盖。

置 $T=M^2/Z$ 与 $C=T^3/M^2$。对不同素数 $p,q\asymp M$，对全体 $\mathbf{c}$ 的 Poisson 求和把协方差化为
$$Z^6(pq)^{-5/2}\sum_{\substack{\mathbf{t}\in\mathbb{Z}^6,\ pq\mid F(\mathbf{t})\\\mathbf{t}\not\equiv0\ (p),\ \mathbf{t}\not\equiv0\ (q)}}\widehat{W}(Z\mathbf{t}/(pq)).$$
去掉零剩余上的两个限制，在素数对的未归一化和中至多花费 $O(M^2(1+T/M)^6)$，因为该权具有紧支集。在我们的范围内这是 $O(M^6)$。完整的同余式现为 $F(\mathbf{t})=pqm$。插入一个固定光滑紧支的权 $w(m/C)$，它在 Fourier 支集上所有实 $\mathbf{t}$ 对应的值 $F(\mathbf{t})/(Cpq)$ 处恒等于 1，其中 $\|\mathbf{t}\|\ll T$。把带权计数写成单位圆上的积分。

在劣弧上，该积分把 $\mathbf{t}$ 中的立方和与 $p,q,m$ 上的三线性求和分开。为说明这种分离，写 $v=\log(pq/M^2)$，并在插入一个在 $[0,\log4]$ 上恒等于 1 的紧支截断、再周期延拓之后，把光滑函数 $e^{-5v/2}\widehat{W}(e^{-v}\mathbf{t}/T)$ 关于 $v$ 展开为 Fourier 级数。所得每个 $\mathbf{t}/T$ 中的权都在一个固定紧集上光滑，且所有固定阶导数范数比 Fourier 指标的任意幂衰减得更快。额外的素数权模有界。对某个所得的立方权 $w_1(\mathbf{t}/T)$，写
$$f_1(\alpha)=\sum_{\mathbf{t}}w_1(\mathbf{t}/T)e(\alpha F(\mathbf{t})).$$
多维部分求和与 Hölder 不等式给出 $\int|f_1(\alpha)|\,\mathrm{d}\alpha\ll_\delta T^{\rho+\delta}$，其中无条件地 $\rho=7/2$，而在所述的六阶矩下 $\rho=3$。事实上每个坐标方向的部分和其六阶矩由大小 $O(T)$ 的盒中的带号碰撞计数所界。对无条件估计，可拆开符号并在正区间上对 Hua 的四阶与八阶矩界作插值。常数依赖于 $w_1$ 的固定导数范数。对任意有界素数对权，三线性求和满足
$$|g(\alpha)|\ll_\delta T^\delta(M^2/r+1)(C+r\log(2r))\qquad(|\alpha-a/r|\le r^{-2},\ (a,r)=1).$$
事实上先对 $m$ 求和，用 $O(\min(C,\|\alpha pq\|^{-1}))$ 界定其变换。每个乘积至多有两个有序素数对，对所有正整数求和 $\ll M^2$ 便给出所述有理逼近界。

令 $\Delta=CT^{-\eta}$，其中 $\eta>0$ 相对 $\varepsilon$ 充分小。优弧有 $r\le\Delta$ 与 $|r\alpha-a|\le\Delta/T^3$。对大 $Z$ 它们互不相交，因为当 $M\le Z^{3/2}$ 时 $C\le T^{3/2}$。在其补集上，Dirichlet 逼近给出 $\Delta<r\ll T^3/\Delta$。由于 $C\le M^2$，前述界给出 $|g|\ll_\delta M^2T^{\eta+\delta}$。于是素数对上的未归一化劣弧积分为 $O_\delta(M^2T^{\rho+\eta+2\delta})$。

在优弧上置 $\beta=\alpha-a/r$。若 $r\nmid pq$，则 $\|\alpha pq\|\gg1/r$，因为 $|\beta|pq\ll\Delta/(Cr)$。对 $m$ 的 Poisson 求和对每个 $A$ 给出 $O_A(C(1+C/r)^{-A})$。所有这些项都可忽略，因为 $C/r\ge T^\eta$。唯一可能的非中心共振分母是 $r=p$ 与 $r=q$；确实 $\Delta<pq$。在 $r=p$ 处，$m$ 的和为 $C\widehat{w}(C\beta pq)$，误差可忽略。用每个线性扭完全立方和的界 $2\sqrt p$，模 $p$ 补全 $f_1(a/p+\beta)$，给出
$$|f_1(a/p+\beta)|\ll T^6p^{-3}(1+T^3|\beta|)^B.$$
这里 $B$ 固定：光滑变换在分部积分后衰减，$T\gg p$，且导数损失是关于 $1+T^3|\beta|$ 的多项式。对 $C\widehat{w}(C\beta pq)$ 积分花费 $O(1/(pq))$，且带同一多项式。对 $a,p,q$ 求和，并在 $r=q$ 处同样处理，给出 $O(T^6/M^2)$。

对中心弧，按每个原始数对来处理。$m$ 的和同样是 $C\widehat{w}(C\beta pq)$，误差可忽略。其速降允许 $|\beta|T^3\le T^{\eta/2}$，必要时把指数向下取整后仍有可忽略的尾部。在这个更小区间上对六个 $\mathbf{t}$ 变量作 Poisson，把它们的和换成相应的实积分，误差可忽略，因为其非零频率在支集上非驻定。把 $\beta$ 积分延拓到实轴并应用 Fourier 反演，恰好留下
$$\frac1{pq}\int_{\mathbb{R}^6}\widehat{W}(Z\mathbf{t}/(pq))\,\mathrm{d}\mathbf{t}=(pq)^5Z^{-6}W(0);$$
辅助权 $w(F(\mathbf{t})/(Cpq))$ 在支集上等于 1。乘以 Poisson 前的因子后，这是 $(pq)^{5/2}W(0)$。原协方差中被略去的仿射原点有权 $W(0)f_p(0)f_q(0)$，其中 $f_p(0)=p^{5/2}(1+O(p^{-2}))$。对素数对求和后总偏差只有 $O(M^5)$。

非中心项在 $T^{\rho+\eta+2\delta}\ll M^4$ 且 $T^6\ll M^8$ 时符合目标，因为它们的前置因子为 $O(Z^6M^{-5})$。取 $T=M^2/Z$，通过选取 $\eta,\delta$ 足够小，这些条件无条件地成立到 $Z^{7/6-\varepsilon}$，并在所述六阶矩下成立到 $Z^{3/2-\varepsilon}$。

对对数范围，使用 Vaughan 的六阶矩界 [32, Theorem 1.2]，即 $O_\epsilon(T^{7/2}(\log(2T))^{-5/2+\epsilon})$。它通过部分求和与 Hölder 不等式适用于该光滑六变量权：把符号拆开后，任何带号子区间上和的六次幂，其均值被长度 $O(T)$ 的正区间上的完整碰撞计数界定，至多差一个绝对因子。对端点尺度更小的区间，正碰撞计数的单调性也足够。

选取非负 Schwartz 函数 $w$，使 $\widehat{w}$ 支撑在 $[-K,K]$ 中，且 $w>0$ 在紧 Fourier 支集上所有实 $\mathbf{t}$ 对应的 $y=F(\mathbf{t})/(Cpq)$ 的一个邻域内成立。一个逆 Fourier 鼓包的模平方的伸缩具有这些性质。取 $\chi\in C_c^\infty$，在该范围上等于 1，并支撑在 $w>0$ 之处。把 $\mathbf{t}$-权乘以 $\chi(y)/w(y)$。这保持了同余计数与中心 Fourier 反演，因为两个权在那里乘积为 1。在缩放后的紧支集上，乘子的所有导数一致有界，故关于 $\log(pq/M^2)$ 的分离仍然有效。

取 $\Delta=c_0C$，其中 $0<c_0<\min(1/8,1/(K+4))$。由 $2\Delta^2<T^3$，这些弧互不相交。若 $r\le\Delta$ 且 $r\nmid pq$，则在其优弧上 $C\|\alpha pq\|\ge(1-4c_0)C/r>K$。因此对自由整数作 Poisson 求和给出零。在剩下的弧上 $r\mid pq$，只有其变换的中心峰存活，迫使 $|\beta|T^3=O(1)$。在 $r=1$ 处，对大 $Z$ 该峰位于弧内。Fourier 反演给出同样的主项，而先前在 $r=p,q$ 处的界仍然适用。在劣弧上存在一个既约逼近，满足 $c_0C<r\ll M^2/c_0$ 与 $|\alpha-a/r|\le1/r^2$。在乘积指标每个长度至多 $r/2$ 的块中，这些频率相隔 $1/(2r)$。因此其中 $O(1+r/C)$ 个落在某个整数的 $K/C$ 邻域内。每个在自由变量变换中贡献 $O(C)$，而乘积重数至多为二。这给出
$$|g(\alpha)|\ll(M^2/r+1)(C+r)\ll M^2.$$
劣弧检验现为 $T^{7/2}(\log(2T))^{-5/2+\epsilon}\ll M^4$。由于 $T=M^2/Z$ 且在此范围内 $\log(2T)\asymp\log(2Z)$，它给出定理中的无条件对数界。 □

条件范围中的指数 $3/2$ 是全局绝对六阶矩估计的局限。命题 13.2 在一个固定伸缩中提供 $\gg T^3$ 个位于有理配对平面之外的整数零点。在劣弧界中使用这样的绝对计数要求 $M^2T^3\ll M^6$，即 $M\ll Z^{3/2}$。这个优控的下界并不给出带号协方差本身的下界。

对每个维数为三的有理向量配对空间 $\Lambda\subset\{F=0\}$，$p^{-5/2}\mathbf{1}_{\Lambda\bmod p}$ 的逆变换为 $\sqrt p\,\mathbf{1}_{\Lambda^\perp\bmod p}$。此垂直族中的一个超平面包含相应的平面，故其三次三维簇在两个法二次曲面于代数闭包上相交处奇异。因此可以在这个例外轨迹上减去每个单独的平面变换。若略去其零频率，逆变换变为 $\sqrt p\,\mathbf{1}_{\Lambda^\perp\bmod p}-p^{-5/2}$，常数项另行处理。逐个相减会带重数地计数平面交。并集的指示函数则需要容斥。无论哪种情形，平面之外的整数零点都保留下来。

> **推论 13.13（Corollary 13.13）.** 固定 $0<\eta\le1$ 并置 $Y=Z^\eta$。对两个倒数系数族，定理 13.9 的粗糙模数估计在整个
> $$2\le M\le Z(Y\log(2Y))^{1/6}$$
> 上成立。

**证明.** 定理 13.9 处理 $M\le Z$，包括 $\eta=1$——此时把该定理中的权限制为粗糙指数 $1/2$。对 $\eta\ge2/3$ 与大 $Z$，两个大小至少 $Y$ 的素因子的乘积 $Y^2>2M$。于是只可能有素数出现，定理 13.12 的无条件范围即已足够。

以下假定 $0<\eta<2/3$ 且 $Z\le M$。把每个指标写为 $n=br$，其中 $b$ 平方满、$r$ 无平方因子且 $(b,r)=1$。若 $b>1$，则 $b\ge Y^2$ 且 $M/b\le Z$。提出 $a_{\mathbf{c}}(b)$，由局部因子的次数与根界，它按 $\eta$ 有界。对余下的 $r$（把 $(r,b)=1$ 并入其权中）在原盒中应用定理 13.9。Minkowski 不等式花费该定理中 $b^{-1/2}$ 的有界粗糙平方满和。若 $1/2\le M/b<2$，直接的有界性即可。在无平方因子部分，确定性素数偏差的非平凡乘积 $t$ 同样留下长度 $M/t\le Z$。其带权 Euler 乘积如短定理中那样有界。对坏素数偏差的任一非空乘积 $d$，在 $D(\mathbf{c})\ne0$ 处的 $O_\eta(1)$ 种可能上用 Cauchy。由 (55)，平方局部优控在模 $d$ 的剩余向量上的和为 $O(C^{\omega(d)}d^5)$。在每个类上用 (53)，取伸缩 $d$、其余指标与 $d$ 互素、以及 $X\asymp\max(1,M/d)$。于是总的平方误差为
$$\ll_\eta M^7\sum_{\substack{d>1\ \text{无平方因子}\\P^-(d)\ge Y}}\frac{C^{\omega(d)}}{d^2}\ll_\eta\frac{M^7}{Y\log(2Y)}\ll_\eta Z^6M.$$
事实上该和为 $\prod_{p\ge Y}(1+C/p^2)-1\ll1/(Y\log(2Y))$，由 Chebyshev 素数界与部分求和得到。现在可以用定理 13.12 的权优控带孔盒上无平方因子几何多项式的整个平方并展开。

在每个 $\mathbf{c}$ 处，令 $A_n=b_nf_n(\mathbf{c})$ 定义在剩余支集上。有公共素因子的指标的贡献恰为
$$\sum_{(n,m)>1}A_n\overline{A_m}=-\sum_{d>1}\mu(d)\left|\sum_{d\mid n}A_n\right|^2.$$
对非负权积分，并用其绝对值之和界定所得的带号平方和。无平方因子性给出 $(n/d,d)=1$，故 $|f_d|^2$ 从每个平方中分离出来。它至多为 $C^{\omega(d)}$ 乘以 $p\mid d$ 上 $1+\mathbf{1}_{p\mid D}|f_p|^2$ 之积。该乘积的空子集由 (53) 花费 $O_\eta(Z^6M/d)$，而由 Mertens 定理 $\sum_{d\le2M,\ P^-(d)\ge Y}C^{\omega(d)}/d\ll_\eta1$。对乘积为 $s\mid d$ 的非空子集，由 (55) 的三个分层，局部因子的联合剩余均值为 $O(C^{\omega(s)}/s)$。在模 $s$ 的每个类中以长度 $M/d$ 应用 (53)，取 $X\asymp\max(1,M/s)$。写 $d=sh$ 花费 $O(C_1^{\omega(d)}M^7/(s^2h))$。关于 $h$ 的同一粗糙调和和与前面关于 $s$ 的 Euler 和给出 $O_\eta(M^7/(Y\log(2Y)))$。对 Schwartz 尾部，用原盒的 $O(2^{6j})$ 个平移铺满半径 $2^jZ$ 的每个环带。对算术级数中心的一致性与速降保持同样的界，并保持 $X\le2Z$。

对互素的 $n,m$，用定理 13.12 的证明并把 $pq$ 换成 $nm$。每个粗糙乘积的重数为 $O_\eta(1)$，故劣弧界不变。去掉 $p\mid nm$ 时的限制 $\mathbf{t}\not\equiv0\pmod p$，在 Poisson 前因子之前花费 $O_\epsilon(T^6Y^{-5+\epsilon}+M^2(1+T^{7/2+\epsilon}))$，其中 $T=M^2/Z$。事实上当 $F(\mathbf{t})\ne0$ 时，$nm$ 的所有其他粗糙因子只以 $O_\eta(1)$ 种方式整除该值；而对 $p\ll T$，盒中 $p$ 的非零倍数有 $O((T/p)^6)$ 个。在 $F=0$ 处，含 $p$ 的数对有 $O(M^2/p)$ 个，而相应的倍数由伸缩与六阶矩有 $O_\epsilon(1+(T/p)^{7/2+\epsilon})$ 个。

在任一 $r\mid nm$、$r>1$、$r\le\Delta$ 的无平方因子 $r$ 处可能出现附加共振。由 CRT 与每个完全线性扭立方和的界 $2^{\omega(r)}\sqrt r$，在这些中心补全立方和花费 $O_\eta(T^6r^{-3}(1+r/T)^6)$ 乘以缩放弧坐标中的一个固定多项式。三线性论证中的光滑 $m$-变量（自由整数，与这里的模指标不同）对该多项式积分，花费 $O(1/(nm))$。由于每对有 $O_\eta(1)$ 个可能的除子，且 $r\ge Y$，总的共振贡献为
$$\ll_\eta T^6(Y^{-2}+T^6/M^8).$$
对 $r>T$，这用到 $r^4/T^6\le\Delta^4/T^6\le T^6/M^8$。中心项抵消仿射原点，归一化后的剩余误差为 $O_\eta(M^7Y^{-2})$，这来自粗糙因子上 $1+O(p^{-2})$ 之积。它是 $O_\eta(Z^6M)$。对 $0<\eta<2/3$，在所述上长度处不等式 $T^{7/2+\epsilon}\ll M^4$、$T^6Y^{-2}\ll M^6$ 与 $T^{12}\ll M^{14}$ 都有幂余量，只要固定的 $\epsilon>0$ 足够小。事实上略去 $\epsilon$ 后它们的比值分别为 $M^3/Z^{7/2}$、$(M/Z)^6Y^{-2}$ 与 $M^{10}/Z^{12}$。于是所有未归一化误差都是 $O_\eta(M^6)$，论断成立。 □

### 附录 A 数值证书与复现（Numerical certificates and reproduction）

辅助压缩包 classical-waring-certificates.zip 包含下文所述的中间次数证书与导子证书。其 SHA-256 摘要为

3d2b2caced8a9ee7e0c6aff22bc6e536
5da678d3de9e0a72f0b821a7408ac707

第 7 节的精确中间次数递推位于 waring-audit/intermediate/。引理 5.1 中所用的互不相交导子带、有理指数对凸包、向上价格界与极限整数提升，实现在 waring-audit/code/independent_menus/ 中。要完整重放，请把 ZIP 解压到可写目录并在那里运行

python3 verify.py full

使用 Python 3.11 或更高版本、支持 128 位整数的 C++17 编译器以及 GMP C++ 库。该驱动还检查一个独立的导子划分以及关于三个立方数的若干有限计算。有理递推也可以用 python3 verify.py quick 单独运行。

子目录 conductor/ 包含 (37) 的精确数据与有效双系数阶。从该目录运行 python3 verify.py price 以重构仿射包络并对精确的胞腔积分，或运行 python3 verify.py finite 以处理有效阶。这两次重放只使用 Python 标准库。为所保存参数文件提供依据的解析估计在第 3.2 与 3.3 节中。

辅助目录 seventh/ 包含第 8 节的证明见证。从该目录运行 python3 verify_vw2000.py 与 python3 verify_old_global.py；两项计算都只使用 Python 标准库。前者检查十个有限矩轮次，后者检查十七个振幅区间与二十条相关的导子链。辅助程序 large-k/verify_tail.py 用精确有理算术验证第 5.2 节中的极限系数增量。

该压缩包包含逐文件的校验和清单，以及其验证程序所用的输入数据。

【译注：原文此处因换行将两个命令分别印作“python3ver ify_vw2000.py”与“python3verify_old_global.py”，按通常写法应为 python3 verify_vw2000.py 与 python3 verify_old_global.py；译文按后者处理。】

## 参考文献（原文照录，未译）

[1] J. Bourgain, C. Demeter and L. Guth, Proof of the main conjecture in Vinogradov’s mean
     value theorem for degrees higher than three, Ann. of Math. (2) 184 (2016), 633–682.
 [2] J. Bourgain, On the Vinogradov mean value, Proc. Steklov Inst. Math. 296 (2017), 30–40.
 [3] J. Brüdern and T. D. Wooley, On Waring’s problem for larger powers, J. Reine Angew. Math.
     805 (2023), 115–142.
 [4] J. Brüdern and T. D. Wooley, Estimates for smooth Weyl sums on major arcs, Int. Math. Res.
     Not. IMRN 2024 (2024), 14662–14688.
 [5] J. Brüdern and T. D. Wooley, On Waring’s problem: beyond Freı̆man’s theorem, J. Lond.
     Math. Soc. (2) 109 (2024), e12820.
 [6] J. Brüdern and T. D. Wooley, Estimates for smooth Weyl sums on minor arcs, Bull. Lond.
     Math. Soc. 57 (2025), 657–668.
 [7] D. A. Burgess, On character sums and L-series. II, Proc. London Math. Soc. (3) 13 (1963),
     524–536.
 [8] S. Chow and R. Dietmann, A linear bound in Waring’s problem, preprint, arXiv:2611.29821v1
     (2026).
 [9] H. Davenport and P. Erdős, On sums of positive integral kth powers, Ann. of Math. (2) 40
     (1939), 533–536.
[10] H. Davenport, On Waring’s problem for cubes, Acta Math. 71 (1939), 123–143.
[11] H. Davenport, On Waring’s problem for fourth powers, Ann. of Math. (2) 40 (1939), 731–747.
[12] M. Davidson (contributor), An improved asymptotic coefficient for Waring’s problem, research
     report, 1 December 2026, Hexagon 2612.00087v1.
[13] M. Davidson, Targeting improvements in G(k), working manuscript, 22 November 2026, original
     dated draft.
[14] J.-M. Deshouillers, F. Hennecart and B. Landreau, On the density of sums of three cubes, in
     Algorithmic Number Theory, Lecture Notes in Comput. Sci. 4076, Springer, 2006, 141–155.
[15] F. Fité and A. V. Sutherland, Sato–Tate distributions of twists of y 2 = x5 − x and y 2 = x6 + 1,
     Algebra Number Theory 8 (2014), 543–585.
[16] D. R. Heath-Brown, The density of rational points on cubic surfaces, Acta Arith. 79 (1997),
     17–30.
[17] D. R. Heath-Brown, The circle method and diagonal cubic forms, Philos. Trans. Roy. Soc.
     London Ser. A 356 (1998), 673–699.
[18] D. R. Heath-Brown, Bounds for the cubic Weyl sum, J. Math. Sci. (N.Y.) 171 (2010), 813–823.
[19] C. Hooley, On Waring’s problem, Acta Math. 157 (1986), 49–97.
[20] C. Hooley, On the number of points on a complete intersection over a finite field, with an
     appendix by N. M. Katz, J. Number Theory 38 (1991), 338–358.
[21] C. Hooley, On Hypothesis K ∗ in Waring’s problem, in Sieve Methods, Exponential Sums, and
     Their Applications in Number Theory, London Math. Soc. Lecture Note Ser. 237, Cambridge
     Univ. Press, 1997, 175–185.
[22] B. Kerr, I. D. Shkredov, I. E. Shparlinski and A. Zaharescu, Energy bounds for modular roots
     and their applications, J. Inst. Math. Jussieu 24 (2025), 1765–1806.
[23] L. Kuipers and H. Niederreiter, Uniform Distribution of Sequences, Wiley-Interscience, New
     York, 1974.
[24] J. Maynard, Sums of three positive cubes, J. Lond. Math. Soc. (2) 113 (2026), e70554.
[25] D. Milićević, Sub-Weyl subconvexity for Dirichlet L-functions to prime power moduli, Compos.
     Math. 152 (2016), 825–875.
[26] H. L. Montgomery and R. C. Vaughan, Multiplicative Number Theory I: Classical Theory,
     Cambridge Studies in Advanced Mathematics 97, Cambridge University Press, 2007.
[27] N. Rome and S. Yamagishi, Integral solutions to systems of diagonal equations, Pacific J. Math.
     340 (2026), 179–198.
[28] R. C. Vaughan, A new iterative method in Waring’s problem, Acta Math. 162 (1989), 1–71.
[29] R. C. Vaughan, The Hardy–Littlewood Method, 2nd ed., Cambridge Tracts in Mathematics 125,
     Cambridge University Press, 1997.
[30] R. C. Vaughan and T. D. Wooley, Further improvements in Waring’s problem, IV: Higher
     powers, Acta Arith. 94 (2000), 203–285.
[31] R. C. Vaughan and T. D. Wooley, Waring’s problem: a survey, in Number Theory for the
     Millennium, III, A K Peters, Natick, MA, 2002, 301–340.
[32] R. C. Vaughan, On some questions of partitio numerorum: Tres cubi, Glasgow Math. J. 63
     (2021), 223–244.
[33] V. Y. Wang, Special cubic zeros and the dual variety, J. Lond. Math. Soc. (2) 110 (2024),
     e12975.
[34] V. Y. Wang, Zeta statistics at the square-root barrier for cubes, J. Assoc. Math. Res. 4 (2026),
     183–236.
[35] M. Davidson, Efficient differencing and linear bounds in the Waring–Siegel problem, including
     the small-powers supplement and conductor certificates, arXiv:2611.38310v2 (2026).
[36] T. D. Wooley, Breaking classical convexity in Waring’s problem: sums of cubes and quasi-
     diagonal behaviour, Invent. Math. 122 (1995), 421–451.
[37] T. D. Wooley, Large improvements in Waring’s problem, Ann. of Math. (2) 135 (1992), 131–164.
[38] T. D. Wooley, New estimates for smooth Weyl sums, J. London Math. Soc. (2) 51 (1995), 1–13.
[39] T. D. Wooley, The asymptotic formula in Waring’s problem, Int. Math. Res. Not. IMRN 2012
     (2012), 1485–1504. Corrigendum, Int. Math. Res. Not. IMRN 2015 (2015), 10702.
[40] T. D. Wooley, Sums of three cubes, II, Acta Arith. 170 (2015), 73–100.
[41] T. D. Wooley, On Waring’s problem for intermediate powers, Acta Arith. 176 (2016), 241–247.
[42] T. D. Wooley, Nested efficient congruencing and relatives of Vinogradov’s mean value theorem,
     Proc. Lond. Math. Soc. (3) 118 (2019), 942–1016.
[43] T. D. Wooley, Explicit linear bounds in Waring’s problem, preprint, 29 November 2026, Hexagon
     2611.01301v1.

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
10. **"a reciprocal exponent sum of 6.219572214"**：译「倒指数和 $6.219572214$」。摘要未给出公式，按字面理解为各指数倒数之和（如 $\sum_i 1/k_i$）；具体所指见正文第 12 节（本文件已全文译出）。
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

### 4 对 Taylor 步长取平均（Averaging over the Taylor step）

记 $e(t)=\exp(2\pi i t)$。我们先直接处理单项式和（monomial sum）本身。它的 Taylor 展开所含的系数比我们实际需要的更多：只有最后两个进入计数。特别地，实线性扭转（real linear twist）是无害的，因为对固定的乘子 $b$，它只影响第一个系数。

**导子估计（Conductor estimate）.** 设 $D\ge 3$ 固定，$k>D$。假设 $m$ 是至多 $J$ 个大于 $k$ 的互异素数的乘积，$q\mid m^k$，$(a_0,q)=1$，且 $q=X^U$，其中 $D-1\le U\le D$。对任何至多含 $X$ 个连续整数的区间 $I$，令
$$S=\sum_{\substack{n\in I\\ (n,m)=1}} e(a_0 n^k/q).$$

在导子 $U$ 的一个固定紧致范围内，假设 $m\le X^{M/k}$，其中 $M$ 有界。在极限导子检验（limiting conductor test）中，可获得如下节省：
$$\omega_D(U)=\frac{1+\beta_D(U)}{D(D+1)},\qquad \beta_D(U)=\min\left\{\frac{D-U}{D},\ \frac{D-2}{D}\left(1-\frac{U}{D+1}\right)\right\}. \tag{M}$$
确切地说，任何严格更小的节省都对所有充分大的 $k$ 局部一致地成立，误差至多 $X^{\epsilon}$。当 $U=D$ 时使用 Wooley 的双系数估计。所有隐含常数都可以依赖 $k$、$J$、$D$、$\epsilon$。

**平移后的均值（The shifted mean）.** 置 $\xi=U/(D+1)$，固定 $0<\beta<\beta_D(U)$，令 $B=X^{\beta}$，并设
$$A=\prod_{p\mid m}p^{\max(1,\lceil v_p(q)/(D+1)\rceil)},\qquad g=A^{D+1}/q,\qquad h=(g,A),\qquad R=A/h,\qquad Y=\left\lfloor\frac{X}{2AB}\right\rfloor .$$
则 $1\le g\le m^{D+1}$，$A=X^{\xi+O_D(M/k)}$，且 $R=X^{\xi+O_D(M/k)}$。从 $[B,2B)$ 中与 $m$ 互素的素数里取 $b$；这样的素数有 $\gg B/\log B$ 个。对每个这样的 $b$ 与 $1\le y\le Y$，把原来的求和变量替换为 $n+Aby$，并将所得的恒等式取平均。对固定的 $n,b$，允许的 $y$ 构成一个区间，且 $(n+Aby,m)=(n,m)$。$y$ 的相位模一至多为 $D$ 次，其系数为
$$\alpha_i(n,b)=\frac{a_0}{q}\binom{k}{i}(Ab)^i n^{k-i}.$$
所有中心 $n$ 都落在长度为 $O(X)$ 的区间内。设 $\mathcal M$ 计数有序中心对 $(n,b),(n',b')$，使得最后两个坐标模一分别相差至多 $2Y^{-D}$ 与 $2Y^{1-D}$。取 $w=D(D+1)/2$，临界的 Vinogradov 中值定理给出
$$\frac{|S|}{X}\ll X^{\epsilon}\left(\frac{\mathcal M}{(BX)^2}\right)^{1/(2w)}. \tag{M1}$$

为得到 (M1)，先把允许区间上的和用前缀和的最大绝对值乘以 2 来界定。分部求和（partial summation）使我们能把系数向量移到下面盒子中的任何位置，代价是这一最大值界中的一个固定因子。该盒子为 $\prod_i[\alpha_i-Y^{-i},\alpha_i+Y^{-i}]$。环面上极大和的 $2w$ 次矩为 $O(Y^{w+\epsilon})$，这由前缀的二进分解与临界中值定理 [1, 16] 得到。若 $\nu$ 计数穿过某一点的盒子数，则 $\int\nu^2\ll Y^{-w}\mathcal M$，这是通过计数重叠、只保留最后两个坐标限制得到的。于是由 Cauchy 不等式得到 $\sum_{b,n}(\max|\sum_y|)^w\ll Y^{w+\epsilon}\mathcal M^{1/2}$。对 $O(BX)$ 个中心用 Hölder 不等式，再除以归一化因子 $Y^{\#\{b\}}$，即给出 (M1)。

**两个模（The two moduli）.** 记 $u=k-D$。由于对充分大的 $k$，由 $\beta$ 的第一个严格界有 $2AY^{-D}<1$，最后一个系数模一恰好相等。因此
$$b^D n^u\equiv b'^D n'^u \pmod R. \tag{M2}$$
把倒数第二个坐标的条件乘以 $h^2/(h^2,g)$ 得到
$$\left\|K\frac{b'^{D-1}n'^{u+1}-b^{D-1}n^{u+1}}{R^2}\right\|\le\delta,\qquad \delta=2Y^{1-D}h^2/(h^2,g),\qquad (K,R)=1. \tag{M3}$$
确实 $K=a_0\binom{k}{D-1}g/(h^2,g)$。在任一 $p\mid R$ 处有 $v_p(g)<v_p(A)$，故 $v_p(h)=v_p(g)$，且 $p\mid q$。(M2) 与 (M3) 中的二项式系数在这些素数处是单位。

**对两个不同素数的平稳同余（Stationary congruence for two different primes）.** 固定 $b\ne b'$。由 (M2) 与 Hensel 提升，至多有 $u^J$ 个相容的局部根 $c$ 的选择，每个 $p\mid R$ 对应 $\mathbb Z_p^{\times}$ 中的一个，满足 $c^u=(b/b')^D$ 且 $n'\equiv cn\pmod R$。对一个固定的根的选择，置 $C=bc-b'$，$d=(C,R)$，$s=R/d$，并设 $bn'-b'n=dH$。gcd 逐素数取，其赋值截断在 $R$ 的赋值处。则 $(H,s)=1$，且对固定的 $b,b'$，可能的 $H$ 落在长度为 $O(BX/d)$ 的区间内。先设 $s>1$。令 $p^e\parallel R$，$j=v_p(C)<e$。作为 $p$ 进变量 $x$ 的多项式，置
$$F(x)=b'^{D-1}\left(\frac{b'x+dH}{b}\right)^{u+1}-b^{D-1}x^{u+1}.$$

点 $x_*=dH/C$ 是一个单位，且 $p^{e-j}\mid n-x_*$。在 $x_*$ 处括号中的表达式等于 $cx_*$。因此
$$F(x_*)=\frac{b^{D-1}}{b'}Cx_*^{u+1},\qquad F'(x_*)=0.$$
对 $\ell\ge 2$，第 $\ell$ 个 Taylor 系数是 $(b'/(bc))^{\ell-1}-1$ 的 $p$ 进整数倍，因此被 $p^j$ 整除。所以 $F(n)\equiv F(x_*)\pmod{p^{2e-j}}$。在 $v_p(C)\ge e$ 的素数处，关系 $n'\equiv cn\pmod{p^e}$ 直接给出 $p^e\mid F(n)$。合并这些同余得到
$$d\mid F(n),\qquad F(n)/d\equiv K_cH^{u+1}\pmod{s^2},\qquad (K_c,s)=1,$$
因为在 $s$ 的素数处局部地 $K_c=(b^{D-1}/b')(C/d)(d/C)^{u+1}$。把 (M3) 乘以 $d$ 现在给出 $\|KK_cH^{u+1}/s^2\|\le d\delta$。对每个 $H$，$n$ 由 $Cn\equiv dH\bmod R$ 确定模 $s$，并由 $bn'=b'n+dH$ 确定模 $b$。它至多有 $O(1+X/(bs))$ 个可能取值。

**一个非一致性估计（A discrepancy estimate）.** 在任意长度为 $L$ 的区间中，与 $s$ 互素且满足 $\|vt^{u+1}/s^2\|\le\Delta$ 的整数 $t$（其中 $(v,s)=1$）的个数为
$$O\left(X^{\epsilon}(\Delta L+s)\right)\qquad(s>1). \tag{M4}$$
在完整周期中，目标对 $0\le\Delta\le 1/2$ 至多含 $2\Delta s^2$ 个非零剩余，而每个单位值至多有 $(u+1)^J$ 个原像。对长度为至多 $s^2$ 的剩余区间，把两个区间的指示函数都按加性特征展开，同时把零剩余从目标中略去。对目标频率 $\ell\not\equiv 0\bmod s^2$，带任一线性扭转的完备化和为 $O_{k,J}(s(\ell,s^2)^{1/2})$。先约去系数与素数幂模的公因子。非零和值要求这个因子也整除线性扭转。若剩余的指数为一，则适用 Weil 界。对更高的指数，由于 $p>k$，每个单位驻点的二阶导数可逆，由驻相法（stationary phase）即得平方根界。非线性项消失的素数处用平凡界。区间上的完备化花费 $O(\log(2s))$；目标在 $1\le|\ell|\le s^2/2$ 处的绝对归一化 Fourier 系数为 $O(1/|\ell|)$。按 gcd 加权的调和和花费 $O(\tau(s^2)\log(2s))$。零 Fourier 项花费 $O(\Delta L)$。这就证明了 (M4)，其中 $\Delta>1/2$ 的情形用平凡估计处理。由此可得：当 $s>1$ 时，对固定的 $(b,b',c)$，贡献除以 $X^2$ 后为
$$\ll X^{\epsilon}(1+X/(Bs))(BX\delta+s)/X^2\ll X^{\epsilon}\{1/(BX)+d\delta/R\}, \tag{M5}$$
其中 $BR<X$。

**退化对（Degenerate pairs）.** 对每个固定的 $b,b'$，按原来的坐标条件的计数为 $O(X^{1+\epsilon+O_D(M/k)})$。为看出这一点，把最后两个环面坐标按给定的边长划分成盒子。对盒子的占据数应用 Cauchy 不等式，并计入它们有限多个相邻盒子，即用边长各放大一个绝对常数后的对角计数的几何平均来界定交叉计数。对 $b=b'$，使用 (M2) 与 (M3)，并像 Wooley 引理 A.6 那样把根 $n$ 分成 $O_{k,J}(1)$ 个类，使得 $n\mapsto n^u,n^{u+1}$ 在一个类内保持差赋值（difference valuations）。对占据数用 Cauchy 不等式允许这些类分别处理。第一个同余在一个类上要求 $n'\equiv n\bmod R$。Wooley 引理 A.8 中首坐标相等的那部分，取 $r_1=R$，$r_2=R^2$，$L\ll X$，则把对角计数界定为
$$\ll_{k,J}X+X^2/R^2+\tau(R^2)\delta(X+X^2/R).$$
这里 $2\xi\ge 1$ 且 $\xi+(D-1)(1-\xi-\beta)>1$，给出所需的界。所有固定的放大仍由其严格余量迫使 (M2) 成立。

对每个根的选择都有 $d\mid b^k-b'^k$，这由把 $bc\equiv b'\bmod d$ 取 $u$ 次幂得到。于是对任一给定的 $d\mid R$，可以以该除子出现的所有有序素数对的比例为 $\ll_{k,J,\epsilon}X^{\epsilon}(1/d+1/B)$，因为对每个 $b$，$b'\bmod d$ 至多有 $k^J$ 个可能的剩余类。相同素数对的比例为 $O(X^{\epsilon}/B)$。对 (M5) 取平均，并用对角界截断。对每个 $d$，在比例为 $1/d$ 的项中用 $d\delta/R$，在比例为 $1/B$ 的项中用对角界除以 $X^2$。把 (M5) 中单独的 $1/(BX)$ 项对每一对及其有界多个根的选择只求和一次。对 $s=1$，使用对角界与比例 $O(X^{\epsilon}/B)$，因为此时 $d=R>B$。由于 $\tau(R)$ 至多依赖于 $k,J$，这就证明了
$$\frac{\mathcal M}{(BX)^2}\ll X^{\epsilon+O_D(M/k)}\left\{\frac{1}{BX}+\frac{\delta}{R}\right\}.$$
关于 $\beta$ 的第二个严格不等式说明 $\xi+(D-1)(1-\xi-\beta)>1+\beta$。现在 (M1) 给出节省 $(1+\beta)/(D(D+1))$，允许所述的各种损失。让 $\beta$ 趋近其上界即得 (M)。

### 5 双系数估计的算术变换（Arithmetic transforms of the two-coefficient estimate）

要在算术 A-过程或 B-过程内部使用双系数估计，我们必须知道第一次变换之后相位变成什么。它在单个剩余类上的限制有一个用其 Taylor 系数表述的便利描述。记 $q=X^U$，其中 $q\mid m^k$，而 $m$ 是有界多个标记素数的无平方因子乘积。固定模 $m$ 的一个剩余类。在 $p^e\parallel q$ 处、在其圆盘 $c_p+p\mathbb Z_p$ 上，设局部相位为 $\exp(2\pi i\Phi_p(x)/p^e)$，其中分子按模 $p^e$ 理解。在和中允许一个任意的实线性扭转。如 [6, §3] 中那样，要求 $\Phi_p(c_p+t)$ 是整系数幂级数，且其模 $p$ 的系数（到某个预先给定的有限阶）与
$$A_p(1+B_pt)^v+C_p+E_pt,\qquad A_pB_p\in\mathbb Z_p^{\times}$$
一致。最初 $v=k$，尽管常数与圆盘中心可以随 $p$ 变化。若每个长度至多 $X$ 的区间给出的和都被
$$(2mqX)^{\epsilon}m^{C}X^{1-g(U)} \tag{D1}$$
界定，我们就称 $g$ 是可用（available）的。此处默认隐含常数依赖于 $k$、$\epsilon$、标记的个数以及那个有限计算。下文 $m$ 的指数 $C$ 只依赖于该计算中的最大次数与变换个数。

**圆盘上的两个系数（Two coefficients on a disk）.** 对 $D\ge 3$，置 $A=\prod_{p\mid m}p^{\max(1,\lceil v_p(q)/(D+1)\rceil)}$，$r_i=q/(q,A^i)$。如 [16, 引理 A.9] 那样，对平移 $Ay$ 取平均，由于 $q\mid A^{D+1}$ 而得到一个关于 $y$ 的次数至多 $D$ 的多项式。对 $i=D-1,D$，把它的系数模一写作 $F_i(n)/r_i$。在每个整除 $r_i$ 的素数处，中国剩余定理把 $F_i(n)$ 等同于一个固定单位乘以 $\Phi_p(n+t)$ 中 $t^i$ 的系数 $\Phi_p^{[i]}(n)$。扭转给线性系数加上一个固定的数。

[16, 引理 A.8] 的间距论证（spacing argument）依赖于两个局部计数。对第一个，注意在每个圆盘上 $F_D'$、$F_{D-1}'$ 与 $F_{D-1}''$ 在各自的局部提升中都是单位：它们分别是 $\Phi_p^{[D+1]}$、$\Phi_p^{[D]}$ 与 $\Phi_p^{[D+1]}$ 的单位倍。因此两个系数映射都保持圆盘上两个自变量之差的赋值。在 $r_D\mid h=n'-n$ 的计数中，对 $h\ne 0$ 置 $c=(h,r_{D-1})$。对每个 $p\mid r_{D-1}/c$，函数
$$\frac{F_{D-1}(n+h)-F_{D-1}(n)}{c}$$

及其导数都是单位：由于两个自变量都属于固定的圆盘，故 $p\mid h$，而 $h/c$ 是 $p$ 进单位。因此每个给定的值在那块圆盘上至多选定一个剩余类，模 $r_{D-1}/c$ 中相应的素数幂，这由 Hensel 引理得到。对其余的对，固定 $n$ 与剩余 $F_D(n')-F_D(n)\bmod r_D$，就在这些圆盘上唯一确定 $n'\bmod r_D$。交换 $n,n'$ 亦有同样结论。这些正是引理 A.8 中的两个计数输入。于是它的对计数与引理 A.9 中临界的 Vinogradov 中值论证在固定圆盘上给出推论 A.10。特别地，次数 $D$ 处极限节省的可用正部为
$$\frac{\max\{0,\min\{1,2U/(D+1),D+1-U\}\}}{D(D+1)}\qquad(U\ge 1). \tag{D2}$$
推论 A.10 中的损失被 $O_D(\log m/\log X)$ 界定，正如 (D1) 所允许的那样。当 $U/(D+1)+\log m/\log X\ge 1$ 时，(D2) 中的正部已至多为 $(\log m)/(D\log X)$，因此在那里平凡估计就足够了。

**变换一个节省（Transforming a saving）.** 在 $0\le U\le 1$ 上取 $g(U)=U/2$。这一延拓以及 $U\ge 1$ 时的直线 $1-U/2$ 都由圆盘上的完备化得到 [6, §3]。对 $U\ge 1$，这里连续的分段仿射剖面满足
$$g(1)=\tfrac12,\qquad -\tfrac12\le a\le 0,\qquad 0\le a+b\le\tfrac12\quad\text{在每个片段 } g(U)=aU+b \text{ 上}. \tag{D3}$$
特别地，$H(l,w)=lg(w/l)$ 关于 $l$ 非减，并且在 $l,w\ge 0$ 的各自变量上是以常数一为常数的 Lipschitz 函数，且 $H(0,w)=0$。这可以在一个片段上由 $H(l,w)=aw+bl$ 验得。

A-过程把点 $(u,g(u))$（$u\ge 1$）送到
$$(u+1-g(u),\ g(u)/2). \tag{D4}$$
确实，写 $U=u+b_0$，$b_0=1-g(u)$。在 $p\mid m$ 处使用局部赋值 $\max(1,\lceil b_0v_p(q)/U\rceil)$ 的平移模。这个模及其与 $q$ 的 gcd 都介于 $X^{b_0}$ 与 $mX^{b_0}$ 之间。在平方归一化界中，对角花费 $O(mX^{b_0-1})$。对以 $h$ 索引的非对角平移，剩余导子等于 $q_0/(h,q_0)$，其中 $X^u/m\le q_0\le X^u$。归一化的差相位局部地化为前一个 jet 的导数，至多相差一个单位与一个仿射项，且指数为 $v-1$。由 (D3)，$q_0/(h,q_0)$ 的调整至多花费 $m(h,q_0)$。$(h,q_0)$ 在 $1\le h\le H_0$ 上的均值至多为 $q_0$ 的除子计数，可按 $k$ 与标记个数来界定。开平方即证明了 (D4)。若平移模超过 $X$，其因子 $m$ 已足以覆盖所声称的增益。完备化给出到 (D4) 中第一个点为止的延拓。

对 $U>1$，B-过程给出
$$1-\frac{U}{2}+(U-1)g\left(\frac{U}{U-1}\right). \tag{D5}$$
为看出对掩码（mask）的依赖，置 $Q=\operatorname{lcm}(q,m)$，$q'=\prod_{p^e\parallel q,\ e\ge 2}p^e$，故 $Q/q'\le m$。在 $e\ge 2$ 的圆盘上，Fourier 变换把对偶指标限制到单一圆盘上，局部变换在该圆盘上的模为 $p^{e/2}$。其相位是稳定值 $\Phi_p(x)+tx$，其中 $\Phi_p'(x)=-t$；其 jet 的幂为 $v/(v-1)$，至多相差单位重标度与仿射项。二次 Gauss 因子在圆盘上是常数。对 $e=1$，以及对不出现在 $q$ 中的掩码素数，单个类的变换只是一个常数乘以一个线性特征。这些因子被允许的实扭转吸收 [6, 命题 3.3 的证明]。在长度为 $L=Q/X$ 的中心频率区间中，去掉端点相位后归一化 Fourier 权的大小与总变差都是 $O(1/L)$。同一个界

在把两个端点指数分离后，这个界在长度 $L\ge Q/X$ 的二进壳层上成立。于是每个壳层至多贡献
$$(2mqX)^{O(\varepsilon)}m^C\sqrt{q'}\exp\{-H(\log L,\log q')\}.$$
由 (D3) 只需用最短的 $L$。把 $Q,q'$ 换成 $q$ 至多付出 $m$ 的一个固定幂。代入 $q=X^U$ 即给出 (D5)，并把对数个数的壳层吸收掉。

两个变换在添上完备化并取最大值之后都保持 (D3)：(D4) 的斜率为 $a/(2(1-a))$，而 (D5) 的斜率为 $a+b-\tfrac12$。Wooley 剖面中最初的差分线由至多三次把 (D4) 应用到完备化而得到。对有限次运算，人们一开始就取足够多的 Taylor 系数，以便在每个运算允许损失一个系数，还要应付最后的 $D+1$ 个系数。所遇到的每个幂 $v$ 都是 $k$ 的非恒定分式线性函数，行列式为 $\pm 1$。被禁止的值 $0,1,\ldots,D$ 与极点因此只排除有限多个 $k$。对其余每个 $k$，标记素数最终会避开相关有理系数及其分母的有限多个除子。把最终估计对至多 $m$ 个圆盘求和，就完成了对原始单项式的应用。

### 6 固定剩余类上的 Taylor 步长平均（Taylor-step averaging on a fixed residue class）

现在我们可以回到素数乘子。为在算术 van der Corput 论证的中间一步得到节省 $\omega_D$，我们必须允许两个变换所产生的局部相位。本质的变化是把 (M2) 中开根换成单个圆盘上函数的反演。像在算术 A-过程与 B-过程中那样，在掩码的每个素数处固定一个类。每个局部相位 $\Phi_p$ 在该圆盘上有整的 Taylor 展开。它到 $D+2$ 阶的 jet 模 $p$ 与一个幂 $(1+B_0(x-c_0))^v$ 的单位倍同余，至多相差一个仿射函数，其中 $B_0$ 是单位。我们在 jet 构造中排除有限多个例外素数。此外还要求 $v\notin\{0,1,\ldots,D+1\}$。对任何固定的字（word）与 $D$，这只排除有限多个初始次数 $k$，因为 jet 的指数是 $k$ 的非恒定分式线性函数。任意的实线性扭转是无害的。

使用第 4 节的参数与平均恒等式。Taylor 系数及其单位因子现在都逐素数地理解，并由中国剩余定理组装起来。特别地，把 $D-1$ 阶 Taylor 系数写作 $G_p=\Phi_p^{[D-1]}$，并置 $g_p=G_p'$。则 $\Phi_p^{[D]}=g_p/D$。精确的最后坐标等式 (M2) 现在读作
$$b^Dg_p(n)\equiv b'^Dg_p(n')\pmod{p^e}\qquad(p^e\parallel R).$$
倒数第二个限制 (M3) 适用于 $b'^{D-1}G_p(n')-b^{D-1}G_p(n)$ 的 CRT 组合，带有固定的局部单位因子。那里所用的因子 $h^2/(g,h^2)$ 仍能去掉所有舍入损失；它乘以公共系数，与 $b,n$ 无关。这里 $g_p$ 的下标用以区分局部导数与整数 $g=A^{D+1}/q$。

在每个 $p\mid R$ 处，把 $(\mathbb Z/p\mathbb Z)^{\times}$ 分成至多 $D$ 个集合，使 $D$ 次幂映射在其上为单射。例如取它的核的一个横截（transversal）及其核平移。使用平均素数 $b$ 的最大联合色类（joint color class）；它至少保留下 $D^{-J}$ 的比例。在固定的输入圆盘上，$g_p(n)\bmod p$ 是固定的单位。因此精确等式对每个 $p\mid R$ 蕴涵 $b\equiv b'\pmod p$。下文所有对都满足这一条件。对互异的素数置
$$t=b'/b,\qquad d=(b-b',R),\qquad s=R/d,\qquad bn'-b'n=dH. \tag{G1}$$

(G1) 中的整除性来自下面的局部构造。特别地 $d<B$ 且 $s>1$，因为大 $k$ 时 $R>B$。

固定 $p^e\parallel R$，略去下标 $p$，并记 $\theta=t-1$。函数 $g$ 与 $g'$ 在输入圆盘上是单位。存在唯一的解析映射 $w(x)$ 映入该圆盘，使得
$$g(w(x))=t^{-D}g(x).$$
确实 $g'$ 是单位，故 $g$ 在中心处的逆幂级数有整系数，且乘子为 $1\bmod p$。此外 $n'\equiv w(n)\pmod{p^e}$。解析函数
$$\psi(x)=\frac{w(x)-tx}{t-1}\equiv -x-D\frac{g(x)}{g'(x)}\pmod p$$
在局部有整系数。这些断言由把逆展开为 $x-c_0$ 与参数 $\theta$ 的级数得到；在 $\theta=0$ 时 $w(x)=x$。它的导数是单位：单项式 jet 给出
$$\psi'(x)\equiv -1-\frac{D}{v-D}=-\frac{v}{v-D}\pmod p.$$
这一计算中 $D\ge 3$，故求导去掉了 jet 的仿射部分。于是 $\psi$ 是从输入圆盘到某个圆盘的双射，具有整解析的逆，并在那里保持差的赋值。

若 $v_p(\theta)\ge e$，则 $n'\equiv n\pmod{p^e}$，此时 $bn'-b'n$ 与倒数第二个差都整除 $p^e$。否则令 $j=v_p(\theta)<e$。有 $n'-tn\equiv\theta\psi(n)\pmod{p^e}$，这就证明 (G1) 中的整除性。现在置 $z=dH/(b\theta)$，它是 $H$ 的单位倍。它属于 $\psi$ 的像圆盘，且 $n\equiv n_*=\psi^{-1}(z)\pmod{p^{e-j}}$。定义
$$F(x,z)=t^{D-1}G(tx+\theta z)-G(x),\qquad W(z)=F(n_*,z)/\theta.$$
在这些圆盘上 $F/\theta$ 是整解析函数，这可由按 $\theta$ 展开得到。在点 $n_*$ 处有 $tn_*+\theta z=w(n_*)$，因此 $F_x(n_*,z)=0$。Taylor 展开给出
$$F(n,z)\equiv\theta W(z)\pmod{p^{2e-j}}.$$
解析映射 $W$ 的一阶与二阶导数都是单位。事实上，写 $x'=tn_*+\theta z$，驻点条件给出
$$W'(z)=t^{D-1}g(x'),\qquad W''(z)=t^{D-1}g'(x')\left(t/\psi'(n_*)+\theta\right).$$
由于 $p\mid\theta$，所有以导数形式出现的因子都是单位。于是把倒数第二个差除以 $d$ 后，相关的模 $p^{2(e-j)}$ 相位就是 $W(z)$ 乘以一个单位，其中 $z$ 本身是 $H$ 的单位倍。在每个 $p\mid s$ 处 $H\bmod p$ 只有一种可能的剩余；把 $v_p(\theta)\ge e$ 的素数处的低精度输出丢弃。对固定的 $H$，$n$ 由 $\psi$ 的逆确定模 $s$，并由 (G1) 确定模 $b$。

剩下要计数落在长度为 $L=O(BX/d)$ 的区间中、且其模 $s^2$ 的 CRT 相位与某个整数相差不超过 $d\delta$ 的 $H$。在一个完整周期中，个数为 $O(d\delta s^2+1)$：在每个素数处，单位的一阶导数使局部映射在其单个圆盘上是单射。对不完整的周期，(M4) 的证明对每个非零 Fourier 频率给出同样的界，仍然成立。在剩余指数为一处，圆盘只有一个剩余；在更高的指数处，单位的二阶导数在圆盘上给出驻相界。事实上这里目标零剩余不出现。写 $z=\psi(x)$ 并在 $\theta=0$ 处展开，得到
$$W(\psi(x))\equiv (D-1)G-Dg^2/g'=-vG/(v-D)\pmod p.$$

最后一个恒等式用到 $G$ 的幂 jet，其指数为 $v-D+1$。右端在输入圆盘上是单位。另一种做法是，保留可能的零剩余至多花费 $L/s^2+O(1)$，即 $O(s)$，因为
$$BXd^2\le B^3X\ll R^3.$$
确实，在整个 $D-1\le U\le D$ 上 $\xi-\beta_D(U)\ge 1/3$：用 $\beta_D(U)\le (D-2)(1-\xi)/D$、$\xi\ge (D-1)/(D+1)$ 以及 $2(D-2)(D-3)\ge 0$。严格的选择 $\beta<\beta_D(U)$ 吸收舍入损失。我们恰好回到 (M5)。

剩下要界定圆盘上的对角计数。由于 $g'$ 是单位，$n,n'$ 的像模 $R$ 相等迫使 $n'\equiv n\bmod R$。对非零差 $l=n'-n$，置 $c=(l,R^2)$。若 $c=R^2$，这样的对的总数为 $O(X^2/R^2)$。否则，在每个 $p\mid R^2/c$ 处，解析函数 $(G(n+l)-G(n))/c$ 的值与导数都是单位，因为 $R\mid l$，$l/c$ 在这样一个素数处是单位，且 $G'$ 与 $G''$ 是单位。每个允许的模 $R^2/c$ 的非零剩余在圆盘上至多给出 $n$ 的一个类。对每个出现的 $c$，$l$ 有 $O(X/c)$ 个可能。求和即得上文所用的界 $O_{k,J}(X+X^2/R^2+\delta\tau(R^2)(X+X^2/R))$。最后，对给定 $d\mid R$ 的比例界现在仅由 $b'\equiv b\bmod d$ 得出；限制到最大色类至多花费 $D^{2J}$。除子平均对这一类相位给出同样的 $\omega_D(U)$，其中包括所有其保留 jet 满足所述有限例外条件的被变换输入。对单位元上的原始和，再加上至多 $m$ 个圆盘的估计，这是可容许的 $O(M/k)$ 损失。

### 7 邻近系数对计数的补全（Completing the count of close coefficient pairs）

在 §5 的任一固定圆盘上，设 $D\ge 3$ 固定，$D\le U\le D+\tfrac12$。设 $s$ 是已可用的通用圆盘剖面（generic disk profile），满足 (D3) 且 $s(2)<1/2$，并置 $a_0=U/(D+1)$，$L_0=2a_0-1$。如下节省是可用（available）的，其损失为 $O_D(\log m/\log X)+\epsilon$：
$$\frac{\min\{1,D+1-U+\eta\}}{D(D+1)},\qquad \eta=\min\{L_0s(1+1/L_0),(D-2)(1-a_0)\}. \tag{P1}$$
常数可以像 (D1) 中那样依赖于有限的输入剖面。增量 $\eta$ 来自两个最高 Taylor 系数之间的导数关系。在两个变量上都完备化之后，这一关系把频率限制在一条直线上，而我们可以估计沿这条直线的相消。

像之前一样置 $A=\prod_{p\mid m}p^{\max(1,\lceil v_p(q)/(D+1)\rceil)}$，并写
$$J=A^{D+1}/q\le m^{D+1},\qquad Y=X/A,\qquad H=A/Y^D,\qquad B=Y^{D-1},\qquad L=A^2/X=HB. \tag{P2}$$
来自整数部分的常数因子没有影响。令 $a=\log_X A=U/(D+1)+O(\log_X m)$。我们可以假设 $\log_X m$ 相对于 $D$ 足够小；否则因子 $m^{O_D(1)}$ 就已覆盖该断言。于是 $3/4\le a<1-c_D$，$H\ge 1$，且 $B\le L$。用中国剩余定理选取本原相位分子 $\Phi$ 的局部代表，在 $p\mid q$ 处带上必要的单位因子。对 $p\mid m$、$p\nmid q$ 取任一整提升。$\Phi(n+Ay)/q$ 的两个最高 Taylor 系数具有形式
$$\frac{f(n)}{A},\quad\frac{g(n)}{A^2},\qquad f=Jf_0=J\Phi^{[D]},\qquad g=Jg_0=J\Phi^{[D-1]},\qquad g_0'=Df_0. \tag{P3}$$
这些公式指的是在所示模处约化后的相容局部解析函数。在导子素数处所需的导数在乘以 $J$ 之前都是单位。

设 $M$ 计数 [16, 引理 A.9] 中的邻近对（close pairs），只保留最后两个系数条件。把区间指示函数放大为宽度 $O(X)$ 的非负光滑优函数，在

原来的区间上。设 $r$ 是 $f(n)-f(n')$ 模 $A$ 的带符号剩余。第一个条件给出 $|r|\le CH$。对 $r=0$，对角项与 [16, 引理 A.8] 中的量 $\mathcal N_1$（取 $r_1=A/(A,J)$，$r_2=A^2/(A^2,J)$，$\delta\ll B^{-1}$）给出
$$\mathcal M_0\ll m^{O_D(1)}X^{\epsilon}\left(X+X^2/A^2+B^{-1}(X+X^2/A)\right)\ll m^{O_D(1)}X^{1+\epsilon}. \tag{P4}$$
确实 $A^2\ge X$ 且 $B\ge Y$。该计数引理的圆盘证明只用上面建立的赋值与 Hensel 性质。

对 $r\ne 0$，用常数乘以次数为 $\lfloor cB\rfloor$ 的归一化 Fejér 核来放大第二个条件，其中 $c>0$ 是小的绝对常数；它的 Fourier 系数为 $O(B^{-1})$。把所得圆盘上满足 $f(n)-f(n')\equiv r\bmod A$、相位为 $\exp(2\pi ib(g(n)-g(n'))/A^2)$ 的关于 $n,n'$ 的光滑和记为 $K_r(b)$。对 $b=0$，每个 $n$ 给出 $O(J(1+X/A))$ 个 $n'$ 的选择，这是由除以 $J$ 后在圆盘上的单射性得到的。它对每个 $r$ 的贡献为 $O(JXY/B)$。这里 $Y/B=Y^{2-D}$ 至少节省 $X^{-1/8+O_D(\log_X m)}$。

**Fourier 直线（The Fourier line）.** 对 $br\ne 0$，把两个和都模 $A^2$ 完备化。由 Poisson 求和，每个归一化 Fourier 权为
$$O_N\left((X/A^2)(1+|h|/L)^{-N}\right).$$
我们只在 $|h|,|h'|\le LX^{\epsilon}$ 上工作；当 $N$ 增大时尾部任意小。两个权的中心指数在精确直线 $h+h'=$ 常数上是常数。在提取公共大小之后，它们剩余的平滑因子有有界总变差。在完备变换中写 $n=u+Av$。对 $v$ 模 $A$ 求和迫使 $h+Dbf(u)=0\bmod A$；第二个和同样迫使 $h'-Dbf(u')=0\bmod A$。因此
$$h+h'=-Dbr. \tag{P5}$$
驻点条件最初只给出模 $A$ 的 (P5)。但 $BH=L$，且对固定的 $D$ 有 $LX^{\epsilon}=o(A)$，故在这个范围上 (P5) 是整数的等式。令 $j_0=(J,A)$，$d=(bJ,A)$。则 $d\mid h$。对每个 $h$，第一个驻点条件在圆盘上至多留下 $d$ 个 $u\bmod A$ 的选择。给定 $u$，至多有 $j_0$ 个 $u'$ 能通过给定的差 $r$。在不被 $q$ 整除的任何素数处，$J$ 被 $A$ 的整局部因子整除，正如这些界所需。于是绝对的完备系数至多为 $A^2dJ$。由于 $d\le J|b|\ll JB\le JL$，对 $O(1+LX^{\epsilon}/d)$ 个指标求和即证明了一致的估计
$$|K_r(b)|\ll J^2X^{1+O(\epsilon)}. \tag{P6}$$
按 $(b,A)$ 与 $(r,A)$ 把非零的 $b,r$ 分组，并置 $\Gamma=(b,A)(r,A)$，$\gamma=\log_X\Gamma$。至多 $\tau(A)^2$ 个组中的每一组含 $O(BH/\Gamma)$ 个对；$\tau(A)$ 可由 $k$ 与标记个数界定。对 $\gamma\ge\eta$，这个计数已经给出 (P6) 中所需的节省。

**沿直线的相消（Cancellation along the line）.** 现在设 $\gamma<\eta$。除非 $j_0\mid r$，否则丢弃 $r$。设 $r_0$ 是由 $(J/j_0)r_0=r/j_0\bmod (A/j_0)$ 定义的模 $A/j_0$ 的剩余。在 (P5) 中两个驻点条件的支撑集上，$f_0(u)-f_0(u')\equiv r_0\bmod (A/d)$。因此，被略去的模 $A/j_0$ 的同余恰好可以通过对
$$\exp\left(2\pi i\nu\frac{f_0(u)-f_0(u')-r_0}{A/j_0}\right),\qquad 0\le\nu<d/j_0 \tag{P7}$$
取平均来施加。由于插入项的导子整除 $A$，驻点条件保持不变。由中国剩余定理，公式 (P7) 在任一素数因子集合上都同样成立。在因子

在我们使用它的那些因子上，完备系数是同一个相位的单变量 Fourier 变换之共轭的乘积的平均，其分子为 $T_\nu=bJg_0+Aj_0\nu f_0$ 模 $A^2$，频率为 $h$ 与 $h+Dbr$，至多相差一个模一常数。

把 $A=A_cA_b$ 分解为互素因子。当 $\alpha>v_p(bJ)$ 且 $\alpha>v_p(r)$ 时，把 $p^\alpha\parallel A$ 分配给 $A_c$。逐素数地，
$$A_b\le J(b,A_b)(r,A_b),\qquad d_c:=(bJ,A_c)\le J(b,A_c). \tag{P8}$$
当 $p^\alpha\parallel A_c$ 且 $\beta=v_p(bJ)$ 时，每个完备 Fourier 变换都消失，除非 $p^\beta\mid h$。除以 $p^\beta$ 后，局部相位的模为 $p^{2\alpha-\beta}$。由于 $\alpha>\beta$，它的 jet 是 $g_0$ 的单位倍的 jet。圆盘上的驻相法给出两个因子，绝对值各为 $p^{\alpha+\beta/2}$，其相位是同一个 Legendre 相位在两个平移后自变量处的取值。局部地，它们的自变量是 $w=h/d_c$ 与 $w+Dbr/d_c$ 的仿射函数，而且斜率是同一个单位。若 $r$ 中的同余在圆盘上有解，则 $v_p(r)\ge v_p(J)+1$：一阶导数是整的，且两个初始剩余模 $p$ 一致。因此该平移的赋值为 $v_p(r)-v_p(J)\ge 1$。用它除相位差，即将 Legendre jet 模 $p$ 求导。所得关于 $w$ 的核心和的模为
$$Q_c=\prod_{p^\alpha\parallel A_c}p^{2\alpha-v_p(b)-v_p(r)}=\frac{A_c^2}{(b,A_c)(r,A_c)}. \tag{P9}$$
若入射的幂为 $v$，这里相继的幂是 $v-D+1$、$(v-D+1)/(v-D)$ 与 $1/(v-D)$。局部变量的单位仿射重标度保持这些 jet。对 (P1)、(D4) 与 (D5) 的任何固定嵌套，每个运算只需比其输出 jet 多有限多个 Taylor 系数。新映射 $v\mapsto 1/(v-D)$ 的行列式为 $-1$。有限复合仍是非恒定的，故它的极点与保留 jet 的被禁值只排除有限多个次数 $k$。对其余每个 $k$，标记素数最终会避开固定的坏素数。

剩下要处理 $A_b$ 中的素数。圆盘条件与给定的差都逐素数地分解。因此我们可以让这两个变量在这些素数处的局部核中保持耦合。写 $d_b=(bJ,A_b)$，于是 $d=d_cd_b$。用于 (P6) 的两个初等提升计数，仅在这些素数幂上，就把耦合核的乘积界定为 $A_b^2d_bJ$，其支撑在 $d_b\mid h$ 上。作为 (P5) 上 $h$ 的函数，它的周期为 $A_b^2$。因此写 $h=dw'$ 时，其周期为 $A_b^2/d_b$。把 $w'$ 限制在一个这样的等差数列上，长度至多相差 $X^{O(\varepsilon)}$ 为 $N=L/(d_cA_b^2)$，而核心变量中的步长在每个核心素数处都是单位。以 $l=\log_XN$，$z=\log_XQ_c$，(P8)–(P9) 给出
$$l\ge L_0-2\gamma-O_D(\log_Xm),\qquad 1-\gamma\le z-l\le 1+O_D(\log_Xm). \tag{P10}$$
确实 $d_cA_b^2\le J^3\Gamma^2$，因为 $A_b$ 与 $A_c$ 中的因子互素。此外恰好有 $Q_c/N=X(J,A_c)/(r,A_c)$；核心的定义包含了 $v_p(bJ)<v_p(A)$。对这里所用的有限输入剖面 $s(2)<1/2$；由单调性 $\eta\le L_0s(2)$，故 $l$ 与零有正距离。把 (D1) 以输入剖面 $s$ 在 $V=z/l>1$ 处应用于差相位。允许 $m^{O_D(1)}X^{O_D(\varepsilon)}$，完备核心振幅为 $A_c^2d_c$ 乘以所得的一维和。乘以两个 Fourier 权，对等差数列的界求和并应用分部求和，即得
$$|K_r(b)|\ll m^{O_D(1)}X^{1+O_D(\epsilon)}N^{-s(z/l)}. \tag{P11}$$
至于前面的因子，恒等式
$$(X/A^2)^2A_c^2d_cA_b^2d_b(A_b^2/d_b)N=X$$

保留了耦合核的周期所带来的节省。在一个仿射片段 $s(V)=pV+b_1$ 上，函数 $h(l)=ls(1+1/l)$ 的斜率为 $p+b_1$，由 (D3) 它介于零与 $1/2$ 之间。同时 $|p|\le 1/2$。先把 (P10) 用于 $z-l$，再用于 $l$，即得每个 gcd 组的总节省：
$$\gamma+ls(z/l)\ge\gamma+h(l)-O_D(\log_Xm)\ge h(L_0)-O_D(\log_Xm)\ge\eta-O_D(\log_Xm).$$

合并 (P4)、零频率项、(P6) 中的除子尾部以及 (P11)，并以 Fourier 权 $O(B^{-1})$ 求和，得到
$$M\ll m^{O_D(1)}X^{\epsilon}\left(X+HX^{1-\eta}\right).$$
由于 $H=A^{D+1}/X^D=JX^{U-D}$，代入 $|S|/X\ll X^{\epsilon}(M/X^2)^{1/[D(D+1)]}$（如 [16, 引理 A.9] 中那样），即证明 (P1)。

### 8 数值证书（The numerical certificate）

对比较界 $6.256096135$，初始剖面用 $\sigma_W$ 一直到 $U=10$，用下降的十次直线一直到 $U=11$，此后取零。定理 1 的计算使用更大的种子以及下面列出的补充估计。一轮（round）保留当前剖面并并入它的两个变换。在一个片段 $g(u)=au+b$ 上，新的直线及其定义域由下表给出。

| | 旧自变量 $u$ 的像 | 新斜率与截距 |
|---|---|---|
| A | $u+1-g(u)$ | $\dfrac{a}{2(1-a)},\ \dfrac{b-a}{2(1-a)}$ |
| B | $u/(u-1)$ | $a+b-\tfrac12,\ 1-b$ |

完备化对 A 填满第一个像点之前的区间，而 B 则反转区间的顺序。所有片段都保持有理。一旦算出它们的交点，在每个片段的一个有理内点处作比较就确定了包络。

估计 (M) 既可直接使用，也可通过 §6 中它的推广使用。在整数截断处节省为 $1/[D(D+1)]$。在取不同区间上可用估计的最大值时，证书要求剖面连续且非增。这一条件保证：对每个不超过 $X^M$ 的约化分母，大小为 $M$ 的一步都具有所声称的节省。

对 $D\ge 4$ 且 $D\le U\le D+1$，一个方便的无限延拓取
$$\frac{D+1-U}{D(D+1)}\qquad\text{与}\qquad\frac{2(D+1)-U}{(D+1)^2(D+2)}$$
的最大值。第二条直线是次数为 $D+1$ 的 (M)。这两条直线相交于
$$U=(D+1)\frac{D^2+D+2}{D^2+2D+2},\qquad s(U)=\frac{1}{D^2+2D+2}.$$
在两个片段上使用 (4) 给出它们的合并贡献
$$T_D=\frac{1}{D+1}\log\frac{(D^2+D+2)(D+1)(D+2)}{D^4}. \tag{5}$$
作为比较，(3) 贡献 $2\Lambda_D=2(D+1)^{-1}\log(1+2(D+1)/D^2)$。它们的精确差为
$$2\Lambda_D-T_D=\frac{1}{D+1}\log\left(1+\frac{D^2}{(D^2+D+2)(D+1)(D+2)}\right),$$

为正。于是新的平均步骤在每一个这样的导子区间上都改进了极限代价。

第一版的计算从 Wooley 的剖面出发，用到次数 16。我们把 §6 的估计并入到这一次数，并用从左起的最小值替代包络。随后进行三轮。每一轮以当前基线开始，用 (D4) 与 (D5) 的变换在深度 16 内形成包络。把这个包络用于 (P1) 的右端，对 $3\le D\le 15$，把 (P1) 的输出并入进入该轮的基线，并取从左起的最小值。因此每次应用 (P1) 都只取用在该轮开始之前已可用的估计。

这些轮之后，我们把 (D4)、(D5) 应用到深度 28，并恢复次数 $32768$ 以内的普通 Wooley 估计。我们并入次数 $32768$ 以内的直接素数乘子估计，以及对 $3\le D<32768$ 用最后确定的圆盘剖面作一次 (P1) 应用，然后取从左起的最小值。在 $U=32768$ 处的拼接接入无限延拓 (5)。种子为 $u_0=141/79$，$t_0=17/79$。在 $137{,}468$ 个精确有限单元中，有 $93{,}606$ 个下降单元在种子之后作出贡献。对 $32768\le D<50000$ 我们直接对 (5) 求和。对这一个特定的上界表达式，精确的外包（outward enclosure）为
$$6.2196801874486599377242995423\le C(s)\le 6.2196801874486990509421694737.$$
由 (1) 与上端点得到 $C\le 6.219680188$。

验证器只用整数与分数。为包住 $\log x$，它提取 2 的幂，对 $[1,2]$ 中的约化自变量写 $y=(x-1)/(x+1)$，并对正项级数 $2\sum_{j\ge 0}y^{2j+1}/(2j+1)$ 求和。第一个被略去的项除以 $1-y^2$ 界定余项。每个加权项都在间距为 $10^{-28}$ 的网格上向外舍入。无限尾部用解析方法界定。例如 $0\le 2/[D(D+1)]-\Lambda_D\le 4/[3D^3(D+1)]$，这由把 $2-\frac{d}{dt}\log(1+2t+2t^2)$ 从 $0$ 积分到 $1/D$ 得到。公式 (5) 随后允许与一个收敛的初等尾部作进一步比较。这些外包既涵盖截断误差，也涵盖数值求值误差。

第一版的外包从 [6] 的矩与表示论证、[16] 的中值估计与间距估计，以及上文证明的导子估计出发。验证器用这些输入构造剖面并计算 (1)。

### 9 极限剖面中的精确支撑线（The exact supporting line in the limiting profile）

在 [8] 的精细构造中，把对数导子为 $V$ 的变换后相位的节省记为 $H(V)$。其分段仿射的界进入 §2 的标记矩递推。精细构造保留驻相环域（stationary annuli）上的 Fourier 估计，并保留一次算术平移之后剩下的模。我们从它的外包出发，而不是从 §8 中所求值的初始剖面出发。用 [8] 的解析估计，极限经典系数满足
$$\limsup_{k\to\infty}G(k)/k\le 6.216216301169.$$
旧的经认证的代价介于 $6.2162163018144242$ 与 $6.2162163019127078$ 之间，因此这一变化是对底层剖面的严格改进。

在 Davidson 的精细代价计算中，四次环形 Fourier 单元后接一次 A-过程，其精确方程为
$$H(V)\ge g-f(V-2),\qquad g=16/93,\qquad f=61/372,\qquad 248/125\le V\le 124/59.$$

确实，固定的四次 Taylor 直线是 $3V/250$。它的环形 B-变换的斜率与截距为 $(-61/125,1)$，而其 A-变换是 $1/2-61V/372$。所引的端点属于该预印本的 `core_cells(2, True, critical_degree=4)` 返回的、包含 2 的单个单元。先前的尾部用 $g_0=43/250$，$f_0=7/40$。保留证书的其余部分。置 $x=U-D$，$a=2(D+x)/(D+1)-1$，并设
$$B_D(x;g,f)=\frac{(g+f)a-f-x}{D+g+2f}.$$
对 $D\ge 385$，在如前的同一区间 $-1\le x$ 上并入混合节省 $(1+B_D)/(D(D+1))$，只要 $B_D\ge 0$。原尾部中所有的参数检验继续成立。确实 $g<863/5000$ 且 $f>3/20$，故单乘子支撑线仍支配混合线。当 $B_D\ge 0$ 时，$x\le g$ 且 $B_D\le (1+g)/384$。同时 $a\ge 381/385$。因此
$$2\le 1+\frac{1+B_D}{a-B_D}\le\frac{41}{20},\qquad a-B_D>2g,\qquad 1-g>4/5,\qquad 2g<1-6/385.$$
例如，由这些同样的界，$x+DB_D=(g+f)a-f-(g+2f)B_D$ 介于零与 $g$ 之间。这些不等式带严格余量地验证了混合约束、零频率约束与长度约束，与原证明中一样。在 $D-1$ 处进入新的次数时，附加的直线低于前一层次数的平台，因为 $(1+g)/D<2/(D-1)$；在第一个拼接点 $U=384$ 处，旧的经认证纵坐标也超过这条直线。在它的另一端点处，它重新接上旧的单乘子帽，或者被带有新参数的单乘子直线覆盖。更明确地说，在 $B_D$ 的零点处，关系 $x=(g+f)a-f$ 与更强的单乘子支撑蕴涵单乘子直线仍处于其平台上。因此与旧剖面取最大值就给出一个连续、非增的改进。种子交叉与生长导子桥（growing-conductor bridge）仍然可用。

下面是归一化价格中节省的一个显式下界。对 $D\ge 386$，旧剖面在 $I_D=[D-41/50,D+17/100]$ 上恰好就是它的旧混合线。为检验左端点，在前一层次数上，其下降的单乘子直线在 $U=(D-1)+9/50$ 处已低于下一层次的混合线。为检验右端点，用 $B_D(17/100;g_0,f_0)>0$。每一条都是有理函数之间的不等式；清分母后得到关于 $D-386$ 的、系数非负且常数项为正的多项式。在 $I_D$ 上 $B_D(x;g,f)\ge B_D(x;g_0,f_0)$，这在两个端点处已验。两者都是仿射的，且关于 $x$ 递减。在原价格表达式中作分部积分表明，这些区间上的增益可由对 $2\log(s_{\mathrm{new}}/s_{\mathrm{old}})/U^2$ 积分来给出下界。在给定区间上用 $\log((1+b)/(1+c))\ge (b-c)/(1+b)$，把 $b$ 的最大值放在分母、把最大的 $U$ 放在 $U^2$ 中，并用中点法则对仿射分子积分（这里它是精确的）。由此得到的第 $D$ 个增量的下界为
$$R_D=\frac{99000(40D^2+37286D+5499)}{(100D+17)^2(500D+261)(9300D^2+23176D+2501)}.$$
直接作整数加法，把每个求和项向下舍入，给出
$$10^{-27}\sum_{D=386}^{200000}\lfloor 10^{27}R_D\rfloor=0.000000000743887279515002276.$$
从原来的经认证上端点减去它，得到 $6.2162163011688204378108368917$。这个计算只计入这些尾部区间。它还把旧的有限前缀在 $U=384.5$ 处抬高，仅高度变化一项就使纵坐标抬高超过 $7.43\cdot 10^{-13}$。

### 10 三十七次幂（Thirty seventh powers）

Wooley 在 [15] 中证明了 $G(7)\le 31$。我们使用 Vaughan 与 Wooley 的偶次矩 [12, §9] 得到完整的矩界 $\mu(83/4)\le 14.2715994993$。随后两次缩短给出对一个普通变量与二十九个标记变量的劣弧估计。

置 $e(t)=\exp(2\pi it)$，$\mathcal A(X,R)=\{n\le X:p\mid n\Rightarrow p\le R\}$。对每个满足 $|\chi|\le 1$ 的完全乘性函数 $\chi$，置
$$f_\chi(\alpha;X,R)=\sum_{n\in\mathcal A(X,R)}\chi(n)e(\alpha n^7).$$
一致许可指数（uniform permissible exponent）是指：对所有这样的扭转以及所有 $R\le X^{\eta(\epsilon)}$，都有 $\int_0^1|f_\chi|^s\ll_\epsilon X^{\mu(s)+\epsilon}$。普通光滑和的整圆偶次矩通过展开与正性给这一族同样的初始界。Hölder 插值也是一致的。

#### 10.1 带乘性扭转的实第一步（The real first step with multiplicative twists）

我们说明如何使用 [13, 引理 2.2、2.3 与 3.3] 的实第一步。把第一对取为 $|f_\chi|^2|f_\chi|^{s-2}$。一个公除子 $d$ 贡献标量 $|\chi(d)|^2$。在大 gcd 情形，如 (2.12)–(2.13) 那样的 Möbius 反演给出尺度 $P/c$（$c>D$）上的两个和。Hölder 不等式与一致的 $s$ 次指数估计其贡献为
$$P^{\mu(s)+\epsilon}\sum_{c>D}c^{-2\mu(s)/s}.$$
对 $\mu(s)>s/2$，取 $D=P^{\delta}$ 即给出严格的节省。当 $P/c$ 低于 $P^{\xi}$ 时，平凡界花费 $P^{O_s(\xi)}$；在 $\delta$ 之后选取 $\xi$，再在 $\xi$ 之后选取光滑性参数。这也证明了在所有更短尺度上使用许可指数是合理的。第二个根至多为 $M$ 的那部分花费 $PM\int|f_\chi|^{s-2}$。

在其余情形，(2.17)–(2.19) 中的标准光滑分解 $w=uv$ 给出标量 $\chi(u)$ 与公共的缩短序列 $\chi(v)$。用 Möbius 方法提取两个变量的额外除子 $e$，得到标量 $|\chi(e)|^2$。所有这些标量都被一界定。引理 2.2 中与 $u$ 互素的和在插入 $\sum_{a\mid(n,u)}\mu(a)$ 之后服从同样的界，因为 $n=an'$ 提取出 $\chi(a)$。因此 Hölder 不等式给出三个因子 (2.23)–(2.26)，其估计一致。缩短和的可变上端点是（对每个固定的 $d,e,\pi$）单个序列的初始部分和的最大值。引理 3.2 的极大不等式关于 Fourier 系数是一致成立的。在 $u^7$ 的一个纤维上，对互素和的模平方取平均，给出各单位的七次幂类上非负平方范数之和。每个类至多有 $O_\epsilon(u^{\epsilon})$ 个单位原像。类内的 Cauchy 不等式给出对角项以及 (3.13)–(3.15) 的非对角核 $K_\chi$，后者带有权 $\chi(x)\chi(y)$。

这里，即使在混合积分内部，对移动端点的依赖也可以去掉。若 $Q$ 是最大端点，$D_Q(\beta)=\min(\lfloor Q\rfloor+1,(2\|\beta\|)^{-1})$，则区间的 Fourier 反演把极大部分和界定为 $\int_0^1D_Q(\beta)|f_{\chi,\beta}(\alpha)|\,d\beta$，其中 $f_{\chi,\beta}=\sum_{n\in\mathcal A(Q,R')}\chi(n)e(\alpha n^7+\beta n)$，光滑截断 $R'$ 取该步的。Jensen 不等式随后展开与正交性给出
$$\int_0^1|K_\chi|^2\tilde f_\chi^{2w}\ll_w(\log(2Q))^{2w}\int_0^1|K_1(\alpha)|^2|f_1(\alpha;Q,R')|^{2w}\,d\alpha.$$

确实，对每个固定的 $\beta$，展开积分中的每个求和项的绝对值至多为 1，且其频率方程就是普通的无权方程。这是一个整圆上的正计数，可以对其应用随后无权的差分法或优弧/劣弧估计。

下面是下文用到的所有行的递推。实第一步差分法的参数为 $t=1$。把它的矩阶记为 $u$，深度记为 $J$，初始偶混合阶记为 $b_1$。置
$$S_i=\sum_{m=1}^{i}\varphi_m,\qquad q_i=1-S_i,\qquad h_i=i-6S_i,\qquad b_i=b_1-2(i-1)\quad(1\le i<J).$$
于是 $P^{q_i}$ 是缩短后光滑和的尺度，而 $P^{h_i}$ 是第 $i$ 层上所有平移范围与乘子范围之积的指数化大小。置 $p=b_{J-1}$。第一步之后的偶混合均值以非负的无权解计数作为优函数，这由正交性得到。对这个均值，人们使用 Vaughan 与 Wooley 的经典有效差分不等式（*Further improvements in Waring's problem, IV*，引理 2.2），并用到 [12, 引理 2.2 的证明, (2.9)] 中平方后的混合因子。在最后一层，辅助和的二阶与四阶矩的指数为 $K_1=1+h_J$ 与 $K_2=2+3h_J$。每一行的参数都满足 [12, 定理 3.4] 的情形 (Ib)，如下文所验证。

对所述的 $c$，置 $a=2(1-c)-1/2$，$b=1/2-(1-c)$。恒等式 $a+b+c=1$ 与 $2a+4b=1$ 具有非负的权，由 Hölder 不等式给出上指数
$$T=aK_1+bK_2+cq_J\mu(p/c).$$
对 $D_i(w)=1+h_{i-1}+\varphi_i+q_i\mu(w)$，从 $Y_J=\max\{T,D_J(p)\}$ 开始。从 $i=J-1$ 倒退到 $i=2$，置
$$Y_i=\max\left\{D_i(b_{i-1}),\ \frac{q_i\mu(2b_{i-1}-b_i)+h_i+(b_i-1)\varphi_{i+1}+Y_{i+1}}{2}\right\}.$$
这里 $D_i$ 是对角项，第二个分支由对其余项应用 Cauchy 不等式得到。由此得到的 $u$ 阶输出界是
$$1+\varphi_1+\mu(u-2),\qquad 1+q_1\mu(u-2)+(u-2)\varphi_1,$$
$$(u-3)\varphi_1+\tfrac12\{h_1+(b_1-1)\varphi_2+Y_2+q_1\mu(2(u-2)-b_1)\}$$
的最大值。特别地，第一个例外分支被显式保留。在这些公式中，所有实输入都由先前建立的指数之间的 Hölder 插值来界定。具有相同轮数的行可以独立求值。

**实第一步中的除子（The divisor in the real first step）.** 我们验证 Wooley（*Breaking classical convexity in Waring's problem*）中 (3.2)–(3.5) 的非对角项，取 $s=u$、$t=1$。它的权（包括 $M_1$ 的外层幂）为
$$M_1^{u-3}\sum_{d\le D}\sum_{\pi\le R}\sum_{e\le P/M_1}d^{2-u/2}e^{u/2-1}T_1(d,\pi,e).$$
单独的对角项由他的 (3.14)–(3.15) 覆盖。写 $M_1=P^{\varphi_1}$，$D=P^{\gamma}$，$R\le P^{\eta}$，$Y=P/(de)$，并置 $A_1=M_1/d$。他的非对角和 $K$ 的每个求和项都有 $m\in(A_1,A_1R]$，$m$ 光滑，且 $1\le y<x\le Y$，$m^7\mid x-y$。因此除非 $Y>A_1^7$，$K$ 为零。缩短后的光滑和长度为 $Y/A_1$。

在固定的 $d,\pi,e$ 处，用光滑矩阶 $v=2(u-2)-b_1$ 与 $b_1$ 应用 Cauchy 不等式。前者在长度 $Y/A_1$ 上由 Wooley 引理 3.2 界定，对所考虑的扭转也成立。对后者，积分涉及 $|K|^2$ 以及缩短后光滑和的偶次幂 $b_1$。对截断上端取最大值可以用 Fourier 完备化以对数代价去掉。这个偶混合均值中的正交性允许在解计数中取所有系数的绝对值。置 $z=x+y$，$h=(x-y)/m^7$。则
$$27m^{-7}(x^7-y^7)=\Psi_1(z;h;m),\qquad z\le 2Y,\qquad 1\le h\le Y/A_1^7.$$
把方程乘以 27 使它的每个光滑变量加倍。它们仍然光滑。现在略去由此得到的支撑限制以及互素性与奇偶性条件，就得到底数 $X=2Y$、第一个模 $A_1$、缩短长度 $X/A_1$ 的标准偶混合计数。确实 $A_1<m\le A_1R$，正是 Vaughan–Wooley IV, (2.1) 中的模范围。他们对引理 2.2 的证明，特别是步骤 (2.9)，用所示的对角项与下一层项界定这个平方混合均值。选取每个后续模 $A_i=X^{\varphi_i}$，$2\le i\le J$。

先置 $d=1$，写 $\beta=\log_P(P/e)$。至多相差常数，以 $P$ 为底的模指数变为 $\psi_1=\varphi_1$，$\psi_i=\beta\varphi_i$（$i\ge 2$），其中 $\beta_0=7\varphi_1\le\beta\le 1$。在之前的递推中用
$$S_j=\sum_{i\le j}\psi_i,\qquad q_j=\beta-S_j,\qquad h_j=j\beta-6S_j,$$
$$K_1=\beta+h_J,\qquad K_2=2\beta+3h_J,\qquad D_j(w)=\beta+h_{j-1}+\psi_j+q_j\mu(w),$$
并在所有混合分支中用 $\psi_i$ 代替 $\varphi_i$。把由此得到的倒向递推记为 $Y_2(\beta)$。一个完整的二进 $e$-区间（连同其成员个数与它们的权）至多花费 $P^{\sup C(\beta)+\epsilon}$，其中上确界在该区间上取，
$$C(\beta)=(1-\beta)u/2+(u-3)\varphi_1+\tfrac12\{h_1+(b_1-1)\psi_2+Y_2(\beta)+q_1\mu(v)\}.$$
在一个最大值之前的每一项都是 $\beta$ 的仿射函数，或者是某个仿射函数与某个更早的最大值的非负和。因此 $C$ 是凸的。验证器检验 Vaughan–Wooley 的假设，并在两个端点处求这个界。对每个带正权的辅助矩，$1\le\ell\le 2$ 且 $1\le J\le 6-\ell$。它按情况检验几何 $(\alpha)$、$(\beta)$ 或 $3S_J\le\beta$ 下的 (Ib)，以及或者 $J\le 1+\lfloor(7-J-\ell+1)/2\rfloor$，或者
$$S_i+7(\psi_{i-1}+\psi_i)\le 2\beta\qquad(3\le i\le J).$$
这些都是关于 $\beta$ 的仿射不等式。若指定了递增的辅助超出量，则平凡许可指数 $2r$ 给出递增的差 $r$，其值不进入 (Ib)。

最后置 $\rho=\log_Pd$。在实际参数中 $\log_PX=\beta-\rho+O(1/\log P)$，$\log_PA_1=\varphi_1-\rho$。非空性给出精确条件 $\beta>7\varphi_1-6\rho$。因此上述所有范围的对数与它们在 $\max(\beta,\beta_0)$ 处的值相差 $O(\gamma+1/\log P)$。$A_1\le X^{1/7}$ 这个界直接由非空性得到，在端点处亦然。严格序关系与 (iii) 中的余量对充分小的 $\gamma$ 保持。一致性可以通过在宽度为 $\delta$ 的固定网格上把 $\log_XA_1$ 向下舍入来看出，同时保留所有后面的指数 $\varphi_i$。把 $R$ 换成 $RX^{\delta}$ 覆盖原来的模区间。平移范围与光滑变量范围都增大，故同一个偶计数是上界。有限网格在指数上花费 $O(\delta)$，而对每个继承的光滑均值，$\eta,\delta$ 都可以取得足够小。对 $d,\pi$ 的求和至多花费 $P^{\gamma+\eta}$，因为 $2-u/2<0$，且只出现 $O(\log P)$ 个二进 $e$-区间。这就证明了该行的估计，其指数中含 $O_u(\gamma)+\epsilon$。Wooley 的收缩 (4.4)–(4.8)，先固定 $\gamma$ 再令其任意小，给出所声称的许可输出。

#### 10.2 来自 Vaughan–Wooley 偶次矩的证书（A certificate from the Vaughan–Wooley even moments）

分数输入取自 R. C. Vaughan 与 T. D. Wooley 所印的偶指数，*Further improvements in Waring's problem, IV: higher powers*, Acta Arith. 94 (2000), 203–285, §9。从 $\mu(0)=0$、$\mu(2)=1$、$\mu(4)=2$ 以及他们七次幂表中 $3\le s\le 16$ 的 $\mu(2s)=\lambda_s$ 出发。例如 $\lambda_{10}=13.6055676$，$\lambda_{12}=17.2932208$。正交性把这些初始界转移到完全乘性扭转后的光滑和上。

用与上面相同的归一化与递推，接连十轮分别使用
$$27,\ 39,\ 39,\ 38,\ 39,\ 39,\ 34,\ 24,\ 10,\ 1$$
个有理参数行。每一行的第一差分参数都是 $t=1$。深度为 2、3 或 4，两个辅助矩的阶为 2 与 4。每一轮使用上一轮末尾的凸包。验证器在除子尺度区间的两端检验 Vaughan 与 Wooley 的定理 3.4(Ib)，并在取任何新的凸包之前插入两个所得非对角指数中较大的一个。所有阶段的输出都在 $10^{-10}$ 网格上向上舍入。

最终界为
$$\mu(83/4)\le\frac{142715994993}{10000000000}=14.2715994993,\qquad \mu(83/4)-(83/4-7)\le 0.5215994993.$$
连同同一 Vaughan–Wooley 表中完整的二十四阶矩一起，这对下文的高度计算已经足够。十轮使用 290 个见证。它们的完整数据在 `vw2000_rows.json` 中。辅助文件 `certificates/seventh/verify_vw2000.py` 重放这些计算。

#### 10.3 固定的一族标记根（A fixed family of marked roots）

固定初始根尺度 $P$ 与充分小的 $\eta>0$。选取 $J$ 个互不相交的素数窗口，其指数在 $(\eta/2,\eta)$ 中，使得对窗口中所有 $p_j$ 的选择都有
$$P^{1-\eta/3}<\prod_{j=1}^{J}p_j<P^{1-\eta/4}.$$
例如取充分大的 $J$ 使 $(1-7\eta/24)/J\in(\eta/2,\eta)$，在该数附近取互异的中心使其和为 $1-7\eta/24$，并取小的固定正宽度。设 $w$ 光滑，紧支撑在 $(0,\infty)$ 中；对代表和取 $w\ge 0$ 且在某个区间上为正。把窗口素数限制为 $p\equiv 3\pmod 4$ 以及 $p\equiv 2\pmod\ell$，其中 $\ell$ 取遍 [8] 的有理导子检验中整除某个驻相指数或剩余奇次数的奇素数。中国剩余定理与等差数列中的素数定理在每个固定窗口中给出正的倒数和质量。取每个正根 $x$，其系数为 $w(x/P)$，且在每个窗口中恰有一个带重数的素因子。剩余整数 $x/(p_1\cdots p_J)$ 为 $O(P^{\eta/3})$，故不含窗口素数。它的取值范围是一个长度与 $P/\prod p_j\gg P^{\eta/4}$ 相当的区间。对这些不受限制的余因子求和，加上固定窗口中倒素数和，即知该和有质量 $\asymp P$。对每个固定的优弧模，所有窗口素数最终都是单位。于是通常的余因子 Poisson 估计给出与标记构造中相同的完备和核；余因子上的光滑权恰好是 $w(z/(P/\prod p_j))$。在标准的一致多对数优弧范围内，余因子长度仍超过 $P$ 的某个固定幂。

若某些带标号的素数已被固定并移除，设 $m$ 为它们的乘积，$Y=P/m$，$I$ 为剩余窗口的集合。$n$ 处的子系数是 $w(n/Y)$ 乘以在每个 $j\in I$ 中恰出现一次、在被移除窗口中零次出现的指示。$n$ 的所有素因子至多 $P^{\eta}$。额外的互素掩码 $p\nmid n$ 可以通过在这些素数处把扭转取零来施加。指示提取是精确的。若 $z\in\mathcal T_I$，且 $\chi_z(p)=z_j$ 在窗口 $j\in I$ 中的允许素数处成立，在这些窗口中的不允许素数处、在被禁止素数处及被移除窗口处为零，而在其余素数处为一，则
$$\int_{\mathcal T_I}\prod_{j\in I}z_j\,\chi_z(n)\,dz=\mathbf 1\{\text{对 } n \text{ 的所有计数与互素限制}\}.$$
互不相交与唯一分解为每个 $n$ 证明这一恒等式。于是 Minkowski 不等式把一致的 $s$ 次矩（$s\ge 1$）转移到这个子上，且没有来自投影的损失。分部求和去掉 $w(n/Y)$，代价为被它的总变差与上确界界定的常数。对 $Y\ge P^{\gamma}$，用 $P^{\eta}\le Y^{\eta/\gamma}$，其中 $\eta$ 在 $\gamma$ 与每个所需的矩容差之后选取。在更小的状态用通常的初始尺度平凡损失。把剩余窗口相继分组，以达到每个预先给定的块长度，相对对数单位的超出为 $O(\eta/\gamma)$。与最后一个余因子之间可能的间隙也是 $O(\eta/\gamma)$。严格的导子余量与块截断的有限选择允许这些误差。在坏纤维容斥中固定任何进一步的标号子集，都留下恰好同样形式的子。这就证明了有理圆上所需的继承性，包括在非整的终端阶处，对这一种正表示权的选择成立。

#### 10.4 三十七次幂的一个振幅覆盖（An amplitude cover for thirty seventh powers）

仍记 $P$ 为根尺度。本小节中 $F$ 始终是上述带非负标记系数的和，而 $f$ 是带一个光滑权、该权支配那些系数的普通和。在宽的普通劣弧 $\mathfrak m^*$ 上我们用
$$\int_{\mathfrak m^*}|f|^{56}\ll_\epsilon P^{48+\epsilon}.$$
对振幅 $y$（$0\le y\le 1$），把 $E_y$ 记作二进带 $|F|\asymp P^{1-y}$。该带定义中的固定因子是无害的。

**固定振幅下的逐次纤维估计（Successive fibre estimates at a fixed amplitude）.** 考虑序列 $(M_i,z_i)_{1\le i\le d}$，置 $L_i=M_i-10^{-6}$，并假设 [8] 的有理标记模导子判据在每一阶段都成立，且节省严格大于 $2z_i$。对一个一致的终端矩界 $U_h(Y)\ll Y^{h-7+D}P^{\epsilon}$（$h\ge 7$），定义
$$C=\prod_{i=1}^{d}(1-L_i/7),\qquad y_{\max}=\min_{1\le i\le d}z_i\prod_{j<i}(1-M_j/7).$$
空乘积为一，空序列则允许 $y_{\max}=1$。于是对 $0\le y\le y_{\max}$，标记纤维论证给出
$$|E_y|\ll P^{-7+B(y)+\epsilon},\qquad B(y)=(h+2d)y+CD. \tag{*}$$
这里以及下文，$\epsilon$ 包含原尺度上的一个容差，它可以在固定窗口之前取得任意小。

对 (*) 中的截断细节，在 $|F_Y|\ge Y/W$ 上对 $r=h+2d$ 阶矩积分。在精确分解 $F_Y=\sum_mF_m(m^7\alpha)$ 中，有 $\sum_m1/m=O(1)$ 且 $Y^{L_1/7}\le m\le Y^{M_1/7}$。大小小于 $c(Y/m)/W$ 的子项之和至多 $Y/(2W)$，只要取足够小的固定 $c$。因此加权 Hölder 不等式把好点上的母矩用常数乘以
$$\sum_m m^{r-3}\int_{\text{good}}|F_Y|^2|F_m(m^7\alpha)|^{r-2}\mathbf 1_{|F_m(m^7\alpha)|\ge c(Y/m)/W}\,d\alpha$$
来界定。

在每个相关的 $m^7$-纤维上，$|F_Y|^2$ 的二进和为 $O(Y^2P^{\epsilon})$。变量替换为每个原像提供 $m^{-7}$。子的截断矩在相对高度至多 $y/(1-M_1/7)+O(1/\log P)$ 处可用。对剩余步骤归纳给出 $O(P^{\epsilon}Y^{r-7}(Y/m)^{D\prod_{i>1}(1-L_i/7)})$ 乘以 $m^{-1}$，正如所需要的那样。在坏点上，通常的标记容斥选取一个非空部分积 $a$，其子的大小 $\gg Y/W$。在尺度 $Y/a$ 上其相对高度至多 $(\log W-\log a)/\log(Y/a)+O(1/\log P)\le\log W/\log Y+O(1/\log P)$。对剩余标记个数作同阶归纳可适用，因为其求和至多花费常数乘以 $\sum_a a^{7-r}$，而后者在所有用到的阶处收敛。底层尺度的损失按标记缩短论证中的方式在原尺度上支付。一致的正导子余量允许这些截断中的所有固定因子。

**插值到一个物理分裂（Interpolation to one physical split）.** 对 $1$ 与 $30$ 之间的整数 $t$，在 $E_y\cap\mathfrak m^*$ 上用 Hölder 不等式，并结合普通第 56 阶矩与 (*)，给出
$$\int_{E_y\cap\mathfrak m^*}|f|^t|F|^{30-t}\ll P^{23-g_t(y)+\epsilon},\qquad g_t(y)=\frac{t}{56}+(30-t)y-\left(1-\frac{t}{56}\right)B(y).$$
证书的十七个闭区间覆盖 $[0,1]$。在 $1923177/50000000=0.03846354$ 之前用 $t=15$，在其余十六个区间上用 $t=1$。前十六个用终端 $h=83/4$ 与向上舍入的 $\mu(h)=14.2715995$。最后一个从 $y=0.0516095839$ 开始，并用到完整的偶次矩 $\mu(24)=17.2932208$。20 个导子对经由 [8] 的双完备化估计的 62 个有理链满足严格检验 $\sigma=2z+10^{-10}$。在每个指定区间上增益是仿射的。在它们的端点处代入给出
$$\min_{\text{rows}}\min_y g_t(y)/t=\frac{5929862850588488729}{21046480000000000000000000}>2.8\cdot10^{-7}.$$
文件 `certificates/seventh/old_seed_global.json` 提供所有端点与导子见证。对 $|F|\le 1$，混合 $(1,29)$ 积分平凡地为 $O(P)$。

为过渡到单个固定的表示，置 $U=\int|F|^{30}$。整圆正交性与正的普通包络给出 $U\le\int|f||F|^{29}$（在计数的解中把一个标记槽换成普通槽）。在普通优弧上普通第 30 阶矩为 $O(P^{23})$，故 Hölder 把贡献界定为 $O(P^{23/30}U^{29/30})$。在指数为 $t$ 的劣弧单元上，Hölder 给出界
$$\left(\int_{E_y\cap\mathfrak m^*}|f|^t|F|^{30-t}\right)^{1/t}U^{1-1/t}.$$
除以 $P^{23}$ 后，这些估计连同严格增益与只有 $O(\log P)$ 个二进单元，由吸收法蕴涵 $U\ll P^{23}$。把这个界代回最后一个显示式，就对单个物理乘积 $fF^{29}$ 在 $\mathfrak m^*$ 上给出严格的幂节省。环形剪枝用到普通矩阶 $30>14$ 与精确的标记阶 30。于是标记优弧下界以一个普通根与二十九个标记根适用。

#### 10.5 优弧上的正性（Positivity on the major arcs）

写 $P=N^{1/7}$。选取根权，使它在 $30^{-1/7}$ 附近为正，其普通包络光滑、非负、支撑远离零且不小于它。于是乘积 $fF^{29}$ 的实奇异积分在三十个变量都相等的那个点附近对一个坐标作变量替换后为正。对固定的模 $q$，一旦 $P$ 充分大，所有标记素数都超过 $q$。对每个标记根的不受限制余因子作 Poisson 求和，给出 $a/q$ 处的普通完备和，并对每个素因子元组给出同样的 archimedes 权。它的归一化乘以它们乘积的倒数和，后者被正的上、下常数界定。在每个固定的优弧核心上，归一化之后误差趋于零，因为所有余因子范围都有正的幂长度。对宽弧的外部，[8] 中的普通剪枝估计与 $\int|F|^{30}\ll P^{23}$ 给出，对某个 $\tau>0$，
$$\int_{\mathcal M^*\setminus\mathcal M(U)}|fF^{29}|\ll U^{-\tau/30}P^{23}.$$
这里核心由 $q(1+P^7|\alpha-a/q|)\le U$ 组成。在令 $P$ 趋于无穷之前，先取足够大且固定的 $U$。

为完整起见，每个目标都有本原局部解。对 $p\ne 7$，$\mathbb F_p$ 中包含零的七次幂集合至少有 $1+(p-1)/7$ 个元素。Cauchy–Davenport 定理用七个求和项覆盖整个域。预先指定一个等于 1 的附加单位根，再用 Hensel 引理提升它。在 $p=7$ 时，模 $49$ 的每个类都有大小至多 $24$ 的带符号整数代表，因此是至多 24 个 $1^7$ 或 $(-1)^7$ 的副本之和。对零类用一对相消项。一个单位坐标可以按 $7^jt$（$j\ge1$）变动，从而把下一个七次幂数字改变 $7^{j+1}t$ 乘以一个单位。这在所有更高层给出解，且局部密度一致为正。额外的坐标可以在初始同余中置零。在大素数处，三十个求和项的通常完备和估计给出局部因子中从 1 开始的绝对可和误差，且关于 $N$ 一致；见 [8] 的局部到整体论证。于是奇异级数一致地有正下界。主项 $\gg P^{23}$，被剪去的环域可以做得比它的一半还小，而劣弧节省 $P$ 的一个固定幂。$fF^{29}$ 在 $N$ 处的 Fourier 系数对每个充分大的 $N$ 为正。它的支撑由三十个正七次幂之和组成。

### 11 固定次数的界（Finite-degree bounds）

在固定次数下，证明用到局部导子阶的分布。对在 $q$ 中阶为 $e$ 的标记素数，把 $\log_Xp$ 之和记为 $\theta_e$。用零阶质量填充使总和为 $\theta=M/k$。于是 $U=\sum_e\theta_e$。导子阶为零的素数只施加一个单位掩码。容斥留下的是步长与活跃导子互素的等差数列。在每个等差数列上，领头局部 jet 被一个可逆仿射替换改变。因此，在未归一化的 Weyl 与 Taylor 估计中把 $X$ 当作上盒长度，不会增加额外的指数。同样的论证在差分之后去掉不活跃的平移掩码。于是 Taylor 次数 $D$ 的步长指数为 $s_e=\lceil e/(D+1)\rceil$，其中包括 $s_0=0$。系数 $D+1-i$ 的分母 $R_i$ 的对数为
$$r_i=\sum_e\theta_e\left(e-(D+1-i)s_e\right)^+.$$
在固定的 $U$ 处，$e$-轴上的下凸包给出每个仿射导子检验在容许分布上的最坏值。区间并集用有理端点检验。双系数检验中的对角项要求 $D(D+1)\sigma\le 1$。

以最初 $i-1$ 个 Taylor 系数相等为条件。系数 $i$ 有 $O(1+\delta_iR_i/R_{i-1})$ 个容许差，其中 $R_0=1$ 且 $\delta_i\asymp Y^{-(D+1-i)}$。对一个固定的差，对系数单元的占据数用 Cauchy 不等式，把平移后的相关用恰好重合的相关来界定。低坐标中的窗口可能按固定因子增大。结果把双系数估计中的因子 $1+X/Y^D$ 换成 $1+R_1/Y^D$。同样的论证可以迭代。在 $j$ 个等式与再一次近系数条件之后，归一化的精确顶部计数有界
$$X^{-1}+R_{j+1}^{-1}+\delta_{j+1}\left(\frac{R_{j+1}}{XR_j^2}+\frac{1}{R_j}\right).$$
这是 [16, 引理 A.8] 中赋值与 Hensel 的估计，其中根差被 $R_j$ 整除。对有限多个幂映射给初始剩余染色，即得以有界重数给出所需的赋值条件。

在单项式相位中作算术 A-步之后，我们也用 Taylor 检验。它们的相邻阶差经检验保持长度间隙，并且至多损失在其导子阶中每单位下降一个素数的对数权。平均的偶然 gcd 随后支付这些下降。在振幅 $X^{1-v}$ 处，标记矩界具有形式 $E_h+(h-r)v$ 与 $(1-L/k)E_h+(h+2-r)v$。后者只在导子检验节省大于 $2v$ 处使用。验证器检验所有振幅层次的一个有理覆盖。

#### 11.1 固定次数下的 Fourier 完备化（Fourier completion at fixed degree）

有限次平移也能包住一个 Fourier 变换。对 $i$ 次外差分与 $j\ge1$ 次对偶差分，分离出导子阶至多 $i+j+1$ 的素数。把这个截断记为 $e_0$，它们的总导子权 $b$ 满足
$$0\le b\le\min(U,e_0(M-U)/(k-e_0)).$$
对它们的导子陪集求和后，以 $\log X$ 为单位，归一化长度剩下 $L=1-b$，导子剩下 $U-b$。剩余根式的权至多 $M/k-b/e_0$。这个不等式由阶分布利用 $\sum_ee(k-e)\theta_e=M-U$ 得到。在存活的素数处，可用的赋值足以把一份因子放入每次平移，并留下两份给终端的二次估计。

当所选的外平移的总指数为 $C_0$ 时，第一次完备化看到的导子为 $P_1=U-b-C_0$。它的对偶长度指数为 $Y_1=P_1-L$。若在这次使用 B 之前所需的节省为 $2^i\sigma$，则选取对偶节省 $\omega_1>2^i\sigma-L+P_1/2$。下一组中第 $h$ 步的平移的指数至多 $Y_1-2^h\omega_1$，且至少是存活的根式权。于是总指数为 $C_1$ 的中间组留下的导子为 $P_1-C_1$。它在完备化之后的下一个对偶长度是 $L-C_1$。在终端阶段用二次界，其在导子指数 $Q$ 与长度指数 $L_*$ 处的归一化节省至少为 $\min(Q/2,L_*-Q/2)$。把总平移与可用的赋值预算作比较。这些条件关于所选的平移总量、导子与对偶高度都是仿射的。程序消去平移总量并检验 $b$ 的区间端点。

为处理一个素数处的所有驻相根，在每个对偶剩余类内给有界多个根标号。每次算术平移都含根式，故标号在差分过程中保持不变。在随后的驻相分支上，固定频率处的导数是原驻相根模 $p$ 的一个非零幂。因此即使剩余权任意且有界，驻相剩余也只有有界多个。这在每个至少为二的终端指数处给出平方根界。偶发的指数一会贡献一个周期为 $p$ 的有界系数。配套文件 `certificates/notes/finite-dual.md` 中的赋值计算检验

一次被丢弃的赋值其累计代价至多为 $p$ 的一个幂。因此除子平均在取平方与开根之前就支付了它。

对某些经典见证，有理标记素数取自单个固定的剩余类。取 $p\equiv 3\bmod 4$，并对每个整除有限字表所用某个驻相幂映射指数的奇素数 $\ell$ 取 $p\equiv 2\bmod\ell$。于是幂映射在每个平方陪集上都是单射。在指数一的情形，这样一条分支上的完备和变成该陪集上 $\lambda s^B+\mu s^A$ 的加性特征和。两个幂互不相同，$B\ne 0$，且 $\lambda\ne 0$。把 $s$ 写成一个固定常数乘以平方，即得有界次数的有理函数的通常平方根界。现在只需保留一份终端赋值。进入 B 本身的输入仍保留两个名义幂，因为每个 B 之后都跟着一个 A-步。等差数列中的素数定理给出经典论证所需的素数窗口。这一细化与标记族一起使用，而它的余因子仍提供优弧剩余类。

#### 11.2 在外层平移中移除导子素数（Removing conductor primes during the outer shifts）

外层算术差分可以移除低阶素数。用 $i\ge1$ 次外平移与 $j\ge1$ 次内平移，并保留一份终端赋值。写 $e_0=i+j$，$\theta=M/k$。在 $e_0$ 以上的素数中保留导子阶最高的那些，至多到根式权 $h\le\theta$。当这样的素数足够多时，它们的平均阶至少为 $U/\theta$；否则全部保留。移除其余素数并给每个存活者 $i$ 个平移因子的代价至多为
$$\max(e_0\theta,\ k\theta-(k-i)h).$$
每次外平移需要至多 $\theta$ 的强制权。若其最大指数 $1-2^u\sigma$ 在 $u\le i$ 时超过 $\theta$，就把剩余的因子分配到未用的容量上。内平移与最后的保留量决定在存活者上留下多少导子。总的外平移指数 $C_0$ 给出第一次 Fourier 导子 $U-C_0$，其长度指数为 1。

用容斥消解不活跃的剩余限制，可能把某个求和项的长度从 $X$ 缩小到 $Z$。对偶权的尺度于是变成 $q/Z$。用尺度 $q/X$ 的平移盒子覆盖它。额外的因子 $O(X/Z)$ 与 Poisson 前因子中的 $Z/X$ 相消。除子平均处理平移过程中不想要的导子缩减。

对九次证书，有用的导子大小接近 $M=3$。在 $M=3$ 时，两个外部平移可以用接近 $31/20$ 的总指数。在 $U=3$ 时对偶导子指数接近 $29/20$，其长度指数接近 $9/20$。两个内部平移在原和中给出极限节省 $\sigma=3/40$。有限见证使用严格余量并覆盖每一个相关的导子。有限证书为所加的区间给出有理端点选择。仿射插值给出每个区间内部的选择。

移除步骤也可以先于两次 Fourier 变换。若中间算术组花掉指数 $C_1$，则第二个 Fourier 导子的指数为 $P_1-C_1$，第二个对偶长度的指数为 $L-C_1$。在每个保留下来的素数处，为每次平移保留一份赋值，并为终端剩余估计保留一份。因此接下来那组平移保证进入任一 Fourier 步时名义指数至少为二。对偶发的指数一与零，一位的完备化与随后的剩余权在名义指数 $E$ 与实际指数 $e$ 处的损失至多 $(E-e)/2$。在 $j\ge1$ 次平移之后，下一组的损失取 $2^{-j}$ 次幂。在这个倒向计算中，把实际赋值减少一的代价至多 $1/2+2^{-j}\le 1$。除子平均支付每一次这样的减少。

在十二次时，四个普通根与 58 个标记根的分配具有精确标记阶

$C=62$。该计算迹（trace）证明
$$E_{1131/19}\le\frac{1092619269833}{41800000000000}<1/38.$$
普通的劣弧节省至少为 $\frac{2460243389}{14300000000000}$，而环形阶为 62。这给出 $G(12)\le 62$，以及对本原局部容许目标几乎所有的阶 31。

对 $w=k(k+1)$，普通劣弧第 $w$ 阶矩给出一个幂节省（带 $a$ 个普通根与 $b$ 个标记根），只要
$$\frac{a}{w}-\left(1-\frac{a}{w}\right)E_{bw/(w-a)}>0.$$
一个 $C>b$ 阶的偶标记矩是精确的（sharp），一旦对某个满足 $u(w-1)\le w(C-1)$ 的先前阶 $u$ 有 $C-u-(w-C)E_u>0$。把一个带符号因子换成普通包络，然后在劣弧上用阶 $w,u,C$ 应用 Hölder 不等式。显示的限制使三个权都非负。普通第 $C$ 阶矩处理宽的优弧。宽优弧环域上的普通指数为 $aC/(C-b)>k+2$，如 [9, 6] 中那样。对中间次数，表示有 $a+b\ge 4k$，这对本原局部条件足够。对相应的核应用 Bessel 不等式，在局部容许目标上给出几乎所有的阶 $\lceil a/2\rceil+\lceil b/2\rceil$。

对八次幂取六个普通根与 31 个标记根。在 $w=72$ 时插值阶为 $r=372/11$。有理外包给出
$$E_r\le\frac{9648863279079}{121000000000000},\qquad \frac{6}{72}-\frac{66}{72}E_r\ge\frac{1351136720921}{132000000000000}>0.$$
在 $u=504/17$ 处，$38-u-34E_u$ 中的余量至少为 $918501489/85000000000$。因此 $C=38$ 是一个精确的标记矩。环形阶为 $228/7>10$，且 $37\ge 4k$。所得的表示有 $6+31=37$ 个求和项。Wooley 在 [17, 附录 C] 中得到相同的个数。[8] 中独立的数域论证给出 38。对所检验的 37 个根的域分配，记录到的最大余量约为 $-0.01909$；这一数值观察使一致的 37 项问题仍然开放。

#### 11.3 在最终劣弧估计中使用全光滑因子（Using full-smooth factors in the final minor-arc estimate）

设 $S$ 为全上光滑和，$F$ 为标记和。在偶的全光滑阶 $v$ 处，选取 $\tau=(k-2E_v^{\mathrm{sm}})/v^2>0$。第二个偶阶 $t>k+1$ 与 [4, 定理 3.3] 的证明给出：在 $\mathfrak M(P^{1-\rho/(2\tau)}R)$ 之外有 $\sup|S|\ll P^{1-\rho+\epsilon}$，只要
$$0<\rho<\left(t+\frac{1+E_t^{\mathrm{sm}}}{2\tau}\right)^{-1},\qquad \frac12<1-\frac{\rho}{2\tau}<1.$$
光滑性界 $R$ 可以选得使这些优弧位于 [6] 的宽普通弧内部。两个全光滑超出量都来自 [12] 的偶容许指数。标记的 $E_r$ 来自有限导子计算。

对 $a$ 个全光滑、$o$ 个普通与 $b$ 个标记根的分配，置 $w=k(k+1)$，$r=bw/(w-o)$。用普通第 $w$ 阶矩与全光滑逐点界的 Hölder 不等式给出劣弧节省
$$\frac{o}{w}+a\rho-\left(1-\frac{o}{w}\right)E_r.$$
对精确的标记阶 $C>b$，未标记因子相关的环形阶为 $(a+o)C/(C-b)$。当 $k\ge 14$ 时，在 [3, 定理 1.3] 中取外宽 $P$，其中取 $t=\lfloor k/2\rfloor$。因此

环形阶必须超过 $2\lfloor k/2\rfloor+4$。这对普通的剪枝界也足够。用 $F$ 的精确第 $C$ 阶矩作 Hölder，在宽度 $Q=(\log P)^{1/15}$ 的核心之外给出对数节省。

在核心上，[2, 定理 6.2 的证明] 中的标准光滑展开与 [6] 中的标记展开有相同的归一化完备和与奇异积分。光滑与标记的领头常数都为正。光滑展开的误差大小为 $O(P^{a+o+b-k}Q^3(\log P)^{-1/4})$。通常的本原局部条件在 $a+o+b\ge 4k$ 时成立。对密度界，偶分配为 Bessel 不等式在本原局部容许目标上提供平方核。

| $k$ | $a$ | $o$ | $b$ | $C$ | $10^6$ 倍节省的下界 | 上界 |
|---|---|---|---|---|---|---|
| 16 | 4 | 0 | 84 | 90 | 2842 | 88 |
| 17 | 4 | 0 | 90 | 96 | 839 | 94 |
| 18 | 4 | 0 | 96 | 102 | 1363 | 100 |
| 19 | 5 | 0 | 102 | 108 | 3635 | 107 |
| 20 | 5 | 0 | 108 | 114 | 3997 | 113 |

### 12 数域上的比较（The comparison over number fields）

我们沿用 [8] 的约定。把由整 $k$ 次幂生成的 $\mathcal O_K$ 的加法子群记为 $J_k$。界 $G_K(k)\le s$ 的意思是：$J_k$ 中绝对范数充分大的每个全正 $\nu$ 都是至多 $s$ 个幂 $x_i^k$ 之和，其中 $x_i$ 是非零的全正代数整数，且 $|N_{K/\mathbb Q}x_i|\ll_{K,k,s}|N_{K/\mathbb Q}\nu|^{1/k}$。范数阈值可以依赖于 $K$。本原局部宽度要求每个有限完备化中有一个单位坐标。对 [8] 中记作 $H_K(k)$ 的量，我们写作 $\Gamma_{0,K}(k)$。它对数域的上确界对每个 $k$ 都是有限的。在 $k=5,\ldots,10$ 处，12 月 2 日的公开域界为 $17,24,31,38,44,50$。未发表的七次改进使用 $\mu_K(83/4)\le 14.2711519171$ 以及对一个普通根与 29 个标记根具有正最小节省的十四区间覆盖。在 $k=9$ 时，公开构造在 $K$ 上取七个普通根与 37 个标记根，而有理构造取五个普通根与 38 个标记根。

#### 12.1 解析阶（Analytic orders）

应用 [8, 定理 11.2]。它的第二个备选在容许偶阶 $S$ 本身给出 $G_K(k)\le\max(S,\Gamma_{0,K}(k))$。在那个论证的术语中，整数 $b$ 计数普通变量。其余变量使用阶为 $r$、亏损为 $D$ 的标记矩。条件包括 $S>2k$、$b/w>(1-b/w)D$ 与 $S-b\ge r(1-b/w)$，其中 $w=k(k+1)$。随附分发的 `anc/number-field/linear/all_degrees.py` 的预备分支正是带严格余量地检验这些条件。它在次数递增时的阶为
$$60,\ 66,\ 72,\ 80,\ 86,\ 94,\ 100,\ 106,\ 114,\ 120.$$
[8] 的定理 5.26 对素数 $p\ge 5$ 给出 $\Gamma_{0,K}(p)\le p$，从而立即解决四个素数行。

#### 12.2 合数次数的数值上限（Numerical ceilings for the composite degrees）

为求值表 1，使用 [8, §4] 中的单值化子（uniformizer）与加权 Witt 估计。若 $p^a\parallel k$，置 $m=k/p^a$，$r=a+1$，$H=(\mathbb F_q^{\times})^m$，$f_0=[\mathbb F_p(H):\mathbb F_p]$，$t=[\mathbb F_q:\mathbb F_p(H)]$。设 $L$ 为 $\mathbb F_p(H)$ 中的剩余代价，故 $tL\le m$。驯顺位（tame places）至多花费 $k+1$。若 $f_0\ge r$，则 [8] 的引理 4.6 与非分歧估计在该位处给出 $4k+r$。

对阈值向量 $N_j$，置 $L_s=\sum_{j=s}^{a}[N_j/p^s]$，$V=(p-1)\sum_{s=1}^{a}p^{s-1}L_s$。奇位界为 $r+tL(L_0+V)$。在二处，系数模二的约化其核长度为 $L_0$，被二消灭。因此全长为 $2L_0$，而它的 $2^s$ 倍长度至多 $L_{s-1}$（$s\ge1$）。与 [8, (4.3)] 中相同的位数计数把包含所保留的根在内的代价界定为 $r+tL(3L_0+2V)$。下表中的条目或者用 [8, (4.3)] 的常数阈值，或者用 [8, 定理 4.4] 的证明中的显式加权阈值。

| $k$ | 二进位（Dyadic places） | 奇野位（Odd wild places） |
|---|---|---|
| 12 | $f_0<3$：$tL\le2$，$N=(7,10,10)$，界 229 | $p=3$：34 |
| 14 | $f_0<2$：$tL\le3$，$N=(5,5)$，界 110 | $p=7$：26 |
| 15 | 驯顺 | $p=3,5$：42 与 32 |
| 16 | $tL=1$，$N=(5,8,12,16,16)$，界 320 | 无 |
| 18 | $f_0<2$：$tL\le2$，$N=(5,5)$，界 74 | $p=3$：$N=(5,9,9)$，界 85 |
| 20 | $f_0<3$：$tL\le2$，$N=(17,17,17)$，界 421 | $p=5$：42 |

对小二进剩余像，各种可能性由 $|H|=(q-1)/\gcd(m,q-1)$ 得到。在次数 12、14、18 与 20 处，例外的 $q$ 分别为 $\{2,4\}$、$\{2,8\}$、$\{2,4\}$ 与 $\{2,4,16\}$。在这些情形 $H$ 是它张成的子域的全部非零元素集，故 $L=1$。这些界对每个分歧指数成立。

### 计算材料（Computational material）

随附的源码档案包含表 1 经典列的精确有限见证、七次幂分数矩与振幅检验，以及有理尾部计算。`certificates/README.md` 中的说明指出每一行的输入。对 $11\le k\le 20$ 的域阶，整数递推与 [8] 一同分发。所计算的不等式进入上面的解析表示论证。

## 参考文献（原文照录，未译）

[1] J. Bourgain, C. Demeter and L. Guth, Proof of the main conjecture in Vinogradov’s mean
     value theorem for degrees higher than three, Ann. of Math. (2) 184 (2016), 633–682. DOI.
 [2] J. Brüdern and T. D. Wooley, On Waring’s problem for larger powers, J. Reine Angew. Math.
     805 (2023), 115–142. Author’s copy.
 [3] J. Brüdern and T. D. Wooley, Estimates for smooth Weyl sums on major arcs, Int. Math. Res.
     Not. IMRN 2024 (2024), 14662–14688. DOI.
 [4] J. Brüdern and T. D. Wooley, Estimates for smooth Weyl sums on minor arcs, Bull. Lond.
     Math. Soc. 57 (2025), 657–668. DOI.
 [5] S. Chow and R. Dietmann, A linear bound in Waring’s problem, 2026. arXiv:2611.29821.
 [6] M. Davidson, Linear bounds and restricted moments in Waring’s problem, 2026.
     arXiv:2611.38306. Manuscript source.
 [7] M. Davidson, An improved asymptotic coefficient for Waring’s problem, first version, 1
     December 2026, Hexagon 2612.00087v1.
 [8] M. Davidson, Efficient differencing and linear bounds in the Waring–Siegel problem, 2
     December 2026, arXiv:2611.38310v2.
 [9] R. C. Vaughan, A new iterative method in Waring’s problem, Acta Math. 162 (1989), 1–71.
[10] R. C. Vaughan and T. D. Wooley, Further improvements in Waring’s problem, II: sixth powers,
     Duke Math. J. 76 (1994), 683–710.
[11] R. C. Vaughan and T. D. Wooley, Further improvements in Waring’s problem, Acta Math.
     174 (1995), 147–240.
[12] R. C. Vaughan and T. D. Wooley, Further improvements in Waring’s problem, IV: Higher
     powers, Acta Arith. 94 (2000), 203–285.
[13] T. D. Wooley, Breaking classical convexity in Waring’s problem: sums of cubes and quasi-
     diagonal behaviour, Invent. Math. 122 (1995), 421–451.
[14] T. D. Wooley, New estimates for smooth Weyl sums, J. London Math. Soc. (2) 51 (1995),
     1–13. DOI. Author’s copy (PDF).
[15] T. D. Wooley, On Waring’s problem for intermediate powers, Acta Arith. 176 (2016), 241–247.
[16] T. D. Wooley, Explicit linear bounds in Waring’s problem, 29 November 2026, Appendix A.
     Hexagon 2611.01301v1. PDF.
[17] T. D. Wooley, Explicit linear bounds in Waring’s problem, revised 3 December 2026, Hexagon
     2611.01301v2.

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

10. **翻译范围**：第一批（导读层）覆盖 PDF 第 1–5 页（题录、摘要、§1–§3）；§4–§12 的全文译文已补入本文件正文。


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

## 参考文献（原文照录，未译）

[1]   M. A. Bennett, Fractional parts of powers of rational numbers, Math.
      Proc. Cambridge Philos. Soc. 114 (1993), 191–201.
[2]          , An ideal Waring problem with restricted summands, Acta
      Arith. 66 (1994), 125–132.
[3]   F. Beukers, Fractional parts of powers of rationals, Math. Proc. Cam-
      bridge Philos. Soc. 90 (1981), 13–20.
[4]   B. J. Birch, Waring’s problem in algebraic number fields, Proc. Cam-
      bridge Philos. Soc. 57 (1961), 449–459.
[5]   K. D. Boklan, The asymptotic formula in Waring’s problem, Mathe-
      matika 41 (1994), 147–161.
[6]   E. Bombieri and J. Pila, The number of integral points on arcs and
      ovals, Duke Math. J. 59 (1989), 337–357.
[7]   J. Brüdern, Sums of squares and higher powers, J. London Math. Soc.
      (2) 35 (1987), 233–243.
[8]          , Iterationsmethoden in der additiven Zahlentheorie, Disserta-
      tion, Göttingen, 1988.
[9]          , On Waring’s problem for cubes and biquadrates, J. London
       Math. Soc. (2) 37 (1988), 25–42.
[10]          , Sums of four cubes, Monatsh. Math. 107 (1989), 179–188.
[11]           , On Waring’s problem for fifth powers and some related top-
       ics, Proc. London Math. Soc. (3) 61 (1990), 457–479.
[12]           , On Waring’s problem for cubes, Math. Proc. Cambridge Phi-
       los. Soc. 109 (1991), 229–256.
[13]          , Sieves, the circle method, and Waring’s problem for cubes,
       Habilitationschrift, Göttingen, 1991, Mathematica Göttingensis 51.
[14]          , A sieve approach to the Waring-Goldbach problem, II. On
       the seven cube theorem, Acta Arith. 72 (1995), 211–227.
[15] J. Brüdern and É. Fouvry, Lagrange’s four squares theorem with al-
     most prime variables, J. Reine Angew. Math. 454 (1994), 59–96.
[16] J. Brüdern and T. D. Wooley, On Waring’s problem: a square, four
     cubes and a biquadrate, Math. Proc. Cambridge Philos. Soc. 127
     (1999), 193–200.
[17]         , On Waring’s problem: two cubes and seven biquadrates,
       Tsukuba J. Math. 24 (2000), 387–417.
[18]         , On Waring’s problem for cubes and smooth Weyl sums, Proc.
       London Math. Soc. (3) 82 (2001), 89–109.
[19]         , On Waring’s problem: three cubes and a sixth power, Nagoya
       Math. J. 163 (2001), 13–53.
[20] M. Car, Le problème de Waring pour l’anneau des polynômes sur un
     corps fini, Séminaire de Théorie des Nombres 1972–1973 (Univ. Bor-
     deaux I, Talence), Lab. Théorie des Nombres, CNRS, Talence, 1973,
     Exp. No. 6, 13pp.
[21]          , Waring’s problem in function fields, Proc. London Math.
       Soc. (3) 68 (1994), 1–30.
[22] M. Car and J. Cherly, Sommes de cubes dans l’anneau F2h [X], Acta
     Arith. 65 (1993), 227–241.
[23] J. W. S. Cassels and R. C. Vaughan, Ivan Matveevich Vinogradov,
     Biographical Memoirs of Fellows of the Royal Society 31 (1985), 613–
     631, reprinted in: Bull. London Math. Soc. 17 (1985), 584–600.
[24] J.-R. Chen, On Waring’s problem for n-th powers, Acta Math. Sinica
     8 (1958), 253–257.
[25]          , On the representation of a large even integer as the sum of
       a prime and the product of at most two primes, Sci. Sinica 16 (1973),
       157–176.
[26] R. J. Cook, A note on Waring’s problem, Bull. London Math. Soc. 5
     (1973), 11–12.
[27] H. Davenport, Sur les sommes de puissances entières, C. R. Acad.
     Sci. Paris, Sér. A 207 (1938), 1366–1368.
[28]         , On sums of positive integral kth powers, Proc. Roy. Soc.
       London, Ser. A 170 (1939), 293–299.
[29]          , On Waring’s problem for cubes, Acta Math. 71 (1939), 123–
       143.
[30]          , On Waring’s problem for fourth powers, Ann. of Math. 40
       (1939), 731–747.
[31]          , On sums of positive integral kth powers, Amer. J. Math. 64
       (1942), 189–198.
[32]         , On Waring’s problem for fifth and sixth powers, Amer. J.
       Math. 64 (1942), 199–207.
[33]         , Sums of three positive cubes, J. London Math. Soc. 25 (1950),
       339–343.
[34]          , The collected works of Harold Davenport, Volume III (B.
       J. Birch, H. Halberstam and C. A. Rogers, eds.), Academic Press,
       London, 1977.
[35] H. Davenport and P. Erdős, On sums of positive integral kth powers,
     Ann. of Math. 40 (1939), 533–536.
[36] H. Davenport and H. Heilbronn, Note on a result in the additive
     theory of numbers, Proc. London Math. Soc. (2) 43 (1937), 142–151.
[37]         , On Waring’s problem: two cubes and one square, Proc. Lon-
       don Math. Soc. (2) 43 (1937), 73–104.
[38] H. Davenport, D. J. Lewis, and A. Schinzel, Equations of the form
     f (x) = g(y), Quart. J. Math. Oxford (2) 12 (1961), 304–312.
[39] M. Davidson, Sums of k-th powers in number fields, Mathematika 45
     (1998), 359–370.
[40]          , A new minor-arcs estimate for number fields, Topics in num-
       ber theory (University Park, PA, 1997), Kluwer Acad. Publ., Dor-
       drecht, 1999, pp. 151–161.
[41]          , On Waring’s problem in number fields, J. London Math. Soc.
       (2) 59 (1999), 435–447.
[42]          , On Siegel’s conjecture in Waring’s problem, to appear, 2001.
[43] J.-M. Deshouillers, F. Hennecart, K. Kawada, B. Landreau, and T. D.
     Wooley, Sums of biquadrates: a survey, in preparation, 2001.
[44] J.-M. Deshouillers,        F. Hennecart,      and B.        Landreau,
     7, 373, 170, 279, 850, Math. Comp. 69 (2000), 421–439.
[45]           , Waring’s problem for sixteen biquadrates – Numerical re-
       sults, J. Théorie Nombres Bordeaux 12 (2000), 411–422, Colloque
       International de Théorie des Nombres (Talence, 1999).
[46] J.-M. Deshouillers, K. Kawada, and T. D. Wooley, On sums of sixteen
     biquadrates, in preparation, 2001.
[47] L. E. Dickson, All integers except 23 and 239 are sums of eight cubes,
     Bull. Amer. Math. Soc. 45 (1939), 588–591.
[48]          , History of the theory of numbers, Vol. II: Diophantine anal-
       ysis, Chelsea, New York, 1966.
[49] A. K. Dubitskas, A lower bound on the value k(3/2)k k, Uspekhi Mat.
     Nauk 45 (1990), 153–154, translation in: Russian Math. Surveys 45
     (1990), 163–164.
[50] Y. Eda, On Waring’s problem in an algebraic number field, Rev.
     Columbiana Math. 9 (1975), 29–73.
[51] G. Effinger and D. Hayes, Additive number theory of polynomials over
     a finite field, Oxford University Press, Oxford, 1991.
[52] T. Estermann, On Waring’s problem for fourth and higher powers,
     Acta Arith. 2 (1937), 197–211.
[53] K. B. Ford, New estimates for mean values of Weyl sums, Internat.
     Math. Res. Notices (1995), 155–171.
[54]         , The representation of numbers as sums of unlike powers. II,
       J. Amer. Math. Soc. 9 (1996), 919–940.
[55]         , Waring’s problem with polynomial summands, J. London
       Math. Soc. (2) 61 (2000), 671–680.
[56] C. F. Gauss, Disquisitiones arithmeticæ, Leipzig, 1801.
[57] G. Harcos, Waring’s problem with small prime factors, Acta Arith.
     80 (1997), 165–185.
[58] G. H. Hardy and J. E. Littlewood, A new solution of Waring’s prob-
     lem, Quart. J. Math. Oxford 48 (1920), 272–293.
[59]         , Some problems of “Partitio Numerorum”: I. A new solution
       of Waring’s problem, Göttingen Nachrichten (1920), 33–54.
[60]           , Some problems of “Partitio Numerorum”: II. Proof that ev-
       ery large number is the sum of at most 21 biquadrates, Math. Z. 9
       (1921), 14–27.
[61]           , Some problems of “Partitio Numerorum”: IV. The singular
       series in Waring’s Problem and the value of the number G(k), Math.
       Z. 12 (1922), 161–188.
[62]          , Some problems of “Partitio Numerorum” (VI): Further re-
       searches in Waring’s problem, Math. Z. 23 (1925), 1–37.
[63]          , Some problems of “Partitio Numerorum” (VIII): The num-
       ber Γ(k) in Waring’s problem, Proc. London Math. Soc. (2) 28 (1928),
       518–542.
[64] G. H. Hardy and S. Ramanujan, Asymptotic formulae in combinatory
     analysis, Proc. London Math. Soc. (2) 17 (1918), 75–115.
[65] D. R. Heath-Brown, Weyl’s inequality, Hua’s inequality, and War-
     ing’s problem, J. London Math. Soc. (2) 38 (1988), 396–414.
[66]           , Weyl’s inequality and Hua’s inequality, Number Theory
       (Ulm, 1987), Lecture Notes in Math., vol. 1380, Springer-Verlag,
       Berlin, 1989, pp. 87–92.
[67]          , The circle method and diagonal cubic forms, Philos. Trans.
       Roy. Soc. London Ser. A 356 (1998), 673–699.
[68] H. Heilbronn, Über das Waringsche Problem, Acta Arith. 1 (1936),
     212–221.
[69] D. Hilbert, Beweis für Darstellbarkeit der ganzen Zahlen durch eine
     feste Anzahl nter Potenzen Waringsche Problem, Nach. Königl. Ges.
     Wiss. Göttingen math.-phys. Kl. (1909), 17–36, Math. Ann. 67
     (1909), 281–300.
[70] C. Hooley, On a new approach to various problems of Waring’s type,
     Recent progress in analytic number theory, Vol. 1 (Durham, 1979),
     Academic Press, London, 1981, pp. 127–191.
[71]         , On Waring’s problem for two squares and three cubes, J.
       Reine Angew. Math. 328 (1981), 161–207.
[72]         , On some topics connected with Waring’s problem, J. Reine
       Angew. Math. 369 (1986), 110–153.
[73]          , On Waring’s problem, Acta Math. 157 (1986), 49–97.
[74]          , On Hypothesis K ∗ in Waring’s problem, Sieve methods, ex-
       ponential sums, and their applications in number theory (Cardiff,
       1995), Cambridge Univ. Press, Cambridge, 1997, pp. 175–185.
[75] L.-K. Hua, On Waring’s problem, Quart. J. Math. Oxford 9 (1938),
     199–202.
[76]          , Some results on Waring’s problem for smaller powers, C. R.
       Acad. Sci. URSS (2) 18 (1938), 527–528.
[77]           , An improvement of Vinogradov’s mean-value theorem and
       several applications, Quart. J. Math. Oxford 20 (1949), 48–61.
[78]         , Die Abschätzungen von Exponentialsummen und ihre An-
       wendung in der Zahlentheorie, B.G. Teubner, Leipzig, 1959.
[79]          , Additive theory of prime numbers, American Math. Soc.,
       Providence, Rhode Island, 1965.
[80] W. C. Jagy and I. Kaplansky, Sums of squares, cubes, and higher
     powers, Experiment. Math. 4 (1995), 169–173.
[81] R. D. James, On Waring’s problem for odd powers, Proc. London
     Math. Soc. 37 (1934), 257–291.
[82] K. Kawada and T. D. Wooley, Sums of fourth powers and related
     topics, J. Reine Angew. Math. 512 (1999), 173–223.
[83]          , On the Waring-Goldbach problem for fourth and fifth powers,
       Proc. London Math. Soc. (3) 83 (2001), 1–50.
[84] O. Körner, Über das Waringsche Problem in algebraischen
     Zahlkörpern, Math. Ann. 144 (1961), 224–238.
[85] J. M. Kubina and M. C. Wunderlich, Extending Waring’s conjecture
     to 471, 600, 000, Math. Comp. 55 (1990), 815–820.
[86] E. Landau, Über eine Anwendung der Primzahlen auf das Waringsche
     Problem in der elementaren Zahlentheorie, Math. Ann. 66 (1909),
     102–105.
[87] Ju. V. Linnik, On the representation of large numbers as sums of
     seven cubes, Dokl. Akad. Nauk SSSR 35 (1942), 162.
[88]          , On the representation of large numbers as sums of seven
       cubes, Mat. Sb. 12 (1943), 218–224.
[89] M. G. Lu, On Waring’s problem for cubes and fifth power, Sci. China
     Ser. A 36 (1993), 641–662.
[90] K. Mahler, Note on hypothesis K of Hardy and Littlewood, J. London
     Math. Soc. 11 (1936), 136–138.
[91]          , On the fractional parts of the powers of a rational number
       (II), Mathematika 4 (1957), 122–124.
[92] K. S. McCurley, An effective seven cube theorem, J. Number Theory
     19 (1984), 176–183.
[93] O. E. Meissner, Über die Darstellung der Zahlen einiger algebraischen
     Zahlkörper als Summen von Quadratzahlen des Körpers, Arch. Math.
     Phys. (3) 7 (1904), 266–268.
[94] Z. Z. Meng, Some new results on Waring’s problem, J. China Univ.
     Sci. Tech. 27 (1997), 1–5.
[95] L. J. Mordell, On the representation of algebraic numbers as a sum
     of four squares, Proc. Cambridge Philos. Soc. 20 (1921), 250–256.
[96] V. Narasimhamurti, On Waring’s problem for 8th, 9th, and 10th pow-
     ers, J. Indian Math. Soc. (N.S.) 5 (1941), 122.
[97] V. I. Nechaev, Waring’s problem for polynomials, Trudy Mat. Inst.
     Steklov, Izdat. Akad. Nauk SSSR, Moscow 38 (1951), 190–243.
[98] C. P. Ramanujam, Sums of m-th powers in p-adic rings, Mathematika
     10 (1963), 137–146.
[99] K. Sambasiva Rao, On Waring’s problem for smaller powers, J. In-
     dian Math. Soc. 5 (1941), 117–121.
[100] C. J. Ringrose, Sums of three cubes, J. London Math. Soc. (2) 33
      (1986), 407–413.
[101] K. F. Roth, Proof that almost all positive integers are sums of a
      square, a positive cube and a fourth power, J. London Math. Soc. 24
      (1949), 4–13.
[102] C. L. Siegel, Darstellung total positiver Zahlen durch Quadrate, Math.
      Z. 11 (1921), 246–275.
[103]         , Additive Theorie der Zahlkörper II, Math. Ann. 88 (1923),
        184–210.
[104]           , Generalisation of Waring’s problem to algebraic number
        fields, Amer. J. Math. 66 (1944), 122–136.
[105]          , Sums of m-th powers of algebraic integers, Ann. of Math. 46
        (1945), 313–339.
[106] T. Tatuzawa, On Waring’s problem in algebraic number fields, Acta
      Arith. 24 (1973), 37–60.
[107] K. Thanigasalam, On Waring’s problem, Acta Arith. 38 (1980), 141–
      155.
[108]          , Some new estimates for G(k) in Waring’s problem, Acta
        Arith. 42 (1982), 73–78.
[109]           , Improvement on Davenport’s iterative method and new re-
        sults in additive number theory, I, Acta Arith. 46 (1985), 1–31.
[110]           , Improvement on Davenport’s iterative method and new re-
        sults in additive number theory, II. Proof that G(5) ≤ 22, Acta Arith.
        46 (1986), 91–112.
[111]           , Improvement on Davenport’s iterative method and new re-
        sults in additive number theory, III, Acta Arith. 48 (1987), 97–116.
[112]         , On sums of positive integral powers and simple proof of
        G(6) ≤ 31, Bull. Calcutta Math. Soc. 81 (1989), 279–294.
[113]         , On admissible exponents for kth powers, Bull. Calcutta
        Math. Soc. 86 (1994), 175–178.
[114] K.-C. Tong, On Waring’s problem, Advancement in Math. 3 (1957),
      602–607.
[115] R. C. Vaughan, Homogeneous additive equations and Waring’s prob-
      lem, Acta Arith. 33 (1977), 231–253.
[116]          , A ternary additive problem, Proc. London Math. Soc. (3) 41
        (1980), 516–532.
[117]           , Recent work in additive prime number theory, Proceedings of
        the International Congress of Mathematicians (Helsinki, 1978), Acad.
        Sci. Fennica, 1980, pp. 389–394.
[118]            , Sums of three cubes, Bull. London Math. Soc. 17 (1985),
        17–20.
[119]          , On Waring’s problem for cubes, J. Reine Angew. Math. 365
        (1986), 122–170.
[120]          , On Waring’s problem for sixth powers, J. London Math. Soc.
        (2) 33 (1986), 227–236.
[121]         , On Waring’s problem for smaller exponents, Proc. London
        Math. Soc. (3) 52 (1986), 445–463.
[122]          , On Waring’s problem for smaller exponents. II, Mathematika
        33 (1986), 6–22.
[123]         , On Waring’s problem: one square and five cubes, Quart. J.
        Math. Oxford (2) 37 (1986), 117–127.
[124]         , A new iterative method in Waring’s problem, Acta Math.
        162 (1989), 1–71.
[125]          , On Waring’s problem for cubes II, J. London Math. Soc. (2)
        39 (1989), 205–218.
[126]         , A new iterative method in Waring’s problem II, J. London
        Math. Soc. (2) 39 (1989), 219–230.
[127]          , The use in additive number theory of numbers without large
        prime factors, Philos. Trans. Roy. Soc. London Ser. A 345 (1993),
        363–376.
[128]           , The Hardy-Littlewood Method, 2nd edition, Cambridge Uni-
        versity Press, Cambridge, 1997.
[129] R. C. Vaughan and T. D. Wooley, On Waring’s problem: some re-
      finements, Proc. London Math. Soc. (3) 63 (1991), 35–68.
[130]          , Further improvements in Waring’s problem, III: Eighth pow-
        ers, Philos. Trans. Roy. Soc. London Ser. A 345 (1993), 385–396.
[131]         , Further improvements in Waring’s problem, II: Sixth powers,
        Duke Math. J. 76 (1994), 683–710.
[132]          , Further improvements in Waring’s problem, Acta Math. 174
        (1995), 147–240.
[133]         , On a certain nonary cubic form and related equations, Duke
        Math. J. 80 (1995), 669–735.
[134]          , Further improvements in Waring’s problem, IV: Higher pow-
        ers, Acta Arith. 94 (2000), 203–285.
[135] I. M. Vinogradov, A new estimate for G(n) in Waring’s problem,
      Dokl. Akad. Nauk SSSR 5 (1934), 249–253.
[136]          , A new solution of Waring’s problem, Dokl. Akad. Nauk SSSR
        2 (1934), 337–341.
[137]         , On some new results in the analytic theory of numbers, C.
        R. Acad. Sci. Paris, Sér. A 199 (1934), 174–175.
[138]         , On the upper bound for G(n) in Waring’s problem, Izv. Akad.
        Nauk SSSR Ser. Phiz.-Matem. 10 (1934), 1455–1469.
[139]        , A new variant of the proof of Waring’s theorem, Trud.
        Matem. instituta it. V. A. Steklov 9 (1935), 5–15.
[140]          , A new variant of the proof of Waring’s theorem, C. R. Acad.
        Sci. Paris, Sér. A 200 (1935), 182–184.
[141]         , An asymptotic formula for the number of representations in
        Waring’s problem, Mat. Sb. 42 (1935), 531–534.
[142]          , New estimates for Weyl sums, Dokl. Akad. Nauk SSSR 8
        (1935), 195–198.
[143]          , On Waring’s problem, Ann. of Math. 36 (1935), 395–405.
[144]          , On Weyl’s sums, Mat. Sb. 42 (1935), 521–530.
[145]          , Representation of an odd number as a sum of three primes,
        Dokl. Akad. Nauk SSSR 15 (1937), 6–7.
[146]          , Some theorems concerning the theory of primes, Mat. Sb. 44
        (1937), 179–195.
[147]          , The method of trigonometrical sums in the theory of numbers,
        Trav. Inst. Math. Stekloff 23 (1947), 109 pp.
[148]         , On an upper bound for G(n), Izv. Akad. Nauk SSSR Ser.
        Mat. 23 (1959), 637–642.
[149]          , Selected Works (translated from the Russian by N. Psv),
        Springer-Verlag, Berlin, 1985.
[150] E. Waring, Meditationes Algebraicæ, second edition, Archdeacon,
      Cambridge, 1770.
[151]          , Meditationes Algebraicæ, third edition, Archdeacon, Cam-
        bridge, 1782.
[152]          , Meditationes Algebraicæ, American Math. Soc., Providence,
        1991, translation by Dennis Weeks of the 1782 edition.
[153] G. L. Watson, A proof of the seven cube theorem, J. London Math.
      Soc. 26 (1951), 153–156.
[154] H. Weyl, Über die Gleichverteilung von Zahlen mod Eins, Math. Ann.
      77 (1916), 313–352.
[155] T. D. Wooley, Large improvements in Waring’s problem, Ann. of
      Math. 135 (1992), 131–164.
[156]          , On Vinogradov’s mean value theorem, Mathematika 39
        (1992), 379–399.
[157]           , The application of a new mean value theorem to the fractional
        parts of polynomials, Acta Arith. 65 (1993), 163–179.
[158]          , Breaking classical convexity in Waring’s problem: sums of
        cubes and quasi-diagonal behaviour, Invent. Math. 122 (1995), 421–
        451.
[159]          , New estimates for smooth Weyl sums, J. London Math. Soc.
        (2) 51 (1995), 1–13.
[160]         , On exponential sums over smooth numbers, J. Reine Angew.
        Math. 488 (1997), 79–140.
[161]         , Quasi-diagonal behaviour and smooth Weyl sums, Monatsh.
        Math. 130 (2000), 161–170.
[162]   , Sums of three cubes, Mathematika, to appear, 2001.

## 引文原文摘录（供核对）

1. "It is presumed that by this, in modern notation, Waring meant that for every $k\ge 3$ there are numbers $s$ such that every natural number is the sum of at most $s$ $k$-th powers of natural numbers and that the smallest such number $g(k)$ satisfies $g(3)=9$, $g(4)=19$."
2. "A much more challenging question is the value, for $k\ge 2$, of the function $G(k)$, the smallest number $t$ such that every sufficiently large number is the sum of at most $t$ $k$-th powers of positive integers."
3. "where $\theta$ is 2 or 3 according as $[(4/3)^k][(3/2)^k]+[(4/3)^k]+[(3/2)^k]$ equals or exceeds $2^k$."
4. "There has been considerable activity reducing this upper bound over the years, and Table 1 below presents upper bounds for $G(k)$ that were probably the best that were known at the time they appeared, at least for $k$ sufficiently large."
5. "The last entry on this list has been refined further by Wooley [159], and this provides the estimate $G(k)\le k(\log k+\log\log k+2+O(\log\log k/\log k))$ that remains the sharpest available for larger exponents $k$."

## 译注与存疑

1. **翻译范围**：第一批（导读层）只译题录与 §1–§3；§4–§17 的全文译文已补入本文件正文；文末参考文献保留英文原文。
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

（五篇均已按上述版本全文逐段译出；参考文献表保留英文原文。）

| | 标题 | 作者 | 出处 | 版本/日期 | 链接 | AI 参与（原文声明） |
|---|---|---|---|---|---|---|
| 文献一 | A linear bound in Waring's problem | Sam Chow、Rainer Dietmann | arXiv:2611.29821 | v1 2026-11-22；v2 2026-12-05；19 页 | https://arxiv.org/abs/2611.29821 | 「The work was carried out by GPT-6.2 Astra, rewritten by the authors, and proof-read by GPT-6.2 Astra.」；OpenAI「ChatGPT for Academic Researchers」资助 |
| 文献二 | Explicit linear bounds in Waring's problem | Trevor D. Wooley | Hexagon:2611.01301 | 页面「Version 2 / Nov 29, 2026」；版本历史 v2「Dec 03, 2026」；v1 112 页，v2 196 页 | https://hexagonmath.org/2611.01301 | 与 Anthropic Claude（Fable 5.2、Opus 5.5）的长期对话产物；作者核对数学论证并轻度编辑；附录计算轻度核对 |
| 文献三 | Linear bounds and restricted moments in Waring's problem | Morley Davidson | arXiv:2611.38306 | v1 2026-11-27；v2 2026-12-04；73 页 | https://arxiv.org/abs/2611.38306 | OpenAI ChatGPT（GPT-6）广泛用于探索、证明、数值实验、证书、Lean 形式化、文献调研、起草修订；作者承担责任 |
| 文献四 | An improved asymptotic coefficient for Waring's problem | Morley Davidson | Hexagon:2612.00087 | 页面「Version 2 / Dec 01, 2026」；版本历史 v2「Dec 04, 2026」；PDF「4 December 2026 (version 2)」；30 页 | https://hexagonmath.org/2612.00087 | 「AI used: GPT-Astra 6.2 (Ultra, 30 minutes of mathematical research time)」 |
| 文献五 | Waring's Problem: A Survey | R. C. Vaughan、T. D. Wooley | 2002 年综述（取自 Purdue 主页 Wooley 个人主页） | PDF 元数据 2002-02-26；40 页；全文 §1–§17 译出 | https://www.math.purdue.edu/~twooley/publ/2002%20wps.pdf | 无（2002 年文本） |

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

