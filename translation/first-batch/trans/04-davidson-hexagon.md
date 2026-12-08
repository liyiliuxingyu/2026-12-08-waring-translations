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
