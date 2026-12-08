# 五篇文献中译任务总则（所有译者必读）

## 背景
用户发来手机截图：短视频问「最多準用幾個？」，公式 n = □^k + □^k + … + □（正整數），字幕「才能保證每個數都夠用」；评论区 @myth-543 列出下面五个来源并写「翻譯成中文（中國）」，@zandrawaoo5777 评论「數學家比以前更忙」。用户要求：读取这些文献，**严谨**译成中文（中国）。

## 五个来源（源文件均已在 /root/workspace/waring/ 下，PDF 也已转成 .txt）
1. arXiv:2611.29821v2 — S. Chow & R. Dietmann, "A linear bound in Waring's problem" — chow-dietmann.txt / .pdf
2. arXiv:2611.38306v2 — M. Davidson, "Linear bounds and restricted moments in Waring's problem" — davidson-arxiv.txt / .pdf
3. Hexagon:2611.01301v2 — T. D. Wooley, "Explicit linear bounds in Waring's problem" — wooley-hexagon.txt / .pdf；Hexagon 页面文本 h1.txt
4. Hexagon:2612.00087v2 — M. Davidson, "An improved asymptotic coefficient for Waring's problem" — davidson-hexagon.txt / .pdf；Hexagon 页面文本 h2.txt
5. R. C. Vaughan & T. D. Wooley, "Waring's Problem: A Survey" (2002) — wps.txt / wps.pdf

## 硬性要求
1. **严谨、逐句忠实**：不得概括代替翻译，不得增删内容；原文有歧义、术语难定、公式排版混乱时，用【译注】说明，不得含糊带过或凭想象补全。
2. **数字、常数、定理编号、公式符号逐字核对**（译完自己回查一遍）。公式一律用 LaTeX（行内 $...$，独立 $$...$$），保持原文编号（Theorem 1.1 → 定理 1.1）。参考文献编号 [12]、[43] 等原样保留。
3. **人名、机构、期刊、模型名不译**：Wooley、Chow、Dietmann、Davidson、Vaughan、Vinogradov、Brüdern、Davenport、Hardy、Littlewood、Hilbert、Bourgain、Demeter、Guth、Karatsuba、Mahler、Beukers、Bennett、Sawin、Hase-Liu、Halász、Montgomery、Erdős、Ramanujan、OpenAI、GPT-6.2 Astra、ChatGPT、Claude、Lean、arXiv、Hexagon。
4. 术语按下方统一表；重要术语首次出现可加英文原词，如「光滑 Weyl 和（smooth Weyl sums）」。
5. 输出**简体中文（中国大陆）**；数学式用半角；保持原文段落与标题结构。
6. **AI 参与声明必须逐字忠实翻译**（几篇文献都有，且是重点），不得改写、弱化或添加评论；可在译注里客观注明原文这一表述。
7. 只写自己负责的输出文件，不改动他人文件、源文件与 PDF。
8. 译完在文件末尾写「译注与存疑」：术语选择理由、原文疑似笔误/排版问题、AI 声明情况、你无法核实的表述。

## 统一术语表
| 英文 | 中文译法 | 说明 |
|---|---|---|
| Waring's problem | Waring 问题（华林问题） | 首次出现写全，后文用 Waring 问题 |
| perfect k-th powers | 完全 k 次幂（正整数的 k 次幂） | |
| sufficiently large | 充分大 | |
| at most s | 至多 s 个 | |
| G(k), g(k), G1(k), G+(k) | 原符号不译 | 保持 G(k)、g(k)、G₁(k)、G⁺(k) |
| circle method / Hardy–Littlewood method | 圆法 / Hardy–Littlewood 方法 | |
| major arcs / minor arcs | 优弧 / 劣弧 | 首次出现加英文 |
| Weyl sum | Weyl 和 | |
| smooth Weyl sums、smooth numbers | 光滑 Weyl 和、光滑数 | |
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
| order of magnitude | 阶（数量级） | |
| implied constant | 隐含常数 | |
| representation | 表示 | |
| congruence condition | 同余条件 | |
| primitive local representation | 本原局部表示 | |
| locally soluble | 局部可解 | |
| almost all | 几乎所有 | |
| powers of two | 2 的幂 | |
| Hölder's inequality、Cauchy's inequality | Hölder 不等式、Cauchy 不等式 | |
| stationary phase | 驻相法 | |
| arithmetic van der Corput transformations | 算术 van der Corput 变换 | |
| power map | 幂映射 | |
| numerical certificate | 数值证书 | |
| support line | 支撑线 | |
| conductor profile | 导子剖面 | |
| Lean formalization | Lean 形式化 | |
| \ll, \gg, \asymp, O, o, ~ | 原样保留 | |

## 输出格式（严格遵守，便于总装）
文件开头：一级标题 `# 文献N：<中文标题>`
然后依次：
```
## 题录
- 原文标题：...
- 作者：...
- 出处与版本：...（arXiv 编号/Hexagon 编号、首次提交日期、修订日期、页数等）
- 分类/关键词：...（有则译，无则略）
- 原文语言：英文
## 摘要（全译）
...
## 正文翻译
（按原文结构逐节翻译，保留节号；必要时用「（原文 §1.2）」标注）
...
## 引文原文摘录（供核对）
（列出 2–5 处关键英文原句，供 Lead 抽查；简短）
## 译注与存疑
...
```
