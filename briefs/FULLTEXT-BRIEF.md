# 全文翻译任务总则（第二批：全文逐段）

## 背景
用户要求：把照片所列五篇文献**全文**（最新版本）**逐段**译成中文（中国）。第一批已译出各篇题录、摘要、引言与主要结果（见 /root/workspace/waring/trans/*.md）；本批补译其余全部正文与附录。

## 底本（均为本地已下载的最新版本）
| 编号 | 文献 | 源文件 / PDF | 页数 |
|---|---|---|---|
| 文献一 | Chow & Dietmann, arXiv:2611.29821v2 | chow-dietmann.txt / .pdf | 19 |
| 文献二 | Wooley, Hexagon:2611.01301v2 | wooley-hexagon.txt / .pdf | 196 |
| 文献三 | Davidson, arXiv:2611.38306v2 | davidson-arxiv.txt / .pdf | 73 |
| 文献四 | Davidson, Hexagon:2612.00087v2 | davidson-hexagon.txt / .pdf | 30 |
| 文献五 | Vaughan & Wooley, Waring's Problem: A Survey (2002) | wps.txt / .pdf | 40 |

所有源文件在 /root/workspace/waring/ 下。已有第一批译文样式参照：
- 文献一：trans/01-chow-dietmann.md
- 文献二：trans/03-wooley-hexagon.md
- 文献三：trans/02-davidson-arxiv.md
- 文献四：trans/04-davidson-hexagon.md
- 文献五：trans/05-vaughan-wooley-survey.md

## 硬性要求（全文版更严格）
1. **逐段全译，不得概括、省略、跳段**。每一段正文（含证明、注记、例子、定理前的说明、脚注）都要译出；数学公式原样保留（LaTeX），定理/引理/命题/注/式号一律保留原编号。
2. 目录、参考文献**不翻译**（参考文献保留英文条目，标题可译；由 Lead 统一附上）。正文中的引用编号 [12] 等保留。
3. 表格：翻译表题、列头与文字单元格；数字与公式照录。
4. 术语按统一表（见下）；人名、机构、模型名不译；AI 参与声明逐字忠实。
5. 源 .txt 的公式可能错排/拆行：**关键公式必须用 PDF 核对**，命令示例：
   - 查看第 p 页文本：pdftotext -layout -f p -l p wooley-hexagon.pdf -
   - 若仍看不清，转图片：pdftoppm -f p -l p -r 150 -png wooley-hexagon.pdf /tmp/w 然后用 read_image 查看 /tmp/w-*.png
6. 标题层级与第一批译文保持一致：
   - 文献一：\`### 2. Setup（设置）\`，定理写作 \`**定理 2.1（Theorem 2.1）.**\`
   - 文献二：\`### 2. 显式界（The explicit bound）\`、\`#### 2.2. …\`
   - 文献三：\`### 2 标记根及其完全和（Marked roots and their complete sums）\`
   - 文献四：\`### 4 对 Taylor 步长取平均（Averaging over the Taylor step）\`
   - 文献五：\`### 4　立方（Cubes）\`
7. 输出：只写自己的输出文件（见任务卡）。若一个文件过大，可拆成 \`<文件名>-1.md\`、\`<文件名>-2.md\`（按序），务必逐段接续，不得缺段。
8. 不要写「题录」「摘要」「译注与存疑」等第一批的结构；本批只输出正文/附录的连续译文（段内必要处可用【译注】）。
9. 译完必须自查：按源文件行号范围核对是否每段都有对应译文；在给 lead 的简报里写明：覆盖的行号范围与页范围、输出文件、拆分数、存疑点。
10. 只读源文件与他人文件，不修改；不联网。

## 统一术语表（延续第一批）
Waring's problem = Waring 问题（华林问题）；perfect k-th powers = 完全 k 次幂；sufficiently large = 充分大；order of magnitude = 阶（数量级）；implied constant = 隐含常数；circle method = 圆法；major/minor arcs = 优弧/劣弧；Weyl sum = Weyl 和；smooth Weyl sums = 光滑 Weyl 和；smooth numbers = 光滑数；Vinogradov's mean value theorem = Vinogradov 中值定理；mean value estimate = 中值估计；efficient differencing = 有效差分法；diminishing ranges = 递减区间法；exponential sum = 指数和；Gram matrix = Gram 矩阵；fibre = 纤维；large sieve = 大筛法；Farey fractions = Farey 分数；conductor = 导子；Taylor shift/coefficients = Taylor 平移/系数；marked roots/moments = 标记根/标记矩；squarefree = 无平方因子；asymptotic formula = 渐近公式；natural density = 自然密度；exceptional set = 例外集；primitive local representation = 本原局部表示；locally soluble = 局部可解；almost all = 几乎所有；powers of two = 2 的幂；stationary phase = 驻相法；arithmetic van der Corput transformations = 算术 van der Corput 变换；power map = 幂映射；numerical certificate = 数值证书；supporting line = 支撑线；conductor profile = 导子剖面；exponent pair = 指数对；fractional parts = 小数部分；potential = 势函数；admissible = 容许的；permissible = 许可的；pruning = 剪枝；regime = 情形/区制；saving = 节省（量）；excess = 超出量；Hölder/Cauchy inequality = Hölder/Cauchy 不等式；Bessel inequality = Bessel 不等式；Riemann–Stieltjes integral = Riemann–Stieltjes 积分；singular series/integral = 奇异级数/奇异积分；Lean formalization = Lean 形式化；GPT-6.2 Astra / Claude / GPT-Astra 6.2 等不译。
