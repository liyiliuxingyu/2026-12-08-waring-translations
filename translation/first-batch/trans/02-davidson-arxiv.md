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