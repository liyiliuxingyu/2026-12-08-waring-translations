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
