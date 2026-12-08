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